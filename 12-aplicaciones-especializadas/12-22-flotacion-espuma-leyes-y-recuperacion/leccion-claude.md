# Flotación: espuma, leyes y recuperación

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

Flotar es elegir cuánto metal recuperar a cambio de cuánta basura aceptar. La mejor operación no es la que más recupera, y un modelo solo ayuda si respeta el tiempo que tarda el laboratorio.

## Intuición

Agrega burbujas a un tanque con roca molida. Un reactivo hace que los granos de cobre se peguen a las burbujas y suban. Arriba se forma una espuma que rebalsa: eso es el concentrado.

Los granos limpios de cobre suben primero. Si sigues esperando suben granos a medias, mitad cobre y mitad roca. Recuperas más metal y ensucias el producto. La fundición paga por el cobre y cobra por la basura, así que en algún punto conviene parar.

El metalurgista mira la espuma como un cocinero mira el punto del caramelo: color, tamaño de burbuja, velocidad. Una cámara puede mirar lo mismo cada segundo y sin cansarse.

## Definición formal

**Recuperación** R: parte del metal que llega al concentrado. **Ley** L: % de metal en el concentrado. **Tirón de masa** m: fracción del mineral que se va al concentrado. Se amarran con L = f·R/m, donde f es la ley de alimentación.

**Cinética de primer orden** (prueba de laboratorio): R(t) = R∞·(1 − e^(−kt)). R∞ es lo máximo que flota y k la velocidad.

**Banco de N celdas** con tiempo total τ: R = R∞·[1 − (1 + kτ/N)^(−N)]. Cada celda es un tanque mezclado, así que parte del mineral pasa de largo. Más celdas en serie se acercan a la prueba de laboratorio.

**Arrastre.** Partículas finas de roca que suben con el agua, sin pegarse. Ensucian el concentrado.

**Valor por tonelada de mineral:** (metal recuperado × precio pagable) − (masa de concentrado × costos de tratamiento y flete).

## Desarrollo paso a paso

**Paso 1. Ajustar la cinética.** Con seis tiempos de una prueba salen R∞ y k. La k de planta suele ser entre un tercio y la mitad de la del laboratorio.

**Paso 2. Dimensionar.** Con la fórmula del banco compara 4, 8 o 16 celdas con el mismo volumen.

**Paso 3. Trazar la curva de ley y recuperación.** Cada punto es una forma de operar: más aire o nivel más alto mueve hacia más recuperación y menos ley.

**Paso 4. Poner precios.** Recorre la curva calculando el valor. El máximo está donde la última libra recuperada paga justo la basura que trae.

**Paso 5. Estimar la ley en tiempo real.** El analizador o el laboratorio tardan. Un sensor virtual usa reactivos, pH, aire, nivel e imágenes de espuma para estimar la ley de ahora.

**Paso 6. Validar como se usará.** Entrena con el pasado, deja un hueco, prueba con lo que sigue. Y compara siempre contra repetir el último ensayo.

**Paso 7. Cerrar el lazo con límites.** Primero recomendar y registrar si el operador acepta. Después, automático dentro de rangos que fija metalurgia.

## Ejemplo resuelto con números

**Cinética.** R∞ = 90,2 % y k = 0,84 por minuto. En planta se usa k = 0,38. Con 20 minutos en total:

| Celdas | Recuperación |
|---|---|
| 1 | 79,8 % |
| 4 | 89,0 % |
| 8 | 89,8 % |
| 16 | 90,1 % |

De 1 a 4 celdas se ganan 9 puntos. De 8 a 16, tres décimas.

**Punto de operación** (0,8 % de cobre en la alimentación):

| Objetivo | Recuperación | Ley | Valor |
|---|---|---|---|
| **Más valor** | 89,5 % | 23,3 % | US$ 54,81/t |
| Más recuperación | 91,3 % | 17,6 % | US$ 53,86/t |

Perseguir 1,8 puntos más de recuperación cuesta 95 centavos por tonelada. En una planta de 100 000 t/día son unos US$ 33 millones al año. Un tablero que solo premia recuperación empuja a perderlos.

**Predecir la sílice del concentrado.** Cuatro resultados con los mismos datos:

| Cómo se hizo | Error medio |
|---|---|
| Partición al azar, con la hora como variable | 0,16 |
| Partición en el tiempo | 0,48 |
| En el tiempo, usando el hierro del mismo ensayo | 0,06 |
| Repetir el último ensayo (2 h de retraso) | 0,20 |

1. El 0,16 es ilusión: el modelo recuerda la hora vecina, que estaba en el entrenamiento.
2. El 0,06 es trampa: el hierro y la sílice salen del mismo tubo de ensayo. Cuando tengas uno ya tienes el otro.
3. El 0,48 es honesto y es **peor que repetir el último dato**.
4. Proceso y último ensayo juntos dan 0,19. Ese es el modelo útil, y su mejora sobre lo simple es pequeña. Mejor saberlo antes de comprar un sistema.

## En Python

```python
import numpy as np
from scipy.optimize import curve_fit
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import RidgeCV
from sklearn.model_selection import KFold
rng = np.random.default_rng(1)

# 1. Prueba de laboratorio: recuperación de cobre en el tiempo
t = np.array([.5, 1, 2, 4, 8, 16])
R = np.array([31.5, 52.0, 72.5, 86.0, 90.4, 91.2])
f = lambda t, Rm, k: Rm * (1 - np.exp(-k * t))
(Rm, k), cov = curve_fit(f, t, R, p0=(90, .5))
print(f"Rmax {Rm:.1f} %, k {k:.2f} por minuto (error {np.sqrt(cov[1, 1]):.2f})")
banco = lambda tau, N, k=k / 2.2: Rm * (1 - (1 + k * tau / N) ** -N)    # en planta k es menor
print("recuperación con 20 min en total:", {N: round(float(banco(20, N)), 1) for N in (1, 4, 8, 16)}, "celdas")

# 2. El punto que más vale no es el de mayor recuperación
masa = np.linspace(.015, .12, 400)                      # fracción que se va al concentrado
rec = 92 * (1 - np.exp(-masa / .0085))                  # curva de una planta: alimenta 0,8 % Cu
ley = .8 * rec / 100 / masa                             # % Cu del concentrado
cu = 9000                                               # US$/t
valor = .8 / 100 * rec / 100 * .965 * (cu - 180) - masa * (90 + 110)   # por t de mineral: fundición y flete
i = valor.argmax(); j = np.argmin(abs(rec - 91.3))
for n, q in (("más valor", i), ("más recuperación", j)):
    print(f"{n:17s} recuperación {rec[q]:.1f} %, ley {ley[q]:.1f} % Cu, US$ {valor[q]:.2f} por t")
print(f"diferencia en 100 000 t/día: US$ {(valor[i] - valor[j]) * 1e5 * 350 / 1e6:.0f} millones al año")

# 3. Predecir la sílice del concentrado: tres formas de validar
n = 4000                                                # horas
def ar(phi, sd, n=n):
    v, e = np.zeros(n), rng.normal(0, sd * np.sqrt(1 - phi**2), n)
    for h in range(1, n):
        v[h] = phi * v[h - 1] + e[h]
    return v
X = np.c_[[ar(.97, 1) for _ in range(6)]].T             # almidón, amina, pH, aire, nivel, sílice de cabeza
sil = 2.3 + .30 * X[:, 5] - .22 * X[:, 1] + .12 * X[:, 3] + ar(.985, .55) + rng.normal(0, .12, n)
fe = 68.5 - 1.05 * sil + rng.normal(0, .08, n)          # sale del mismo ensayo que la sílice
def mae(Z, y, cv, mod):
    return np.mean([abs(mod().fit(Z[a], y[a]).predict(Z[b]) - y[b]).mean() for a, b in cv])
gb = lambda: HistGradientBoostingRegressor(max_iter=200, learning_rate=.08, random_state=0)
azar = list(KFold(5, shuffle=True, random_state=0).split(X))
tiempo = [(np.arange(0, c), np.arange(c + 24, min(c + 500, n))) for c in range(2000, 3600, 500)]
H = np.c_[X, np.arange(n)]                              # la hora corrida delata al vecino
print(f"MAE de sílice | al azar {mae(H, sil, azar, gb):.2f} | en el tiempo {mae(X, sil, tiempo, gb):.2f} "
      f"| con el hierro del mismo ensayo {mae(np.c_[X, fe], sil, tiempo, RidgeCV):.2f}")
ult = np.r_[np.repeat(sil[0], 2), sil[:-2]]             # último ensayo disponible: 2 horas de retraso
repite = np.mean([abs(ult[b] - sil[b]).mean() for _, b in tiempo])
print(f"MAE en el tiempo | repetir el último ensayo {repite:.2f} "
      f"| proceso más último ensayo {mae(np.c_[X, ult], sil, tiempo, RidgeCV):.2f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Primer orden con una sola k.** El mineral tiene partes rápidas y lentas. Si el ajuste falla al inicio y al final, usa dos velocidades.
- **La curva es estable.** Cambia con el mineral. Recalcula el punto óptimo por tipo de mineral.
- **Precios fijos.** Con otro precio de cobre u otra tarifa de fundición el óptimo se mueve.
- **La cámara ve la espuma.** Vapor, luz y lentes sucios cambian la imagen sin que cambie el proceso. Vigila brillo y nitidez como un sensor más.
- **La etiqueta es correcta.** Un analizador descalibrado enseña mal. Contrástalo con la muestra de turno (tema 12.17).

## Comparación con alternativas

| Enfoque | A favor | En contra |
|---|---|---|
| Operador experto | integra lo que ve y oye | varía por turno |
| Reglas o sistema experto | explicable | no aprende minerales nuevos |
| Modelo cinético | extrapola, dimensiona | muchos ensayos |
| Aprendizaje con señales | rápido, usa lo que hay | hereda los retrasos |
| Visión de espuma | medición sin contacto, cada segundo | sensible a luz y suciedad |
| Control predictivo | maneja varias celdas y límites | necesita modelos y mantenimiento |

## En minería y cemento

- **Cerro Verde.** Modelos de Random Forest y gradient boosting con leyes, dureza, P80 y reactivos se asocian a 6,5 % más libras de cobre y 0,8 % más de recuperación ([Bedregal y otros, 2025](https://www.iieta.org/download/file/fid/189668)). Validaron con particiones y muestra apartada. Fíjate en la proporción: con 0,8 % más de recuperación, el resto tuvo que venir de más tonelaje o de mejor ley.
- **Estado del arte.** Una revisión de 2026 concluye que la visión de la espuma es la medición sin contacto más madura ([Sensors](https://www.mdpi.com/1424-8220/26/17/5560)). Otra resume una década de modelos de ley y recuperación ([Minerals, 2024](https://www.mdpi.com/2075-163X/14/4/331)).
- **Datos para practicar.** Hay un conjunto público de una planta de flotación de hierro, con sílice del concentrado como objetivo ([OpenML 43311](https://api.openml.org/d/43311), también en Kaggle). Trae la misma trampa del hierro y la sílice.

## En banca

La curva de ley y recuperación es la curva de aprobación y mora. Aprobar más clientes trae más ingreso y peores perfiles. El corte óptimo está donde el último cliente aprobado paga justo su pérdida esperada, y no donde se aprueba más.

## Errores comunes

1. **Predecir la sílice con el hierro del mismo ensayo.**
2. **Partir al azar datos con memoria.**
3. **Premiar solo la recuperación.**
4. **No comparar contra el último ensayo.**
5. **Usar la k del laboratorio para dimensionar la planta.**
6. **Corregir cinco variables a la vez** y no saber cuál funcionó.

## Práctica guiada

Predice la sílice del concentrado con los datos públicos de una planta de hierro, con validación en el tiempo.

1. Descarga los datos y pásalos a una tabla horaria. La sílice cambia una vez por hora aunque se repita cada 20 segundos.
2. Mide el error de repetir el último valor con 1, 2 y 4 horas de retraso.
3. Entrena un modelo sin el hierro del concentrado, con cinco cortes en el tiempo.
4. Súmale el hierro y mira cuánto «mejora». Escribe por qué no se puede usar.
5. Decide si tu modelo merece ir a planta, con la diferencia contra el paso 2.

Quedó bien si reportas el error por horizonte y dices desde qué retraso el modelo supera a lo simple.

## Preguntas de entrevista técnica

**1. ¿Por qué no maximizar la recuperación?** Porque las últimas unidades de metal traen mucha basura, que se paga en flete y fundición. Se maximiza el valor.

**2. ¿Para qué poner celdas en serie?** Para que menos mineral pase de largo. Con el mismo volumen, el rendimiento se acerca al de la prueba por lotes.

**3. Tu modelo tiene error de 0,16 y en planta da 0,48. ¿Qué pasó?** Se validó al azar datos con memoria. La partición en el tiempo habría dado el número real.

**4. ¿Qué harías antes de instalar cámaras?** Verificar que el analizador esté calibrado y que los lazos de nivel y aire respondan. Sin eso, ver mejor no sirve para actuar.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Wills y Finch, *Wills' Mineral Processing Technology*.
- La validación en el tiempo está en el tema 9.6 y la fuga de datos en el 6.9.

## Comprueba que lo entendiste

1. Con f = 0,8 %, R = 89,5 % y ley de 23,3 %, ¿qué fracción del mineral se va al concentrado?
2. Si el flete sube 50 %, ¿hacia dónde se mueve el punto óptimo?
3. Explica a un jefe de planta por qué el modelo de 0,06 no sirve.
