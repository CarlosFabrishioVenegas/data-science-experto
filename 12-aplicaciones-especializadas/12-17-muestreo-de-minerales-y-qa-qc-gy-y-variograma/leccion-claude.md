# Muestreo de minerales y QA/QC: Gy y variograma

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Antes de afinar un modelo de ley hay que saber cuánto se equivoca la muestra. En minería el error del muestreo suele ser varias veces mayor que el del laboratorio, y ningún algoritmo lo quita.

## Intuición

Tienes un balde con mil canicas grises y tres rojas. Sacas un puñado de cincuenta. Lo más probable es que no salga ninguna roja, y dirás «no hay». Si sale una, dirás que hay veinte en el balde. La balanza y el ojo funcionaron perfecto. Falló el puñado.

Una roca con poco metal se comporta igual. El cobre viene en granos, y una muestra pequeña de roca gruesa contiene muy pocos. Hay dos salidas: tomar más masa o moler antes de dividir. La teoría de Pierre Gy dice cuánto de cada una.

El control de calidad, QA/QC, es la otra mitad: poner muestras de respuesta conocida, a ciegas, para saber si el laboratorio repite y si acierta.

## Definición formal

**Error fundamental.** El mínimo inevitable por la heterogeneidad del material, incluso con un muestreo perfecto. Su varianza relativa es

s² = C · d³ · (1/Mₛ − 1/M_L), con C = c · l · f · g

- d: tamaño de partícula (el que deja pasar 95 %), en cm;
- Mₛ y M_L: masa de la muestra y del lote, en gramos;
- c: factor mineralógico; crece cuando la ley baja;
- l: liberación, entre 0 y 1; aquí l = √(d_lib/d);
- f ≈ 0,5: forma; g ≈ 0,25: distribución de tamaños.

**Otros errores.** Segregación (finos abajo), delimitación y extracción (el cortador no toma toda la corriente), preparación y análisis.

**QA/QC:**

- duplicado de campo: repite todo el proceso; mide el error total;
- duplicado de pulpa: repite solo el análisis; mide el laboratorio;
- estándar certificado: ley conocida; mide el sesgo;
- blanco: sin metal; mide contaminación.

**Variograma.** γ(h) = ½·media[(x(t+h) − x(t))²]. Su valor cerca de cero (pepita) junta errores de muestreo y análisis. Su crecimiento dice qué tan rápido cambia el proceso.

## Desarrollo paso a paso

**Paso 1. Lo que manda es d³.** Si reduces el tamaño a la mitad, la masa necesaria cae ocho veces (algo menos, porque la liberación sube). Por eso se tritura antes de cuartear y nunca al revés.

**Paso 2. Sumar etapas.** Cada división agrega su varianza: s² total = Σ s² de cada etapa. Una sola etapa mala domina el resultado.

**Paso 3. Separar con duplicados.** De cada par se calcula la diferencia relativa r. La varianza de una sola medición es media(r²)/2. Con duplicados de campo sale el total; con pulpas, el laboratorio. La resta de varianzas es muestreo y preparación.

**Paso 4. Buscar sesgo con estándares.** Se compara la media con el valor certificado mediante una prueba t. La precisión (repetir) y la exactitud (acertar) son cosas distintas: un laboratorio puede repetir muy bien un número equivocado.

**Paso 5. Elegir cada cuánto muestrear.** Si el proceso tiene memoria, muestras muy seguidas agregan poco. Si se espacian más que esa memoria, el promedio del turno pierde precisión rápido.

**Paso 6. Decidir.** Fija antes la regla. Por ejemplo: lote rechazado si un estándar cae fuera de 3 desviaciones, o dos seguidos fuera de 2.

## Ejemplo resuelto con números

**Error fundamental a mano.** Mineral con 0,8 % de cobre en calcopirita (34,6 % de cobre).

1. Fracción de calcopirita: a = 0,008/0,346 = 0,0231.
2. Factor c = (1 − a)/a · [(1 − a)·4,2 + a·2,65] = 42,3 · 4,16 ≈ 176 g/cm³.
3. Con d = 1 cm y liberación a 0,1 mm: l = √(0,01/1) = 0,1.
4. C = 176 · 0,1 · 0,5 · 0,25 = 2,2 g/cm³.
5. Con 5 kg: s² = 2,2 · 1/5 000 = 0,00044. Raíz: **2,1 %** relativo.

| Tamaño | Masa | Error relativo |
|---|---|---|
| 25 mm | 5 kg | 6,6 % |
| 10 mm | 5 kg | 2,1 % |
| 2 mm | 500 g | 0,9 % |
| 0,1 mm | 1 g | 0,5 % |

Para bajar a 3 % con mineral de 10 mm hacen falta 2,4 kg.

**QA/QC de 120 lotes.** Los duplicados de campo dan un error total de 11,1 %. Las pulpas, 2,0 %. Entonces el muestreo y la preparación aportan √(11,1² − 2,0²) = 10,9 %. **El laboratorio explica 3 % de la varianza.** Cambiar de laboratorio no arreglará nada.

**Sesgo.** El estándar de 0,80 % da 0,821 de media en 40 análisis: +2,6 %, con p cercano a cero. Es poco al lado del 11 %, pero no se cancela al promediar. En un mes de producción, el error al azar casi desaparece y el sesgo queda entero.

**Intervalo de muestreo en la faja.** Error de la ley media de un turno de 12 horas:

| Cada | Error |
|---|---|
| 10 min | 1,0 % |
| 30 min | 1,9 % |
| 60 min | 3,1 % |
| 120 min | 5,1 % |
| 240 min | 8,6 % |

## En Python

```python
import numpy as np
from scipy import stats
rng = np.random.default_rng(1)

# 1. Error fundamental de Gy para mineral de cobre con calcopirita
def gy(ley, d_cm, masa_g, liberacion_cm=0.01, cu_mineral=0.346, rho_m=4.2, rho_g=2.65):
    a = ley / cu_mineral                                  # fracción de calcopirita
    c = (1 - a) / a * ((1 - a) * rho_m + a * rho_g)       # factor mineralógico, g/cm3
    l = min(1, np.sqrt(liberacion_cm / d_cm))             # factor de liberación
    return np.sqrt(c * l * 0.5 * 0.25 * d_cm ** 3 / masa_g)   # desviación relativa
for d, masa in ((2.5, 5000), (1.0, 5000), (0.2, 500), (0.0106, 1)):
    print(f"tamaño {d * 10:6.2f} mm, masa {masa:5d} g -> error relativo {gy(0.008, d, masa):.1%}")
c1 = gy(0.008, 1.0, 1) ** 2
print(f"masa para 3 % de error a 10 mm: {c1 / 0.03**2 / 1000:.1f} kg")

# 2. Programa de QA/QC: duplicados de campo y de pulpa, estándares y blancos
s_muestra, s_prep, s_lab, sesgo = 0.09, 0.05, 0.02, 0.025
ley = rng.lognormal(np.log(0.75), 0.35, 120)
campo = [ley * (1 + rng.normal(0, s_muestra, 120)) * (1 + rng.normal(0, s_prep, 120))
         * (1 + rng.normal(0, s_lab, 120)) for _ in range(2)]
pulpa = [ley * (1 + rng.normal(0, s_lab, 120)) for _ in range(2)]
rel = lambda p: np.sqrt((((p[0] - p[1]) / ((p[0] + p[1]) / 2)) ** 2).mean() / 2)
tot, lab = rel(campo), rel(pulpa)
print(f"error total {tot:.1%} | laboratorio {lab:.1%} | muestreo y preparación {np.sqrt(tot**2 - lab**2):.1%}")
print(f"parte de la varianza que viene del laboratorio: {lab**2 / tot**2:.0%}")
est = 0.80 * (1 + sesgo) * (1 + rng.normal(0, s_lab, 40))           # estándar certificado: 0,80 %
p = stats.ttest_1samp(est, 0.80)
print(f"estándar: media {est.mean():.3f}, sesgo {est.mean() / 0.80 - 1:+.1%}, p = {p.pvalue:.1e}")

# 3. ¿Cada cuánto muestrear la faja? Error de la ley media de un turno de 12 horas
n = 720
def turno():
    x = np.zeros(n + 200); e = rng.normal(0, 1, n + 200)
    for i in range(1, n + 200):
        x[i] = 0.98 * x[i - 1] + np.sqrt(1 - 0.98**2) * e[i]
    return 0.8 * (1 + 0.15 * x[200:])                              # proceso: varía 15 % y tiene memoria
E = {k: [] for k in (10, 30, 60, 120, 240)}
for _ in range(1500):
    y = turno()
    for k in E:
        m = y[rng.integers(k)::k]
        E[k].append((m * (1 + rng.normal(0, 0.08, len(m)))).mean() / y.mean() - 1)
print("error de la ley del turno:", {f"cada {k} min": f"{np.std(v):.1%}" for k, v in E.items()})
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La fórmula de Gy es un orden de magnitud.** La liberación es el factor más incierto y con oro grueso la fórmula simple falla. Se calibra con una prueba de heterogeneidad: muchas muestras del mismo lote a distintos tamaños.
- **El cortador es correcto.** Debe cruzar toda la corriente, a velocidad constante y con abertura de al menos tres veces el tamaño máximo. Si no, hay sesgo y la teoría no lo cubre.
- **Los duplicados son ciegos.** Si el laboratorio sabe cuáles son, se esmera.
- **La precisión depende de la ley.** Cerca del límite de detección el error relativo se dispara. Grafica diferencia contra ley media.
- **Periodicidad.** Si el proceso oscila cada 60 minutos y muestreas cada 60, verás siempre la misma fase. Elige el inicio al azar.

## Comparación con alternativas

| Forma de medir la ley | A favor | En contra |
|---|---|---|
| Muestra y laboratorio | exacta si se muestrea bien | lenta, pocas |
| Analizador en faja | continua, toda la masa | hay que calibrarlo con muestras |
| Sensor portátil | barato, inmediato | mide la superficie |
| Modelo o sensor virtual | rápido y sin equipo | hereda el error de su etiqueta |

## En minería y cemento

- **Techo de un modelo.** Si la etiqueta tiene 11 % de error relativo y las leyes varían 35 %, una parte de lo que ves como error del modelo es de la muestra. La cota aproximada del R² es 1 − (11/35)² = 0,90. Perseguir 0,97 es ajustar ruido.
- **Conciliación mina-planta.** Un sesgo de 2,6 % en la ley de cabeza se lee como metal perdido. Antes de buscar robos o relaves ricos, revisa estándares.
- **Cemento.** La pila de prehomogeneización existe por esto: convierte una cantera variable en una alimentación pareja. El factor de homogeneización compara la desviación a la entrada y a la salida.
- **Combustibles alternos.** La paja o los residuos son muy heterogéneos: el poder calorífico de un puñado dice poco del camión.

## En banca

El equivalente es la calidad del dato de ingreso. Si el ingreso declarado tiene 30 % de error, el modelo no puede estimar mejor que eso. Tomar 200 expedientes y verificarlos a mano es un duplicado de campo.

## Errores comunes

1. **Cuartear antes de triturar.** Se pierde la ventaja de d³.
2. **Pedir más decimales al laboratorio** cuando el problema está en la toma.
3. **Confundir precisión con exactitud.**
4. **Descartar los duplicados que no coinciden.** Son la información.
5. **Usar R² contra el laboratorio sin saber el error del laboratorio.**
6. **Muestrear donde es cómodo.** Una pala en la orilla de la pila toma lo que rodó.

## Práctica guiada

Evalúa con duplicados, blancos y estándares si un laboratorio tiene sesgo y cuánto del error viene del muestreo.

1. Simula seis meses con el código. En el cuarto mes agrega un sesgo de +4 %.
2. Haz una carta de control del estándar y di qué día lo detectas con la regla del paso 6.
3. Separa la varianza por mes con los dos tipos de duplicado.
4. Agrega contaminación: 2 % de los blancos con ley. ¿Cuántos blancos necesitas para verla?
5. Calcula cuánto metal aparente crea el sesgo en un mes de 3 millones de toneladas.

Quedó bien si tu informe dice qué lote se acepta, cuál se repite y por qué, sin mirar los parámetros con que simulaste.

## Preguntas de entrevista técnica

**1. ¿Qué pesa más en el error de una ley?** Casi siempre el muestreo primario, porque se hace con roca gruesa y el error crece con el cubo del tamaño.

**2. ¿Diferencia entre un duplicado de campo y uno de pulpa?** El primero repite desde la toma y mide todo. El segundo repite solo el análisis.

**3. Tu modelo de ley tiene R² de 0,88 y te piden 0,95. ¿Qué respondes?** Calculo el error de la etiqueta con duplicados. Si el techo es 0,90, el camino es muestrear mejor.

**4. ¿Por qué un sesgo pequeño importa?** Porque no se promedia. Un 2,6 % en la ley de cabeza es 2,6 % de metal que aparecerá como pérdida todos los meses.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Gy, *Sampling for Analytical Purposes*, y Pitard, *Theory of Sampling and Sampling Practice*.
- El diseño anidado para separar varianzas se conecta con ANOVA (tema 3.6).

## Comprueba que lo entendiste

1. Con d = 0,5 cm y la misma liberación, ¿qué masa necesitas para 3 % de error? Compárala con los 2,4 kg.
2. Los duplicados de campo dan 6 % y los de pulpa 5 %. ¿Dónde está el problema ahora?
3. Un estándar sale +3 % tres veces seguidas, siempre dentro de 2 desviaciones. ¿Lo aceptas?
