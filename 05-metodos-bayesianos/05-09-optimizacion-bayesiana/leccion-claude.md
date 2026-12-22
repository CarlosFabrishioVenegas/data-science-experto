# Optimización bayesiana

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

Cuando cada prueba cuesta plata o semanas, no se prueba al azar ni en cuadrícula: un modelo barato propone el próximo ensayo, el que más puede enseñar o ganar.

## Intuición

Buscas el mejor ceviche de la ciudad y solo puedes comer uno por semana. Has probado ocho. ¿A dónde vas mañana? Tienes dos impulsos. Uno: volver cerca del mejor que comiste, que sabes que es bueno. Otro: ese barrio donde nunca has ido y de donde podría salir una sorpresa.

Ir siempre al seguro es quedarse con lo conocido. Ir siempre a lo nuevo es comer mal muchas semanas. Lo sensato es mirar, para cada lugar, qué tan bueno **podría** ser según lo que ya sabes.

La optimización bayesiana hace eso con números. Un proceso gaussiano guarda lo que crees de cada punto y cuánto dudas. Una fórmula combina las dos cosas y dice «prueba aquí».

## Definición formal

**Problema:** encontrar x que maximiza f(x), con f cara, ruidosa y sin fórmula.

**Modelo sustituto:** un proceso gaussiano (tema 5.8) que para cada x da media μ y desviación s.

**Funciones de adquisición:**

- **Mejora esperada:** EI = (μ − f*)·Φ(z) + s·φ(z), con z = (μ − f*)/s y f* lo mejor hasta hoy;
- **Límite superior de confianza:** μ + κ·s. κ grande explora más;
- **Thompson:** sortea una función del posterior y ve a su máximo.

**Con restricción** g(x) ≥ c: EI multiplicada por la probabilidad de cumplir.

**Bucle:** ajustar el sustituto → maximizar la adquisición (es barata) → ensayar → repetir.

**TPE** es una alternativa que modela por separado los buenos y los malos resultados. Funciona bien con variables categóricas.

## Desarrollo paso a paso

**Paso 1. Confirmar que vale la pena.** Evaluación cara, menos de unas 15 variables, presupuesto de 20 a 200 pruebas. Si evaluar toma un segundo, usa búsqueda aleatoria.

**Paso 2. Elegir variables y rangos** con quien conoce el proceso. Usa logaritmo donde importa el orden de magnitud.

**Paso 3. Diseño inicial.** Entre 2 y 4 puntos por variable, bien repartidos.

**Paso 4. Decidir qué se modela y qué se calcula.** Si el costo o el CO₂ salen de una fórmula, no gastes ensayos en aprenderlos.

**Paso 5. Correr el bucle.** Revisa cada propuesta con sentido común antes de ensayarla.

**Paso 6. Parar** cuando la mejora esperada sea menor que lo que cuesta un ensayo.

**Paso 7. Confirmar al ganador** con repeticiones. Es obligatorio y casi siempre se olvida.

## Ejemplo resuelto con números

**Mejora esperada a mano.** El mejor ensayo dio 42 MPa. Dos candidatos:

- A: 41 ± 3. z = −0,33. EI = (−1)·0,369 + 3·0,377 = **0,76**.
- B: 42,5 ± 0,5. z = 1. EI = 0,5·0,841 + 0,5·0,242 = 0,54.

Gana A, que en promedio es **peor**. Su duda es grande y podría esconder un 46. Eso es explorar con cuentas.

**Concreto con menos CO₂.** Cuatro variables (cemento, agua, adición, aditivo), 40 probetas, resistencia mínima de 40 MPa. El óptimo verdadero es de 246 kg de CO₂ por metro cúbico:

| Estrategia | CO₂ de la elegida | Resistencia **verdadera** |
|---|---|---|
| Al azar | 286 ± 17 | 38,2 a 41,6 |
| Bayesiana, mejor ensayo | 247 ± 8 | **38,0 a 39,3** |
| Bayesiana, con margen | 273 ± 14 | 40,2 a 43,2 |

La segunda fila parece perfecta y es una trampa. En las ocho repeticiones, la mezcla «ganadora» **no cumple**. El método se acercó al límite de 40 MPa, y entre muchas mezclas de 39 eligió las que tuvieron suerte en su ensayo. Se llama la maldición del ganador.

La tercera fila elige con el modelo y pide que la media menos una desviación llegue a 40. Pierde 26 kg y cumple siempre. Aun así mejora 13 kg a la búsqueda al azar, que tampoco cumple siempre.

**Cinco hiperparámetros con 40 pruebas:**

| | Tras 10 | Tras 20 | Tras 40 |
|---|---|---|---|
| Al azar | 0,291 | 0,286 | 0,284 |
| Bayesiana | 0,291 | 0,276 | **0,266** |

Una mejora de 6 %, que vale si cada prueba toma una hora. Si toma dos segundos, lanza 400 al azar y ahórrate el código.

## En Python

```python
import warnings
import numpy as np
from scipy.stats import norm
from sklearn.datasets import make_regression
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.gaussian_process import GaussianProcessRegressor as GP
from sklearn.gaussian_process.kernels import ConstantKernel, Matern, WhiteKernel
warnings.filterwarnings("ignore")

# 1. Mejora esperada a mano (se busca el máximo)
def ei(m, s, mejor): z = (m - mejor)/s; return (m - mejor)*norm.cdf(z) + s*norm.pdf(z)
print(f"mejor hasta hoy 42 MPa · A (41 ± 3): {ei(41, 3, 42):.2f} · B (42,5 ± 0,5): {ei(42.5, .5, 42):.2f}")

def sustituto(d):
    k = ConstantKernel(1.0, (0.05, 50))*Matern(np.full(d, 0.4), (0.05, 5), nu=2.5)
    return GP(k + WhiteKernel(0.05, (1e-4, 1)), normalize_y=True, random_state=0)

# 2. Concreto con menos CO2 que llegue a 40 MPa. Variables de 0 a 1: cemento, agua, adición y aditivo
def probeta(x, rng=None):
    cem, agua, ad, sp = 180 + 250*x[..., 0], 140 + 60*x[..., 1], 0.45*x[..., 2], 1.2*x[..., 3]
    efec = cem*(1 + 0.9*ad - 1.9*ad**2); seca = np.maximum(0, 172 - 22*sp - agua)                # le falta agua
    r28 = 112/10**((agua - 4*sp)/efec) - 0.45*seca                           # Abrams, y castigo si no compacta
    return (r28 if rng is None else r28 + rng.normal(0, 1.2, np.shape(r28))), 0.82*cem + 1.5*sp + 8
def busca(modo, semilla, margen=False, n0=8, total=40):
    rng = np.random.default_rng(semilla); X = rng.random((n0, 4)); R, C = probeta(X, rng)
    if modo == "azar": X = np.r_[X, rng.random((total - n0, 4))]; R, C = probeta(X, rng)
    while len(X) < total:
        g = sustituto(4).fit(X, R); cand = rng.random((3000, 4)); ok = R >= 40
        if ok.any(): cand[:600] = np.clip(X[ok][np.argmin(C[ok])] + rng.normal(0, 0.08, (600, 4)), 0, 1)
        m, s = g.predict(cand, return_std=True); co2 = probeta(cand)[1]          # el CO2 se calcula, no se mide
        cumple = norm.cdf((m - 40)/s); gana = np.maximum(C[ok].min() - co2, 0) if ok.any() else np.ones(3000)
        x = cand[[np.argmax(gana*cumple)]]; r, c = probeta(x, rng)
        X, R, C = np.r_[X, x], np.r_[R, r], np.r_[C, c]
    if margen:                                   # elegir con el modelo y no con el ensayo suelto que salió bien
        m, s = sustituto(4).fit(X, R).predict(X, return_std=True); ok = m - s >= 40
    else: ok = R >= 40
    k = np.flatnonzero(ok)[np.argmin(C[ok])]; return C[k], probeta(X[k])[0]
rng = np.random.default_rng(0); Z = rng.random((400_000, 4)); rz, cz = probeta(Z)
k = np.where(rz >= 40, cz, 1e9).argmin(); print(f"óptimo real: {cz[k]:.0f} kg CO2 por m³, en {Z[k].round(2)}")
for modo, mg in [("azar", False), ("bayesiana", False), ("bayesiana", True)]:
    v = np.array([busca(modo, s, mg) for s in range(8)])
    q = "con margen" if mg else "mejor ensayo"
    print(f"{modo:9s} {q:12s} {v[:, 0].mean():.0f} ± {v[:, 0].std():.0f} kg; "
          f"resistencia verdadera, de {v[:, 1].min():.1f} a {v[:, 1].max():.1f} MPa")

# 3. Cinco hiperparámetros de un boosting con 40 evaluaciones
def tarea(semilla):
    X, y = make_regression(1200, 12, n_informative=6, noise=12, random_state=semilla)
    y = y + 60*np.sin(3*X[:, 0])*(X[:, 1] > 0); y = (y - y.mean())/y.std()
    return X[:700], y[:700], X[700:], y[700:]
def error(u, D):
    h = dict(learning_rate=10**(-2.5 + 2.2*u[0]), max_leaf_nodes=int(3 + 60*u[1]),
             min_samples_leaf=int(2 + 60*u[2]), l2_regularization=10**(-3 + 5*u[3]), max_features=.2 + .8*u[4])
    m = HistGradientBoostingRegressor(max_iter=80, random_state=0, **h).fit(D[0], D[1])
    return np.sqrt(np.mean((m.predict(D[2]) - D[3])**2))
def afina(modo, semilla, total=40):
    rng = np.random.default_rng(100 + semilla); D = tarea(semilla)
    U = rng.random((10, 5)); E = [error(u, D) for u in U]
    while len(U) < total:
        if modo == "azar": u = rng.random(5)
        else:
            m, s = sustituto(5).fit(U, -np.log(E)).predict(c := rng.random((2000, 5)), return_std=True)
            u = c[np.argmax(ei(m, s, -np.log(min(E))))]
        U = np.r_[U, [u]]; E.append(error(u, D))
    return np.minimum.accumulate(E)
A = {m: np.array([afina(m, s) for s in range(4)]) for m in ("azar", "bayesiana")}
for m, v in A.items(): print(f"{m:9s} error tras 10, 20 y 40 pruebas: {v.mean(0)[[9, 19, 39]].round(3)}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Función más o menos lisa.** Con saltos (cambia de fase, se tapa el molino) el sustituto se confunde. Modela la probabilidad de falla aparte.
- **Ruido parecido en todas partes.** Si no, repite ensayos donde hay más ruido.
- **Rangos bien puestos.** Si el óptimo cae en un borde, amplía ese borde si es seguro.
- **Muchas variables.** Con más de 20 pierde ventaja. Reduce antes con un diseño factorial.
- **Lotes.** Si puedes ensayar ocho probetas a la vez, pide ocho puntos distintos y no el mismo ocho veces.

## Comparación con alternativas

| Método | Cuándo |
|---|---|
| Cuadrícula | dos variables y función barata |
| Búsqueda aleatoria | barata o muchas variables |
| Diseño de experimentos (3.6) | entender efectos, ensayos en paralelo |
| **Bayesiana** | cara, de 2 a 15 variables, secuencial |
| TPE | categóricas y condicionales |
| Gradiente | cuando hay derivadas |

## En minería y cemento

- **Un caso notable.** Meta, Amrize y la Universidad de Illinois hallaron con este método una mezcla que gana resistencia 43 % más rápido, con 35 % menos carbono ([ENR, 2025](https://www.enr.com/articles/61140-amrize-meta-partner-on-low-carbon-concrete-for-minnesota-data-center), nota de prensa).
- **Puedes repetirlo.** El modelo (BOxCrete) y los datos son abiertos ([Engineering at Meta, 2026](https://engineering.fb.com/2026/03/30/data-center-engineering/ai-for-american-produced-cement-and-concrete/)). Es un proyecto listo para tu repositorio.
- **Otros usos:** dosis de reactivos en laboratorio, aditivo de molienda, malla de voladura con pocas pruebas.
- **En planta, con límites.** Las propuestas deben respetar rangos seguros, y conviene avanzar por pasos pequeños.

## En banca

Ajustar hiperparámetros de un modelo de riesgo es el uso habitual, con una advertencia: 200 pruebas sobre la misma muestra de validación también eligen al suertudo. Guarda una muestra que nadie haya mirado. Los experimentos de tasas o de mensajes con clientes se tratan mejor como bandits (tema 5.14).

## Errores comunes

1. **Usarla con funciones baratas o en decenas de dimensiones.**
2. **Declarar ganador al mejor ensayo** sin repetirlo.
3. **Poner una restricción sin margen** y quedar justo debajo.
4. **Aceptar propuestas absurdas** porque «lo dijo el modelo».
5. **No comparar con búsqueda aleatoria** con el mismo presupuesto.

## Práctica guiada

Ajusta cinco hiperparámetros de LightGBM con 40 evaluaciones y compara con búsqueda aleatoria.

1. Corre el código. Usa el boosting de scikit-learn; cambia a LightGBM si lo tienes instalado.
2. Repite con 10 semillas y dibuja la mediana y los cuartiles de cada curva.
3. En el concreto, cambia el margen de una a dos desviaciones. ¿Cuánto CO₂ cuesta?
4. Sustituye la mejora esperada por μ + 2s y compara.
5. Descarga los datos abiertos de BOxCrete y ajusta un proceso gaussiano a la resistencia a 28 días.

Quedó bien si reportas al ganador con ensayos de confirmación.

## Preguntas de entrevista técnica

**1. ¿Qué equilibra la función de adquisición?** Explotar lo que ya parece bueno y explorar donde la duda es grande.

**2. ¿Cuándo no la usarías?** Si evaluar es barato, si hay decenas de variables o si puedo ensayar todo en paralelo una sola vez.

**3. ¿Qué es la maldición del ganador?** Entre muchos ensayos con ruido, el mejor suele deber parte de su resultado a la suerte. Al repetirlo, baja.

**4. ¿Cómo manejas una restricción de seguridad?** Limitando el espacio a lo permitido y exigiendo alta probabilidad de cumplir, no solo que la media cumpla.

## Dónde profundizar en tu cuaderno

- *02 - Bayesian Reasoning and Machine Learning (2011)* de David Barber, en tu cuaderno 05: por su título, para las bases.
- Conviene agregar: Garnett, *Bayesian Optimization*, de acceso libre.

## Comprueba que lo entendiste

1. Calcula la EI de un candidato con media 40 y desviación 4 si el mejor es 42.
2. ¿Por qué el CO₂ de la mezcla no se modela con un proceso gaussiano?
3. Tienes 30 probetas y seis semanas. ¿Cómo repartes los lotes?
