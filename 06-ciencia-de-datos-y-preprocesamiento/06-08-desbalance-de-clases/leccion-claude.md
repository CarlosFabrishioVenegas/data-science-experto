# Desbalance de clases

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Que haya 2 malos por cada 100 no es un defecto de los datos: es la realidad. Casi siempre se resuelve con la métrica y el umbral correctos, no inventando malos.

## Intuición

Un detector de metales en un aeropuerto casi nunca encuentra un arma. Nadie propone llenar la fila de personas armadas para que el detector aprenda mejor. Lo que se hace es ajustar la sensibilidad según lo que cuesta dejar pasar una y lo que cuesta revisar a alguien inocente.

Con un modelo pasa igual. Si cae el 2 %, decir siempre «no cae» acierta el 98 %. El problema ahí no son los datos: es que «acierto» no mide lo que importa, y que el corte de 0,5 supone que ambos errores cuestan lo mismo.

Rebalancear la muestra cambia lo que el modelo cree que es normal. Aprende en un mundo donde la mitad cae, y al volver al mundo real cree que todos son peligrosos.

## Definición formal

- **Prevalencia π:** proporción de la clase minoritaria.
- **Rebalancear:** cambiar π por ρ en el entrenamiento, con submuestreo, sobremuestreo, pesos o casos sintéticos.
- **SMOTE:** crea casos nuevos entre un caso minoritario y uno de sus vecinos minoritarios.
- **Pesos de clase:** multiplican la pérdida de cada clase. Equivalen en promedio a repetir casos.
- **Umbral óptimo por costos:** con costo C_fn por malo no detectado y C_fp por bueno rechazado, conviene marcar como malo si p > C_fp / (C_fp + C_fn).

**Corrección de la probabilidad.** Si entrenaste con prevalencia ρ y la real es π, y el modelo da p*:

p = p*·(π/ρ) / [ p*·(π/ρ) + (1 − p*)·((1 − π)/(1 − ρ)) ]

## Desarrollo paso a paso

**Paso 1. Preguntar si hay problema.** Lo que limita es el número de malos, no la proporción. 1 % de un millón son 10 000 malos: sobran. 20 % de 100 son 20: faltan, y ningún remuestreo los crea.

**Paso 2. Deducir el umbral.** Marcar cuesta (1 − p)·C_fp. No marcar cuesta p·C_fn. Se marca si p·C_fn > (1 − p)·C_fp, es decir, p > C_fp/(C_fp + C_fn).

**Paso 3. Deducir la corrección.** Por Bayes en odds, los odds del modelo son odds de base por evidencia. La evidencia no cambia al remuestrear; cambia la base:

odds reales = odds del modelo · [π/(1 − π)] / [ρ/(1 − ρ)]

En una logística basta con mover el intercepto: ln de ese factor.

**Paso 4. Elegir métricas.** AUC para ordenar. Precisión y sensibilidad en los casos que puedes revisar. Log-loss o Brier para la probabilidad. Costo esperado para decidir. La exactitud, no.

**Paso 5. Cuándo sí ayuda rebalancear.**

- Submuestrear la clase grande para entrenar rápido con millones de filas, y corregir después.
- Algoritmos que casi no aprenden la minoría con sus valores de fábrica (redes, árboles con hojas mínimas grandes).
- Cuando solo importa el orden y nadie usará la probabilidad.

**Paso 6. Validar sin tocar la prueba.** El remuestreo se hace dentro de cada partición de entrenamiento. Prueba y validación conservan la proporción real.

## Ejemplo resuelto con números

60 000 clientes con 2,4 % de malos. La misma logística, entrenada de cinco formas:

| Entrenamiento | AUC | PD media | Brier |
|---|---|---|---|
| Sin tocar | 0,794 | 2,3 % | 0,0225 |
| Con pesos | 0,794 | 38,1 % | 0,1866 |
| Submuestreo 50/50 | 0,794 | 38,0 % | 0,1839 |
| SMOTE | 0,794 | 37,6 % | 0,1856 |
| Submuestreo corregido | 0,794 | 2,2 % | 0,0225 |

1. El AUC es idéntico. Rebalancear no enseñó nada nuevo sobre quién es más riesgoso.
2. La PD media se multiplicó por 16. Para precio o provisiones sería un desastre.
3. Con la corrección, el submuestreo vuelve a ser como el original.

**Corrección a mano.** Con π = 0,024 y ρ = 0,5, un p* de 0,60: odds 1,5 · (0,024/0,976)/1 = 0,0369. p = 3,6 %.

**El umbral.** Malo aprobado cuesta S/ 4 800 y bueno rechazado S/ 900: umbral 900/5 700 = 0,158.

| Modelo | Umbral 0,5 | Umbral 0,158 |
|---|---|---|
| Sin tocar | S/ 116,7 por caso | **S/ 109,7** |
| Con pesos | S/ 282,9 | S/ 723,1 |

El modelo sin tocar con el umbral por costos es el mejor. El modelo con pesos y ese umbral rechaza a casi todos, porque sus probabilidades ya venían infladas. Mezclar las dos correcciones es aplicar el remedio dos veces.

## En Python

```python
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import brier_score_loss, roc_auc_score
from sklearn.neighbors import NearestNeighbors

rng = np.random.default_rng(9)
n = 60_000
X = rng.normal(size=(n, 4))
# Cerca de 2,5 % de malos
y = rng.random(n) < 1 / (1 + np.exp(4.4 - 0.9 * X[:, 0] - 0.6 * X[:, 1] + 0.5 * X[:, 2]))
tr, te = np.arange(n) < 40_000, np.arange(n) >= 40_000
Xt, yt = X[tr], y[tr]
malos, buenos = np.where(yt)[0], np.where(~yt)[0]

def smote(k=5):                                            # malos sintéticos entre vecinos
    A = Xt[malos]
    v = NearestNeighbors(n_neighbors=k + 1).fit(A).kneighbors(A, return_distance=False)[:, 1:]
    m = len(buenos) - len(malos); i = rng.integers(0, len(A), m); j = v[i, rng.integers(0, k, m)]
    N = A[i] + rng.random((m, 1)) * (A[j] - A[i])
    return np.vstack([Xt, N]), np.r_[yt, np.ones(m, bool)]

sub = np.r_[malos, rng.choice(buenos, len(malos), replace=False)]
mod = {"sin tocar": LogisticRegression().fit(Xt, yt),
       "con pesos": LogisticRegression(class_weight="balanced").fit(Xt, yt),
       "submuestreo": LogisticRegression().fit(Xt[sub], yt[sub]),
       "SMOTE": LogisticRegression().fit(*smote())}
print(f"malos reales en prueba: {y[te].mean():.3%}")
P = {k: m.predict_proba(X[te])[:, 1] for k, m in mod.items()}
r1, r0 = yt.mean() / 0.5, (1 - yt.mean()) / 0.5             # corrección de la probabilidad a priori
P["submuestreo corregido"] = P["submuestreo"] * r1 / (P["submuestreo"] * r1 + (1 - P["submuestreo"]) * r0)
for k, p in P.items():
    print(f"{k:22s} AUC {roc_auc_score(y[te], p):.4f} | PD media {p.mean():.3f} | "
          f"Brier {brier_score_loss(y[te], p):.4f}")

# Umbral por costos: un malo aprobado cuesta 4 800, un bueno rechazado 900
u = 900 / (900 + 4800)
costo = lambda p, c: (4800 * (y[te] & (p < c)) + 900 * (~y[te] & (p >= c))).mean()
for k in ("sin tocar", "con pesos"):
    print(f"{k}: costo por caso con umbral 0,5: {costo(P[k], .5):.1f} | con {u:.3f}: {costo(P[k], u):.1f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Los costos se conocen aproximadamente.** Si no, muestra el costo total para varios umbrales.
- **La probabilidad está calibrada.** El umbral por costos lo exige. Mira la curva de confiabilidad en la zona baja, donde está casi toda la gente.
- **SMOTE entre vecinos con sentido.** Con variables categóricas o muchas dimensiones crea personas imposibles.
- **Muy pocos eventos.** Con menos de 50 malos, junta periodos, usa una definición más temprana, agrega conocimiento previo (bayesiano) o regulariza más.
- **La prevalencia cambia.** Si la mora pasa de 2 a 4 %, la PD queda corta aunque el orden siga bien. Recalibra el intercepto.

## Comparación con alternativas

| Opción | A favor | En contra |
|---|---|---|
| No tocar y mover el umbral | conserva la probabilidad | hay que conocer costos |
| Pesos | un parámetro | descalibra |
| Submuestrear y corregir | rápido con datos enormes | descarta información |
| Sobremuestrear | no pierde datos | sobreajusta copias, descalibra |
| SMOTE | suaviza la frontera en algunos casos | poco aporte en modelos fuertes, casos irreales |
| Focal loss | concentra en casos difíciles (redes) | descalibra, otro parámetro |
| Detección de anomalías | casi sin etiquetas | menos precisa si hay etiquetas |

## En minería y cemento

Las fallas graves son 1 de cada 5 000 horas. La salida suele estar en cambiar la pregunta: predecir «degradación en los próximos 7 días» en vez de «falla en la próxima hora» multiplica los eventos y da tiempo para actuar. El umbral sale de comparar una inspección con una parada.

## En banca

- **PD:** no rebalancear, o corregir siempre. Alguien usará el número.
- **Fraude:** submuestrear legítimas para entrenar es práctica común. Mide precisión en los primeros casos que el equipo alcanza a revisar.
- **Scorecards clásicas** suelen armarse con tantos buenos como malos y luego ajustar el intercepto. Es submuestreo con corrección: documéntalo.
- **Validación.** Preguntará por la prevalencia del entrenamiento, la corrección y la PD media por segmento.

## Errores comunes

1. **Aplicar SMOTE antes de partir los datos.** Los sintéticos llevan información de la prueba.
2. **Juzgar por exactitud.**
3. **Usar pesos y luego leer p como una probabilidad.**
4. **Balancear por reflejo** sin comparar con el modelo sin tocar.
5. **Reportar la precisión medida en una prueba balanceada.** En producción será mucho menor.
6. **Dejar 0,5** porque el programa lo trae así.

## Práctica guiada

Compara una logística sin balancear, con pesos y con SMOTE en discriminación y en calibración.

1. Repite el ejemplo con prevalencias de 0,5 %, 2 % y 10 %.
2. Agrega un boosting con y sin pesos.
3. Dibuja la curva de confiabilidad de cada uno, con más detalle entre 0 y 10 %.
4. Calcula el umbral con tres pares de costos y el costo total de cada modelo.
5. Escribe una regla de dos líneas para tu equipo sobre cuándo balancear.

Quedó bien si la corrección deja la PD media a menos de 0,2 puntos de la real y si tu regla menciona el número de malos y no solo el porcentaje.

## Preguntas de entrevista técnica

**1. Tienes 1 % de malos. ¿Balanceas?** Primero cuento cuántos son. Si hay miles, no: elijo buena métrica y umbral. Si uso submuestreo por velocidad, corrijo la probabilidad.

**2. ¿Por qué el AUC no cambió al balancear?** Porque el AUC mide el orden y el balanceo sobre todo mueve el intercepto.

**3. ¿Cómo eliges el umbral?** Con los costos: C_fp/(C_fp + C_fn). Si hay capacidad fija de revisión, tomo los primeros de la lista que caben.

**4. ¿SMOTE sirve?** A veces ayuda a clasificadores débiles si solo importa el orden. Con modelos bien ajustados suele no aportar, y siempre obliga a recalibrar.

## Dónde profundizar en tu cuaderno

- *evaluatingMachineLearningModels*: por su título, para métricas con clases raras.
- *XGBoost with Python - Jason Brownlee*: por su título, para los parámetros de peso en boosting.

## Comprueba que lo entendiste

1. Un modelo entrenado con 50 % de malos da p* = 0,30. La prevalencia real es 3 %. ¿Cuál es la PD corregida?
2. Un fraude no detectado cuesta S/ 1 200 y revisar una alerta S/ 8. ¿Qué umbral usas? ¿Y si solo puedes revisar 200 al día?
3. Tu colega presenta una precisión de 85 % medida en una prueba 50/50. ¿Cuánto esperas en producción con 1 % de prevalencia, si la sensibilidad es 80 %?
