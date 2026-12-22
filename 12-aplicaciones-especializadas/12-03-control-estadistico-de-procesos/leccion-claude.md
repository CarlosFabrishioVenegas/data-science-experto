# Control estadístico de procesos

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Una carta de control responde una sola pregunta: ¿esto que veo es el ruido de siempre o pasó algo? Responderla bien evita dos daños, el de no actuar y el de ajustar por gusto.

## Intuición

Pésate todos los días. Un día marcas 70,4 kg, al siguiente 71,1 y al otro 70,2. Nadie cambia de dieta por eso: el cuerpo sube y baja. Pero si durante diez días seguidos estás sobre 71, algo cambió, aunque ningún día haya sido escandaloso.

El operador de un molino vive lo mismo con la finura. Si corrige cada vez que un ensayo sale un poco alto, persigue el ruido y agrega variación propia. Si espera a que el producto salga fuera de especificación, llega tarde.

La carta pone dos líneas que no salen de lo que el cliente quiere, sino de **cuánto varía el proceso cuando está tranquilo**.

## Definición formal

**Causa común:** variación de siempre, muchas fuentes pequeñas. Se reduce cambiando el proceso. **Causa especial:** algo identificable. Se busca y se corrige.

**Carta I-MR** (un dato por vez). Con rango móvil MR = |xᵢ − xᵢ₋₁|:

- σ = promedio(MR)/1,128;
- límites: media ± 3σ, que equivale a media ± 2,66·promedio(MR);
- límite del rango: 3,267·promedio(MR).

**EWMA:** zₖ = λ·xₖ + (1 − λ)·zₖ₋₁. Suaviza, así que junta desvíos chicos. **CUSUM:** suma acumulada de lo que excede media ± 0,5σ. Avisa cuando la suma pasa de unas 5σ.

**ARL** (longitud media de corrida): cuántas muestras pasan hasta la alarma. Se quiere grande cuando todo está bien y chica cuando algo cambió.

**T² de Hotelling:** (x − μ)ᵀ·Σ⁻¹·(x − μ). Una sola distancia para varias variables amarradas.

**Capacidad:** Cp = (LS − LI)/(6σ). Cpk usa la distancia de la media al límite más cercano, sobre 3σ. Con σ de corto plazo son Cp y Cpk; con la total, Pp y Ppk.

## Desarrollo paso a paso

**Paso 1. Elegir qué medir y cada cuánto.** El subgrupo debe juntar piezas hechas en las mismas condiciones. Eso se llama muestreo racional: la variación dentro del grupo es solo causa común.

**Paso 2. Fase 1, conocer el proceso.** Con 20 a 30 grupos calcula límites provisionales. Los puntos fuera con causa conocida se retiran y se recalcula.

**Paso 3. Mirar la autocorrelación.** Si es mayor que 0,3, la carta común dará falsas alarmas. Usa los residuos de un modelo simple o muestrea más espaciado.

**Paso 4. Elegir la carta por el tamaño del cambio.** Saltos grandes: Shewhart. Desvíos de 0,5 a 1,5σ: EWMA o CUSUM.

**Paso 5. Fase 2, vigilar.** Límites congelados. Las reglas extra (ocho puntos seguidos a un lado, tendencia) detectan antes y también gritan más: usa pocas.

**Paso 6. Plan de reacción.** Junto a la carta debe estar escrito qué hacer con una alarma y quién lo hace. Sin eso es un adorno.

**Paso 7. Recién entonces, capacidad.** Solo tiene sentido con el proceso estable.

## Ejemplo resuelto con números

**A mano.** Diez medidas de finura Blaine (cm²/g): 3 420, 3 455, 3 390, 3 440, 3 470, 3 430, 3 405, 3 450, 3 460, 3 425.

- Media = 3 434,5.
- Rangos móviles: 35, 65, 50, 30, 40, 25, 45, 10, 35. Promedio = 37,2.
- σ = 37,2/1,128 = 33.
- Límites: 3 434,5 ± 99 → **3 336 a 3 533**. Rango máximo: 122.

Un ensayo de 3 380 no pide nada. Dos ensayos seguidos de 3 400 y 3 530 sí, por el rango: 130 pasa de 122.

**¿Cuánto tarda cada carta en avisar?**

| Cambio de la media | Shewhart | EWMA | CUSUM |
|---|---|---|---|
| Ninguno (falsa alarma) | 369 | 373 | 381 |
| 0,5 σ | 155 | **34** | **34** |
| 1 σ | 44 | **9** | 10 |
| 2 σ | 6 | 3 | 4 |
| 3 σ | 2 | 2 | 2 |

Con un ensayo cada dos horas, un corrimiento de 1σ se ve en 18 horas con EWMA y en casi cuatro días con la carta clásica. Las tres dan la misma cantidad de falsas alarmas.

**Datos pegados entre sí.** Con autocorrelación de 0,8, la carta de individuos da una falsa alarma **cada 5 muestras** en vez de cada 370. Sobre los residuos de un modelo de un solo término vuelve a 392. Este es el motivo por el que muchas cartas de planta terminan apagadas.

**Capacidad** con especificación de 3 300 a 3 500:

| | Cp | Cpk | Pp | Ppk | Fuera |
|---|---|---|---|---|---|
| Antes | 1,22 | 0,69 | 0,83 | 0,47 | 7,9 % |
| Después | 1,36 | 1,36 | 1,26 | 1,26 | 0,0 % |

Léelo así. Cp de 1,22 dice que dentro de un turno el molino es capaz. Cpk de 0,69 dice que está descentrado. Y Pp de 0,83 dice que el nivel salta de turno en turno. El ajuste centró la media y emparejó los turnos; el ruido de corto plazo casi no cambió.

**Dos variables amarradas.** Finura alta va con residuo bajo. Un punto con 3 465 y 5,8 % es normal: T² = 4. Otro con 3 465 y 10,2 % está dentro de 2σ en ambas cartas, pero su T² es **48**, con límite de 11,8. Esa combinación no ocurre nunca: probablemente falló un ensayo o el separador.

## En Python

```python
import numpy as np
from scipy.stats import norm
rng = np.random.default_rng(12)

# 1. Carta I-MR con diez medidas de finura Blaine (cm²/g)
x = np.array([3420, 3455, 3390, 3440, 3470, 3430, 3405, 3450, 3460, 3425.])
def imr(x):
    mr = np.abs(np.diff(x)).mean(); s = mr/1.128
    return x.mean(), s, x.mean() - 3*s, x.mean() + 3*s, 3.267*mr
m, s, li, ls, um = imr(x)
print(f"media {m:.1f}, rango móvil medio {s*1.128:.1f}, sigma {s:.1f}")
print(f"límites {li:.0f} a {ls:.0f}; rango máximo {um:.0f}")

# 2. ¿Cuántas muestras tarda cada carta en avisar? Longitud media de corrida (ARL)
def arl(z):
    """z: corridas × muestras en desviaciones estándar. Muestra en que avisa cada carta."""
    n, T = z.shape; e = np.zeros(n); cp = np.zeros(n); cm = np.zeros(n); t = np.full((3, n), T, float)
    for k in range(T):
        e = 0.8*e + 0.2*z[:, k]; le = 2.86*np.sqrt(0.2/1.8*(1 - 0.8**(2*(k + 1))))
        cp = np.maximum(0, cp + z[:, k] - 0.5); cm = np.maximum(0, cm - z[:, k] - 0.5)
        for j, a in enumerate((np.abs(z[:, k]) > 3, np.abs(e) > le, np.maximum(cp, cm) > 4.77)):
            t[j] = np.where(a & (t[j] == T), k + 1, t[j])
    return t.mean(1)
for d in (0, 0.5, 1, 2, 3):
    p = norm.sf(3 - d) + norm.cdf(-3 - d)
    a = arl(rng.normal(d, 1, (2500, 4000 if d == 0 else 1200)))
    print(f"salto {d} sigma: Shewhart {a[0]:4.0f} (exacto {1/p:4.0f}) · EWMA {a[1]:4.0f} · CUSUM {a[2]:4.0f}")

# 3. Datos autocorrelacionados: la carta de individuos grita sola
def ar1(phi, n):
    e = rng.normal(0, np.sqrt(1 - phi**2), n); y = np.zeros(n); y[0] = rng.normal()
    for k in range(1, n): y[k] = phi*y[k - 1] + e[k]
    return y
y = ar1(0.8, 40_000); m, s, li, ls, _ = imr(y); fuera = ((y < li) | (y > ls)).mean()
phi = np.corrcoef(y[1:], y[:-1])[0, 1]; r = y[1:] - phi*y[:-1]; mr, sr, lr, ur, _ = imr(r)
print(f"autocorrelación {phi:.2f}: falsa alarma cada {1/fuera:.0f} muestras; en los residuos, cada "
      f"{1/((r < lr) | (r > ur)).mean():.0f}")

# 4. Capacidad antes y después de ajustar el molino. Especificación 3 300 a 3 500
LI, LS = 3300, 3500
def capacidad(v, sub=4):
    g = v.reshape(-1, sub); corto = (np.ptp(g, axis=1).mean())/2.059; largo = v.std(ddof=1); mu = v.mean()
    f = lambda s: ((LS - LI)/(6*s), min(LS - mu, mu - LI)/(3*s))
    return (*f(corto), *f(largo), ((v < LI) | (v > LS)).mean())
def dia(mu, dentro, entre, n=120):               # 4 muestras por turno; el nivel cambia de turno en turno
    return (mu + rng.normal(0, entre, (n, 1)) + rng.normal(0, dentro, (n, 4))).ravel()
for n, v in [("antes", dia(3442, 27, 34)), ("después", dia(3402, 24, 12))]:
    c = capacidad(v)
    print(f"{n:8s} Cp {c[0]:.2f} Cpk {c[1]:.2f} · Pp {c[2]:.2f} Ppk {c[3]:.2f} · fuera {c[4]:.1%}")

# 5. Dos variables amarradas: finura y residuo en malla 45 micras
S = np.array([[33**2, -0.85*33*1.2], [-0.85*33*1.2, 1.2**2]]); mu = np.array([3400, 8.0])
for p in ([3465, 5.8], [3465, 10.2]):
    d = np.array(p) - mu; T2 = d @ np.linalg.solve(S, d)
    print(p, "en sigmas", np.round(d/np.sqrt(np.diag(S)), 1), f"T2 = {T2:.1f} (límite 11.8 al 99.7 %)")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Normalidad.** La carta aguanta desvíos moderados. Con conteos o porcentajes cerca de cero usa cartas p, u o una transformación.
- **Independencia.** Es el supuesto que más se rompe en procesos continuos. Calcula la autocorrelación antes que nada.
- **Límites viejos.** Tras un cambio de cuerpos moledores o de materia prima, recalcula con datos nuevos y anota la fecha.
- **Capacidad de un proceso inestable.** El número existe pero no predice nada.
- **Pocos datos.** Con 30 valores, un Cpk de 1,3 tiene un intervalo de aproximadamente 0,95 a 1,65. Repórtalo.

## Comparación con alternativas

| Carta | Mejor para | Cuidado |
|---|---|---|
| Media y rango | subgrupos de 3 a 5 | exige muestreo racional |
| I-MR | un ensayo por vez | sensible a autocorrelación |
| EWMA y CUSUM | corrimientos chicos | menos intuitivas |
| T² | variables amarradas | no dice cuál falló |
| p y u | defectos, reclamos | muestras de tamaño distinto |
| Anomalías con modelos (9.10) | muchas señales | más difícil de explicar |

## En minería y cemento

- **Laboratorio de cemento:** finura, SO₃, cal libre y resistencias. La carta EWMA de la finura es el primer proyecto barato de casi cualquier planta.
- **Concentradora:** ley de cabeza, P80 y pH. La autocorrelación es alta porque hay tanques grandes: trabaja con residuos.
- **Balanzas y analizadores.** Una carta sobre la diferencia contra un patrón detecta deriva del equipo antes que cualquier modelo.
- **Antes de un modelo de aprendizaje automático.** Los especialistas del sector repiten el mismo consejo: estabilizar el proceso primero ([Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), crónica del congreso).

## En banca

El monitoreo de modelos es control de procesos. El PSI, el Gini mensual o la tasa de aprobación admiten una carta con límites calculados de su propia historia, en vez de semáforos fijos. EWMA sirve para detectar una mora que sube de a pocos.

## Errores comunes

1. **Usar los límites de especificación como límites de control.** Unos son lo que el cliente pide y los otros, lo que el proceso hace.
2. **Ajustar el equipo por cada punto alto o bajo** dentro de los límites.
3. **Calcular σ con la desviación de todos los datos,** que ya incluye los saltos que quieres detectar.
4. **Encender todas las reglas a la vez** y ahogar al operador.
5. **Reportar Cpk sin decir si el proceso es estable.**

## Práctica guiada

Monitorea la finura de un molino y calcula su capacidad antes y después de un ajuste.

1. Rehaz a mano la carta I-MR del ejemplo y verifica con el código.
2. Agrega un corrimiento de 1σ desde la muestra 40 y anota cuándo avisa cada carta.
3. Mezcla en un subgrupo muestras de dos turnos. ¿Qué pasa con los límites y por qué?
4. Baja la autocorrelación tomando una de cada cuatro muestras. ¿Cuánta información pierdes?
5. Escribe el plan de reacción: tres causas probables en orden y quién revisa cada una.

Quedó bien si un operador puede usar tu carta sin preguntarte.

## Preguntas de entrevista técnica

**1. ¿Qué diferencia hay entre control y capacidad?** Control: el proceso es predecible. Capacidad: lo predecible cabe en la especificación. Se puede tener uno sin el otro.

**2. ¿Por qué ±3σ y no ±2σ?** Con 2σ habría una falsa alarma cada 22 muestras. Con 3σ, cada 370. El equilibrio lo define el costo de buscar una causa que no existe.

**3. ¿Cuándo usas EWMA?** Cuando el cambio que me preocupa es de 0,5 a 1,5σ y no puedo esperar decenas de muestras.

**4. Cp de 1,4 y Cpk de 0,7. ¿Qué haces?** Centrar la media. La dispersión ya alcanza.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Montgomery, *Introduction to Statistical Quality Control*, y el *e-Handbook of Statistical Methods* de NIST y SEMATECH, de acceso libre.
- El error del ensayo y del muestreo está en el tema 12.17.

## Comprueba que lo entendiste

1. Con promedio de rangos móviles de 12 y media de 250, calcula los límites.
2. ¿Por qué usar el rango móvil y no la desviación estándar de toda la serie?
3. Tu carta da tres alarmas por turno y ninguna tiene causa. ¿Qué revisas primero?
