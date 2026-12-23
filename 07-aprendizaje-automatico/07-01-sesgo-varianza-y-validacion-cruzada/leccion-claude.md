# Sesgo-varianza y validación cruzada

> Nota de fuente: no hay informe de NotebookLM para este tema. Todo lo que sigue es aporte del tutor. Los números de los ejemplos son ilustrativos y están construidos para enseñar; no provienen de casos reales.

## La idea en una frase

El error de un modelo sobre datos nuevos se descompone en sesgo (supuestos demasiado rígidos), varianza (sensibilidad excesiva a la muestra de entrenamiento) y ruido irreducible. La validación cruzada es la herramienta práctica para estimar ese error y elegir la complejidad que mejor equilibra los dos primeros.

## Intuición

Piensa en el control de calidad de un molino de cemento. Quieres predecir la finura Blaine a partir de variables de operación.

- **Operador rígido (alto sesgo):** usa siempre la misma regla, "más carga, menos finura", sin importar el clínker ni la temperatura. Es estable porque da casi lo mismo cada turno, pero se equivoca de forma sistemática cuando cambian las condiciones.
- **Operador nervioso (alta varianza):** ajusta su criterio con cada muestra del último turno. Explica perfecto lo que acaba de pasar, pero si le das otro turno de datos cambia completamente de opinión. Ha memorizado ruido.
- **Operador experto:** captura las relaciones reales sin perseguir cada fluctuación.

La validación cruzada equivale a evaluar a cada operador con turnos que no vio al formar su criterio, varias veces y con turnos distintos, y promediar su desempeño.

En banca la analogía es un analista de riesgo: uno que aprueba con una sola regla de ingreso mínimo (sesgo) frente a otro que construye reglas hiperespecíficas a partir de los últimos cien expedientes (varianza).

## Definición formal

Supón que los datos se generan así:

y = f(x) + ε, con E[ε] = 0 y Var(ε) = σ²

- f(x) es la relación verdadera, desconocida.
- f̂(x) es el modelo estimado. Depende del conjunto de entrenamiento D, que es aleatorio.
- Las esperanzas E_D[·] promedian sobre todos los conjuntos de entrenamiento posibles.

Las definiciones en un punto x₀ son:

- **Sesgo:** Sesgo[f̂(x₀)] = E_D[f̂(x₀)] − f(x₀)
- **Varianza:** Var[f̂(x₀)] = E_D[(f̂(x₀) − E_D[f̂(x₀)])²]
- **Error esperado de predicción:** E[(y₀ − f̂(x₀))²]

**Validación cruzada k-fold:** se parte la muestra en k bloques. Para cada bloque j se entrena con los otros k − 1 bloques y se calcula el error en el bloque j. El estimador es:

CV₍ₖ₎ = (1/k) · Σⱼ₌₁ᵏ Errⱼ

## Desarrollo paso a paso

Para simplificar, escribe f = f(x₀), f̂ = f̂(x₀) y f̄ = E_D[f̂].

**Paso 1.** Sustituye y₀ = f + ε:

E[(y₀ − f̂)²] = E[(f + ε − f̂)²]

**Paso 2.** Expande. El ruido ε del punto nuevo es independiente de D, así que E[ε·(f − f̂)] = E[ε]·E[f − f̂] = 0:

E[(y₀ − f̂)²] = E[(f − f̂)²] + E[ε²] = E[(f − f̂)²] + σ²

**Paso 3.** Suma y resta f̄ dentro del primer término:

E[(f − f̂)²] = E[(f − f̄ + f̄ − f̂)²]
= (f − f̄)² + E[(f̄ − f̂)²] + 2·(f − f̄)·E[f̄ − f̂]

**Paso 4.** El término cruzado se anula porque E[f̄ − f̂] = f̄ − f̄ = 0.

**Resultado:**

E[(y₀ − f̂)²] = Sesgo² + Varianza + σ²

Lecturas clave:

1. **σ² es un piso.** Ningún modelo baja de ahí. Viene de la medición y de las variables que no observas.
2. **El dilema.** Al aumentar la complejidad (grado del polinomio, profundidad del árbol, menos regularización), el sesgo suele bajar y la varianza suele subir. El error total suele tener forma de U frente a la complejidad.
3. **Por qué no basta el error de entrenamiento.** Este error baja de forma monótona con la complejidad y no ve la varianza. Necesitas datos no usados para entrenar.
4. **Qué aporta la validación cruzada.** Estima el error de generalización reutilizando todos los datos. Con k pequeño (por ejemplo 5) cada modelo se entrena con menos datos, así que el estimador tiende a ser algo pesimista: tiene más sesgo. Con k grande (leave-one-out, k = n) el sesgo baja, pero los modelos se entrenan con datos casi idénticos y el estimador puede tener más varianza y más costo. Valores de k entre 5 y 10 son la práctica habitual [verificar si deseas la referencia formal].
5. **La dispersión entre folds informa.** Si los Errⱼ varían mucho, tu estimación es inestable y el modelo puede tener alta varianza.

## Ejemplo resuelto con números

**Parte A: descomposición.** En un punto x₀ el valor verdadero es f(x₀) = 10 y el ruido tiene σ² = 1. Entrenas dos modelos con 4 muestras de entrenamiento distintas y obtienes estas predicciones en x₀:

- Modelo A (simple): 7, 8, 7, 8
- Modelo B (complejo): 6, 14, 9, 11

Cálculo para el modelo A:
- Media = 7,5, así que Sesgo = 7,5 − 10 = −2,5 y Sesgo² = 6,25
- Varianza = (0,25 + 0,25 + 0,25 + 0,25)/4 = 0,25
- Error esperado = 6,25 + 0,25 + 1 = **7,5**

Cálculo para el modelo B:
- Media = 40/4 = 10, así que Sesgo = 0
- Desviaciones respecto a la media: −4, 4, −1, 1. Varianza = (16 + 16 + 1 + 1)/4 = 8,5
- Error esperado = 0 + 8,5 + 1 = **9,5**

El modelo insesgado pierde. Un sesgo moderado con baja varianza puede generalizar mejor.

**Parte B: validación cruzada.** Con k = 5 obtienes estos MSE por fold: 4,1; 3,8; 4,5; 4,0; 3,6.

- CV₍₅₎ = 20,0/5 = **4,0**
- Desviaciones respecto a la media: 0,1; −0,2; 0,5; 0; −0,4. Sus cuadrados suman 0,46.
- Desviación estándar muestral = √(0,46/4) = √0,115 ≈ **0,34**

Lo reportas como 4,0 ± 0,34. Si otro modelo da 4,2 ± 0,35, la diferencia cae dentro de la variabilidad entre folds. No concluyas que es peor sin más evidencia.

## En Python

```python
import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold, cross_val_score

# Datos sintéticos: relación no lineal + ruido
rng = np.random.default_rng(42)
X = rng.uniform(-3, 3, size=(120, 1))
y = np.sin(X).ravel() + rng.normal(0, 0.3, size=120)

kf = KFold(n_splits=5, shuffle=True, random_state=0)

for grado in [1, 3, 5, 10, 15]:
    # El pipeline garantiza que el escalado se ajuste solo dentro de cada fold
    modelo = make_pipeline(PolynomialFeatures(grado),
                           StandardScaler(),
                           LinearRegression())
    # sklearn maximiza scores, por eso devuelve el MSE con signo negativo
    mse = -cross_val_score(modelo, X, y, cv=kf,
                           scoring="neg_mean_squared_error")
    print(f"grado={grado:2d}  CV-MSE={mse.mean():.3f} ± {mse.std():.3f}")
# Esperable: grado 1 alto (sesgo), mínimo en grado intermedio,
# y subida y mayor dispersión en grados altos (varianza)
```

### Segunda parte: los mismos datos, tres validaciones

La forma de partir decide **qué pregunta** contestas. Aquí hay 100 clientes seguidos 24 meses. Cada uno tiene un nivel propio, y cinco variables que no predicen nada pero lo **identifican**, como suele pasar con la agencia, la antigüedad o el código postal.

```python
import numpy as np
from sklearn.datasets import make_friedman1
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import GroupKFold, KFold, TimeSeriesSplit
rng = np.random.default_rng(71); ecm = lambda M, X, y: np.mean((M.predict(X) - y)**2)
def bosque(): return RandomForestRegressor(150, min_samples_leaf=3, n_jobs=2, random_state=0)

# 1. Los mismos datos, tres validaciones: 100 clientes durante 24 meses, cada uno con su nivel propio
n = 1100; c, m = (v.ravel() for v in np.meshgrid(np.arange(n), np.arange(30), indexing="ij"))
nivel, rasgos, V = rng.normal(0, 1.2, n), rng.normal(size=(n, 5)), rng.normal(size=(c.size, 3))
y = V[:, 0] - .5*V[:, 1] + nivel[c] + .03*m + rng.normal(0, 1, c.size)
X = np.c_[V, rasgos[c] + rng.normal(0, .1, (c.size, 5)), m]      # los rasgos no predicen nada: solo identifican
D = np.flatnonzero((c < 100) & (m < 24)); D = D[np.argsort(m[D], kind="stable")]
CV = {"al azar": KFold(5, shuffle=True, random_state=0).split(D), "temporal": TimeSeriesSplit(5).split(D),
      "por cliente": GroupKFold(5).split(D, groups=c[D])}
for q, cv in CV.items():
    e = np.array([ecm(bosque().fit(X[D[i]], y[D[i]]), X[D[j]], y[D[j]]) for i, j in cv])
    print(f"validación {q:12s} ECM {e.mean():.2f} ± {e.std(ddof=1)/5**.5:.2f}")
F = bosque().fit(X[D], y[D]); mismos, nuevos = (c < 100) & (m >= 24), (c >= 100) & (m >= 24)
print(f"en los seis meses siguientes: mismos clientes {ecm(F, X[mismos], y[mismos]):.2f},",
      f"clientes nuevos {ecm(F, X[nuevos], y[nuevos]):.2f}")

# 2. Curva de aprendizaje: error al entrenar y al validar según el tamaño de la muestra (ruido irreducible: 1)
X2, y2 = make_friedman1(24_000, noise=1, random_state=1); Xv, yv = X2[20_000:], y2[20_000:]
for q, f in (("lineal", LinearRegression), ("bosque", bosque)):
    r = [(k, f().fit(X2[:k], y2[:k])) for k in (50, 500, 5000, 20_000)]
    print(f"{q}:", " · ".join(f"{k} filas {ecm(M, X2[:k], y2[:k]):.1f} y {ecm(M, Xv, yv):.1f}" for k, M in r))

# 3. Elegir y reportar con los mismos datos: 60 modelos de puro ruido, 120 casos, repetido 400 veces
def auc(S, w):
    r = S.argsort(1).argsort(1) + 1; k = w.sum(); return (r[:, w == 1].sum(1) - k*(k + 1)/2)/(k*(len(w) - k))
A = []
for _ in range(400):
    S, w = rng.normal(size=(60, 120)), np.r_[np.zeros(60, int), np.ones(60, int)][rng.permutation(120)]
    e, p = np.arange(120) < 80, np.arange(120) >= 80; mejor = auc(S[:, e], w[e]).argmax()
    A.append((auc(S, w).max(), auc(S[[mejor]][:, p], w[p])[0]))
a, b = np.mean(A, 0)
print(f"AUC del elegido entre 60: con los datos que lo eligieron {a:.2f}, con datos aparte {b:.2f}")
```

| Validación | Error que promete | Pregunta que contesta |
|---|---|---|
| Al azar | **1,64 ± 0,04** | ninguna que te interese |
| Temporal | 1,80 ± 0,05 | los mismos clientes, más adelante |
| Por cliente | 2,15 ± 0,09 | clientes que nunca vi, en los mismos meses |

Lo que pasó de verdad en los seis meses siguientes: **1,76** con los mismos clientes y **2,70** con clientes nuevos.

- La temporal acertó en su pregunta. La aleatoria quedó por debajo de **todo**: el modelo reconocía a cada cliente por sus variables y recordaba su nivel.
- La de por cliente se acerca y se queda corta, porque mezcla meses. Para admisión, donde llegan personas nuevas en meses futuros, hay que separar **las dos cosas a la vez**.

**Curva de aprendizaje: ¿faltan datos o faltan variables?** Error al entrenar y al validar, con ruido irreducible de 1:

| Filas | Lineal | Bosque |
|---|---|---|
| 50 | 6,0 y 9,3 | 3,2 y 12,4 |
| 500 | 6,0 y 7,1 | 1,2 y 5,0 |
| 5 000 | 6,8 y **7,1** | 0,7 y 2,6 |
| 20 000 | 6,9 y **7,1** | 0,5 y **1,9** |

El lineal se junta arriba: 7,1 con 500 filas y con 20 000. Es **sesgo**: más datos no lo mueven, necesita otra forma o más variables. El bosque tiene las dos líneas separadas y la segunda sigue bajando: es **varianza**, y más datos ayudan.

**Elegir y reportar con lo mismo.** Entre 60 modelos de puro ruido, el mejor marca un AUC de **0,62** con los datos que lo eligieron y **0,50** con datos aparte. Nadie hizo trampa: basta con elegir.

## Supuestos, casos límite y cómo diagnosticarlos

- **Las particiones imitan el uso real.** Pregunta: cuando el modelo trabaje, ¿conocerá al cliente?, ¿conocerá el mes?
- **El ± entre particiones es optimista.** Comparten datos de entrenamiento, así que no son independientes. Úsalo como orden de magnitud.
- **Pocos eventos por partición.** Con 30 defaults en total, repite la validación con varias semillas y promedia.
- **Doble descenso.** En redes muy grandes, el error puede volver a bajar después de memorizar. La U clásica es una guía, no una ley.
- **Prueba rápida de fuga:** si la validación al azar gana por mucho a la de por grupo, el modelo está reconociendo unidades.

## Comparación con alternativas

| Esquema | Úsalo cuando |
|---|---|
| k-fold al azar | filas independientes de verdad |
| Estratificada | clases desbalanceadas |
| Por grupos | varias filas por cliente, voladura o equipo |
| Temporal, con hueco | vas a predecir el futuro |
| Anidada | eliges hiperparámetros y quieres un error honesto |
| Bootstrap .632 | muestras muy pequeñas |
| Muestra aparte fija | muchos datos, o lo exige la norma |

## En minería y cemento

- **Sensores virtuales (soft sensors).** Ejemplos: predecir cal libre en el clínker, finura de cemento o ley de cabeza en planta concentradora. Un modelo lineal con dos variables suele quedarse corto (sesgo). Un gradient boosting profundo entrenado con pocas semanas puede memorizar una campaña concreta de materia prima (varianza).
- **Los datos son series de tiempo autocorrelacionadas.** Un KFold aleatorio mezcla minutos contiguos entre entrenamiento y validación. El modelo "ve el futuro" y el CV sale optimista. Usa `TimeSeriesSplit` o validación por bloques temporales, idealmente con un hueco (gap) entre bloques.
- **Agrupa por unidad física.** Si predices fragmentación por voladura o comportamiento por frente de mina, valida con `GroupKFold`, agrupando por voladura, frente o campaña. Lo que te interesa es generalizar a una unidad nueva, no a una fila nueva.
- **Cambios de régimen.** Un mantenimiento de horno, un cambio de mineral o un cambio de liner del molino alteran la distribución. Un CV bueno en histórico no garantiza desempeño tras el cambio. Reserva el periodo más reciente como prueba final.

## En banca

- **Scoring y probabilidad de incumplimiento (PD).** Una regresión logística con pocas variables y binning tiene más sesgo, pero es estable e interpretable. Un modelo de boosting puede ganar en discriminación con mayor riesgo de varianza. Compara con CV y mira la dispersión entre folds, no solo la media.
- **Desbalance de clases.** Los incumplimientos suelen ser minoría. Usa `StratifiedKFold` para que cada fold tenga una proporción similar de malos pagadores. Con muy pocos eventos por fold, la varianza del AUC o del KS entre folds puede ser grande.
- **Validación fuera de tiempo (out-of-time).** En riesgo es práctica común validar en cosechas o periodos posteriores al desarrollo, además del CV dentro de la muestra [verificar requisitos específicos de tu regulador y de tus políticas internas de validación de modelos]. El CV aleatorio responde a "¿generaliza a otros clientes del mismo periodo?". El out-of-time responde a "¿generaliza al futuro?".
- **Fuga por cliente.** Si un cliente tiene varias operaciones, todas deben caer en el mismo fold (`GroupKFold`). Si no, el modelo aprende la identidad del cliente.
- **Ajuste de hiperparámetros.** Si eliges hiperparámetros con CV y reportas ese mismo CV como desempeño, sobreestimas. Usa CV anidado o un holdout final intocable.

## Errores comunes

1. **Preprocesar antes de dividir.** Escalar, imputar, seleccionar variables o aplicar SMOTE sobre todo el dataset filtra información del conjunto de validación. Todo va dentro de un `Pipeline`.
2. **KFold aleatorio con datos temporales o agrupados.** Infla el desempeño. Respeta la estructura de los datos.
3. **Reportar el CV del mejor hiperparámetro como error final.** Es optimista por selección. Necesitas un conjunto de prueba separado o CV anidado.
4. **Ignorar la desviación entre folds.** Elegir el modelo con 0,01 menos de error medio cuando la dispersión es diez veces mayor es elegir ruido.
5. **Creer que más datos arreglan todo.** Más datos reducen sobre todo la varianza. Si el modelo tiene alto sesgo, necesitas mejores variables o más flexibilidad.
6. **Confundir "sesgo" estadístico con sesgo de equidad.** En banca ambos importan, pero son conceptos distintos. Aquí sesgo significa un error sistemático de la estimación.
7. **Usar el test set varias veces.** Cada consulta lo convierte un poco más en validación.

## Práctica guiada

Compara k-fold aleatorio, por grupos y temporal con los mismos datos y explica la diferencia.

1. Corre la segunda parte. Borra las cinco variables que identifican y repite. ¿Cuánto se acercan las tres?
2. Arma la cuarta validación: entrena con 80 clientes hasta el mes 18 y prueba con los otros 20 desde el mes 19.
3. Compara su error con 2,70.
4. Dibuja la curva de aprendizaje de un modelo tuyo y decide: ¿más datos o más variables?
5. Escribe en una línea, para un modelo real, qué unidad y qué fecha no deben cruzarse.

Quedó bien si puedes decir qué pregunta contesta cada número antes de compararlos.

## Preguntas de entrevista técnica

**1. ¿Cómo distingues sesgo de varianza?** Con la curva de aprendizaje. Errores altos y juntos: sesgo. Entrenamiento bajo y validación alta: varianza.

**2. ¿Por qué validación anidada?** Porque elegir hiperparámetros con una validación la vuelve parte del entrenamiento.

**3. ¿k = 5 o k = 10?** Con muchos datos, 5. Con pocos, 10 o repetida. Más importante es que la partición respete clientes y fechas.

**4. Tu validación da 0,85 y en producción 0,72. ¿Qué revisas?** Fuga por cliente o por fecha, cambio de población, y si el 0,85 fue el mejor de muchos intentos.

## Dónde profundizar en tu cuaderno

Por sus títulos, estos parecen los más pertinentes:

- *Hands-On_Machine_Learning_with_Scikit-Learn_Keras_and_Tensorflow_-_Aurelien_Geron*: para la implementación práctica de validación cruzada y ajuste de modelos en scikit-learn.
- *11 - Generalized Additive Models - Simon Wood (2017)*: para el equilibrio entre suavidad y ajuste en modelos penalizados.
- *building-machine-learning-powered-applications-going-from-idea-to-product*: para llevar la evaluación de modelos al contexto de un producto.
- *Practical MLOps_ Operationalizing Machine Learning Models*: para el monitoreo del desempeño cuando cambia la distribución en producción.

## Comprueba que lo entendiste

1. Un modelo tiene error de entrenamiento muy bajo, CV-MSE alto y mucha dispersión entre folds. ¿Qué componente domina y qué dos acciones concretas tomarías?
2. Tienes datos minuto a minuto de un horno de clínker durante un año. ¿Por qué un KFold aleatorio te daría una estimación optimista y cómo diseñarías la validación?
3. En un modelo de PD elegiste la profundidad del árbol con CV de 5 folds y obtuviste AUC medio de 0,80. ¿Por qué no deberías reportar ese 0,80 como el desempeño esperado en producción y qué harías en su lugar?
