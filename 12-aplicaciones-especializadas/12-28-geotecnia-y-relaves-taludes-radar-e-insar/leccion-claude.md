# Geotecnia y relaves: taludes, radar e InSAR

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente. No reemplaza el análisis de un ingeniero geotécnico.

## La idea en una frase

Un talud avisa antes de caer, porque se acelera. La analítica sirve para leer ese aviso con su incertidumbre y para fijar por adelantado qué se hará cuando llegue.

## Intuición

Una pila de libros torcida no se cae de golpe. Primero se mueve un poco, luego más rápido, y en un momento ya no hay vuelta. Si alguien mide cuánto se mueve cada hora, puede decir «se cae hoy» antes de que se caiga.

Lo difícil no es la cuenta. Es decidir con un pronóstico incierto. Si esperas a estar seguro, evacúas tarde. Si evacúas con cada crujido, a la quinta vez nadie corre.

Por eso el plan se escribe antes, en frío: a esta velocidad se avisa, a esta se retira el equipo, a esta sale todo el mundo. El día de la alarma no se discute.

## Definición formal

**Factor de seguridad:** FS = fuerzas que resisten / fuerzas que empujan. Para un deslizamiento plano:

FS = [c·A + (W·cos ψ − U)·tan φ] / (W·sen ψ)

c: cohesión; φ: ángulo de fricción; A: área del plano; W: peso; U: empuje del agua; ψ: inclinación del plano.

**Probabilidad de falla:** P(FS < 1), con c, φ y agua como variables aleatorias.

**Velocidad inversa.** En la aceleración final muchas fallas siguen v = A/(t_f − t). Entonces 1/v baja en línea recta y corta el eje en t_f, la hora de la falla.

**Instrumentos.** Radar de talud (milímetros, cada pocos minutos, una pared), prismas, extensómetros, piezómetros (presión de agua) e InSAR (radar satelital: áreas enormes, cada varios días).

**Plan de respuesta (TARP).** Tabla que une cada nivel de alerta con una acción, un responsable y un tiempo.

## Desarrollo paso a paso

**Paso 1. Modelo del talud.** Geometría, planos de falla, resistencia y agua. Con valores medios se obtiene un FS; con distribuciones, una probabilidad.

**Paso 2. Mirar el agua.** Es lo que más cambia en el tiempo. El mismo talud puede ser estable en junio y crítico en febrero.

**Paso 3. Monitorear y limpiar.** Las lecturas de radar traen saltos por lluvia, polvo o equipos que pasan. Se trabaja con velocidad en ventanas de 1 a 24 horas.

**Paso 4. Reconocer la aceleración.** Velocidad constante no es falla inminente. Lo que importa es que aumente. Un gráfico de 1/v lo muestra a simple vista.

**Paso 5. Proyectar con intervalo.** Recta sobre la ventana reciente y remuestreo de residuos para el rango. Se repite con cada dato.

**Paso 6. Fijar umbrales** con la historia del propio talud: cuántas falsas alarmas daría cada valor y cuántos días de aviso deja.

**Paso 7. Decidir por costos.** Conviene evacuar cuando P(falla)·costo de no evacuar supera el costo de parar.

## Ejemplo resuelto con números

**Talud de 60 m.** Con valores medios, FS = 1,30 en seco y 1,09 con agua. Con la variación de c, φ y presión de agua:

| Condición | FS medio | P(FS < 1) |
|---|---|---|
| Seco | 1,30 | 2,1 % |
| Temporada de lluvia | 1,06 | **37,1 %** |

El FS medio de 1,06 «está sobre uno». La probabilidad dice que en más de un tercio de los casos posibles, falla.

**Velocidad inversa.** La falla real ocurre el día 60:

| Hoy | Velocidad | Pronóstico | Rango de 90 % |
|---|---|---|---|
| Día 40 | 2,8 mm/día | 63,2 | 55,5 a 79,0 |
| Día 48 | 4,6 | 60,0 | 57,0 a 64,9 |
| Día 54 | 9,2 | 60,4 | 58,9 a 62,2 |
| Día 57 | 18,3 | 59,9 | 59,0 a 61,1 |

Veinte días antes el rango es de tres semanas y media: sirve para preparar, no para poner fecha. Tres días antes es de dos días: ahí ya no queda tiempo para dudar.

**Umbral.** En un año estable con ruido normal del equipo:

| Umbral | Falsas alarmas por día, con una lectura | Con 3 de 4 lecturas | Días de aviso |
|---|---|---|---|
| 4 mm/día | 1,41 | ninguna en el año | 14 |
| 6 | 0,11 | ninguna | 9 |
| 10 | 0,00 | ninguna | 6 |

Pedir 3 de 4 lecturas seguidas cuesta una hora de demora y permite usar el umbral de 4, que avisa ocho días antes que el de 10.

**¿Cuándo evacuar?** Si parar un día cuesta US$ 1,5 millones y una falla con gente dentro se valora en 400, conviene salir desde una probabilidad de **0,38 % por día**. Nadie que espere «estar seguro» actuará a tiempo.

## En Python

```python
import numpy as np
from scipy import stats
rng = np.random.default_rng(9)

# 1. Talud plano: factor de seguridad y probabilidad de falla por simulación
g, H, beta, psi = 26.0, 60.0, np.radians(55), np.radians(38)   # kN/m3, altura m, talud y plano de falla
def fs(c, phi, ru):                                  # c en kPa, phi en grados, ru: presión de agua
    A = H / np.sin(psi)
    W = .5 * g * H**2 * (1 / np.tan(psi) - 1 / np.tan(beta))
    N = W * np.cos(psi) - ru * W / np.cos(psi)
    return (c * A + N * np.tan(np.radians(phi))) / (W * np.sin(psi))
print(f"FS con valores medios: seco {fs(75, 34, 0):.2f}, con agua {fs(75, 34, .15):.2f}")
n = 200000
c = np.maximum(rng.normal(75, 20, n), 5); phi = rng.normal(34, 3, n)
for nombre, ru in (("seco", 0 * c), ("temporada de lluvia", rng.uniform(.05, .30, n))):
    F = fs(c, phi, ru)
    print(f"{nombre:20s} FS medio {F.mean():.2f}, probabilidad de FS < 1: {np.mean(F < 1):.1%}")

# 2. Velocidad inversa: 1/v cae en línea recta hacia cero el día de la falla
tf, A = 60.0, 55.0                                   # la falla ocurre el día 60; v = A / (tf - t) en mm/día
t = np.arange(20, 60, .25)
v = A / (tf - t) * np.exp(rng.normal(0, .18, len(t)))               # velocidad con ruido
def pronostico(hoy, ventana=12, B=2000):
    s = (t <= hoy) & (t > hoy - ventana); x, y = t[s], 1 / v[s]
    m, b = np.polyfit(x, y, 1); e = y - (m * x + b); R = []
    for _ in range(B):                                              # remuestreo de residuos
        mb = np.polyfit(x, m * x + b + rng.choice(e, len(e)), 1)
        if mb[0] < 0: R.append(-mb[1] / mb[0])
    return -b / m, np.quantile(R, [.05, .95])
for hoy in (40, 48, 54, 57, 59):
    p, q = pronostico(hoy)
    print(f"día {hoy}: velocidad {A / (tf - hoy):5.1f} mm/día, falla pronosticada el día {p:.1f} "
          f"(90 %: {q[0]:.1f} a {q[1]:.1f})")

# 3. Umbral de alerta: falsas alarmas contra aviso
quieto = 1.5 * np.exp(rng.normal(0, .45, 96 * 365))                 # un año estable, lectura cada 15 minutos
for u in (4, 6, 10):
    uno = np.mean(quieto > u) * 96
    tres = np.convolve(quieto > u, np.ones(4), "valid")             # al menos 3 de 4 lecturas seguidas
    ev = np.sum(np.diff((tres >= 3).astype(int)) == 1) / 365
    print(f"umbral {u:2d} mm/día: {uno:5.2f} alarmas al día con una lectura, {ev:.3f} con 3 de 4 | "
          f"aviso {A / u:.0f} días antes")

# 4. ¿Cuándo conviene evacuar? Decide el costo, no la certeza
falsa, perdida = 1.5, 400.0                          # millones de US$: parar un día; una falla con gente
print(f"conviene evacuar desde una probabilidad de falla de {falsa / perdida:.2%} por día")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La falla es progresiva.** En roca dura y frágil puede haber caída sin aviso. Ahí mandan las bermas y las distancias, no el pronóstico.
- **La recta de 1/v se mantiene.** Un cambio de régimen (lluvia, descarga por minado) la quiebra. Compara ventanas cortas y largas.
- **Los errores del radar son independientes.** La atmósfera mueve toda la pared a la vez. Usa puntos estables como referencia.
- **c y φ independientes y normales.** Suelen estar correlacionados en sentido contrario, lo que cambia la probabilidad.
- **InSAR ve hacia su línea de vista.** Un movimiento norte-sur casi no se nota.

## Comparación con alternativas

| Instrumento | Cada cuánto | Cubre | Sirve para |
|---|---|---|---|
| Radar de talud | minutos | una pared | alarma |
| Prismas con estación | horas | puntos | tendencia |
| Piezómetros | minutos | puntos dentro | causa: el agua |
| InSAR | días | kilómetros | encontrar zonas que se mueven |
| Dron | semanas | tajo completo | geometría y volumen |

## En minería y cemento

- **Cerro Verde** usa aprendizaje automático para estimar el potencial de deslizamiento dentro del tajo ([Minergy](https://minergy.pe/la-revolucion-silenciosa-como-la-inteligencia-artificial-esta-transformando-el-sector-minero-energetico-peruano/), nota de prensa).
- **InSAR en relaves.** Sirve sobre todo para deformaciones lentas y progresivas, porque pasa pocas veces sobre el mismo punto ([Sebothoma, ISSMGE](https://www.issmge.org/uploads/publications/51/135/21._L_Sebothoma.pdf)).
- **Lo más reciente** une radar satelital, un modelo geomecánico y aprendizaje profundo para dar alerta temprana ([artículo de 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13385925/)).
- **Una deuda del área.** En una revisión, 32 % de los estudios experimentales sobre relaves no cuantifica su incertidumbre ([Geomatics, 2026](https://www.mdpi.com/2673-7418/6/5/124)).
- El estándar mundial de relaves (GISTM, 2020) pide diseño, monitoreo y planes de respuesta con responsables con nombre.

## En banca

Es la alerta temprana de una empresa deudora. Lo que avisa no es el nivel de deuda sino su aceleración: más uso de línea, más días de atraso, más consultas. Y el umbral se fija por costos, porque recibir una garantía a tiempo vale más que tener la certeza.

## Errores comunes

1. **Reportar la fecha de falla sin su intervalo.**
2. **Esperar la certeza para evacuar.**
3. **Quedarse con el FS medio** y no con su probabilidad.
4. **Alarmar con una sola lectura** y cansar a la gente.
5. **Entrenar un clasificador con tres fallas.** Con tan pocos eventos, la física manda.
6. **Cambiar el umbral el día de la alarma.**

## Práctica guiada

Analiza una serie de desplazamiento, proyecta la falla con datos hasta tres días antes y mide cuánto cambia el pronóstico cada día.

1. Corre el código y grafica 1/v con la recta de cada día.
2. Mete una lluvia el día 50 que triplica la velocidad por dos días y luego cede. ¿Qué dice el pronóstico?
3. Prueba ventanas de 5, 12 y 25 días.
4. Escribe un plan de respuesta de cuatro niveles con velocidad, acción, responsable y plazo.
5. Aplica tu plan a 200 series simuladas: cuántas evacuaciones falsas y cuántas tardías.

Quedó bien si tu plan no necesita que nadie piense el día de la alarma.

## Preguntas de entrevista técnica

**1. ¿Qué diferencia hay entre FS = 1,3 y probabilidad de falla de 2 %?** El primero es un cociente con valores medios. El segundo cuenta la incertidumbre. Dos taludes con el mismo FS pueden tener probabilidades muy distintas.

**2. ¿Por qué graficar 1/v?** Porque convierte una curva que explota en una recta que corta el eje el día de la falla.

**3. ¿InSAR sirve como alarma?** Para vigilar grandes áreas y encontrar dónde poner radar. Con pasadas cada varios días no alcanza para alarmar.

**4. ¿Cómo eliges el umbral?** Con falsas alarmas y días de aviso medidos en la historia del talud, y el costo de cada error. No con el valor de otra mina.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Read y Stacey, *Guidelines for Open Pit Slope Design*, y el estándar GISTM, que es de acceso libre.
- La simulación está en el tema 2.8 y la decisión por costos en el 7.9.

## Comprueba que lo entendiste

1. Con velocidades de 5, 10 y 20 mm/día en los días 10, 15 y 17,5, ¿qué día pronosticas la falla?
2. ¿Por qué el FS medio de 1,06 convive con 37 % de probabilidad de falla?
3. Si el costo de parar sube a US$ 6 millones, ¿desde qué probabilidad conviene evacuar?
