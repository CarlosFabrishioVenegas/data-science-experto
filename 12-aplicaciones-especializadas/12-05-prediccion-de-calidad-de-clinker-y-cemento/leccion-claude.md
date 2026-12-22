# Predicción de calidad de clínker y cemento

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

La resistencia a 28 días se conoce cuando el cemento ya está en una columna. Predecirla sirve si se usa solo lo que se sabía al despachar y si se aclara qué se puede mover para corregirla.

## Intuición

Un panadero no espera a que el cliente muerda el pan. Mira la harina, el tiempo de horno y el color de la primera bandeja. Con eso apuesta.

El cemento se parece. La harina es la química del crudo. El horno la convierte en cuatro minerales, y cada uno trabaja a su ritmo: uno da resistencia rápida, otro la da despacio. La molienda decide qué tan pronto reacciona todo. Y la resistencia a un día es la primera bandeja: ya cuenta mucho de lo que vendrá.

La trampa es igual de vieja que el oficio. Si usas la resistencia a 7 días tu predicción mejora, pero el camión se fue hace cinco.

## Definición formal

**Módulos del crudo o del clínker** (óxidos en %):

- **LSF** = 100·CaO/(2,8·SiO₂ + 1,18·Al₂O₃ + 0,65·Fe₂O₃). Cuánta cal hay respecto de la que cabe;
- **MS** = SiO₂/(Al₂O₃ + Fe₂O₃). Alto: difícil de quemar;
- **MA** = Al₂O₃/Fe₂O₃. Alto: fraguado más rápido.

**Fases por Bogue:**

- C₃S = 4,071·(CaO − cal libre) − 7,600·SiO₂ − 6,718·Al₂O₃ − 1,430·Fe₂O₃ − 2,852·SO₃;
- C₂S = 2,867·SiO₂ − 0,7544·C₃S;
- C₃A = 2,650·Al₂O₃ − 1,692·Fe₂O₃; C₄AF = 3,043·Fe₂O₃.

C₃S (alita) da resistencia temprana. C₂S (belita), tardía. C₃A reacciona rápido y con sulfatos.

Bogue supone equilibrio y fases puras. La difracción con Rietveld las mide de verdad y puede diferir en varios puntos.

**El modelo:** R28 = f(fases, álcalis, SO₃, finura, adición, resistencias tempranas) + error.

## Desarrollo paso a paso

**Paso 1. Escribir la línea de tiempo.** Qué dato existe a la hora cero, a un día, a 3, a 7 y a 28. Esa tabla define qué modelos son posibles.

**Paso 2. Unir por lote.** Clínker, molienda, silo y probeta deben ser el mismo cemento. Los silos mezclan: usa tiempos de residencia.

**Paso 3. Elegir el rival.** Dos reglas simples: el promedio de los últimos ensayos conocidos y «R7 más una constante».

**Paso 4. Ajustar un modelo lineal regularizado.** Con pocos cientos de lotes suele ganarle a los árboles.

**Paso 5. Validar en el tiempo.** Entrenar con los primeros años y probar con el último.

**Paso 6. Separar predecir de mover.** Para predecir vale cualquier variable. Para recomendar un ajuste necesitas efectos, y los efectos se confunden con lo que cambia lento.

**Paso 7. Actualizar.** Cada ensayo de 28 días que llega corrige el nivel, igual que en un sensor virtual (tema 12.2).

## Ejemplo resuelto con números

**A mano.** Clínker con CaO 65,2, SiO₂ 21,4, Al₂O₃ 5,5, Fe₂O₃ 3,4, SO₃ 0,6 y cal libre 1,1:

- LSF = 6 520/(59,92 + 6,49 + 2,21) = **95,0**; MS = 21,4/8,9 = 2,40; MA = 1,62;
- C₃S = 4,071·64,1 − 162,6 − 36,9 − 4,9 − 1,7 = **54,8 %**; C₂S = 61,4 − 41,3 = 20,0 %;
- C₃A = 8,8 %; C₄AF = 10,3 %.

Con el error normal del laboratorio, ese C₃S es **54,8 ± 2,1**. Dos clínkeres de 54 y 56 no son distintos.

**1 200 despachos simulados.** La resistencia a 28 días varía 3,2 MPa:

| Qué se sabe | Error lineal (MPa) | Boosting |
|---|---|---|
| Promedio de los últimos ensayos | 2,76 | |
| Composición y finura, al despachar | 2,55 | 2,62 |
| + resistencia a 1 día | **1,98** | 2,25 |
| + a 3 días | 1,50 | 1,90 |
| Regla del laboratorio: R7 + 11,3 | 2,15 | |
| + a 7 días | 1,30 | 1,63 |

Tres lecturas:

- Con solo la composición casi no se gana al promedio. Hay algo que nadie registra: el curado, la arena, el molde. La probeta de un día sí lo trae.
- **Con un día ya le ganas a la regla de siete.** Son seis días para retener un silo o ajustar.
- El modelo lineal gana en todas las filas. El proceso es casi lineal en su rango normal.

**¿Qué muevo para subir 2 MPa?**

| Palanca | Con datos en niveles | Con cambios de un día al otro | Verdadero | R1 cambia |
|---|---|---|---|---|
| C₃S (puntos) | +4,9 | +6,3 | +5,9 | +0,6 |
| Álcalis (puntos) | −0,07 | −0,09 | −0,12 | −0,9 |
| Blaine (cm²/g) | +431 | +361 | +444 | +2,0 |
| Adición (puntos) | **−15,7** | −7,3 | −6,7 | +2,2 |

La adición se mueve lento, igual que la deriva del laboratorio, y la regresión las confunde: pide bajar el doble de lo necesario. Comparar cambios de un día al siguiente elimina la deriva.

Y cada palanca tiene precio. Más Blaine cuesta kWh y agua en el concreto. Menos adición sube el clínker, el costo y el CO₂. Bajar álcalis **reduce** la resistencia a un día.

## En Python

```python
import numpy as np
from sklearn.linear_model import RidgeCV
from sklearn.ensemble import HistGradientBoostingRegressor
rng = np.random.default_rng(8)

# 1. Módulos y fases de Bogue a mano, en % de óxidos del clínker
def bogue(c, s, a, f, so3=0.6, libre=1.1):
    lsf = 100*c/(2.8*s + 1.18*a + 0.65*f); ms, ma = s/(a + f), a/f
    c3s = 4.071*(c - libre) - 7.600*s - 6.718*a - 1.430*f - 2.852*so3
    return lsf, ms, ma, c3s, 2.867*s - 0.7544*c3s, 2.650*a - 1.692*f, 3.043*f
ox = (65.2, 21.4, 5.5, 3.4); v = bogue(*ox)
print("LSF {:.1f} · MS {:.2f} · MA {:.2f} · C3S {:.1f} · C2S {:.1f} · C3A {:.1f} · C4AF {:.1f}".format(*v))
err = np.array([bogue(*(np.array(ox) + rng.normal(0, [0.15, 0.10, 0.06, 0.04])))[3:5] for _ in range(20_000)])
print("con el error del laboratorio, C3S varía ± {:.1f} y C2S ± {:.1f} (1,96 sigma)".format(*1.96*err.std(0)))

# 2. Cuatro años de despachos: composición, finura y resistencias a 1, 3, 7 y 28 días (MPa)
n = 1200
def ar(phi, sd):
    e = rng.normal(0, sd*np.sqrt(1 - phi**2), n); y = np.zeros(n); y[0] = rng.normal(0, sd)
    for k in range(1, n): y[k] = phi*y[k - 1] + e[k]
    return y
c3s, c3a, alc = 56 + ar(0.8, 2.6), 8.6 + ar(0.9, 0.6), 0.75 + ar(0.97, 0.08)
blaine, r45, so3 = 3450 + ar(0.6, 110), 7 + ar(0.6, 1.3), 2.8 + ar(0.5, 0.2)
puz = np.clip(12 + ar(0.95, 3), 3, 22)                           # % de adición (puzolana o caliza)
labo = ar(0.985, 1.3)                                            # curado, molde y arena: lo que nadie registra
base = lambda k3, kb, kp: k3*(c3s - 56) + kb*(blaine - 3450)/100 - kp*(puz - 12)
R1 = 14.5 + base(0.10, 0.55, 0.34) + 9*(alc - 0.75) + 0.5*(c3a - 8.6) + 0.25*labo + rng.normal(0, 0.6, n)
R3 = 26.0 + base(0.24, 0.70, 0.48) + 8*(alc - 0.75) - 0.7*np.abs(so3 - 2.9)*3 + 0.6*labo + rng.normal(0, 0.8, n)
R7 = 34.5 + base(0.33, 0.62, 0.45) - 2*(alc - 0.75) + 0.85*labo + rng.normal(0, 0.9, n)
R28 = 45.5 + base(0.34, 0.45, 0.30) - 17*(alc - 0.75) - 0.35*(r45 - 7) + labo + rng.normal(0, 1.1, n)
comp = np.c_[c3s, c3a, alc, blaine, r45, so3, puz]; tr, te = np.arange(800), np.arange(800, n)
def rmse(X, mod="lin"):
    gb = HistGradientBoostingRegressor(max_iter=150, max_depth=3)
    m = RidgeCV(np.logspace(-3, 3, 13)) if mod == "lin" else gb
    mu, sd = X[tr].mean(0), X[tr].std(0); m.fit((X[tr] - mu)/sd, R28[tr])
    return np.sqrt(np.mean((m.predict((X[te] - mu)/sd) - R28[te])**2))
sabido = np.array([R28[max(0, k - 58):max(1, k - 28)].mean() for k in range(n)])     # 30 días ya ensayados
print(f"desviación de R28 {R28[te].std():.2f} MPa")
print(f"media de los últimos 30 ensayos conocidos: {np.sqrt(np.mean((sabido[te] - R28[te])**2)):.2f}")
g = (R28[tr] - R7[tr]).mean(); regla = R7[te] + g
print(f"regla del laboratorio, R7 + {g:.1f}: {np.sqrt(np.mean((regla - R28[te])**2)):.2f}")
for q, X in [("composición (al despachar)", comp), ("+ R1 (un día)", np.c_[comp, R1]),
             ("+ R1 y R3 (3 días)", np.c_[comp, R1, R3]),
             ("+ R1, R3 y R7 (7 días)", np.c_[comp, R1, R3, R7])]:
    print(f"{q:28s} lineal {rmse(X):.2f} · boosting {rmse(X, 'gb'):.2f}")

# 3. ¿Qué muevo para subir 2 MPa a 28 días? En niveles y en cambios de un día al siguiente
X = np.c_[np.ones(800), comp[tr]]; dif = np.diff(comp[tr], axis=0)
nivel = np.linalg.lstsq(X, R28[tr], rcond=None)[0][1:]
c28, c1 = (np.linalg.lstsq(dif, np.diff(r[tr]), rcond=None)[0] for r in (R28, R1))
for q, j, real in [("C3S, puntos", 0, 0.34), ("álcalis, puntos", 2, -17), ("Blaine, cm²/g", 3, 0.0045),
                   ("adición, puntos", 6, -0.30)]:
    print(f"{q:16s} en niveles {2/nivel[j]:+8.2f} · en cambios {2/c28[j]:+8.2f} · verdadero {2/real:+8.2f}"
          f" → R1 cambia {c1[j]*2/c28[j]:+.1f} MPa")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Probeta bien hecha.** Compara con ensayos repetidos: si el laboratorio varía ±1,5 MPa, ningún modelo bajará de ahí.
- **Rango estable.** Un combustible con cloro o una adición nueva cambian la relación. Reentrena y avisa.
- **Bogue con cal libre alta.** Si no la descuentas, infla la alita.
- **Clínker envejecido.** Un mes a la intemperie baja la reactividad y la química no lo muestra.
- **Efectos que se cruzan.** El sulfato óptimo depende del C₃A y de la finura. Ahí un término cuadrático o de interacción sí ayuda.

## Comparación con alternativas

| Método | A favor | En contra |
|---|---|---|
| R7 + constante | cero esfuerzo | llega tarde |
| Regresión regularizada | estable, explicable | interacciones a mano |
| Boosting | interacciones solas | pide más lotes |
| Proceso gaussiano (5.8) | da incertidumbre | costoso con muchos datos |
| Ensayo acelerado | mide de verdad | trabajo extra |
| Calorimetría | ve la reacción | equipo y calibración |

## En minería y cemento

- **Finura en minutos.** Pacasmayo informa una estimación de Blaine que se aproxima en 95 %, cuando antes el resultado tomaba cerca de día y medio ([Revista Economía, 2026](https://www.revistaeconomia.com/cementos-pacasmayo-multiplica-por-cinco-su-capacidad-de-prospeccion-comercial-con-inteligencia-artificial/), dato de la empresa).
- **El techo.** Un estudio con cementos de varios productores examina hasta dónde llega la predicción con ensayos de rutina ([arXiv 2607.22512](https://arxiv.org/pdf/2607.22512), preprint). Léelo antes de prometer un error de 0,5 MPa.
- **Normas.** En Perú rigen las NTP 334.009, 334.090 y 334.082 [verificar la versión vigente]. La especificación manda sobre el modelo.
- **Tu experiencia cuenta.** Si contaste alita y belita al microscopio, tienes la validación que a Bogue le falta.

## En banca

Es el puntaje de comportamiento. A la apertura sabes poco; con un mes de pagos la predicción salta. La disciplina es la misma: no usar lo que ocurre después de la decisión y separar lo que predice de lo que se puede mover.

## Errores comunes

1. **Usar variables que se conocen después del despacho.**
2. **Leer los coeficientes como palancas** sin mirar qué se movía a la vez.
3. **Tomar Bogue como medición.**
4. **Comparar contra nada.** El rival es la regla del laboratorio.
5. **Validar al azar** lotes del mismo silo.

## Práctica guiada

Construye un modelo de resistencia a 28 días y compáralo con la regla del laboratorio.

1. Corre el código y elimina la deriva del laboratorio (`labo`). ¿Cuánto mejora el modelo de la hora cero?
2. Añade la actualización por sesgo con ensayos de 28 días ya conocidos.
3. Agrega el cuadrado de SO₃ y mira si baja el error.
4. Calcula el costo de retener un silo contra el de un reclamo y propone un umbral.
5. Escribe la línea de tiempo real de tu laboratorio, con horas.

Quedó bien si cada variable de tu modelo tiene la hora en que se conoce.

## Preguntas de entrevista técnica

**1. ¿Qué indica un LSF de 100?** Que hay tanta cal como puede combinarse. En la práctica quedará cal libre alta o costará más combustible.

**2. ¿Por qué el modelo lineal le gana al boosting aquí?** Pocos datos y relaciones casi lineales en el rango de operación. Los árboles gastan datos en aproximar rectas.

**3. ¿Cómo evitarías fuga de información?** Con una tabla de hora de disponibilidad por variable y una validación que solo use lo conocido en cada fecha.

**4. Calidad pide subir 2 MPa. ¿Qué recomiendas?** Muestro las palancas con su efecto en R1, energía, agua y CO₂, y propongo un ensayo industrial corto antes de cambiar la receta.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Taylor, *Cement Chemistry*, y Hewlett, *Lea's Chemistry of Cement and Concrete*.
- La mezcla de crudo está en el 12.24, el horno en el 12.25 y el diseño de concreto en el 12.26.

## Comprueba que lo entendiste

1. Calcula LSF y C₃S con CaO 64,5, SiO₂ 21,0, Al₂O₃ 5,8, Fe₂O₃ 3,2, SO₃ 0,5 y cal libre 1,5.
2. ¿Por qué la resistencia a un día aporta tanto si ya tienes la química?
3. Un reclamo llega por un cemento con R7 normal. ¿Qué variable tardía revisarías?
