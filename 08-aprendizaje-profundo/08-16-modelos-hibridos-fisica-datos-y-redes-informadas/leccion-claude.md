# Modelos híbridos: física, datos y redes informadas

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

Deja que la ecuación haga lo que ya sabe hacer y que los datos aprendan solo lo que le falta. Así el modelo acierta donde hay historia y no se pierde donde no la hay.

## Intuición

Un chofer nuevo tiene un mapa. El mapa no sabe de baches ni de semáforos, pero nunca lo mandará al mar. Un chofer con años en su barrio no necesita mapa: conoce cada bache. Llévalo a otra ciudad y está ciego.

La física es el mapa: general, algo inexacta, sirve en todas partes. Un modelo de datos es el chofer del barrio: muy preciso en lo que ha visto. El híbrido es el chofer con experiencia **y** mapa.

En planta la «otra ciudad» llega sola: un mineral más duro, un combustible nuevo, una carga mayor. Es justo cuando más falta hace un buen pronóstico.

## Definición formal

**Caja blanca:** ecuaciones con parámetros medidos. **Caja negra:** solo datos. **Caja gris o híbrido:** estructura física con partes aprendidas.

**Formas de unir:**

- en serie: los datos estiman un parámetro que entra a la ecuación;
- residuo aditivo: y = f(x) + g(x), con g aprendida;
- residuo multiplicativo: y = f(x)·g(x), útil si el error es proporcional;
- restricciones: exigir monotonía o balance dentro del modelo de datos.

**Red informada por la física (PINN).** Una red u(t) que minimiza

pérdida = Σ (u(tᵢ) − yᵢ)² + λ·Σ [ecuación evaluada en puntos sin datos]² + frontera

La derivada de la red se calcula de forma exacta. Los parámetros de la ecuación pueden aprenderse a la vez (problema inverso).

## Desarrollo paso a paso

**Paso 1. Escribir la mejor ecuación simple.** Balance de masa, de energía o una ley empírica conocida. No busques la perfecta.

**Paso 2. Mirar el residuo.** Grafica y/f(x) contra cada variable. Si es plano, la ecuación basta. Si tiene forma, ahí está lo que falta.

**Paso 3. Elegir qué ve el modelo de datos.** Clave del método: dale solo las variables que la ecuación **no** usa. Si le das también la dureza, aprenderá la dureza de los datos y volverá a fallar fuera de ellos.

**Paso 4. Entrenar el residuo** con validación en el tiempo y con poca capacidad.

**Paso 5. Probar fuera de rango a propósito.** Aparta el mineral más duro o la carga más alta y evalúa ahí. Es la prueba que importa.

**Paso 6. Cuando hay una ecuación diferencial y pocos datos,** considera una red informada: la ecuación hace de datos donde no se midió.

**Paso 7. Vigilar la corrección.** Si g(x) empieza a pesar más que f(x), algo cambió en la planta o la ecuación ya no aplica.

## Ejemplo resuelto con números

**Energía de un molino de bolas.** La ley de Bond da kWh/t con la dureza y los tamaños. No sabe de carga de bolas ni de sólidos. Se entrena con mineral de dureza media 13 y se prueba también con uno de 17.

A mano, con Wi = 13, F80 = 2 200 y P80 = 150 micrones: 10 · 13 · (1/√150 − 1/√2 200) = 130 · (0,0816 − 0,0213) = **7,84 kWh/t**. Con Wi = 17: 10,26.

| Modelo | Error con mineral conocido | Error con mineral más duro | Sesgo |
|---|---|---|---|
| Física (Bond con un factor) | 0,28 | 0,33 | +0,03 |
| Solo datos (boosting) | 0,22 | **1,45** | **−1,45** |
| Híbrido | **0,20** | **0,22** | 0,00 |

1. Con mineral conocido, los datos le ganan a la física. Un equipo apurado elegiría boosting.
2. Con mineral duro, el boosting se queda en lo que vio y subestima 1,45 kWh/t. En un molino de 1 000 t/h son 1,45 MW que nadie contrató.
3. El híbrido gana en los dos. Su corrección aprendió bolas y sólidos, que valen igual para cualquier dureza.

**Red informada.** Un clínker se enfría según dT/dt = −h·(T − T ambiente). Solo hay seis mediciones en las primeras dos horas, con error de 25 °C. En 100 repeticiones:

| Red | Error donde se midió | Error de 2,5 a 10 h |
|---|---|---|
| Solo con datos | 19 °C | 473 °C |
| Con la ecuación | 10 °C | 11 °C |

Y de paso estimó el coeficiente: h = 0,35 ± 0,02, igual al verdadero.

## En Python

```python
import numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import LinearRegression
rng = np.random.default_rng(0)

# 1. Energía de un molino de bolas: ley de Bond más efectos que la ley no conoce
def bond(wi, f80, p80):                                    # kWh/t, tamaños en micrones
    return 10 * wi * (1 / np.sqrt(p80) - 1 / np.sqrt(f80))
def datos(n, wi_medio, sd=.8):
    wi = rng.normal(wi_medio, sd, n); f80 = rng.normal(2200, 250, n); p80 = rng.normal(150, 15, n)
    bolas = rng.uniform(30, 38, n); sol = rng.uniform(70, 78, n)          # % de carga de bolas y de sólidos
    y = bond(wi, f80, p80) * (1 + .012 * (34 - bolas) + .0025 * (sol - 74) ** 2) + rng.normal(0, .25, n)
    return np.c_[wi, f80, p80, bolas, sol], y
X, y = datos(1500, 13.0)                                   # el mineral que la planta conoce
Xi, yi = datos(500, 13.0); Xf, yf = datos(500, 17.0)       # igual que antes, y uno mucho más duro
B = lambda X: bond(X[:, 0], X[:, 1], X[:, 2])
gb = lambda: HistGradientBoostingRegressor(max_iter=150, learning_rate=.06, max_leaf_nodes=8, random_state=0)
k = (B(X) @ y) / (B(X) @ B(X))                             # Bond con un solo factor de ajuste
negro = gb().fit(X, y)
resid = gb().fit(X[:, 3:], y / B(X))                       # el dato solo aprende la corrección
M = {"física (Bond ajustado)": lambda Z: k * B(Z), "solo datos (boosting)": negro.predict,
     "híbrido": lambda Z: B(Z) * resid.predict(Z[:, 3:])}
for n, m in M.items():
    print(f"{n:24s} error con mineral conocido {np.abs(m(Xi) - yi).mean():.2f} kWh/t | "
          f"más duro {np.abs(m(Xf) - yf).mean():.2f} kWh/t, sesgo {np.mean(m(Xf) - yf):+.2f}")

# 2. Red informada por la física: enfriamiento de un clínker, dT/dt = -h (T - Ta), con 6 datos
h, Ta, T0 = .35, 30.0, 1400.0
real = lambda t: Ta + (T0 - Ta) * np.exp(-h * t)
td = np.array([0, .4, .8, 1.2, 1.6, 2.0])                  # solo se midió durante dos horas
tc = np.linspace(0, 10, 60)                                # puntos donde se exige la ecuación
W, c = rng.normal(0, 1.2, 30), rng.uniform(-3, 3, 30)      # capa oculta fija de 30 neuronas tanh
H = lambda t: np.c_[np.ones(len(t)), np.tanh(np.outer(t, W) + c)]
dH = lambda t: np.c_[np.zeros(len(t)), (1 - np.tanh(np.outer(t, W) + c) ** 2) * W]
def red(yd, peso, hh, ridge=1e-6):                         # pérdida = datos + peso · ecuación
    A = np.vstack([H(td), np.sqrt(peso) * (dH(tc) + hh * H(tc)), np.sqrt(ridge) * np.eye(31)])
    z = np.r_[yd, np.full(60, np.sqrt(peso) * hh * Ta / 1000), np.zeros(31)]
    w = np.linalg.lstsq(A, z, rcond=None)[0]
    return w, ((A @ w - z) ** 2).sum()
hs = np.linspace(.15, .6, 91); dentro, fuera = np.linspace(0, 2, 30), np.linspace(2.5, 10, 30)
E = []
for _ in range(100):                                       # 100 enfriamientos con otro ruido
    yd = (real(td) + rng.normal(0, 25, 6)) / 1000
    hh = hs[np.argmin([red(yd, 1.0, q)[1] for q in hs])]   # la ecuación también estima h
    E.append([np.abs(1000 * H(t) @ red(yd, p, q)[0] - real(t)).mean()
              for p, q in ((0.0, 0.0), (1.0, hh)) for t in (dentro, fuera)] + [hh])
m = np.mean(E, 0)
print(f"red solo con datos : error {m[0]:.0f} °C donde se midió, {m[1]:.0f} °C después")
print(f"red con la ecuación: error {m[2]:.0f} °C donde se midió, {m[3]:.0f} °C después | "
      f"h estimado {m[4]:.2f} ± {np.std(E, 0)[4]:.2f}, real {h}")
```

La red del código tiene una capa oculta con pesos fijos y solo ajusta la salida. Así el problema es de mínimos cuadrados y se resuelve al instante. Una PINN completa entrena todas las capas con descenso de gradiente.

## Supuestos, casos límite y cómo diagnosticarlos

- **La ecuación es correcta en lo esencial.** Una física equivocada con mucho peso arrastra a la red a una mentira elegante. Compara la pérdida de datos con y sin ecuación.
- **La corrección no depende de lo que cambió.** Si la carga de bolas importa más con mineral duro, el híbrido también fallará, aunque menos.
- **Un residuo multiplicativo pide f(x) lejos de cero.**
- **Las PINN son delicadas.** Con frentes bruscos o varias escalas de tiempo, el entrenamiento se atasca. Pondera los términos y normaliza.
- **Extrapolar sigue siendo extrapolar.** El híbrido compra distancia, no infinito. Reporta hasta dónde se probó.

## Comparación con alternativas

| Modelo | Datos que pide | Fuera de rango | Interpretable |
|---|---|---|---|
| Ecuación con un factor | pocos | bien | sí |
| Boosting o red | muchos | mal | poco |
| Boosting con monotonía | muchos | regular | algo |
| Híbrido con residuo | medianos | bien | la parte física, sí |
| Red informada | pocos, más la ecuación | bien si la ecuación vale | los parámetros |
| Simulador completo (CFD, DEM) | geometría y propiedades | bien | sí, pero lento |

## En minería y cemento

- **Prensa de rodillos.** KHD combinó ecuaciones y datos: el error del modelo pasó de 3,47 % a 0,38 % ([Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa).
- **Horno de Siggenthal (Holcim).** Gemelo que une física y datos, con explicaciones SHAP: entre 150 y 200 kJ menos por kg de clínker (misma fuente).
- **Por qué importa aquí.** Una revisión con casos peruanos señala que los modelos rinden dentro de su rango de entrenamiento y empeoran con minerales nuevos ([Bedregal y otros, 2025](https://www.iieta.org/download/file/fid/189668)). El híbrido es la respuesta más directa a ese problema.
- **Dónde empezar:** molienda (Bond), espesadores (flujo de sólidos), hornos (balance de calor), lixiviación (cinética), camiones (fuerza y pendiente).

## En banca

El equivalente es poner la estructura económica o contractual primero. El flujo de un crédito se calcula con su cronograma y los datos aprenden solo el prepago y el atraso. En una PD con escenarios, los signos esperados (más desempleo, más mora) son la «física»: se imponen como restricción.

## Errores comunes

1. **Confiar en un modelo solo de datos** para condiciones que la planta nunca tuvo.
2. **Darle al residuo las variables de la ecuación** y perder la ventaja.
3. **Probar solo con datos parecidos** y declarar empate.
4. **Usar una PINN** cuando bastaba ajustar un parámetro.
5. **Mezclar unidades.** Bond pide micrones; un F80 en milímetros da un número creíble y falso.
6. **Llamar gemelo digital** a un modelo que nadie actualiza.

## Práctica guiada

Modela la potencia de un molino con la ley de Bond, con boosting y con un híbrido, y compara los tres con un mineral más duro que todos los vistos.

1. Corre el código y repite con durezas de 15, 17 y 20. Dibuja el error de cada modelo contra la dureza.
2. Dale al residuo también la dureza. ¿Cuánto empeora fuera de rango?
3. Agrega una interacción: la carga de bolas pesa el doble cuando la dureza pasa de 16. ¿Quién resiste mejor?
4. Prueba boosting con restricción de monotonía en la dureza.
5. Escribe hasta qué dureza confiarías en cada uno.

Quedó bien si tu recomendación incluye un rango de uso con números.

## Preguntas de entrevista técnica

**1. ¿Por qué el boosting no extrapola?** Porque predice con promedios de hojas. Más allá del último corte devuelve siempre el mismo valor.

**2. ¿Qué ventaja da aprender el residuo y no la variable?** El residuo es más pequeño, más suave y depende de menos cosas. Hace falta menos modelo y menos datos.

**3. ¿Cuándo una PINN y cuándo mínimos cuadrados?** Si la ecuación tiene solución cerrada o se integra fácil, ajusto parámetros. La PINN ayuda con geometrías o datos incompletos.

**4. ¿Cómo validas un híbrido?** En el tiempo y, aparte, con un bloque de condiciones extremas que no se usó.

## Dónde profundizar en tu cuaderno

- *155 - Understanding Deep Learning (2025)* y *294 - Deep Learning with Python*, en tu cuaderno 08: por sus títulos, para redes y derivación automática.
- Conviene agregar: Brunton y Kutz, *Data-Driven Science and Engineering*.

## Comprueba que lo entendiste

1. Calcula con Bond la energía para Wi = 15, F80 = 2 000 y P80 = 106 micrones.
2. ¿Por qué el sesgo del boosting es igual a su error medio con mineral duro?
3. Propón un híbrido para el consumo de combustible de un camión: qué pone la física y qué los datos.
