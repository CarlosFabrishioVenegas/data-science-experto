# Fuga de datos y partición train/valid/test

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Hay fuga cuando el modelo aprende con información que no tendrá el día que lo uses. La partición correcta es la que imita ese día: separa el tiempo, los clientes y cada paso del preparado.

## Intuición

Un alumno saca 20 en el simulacro porque alguien le pasó las respuestas. No hizo trampa a propósito: las respuestas estaban en la última página del cuadernillo. El día del examen saca 11.

Los modelos hacen eso con gusto. Buscan el camino más corto hacia el acierto, y si una columna contiene la respuesta, la usan. «Número de llamadas de cobranza» predice la mora casi perfecto, porque a nadie lo llaman antes de atrasarse.

La fuga es peligrosa porque se presenta como éxito. Un modelo malo se nota. Uno con fuga se celebra, se aprueba y fracasa en producción.

## Definición formal

Sea t₀ el momento de la decisión e I(t₀) la información disponible entonces. Un modelo f(x) es válido si x ∈ I(t₀). Hay fuga si x, los parámetros del preparado o la selección del modelo dependen de algo fuera de I(t₀) o del conjunto de prueba.

**Tipos:**

1. **Del objetivo:** una variable es consecuencia del resultado o una forma de medirlo.
2. **Temporal:** se usan datos posteriores a t₀.
3. **De grupo:** la misma entidad está en entrenamiento y prueba.
4. **De preparado:** escalar, imputar, codificar o seleccionar variables con todos los datos.
5. **De evaluación:** elegir el modelo mirando muchas veces la prueba.

**Conjuntos:** entrenamiento (ajusta), validación (elige) y prueba (mide una vez). En riesgo se agrega una muestra **fuera de tiempo**: periodos posteriores a los de desarrollo.

## Desarrollo paso a paso

**Paso 1. Escribir cómo se usará.** ¿A quién se aplica: clientes nuevos o conocidos? ¿Cuándo: el mes siguiente? La partición copia esa situación.

| Uso real | Partición |
|---|---|
| Clientes nuevos, mismo periodo | por cliente (GroupKFold) |
| Mismos clientes, meses futuros | temporal |
| Clientes nuevos en meses futuros | temporal y por cliente |
| Filas de verdad independientes | aleatoria estratificada |

**Paso 2. Separar la prueba antes de mirar.** Se aparta, se guarda y no se toca. La exploración se hace con el entrenamiento.

**Paso 3. Meter todo en un Pipeline.** Imputar, escalar, codificar y seleccionar se ajustan dentro de cada partición de la validación cruzada. Si un paso «aprende» algo de los datos, va adentro.

**Paso 4. Auditar cada variable.** Tres preguntas: ¿qué mide?, ¿en qué fecha se llena?, ¿puede cambiar después? Una columna que se sobrescribe (estado actual, último score) es sospechosa aunque su nombre sea inocente.

**Paso 5. Buscar señales de alarma.**

- Un AUC muy alto para el problema.
- Una sola variable que concentra casi toda la importancia.
- Faltantes que coinciden con el resultado.
- Mucha diferencia entre partición aleatoria y temporal.

**Paso 6. Dejar un hueco.** Si el objetivo mira 12 meses adelante, un crédito de diciembre y uno de enero comparten casi todo su futuro. Deja un hueco entre entrenamiento y prueba igual a la ventana.

**Paso 7. Validación anidada.** Si eliges hiperparámetros con validación cruzada y reportas ese mismo número, es optimista. Un bucle elige, otro de afuera mide.

## Ejemplo resuelto con números

**Tres fugas medidas:**

| Fuga | AUC con fuga | AUC honesto | Verdad |
|---|---|---|---|
| Elegir 20 de 5 000 variables de ruido con todos los datos | 0,83 | 0,56 | 0,50 |
| Mismo cliente en ambos lados | 1,00 | 0,47 | 0,50 |
| Llamadas de cobranza como variable | 0,98 | 0,70 | la que tendrás al decidir |

1. **Ruido puro.** No había nada que aprender: 200 filas y 5 000 columnas al azar. Al elegir las 20 que más se parecían al resultado usando también las filas de prueba, el modelo parece bueno. Al mover la selección dentro de la validación cruzada, vuelve cerca de 0,5.
2. **Cliente repetido.** Cada cliente tiene 6 meses casi iguales. El bosque reconoce al cliente y recuerda si fue malo. Con un cliente nuevo no sabe nada.
3. **Variable posterior.** El 0,98 es real en la base y falso en la vida.

**Cuánto dato en cada conjunto.** Lo que manda es el número de eventos. Con 2 % de malos y 10 000 filas de prueba tienes 200 malos: el margen del AUC es cercano a ± 0,04. Con 50 malos sube a ± 0,08.

## En Python

```python
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold, KFold, cross_val_score
from sklearn.pipeline import make_pipeline

rng = np.random.default_rng(3)

# 1) Elegir variables con todos los datos: 200 filas, 5 000 variables de puro ruido
X, y = rng.normal(size=(200, 5000)), rng.integers(0, 2, 200)
cv = KFold(5, shuffle=True, random_state=0)
elegidas = SelectKBest(f_classif, k=20).fit(X, y).get_support()
mal = cross_val_score(LogisticRegression(), X[:, elegidas], y, cv=cv, scoring="roc_auc").mean()
tubo = make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression())
bien = cross_val_score(tubo, X, y, cv=cv, scoring="roc_auc").mean()
print(f"ruido puro: AUC eligiendo fuera {mal:.2f}, eligiendo dentro {bien:.2f}")

# 2) El mismo cliente en entrenamiento y prueba
clientes, meses = 1000, 6
id_ = np.repeat(np.arange(clientes), meses)
rasgo = rng.normal(size=(clientes, 5))[id_] + rng.normal(0, 0.05, (clientes * meses, 5))
malo = (rng.random(clientes) < 0.3)[id_]                 # el resultado no depende de los rasgos
rf = RandomForestClassifier(200, random_state=0, n_jobs=-1)
azar = cross_val_score(rf, rasgo, malo, cv=cv, scoring="roc_auc").mean()
grupo = cross_val_score(rf, rasgo, malo, cv=GroupKFold(5), groups=id_, scoring="roc_auc").mean()
print(f"mismo cliente en ambos lados: AUC {azar:.2f}; clientes separados: {grupo:.2f}")

# 3) Una variable que se llena después del resultado
n = 20_000
x = rng.normal(size=n)
z = rng.random(n) < 1 / (1 + np.exp(2.5 - 0.8 * x))
llamadas = rng.poisson(np.where(z, 4.0, 0.3))            # la cobranza llama después de la mora
for nombre, V in (("solo x", x[:, None]), ("x y llamadas", np.column_stack([x, llamadas]))):
    auc = cross_val_score(LogisticRegression(), V, z, cv=5, scoring="roc_auc").mean()
    print(f"{nombre}: AUC {auc:.3f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Prueba de la fecha.** Reconstruye la base como si hoy fuera hace un año, con las tablas de ese día. Si las variables salen distintas, hay sobrescritura.
- **Prueba de quitar.** Elimina la variable más importante. Si el AUC se derrumba, investiga esa variable antes que el modelo.
- **Prueba de predecir el conjunto.** Entrena un clasificador que distinga entrenamiento de prueba. Un AUC alto indica que son poblaciones distintas o que hay un identificador escondido.
- **Duplicados casi iguales.** Dos fotos del mismo objeto o dos solicitudes del mismo día en conjuntos distintos son fuga de grupo.
- **Codificar por el objetivo.** Requiere ajuste cruzado; con toda la base filtra la respuesta.

## Comparación con alternativas

| Esquema | Conviene | Cuidado |
|---|---|---|
| Aleatorio | filas independientes | optimista con tiempo o grupos |
| Estratificado | pocos eventos | no corrige tiempo ni grupos |
| Por grupos | entidades repetidas | grupos muy grandes desbalancean |
| Temporal con ventana móvil | series y riesgo | menos datos al inicio |
| Fuera de tiempo | aprobar un modelo | una sola foto: agrega varios cortes |
| Anidado | comparar algoritmos | costoso |

## En minería y cemento

- **Soft sensors.** Con datos por minuto, el vecino de la prueba está en el entrenamiento. Separa por campañas o por semanas.
- **Fallas.** Las horas previas a la parada ya muestran la falla. Define cuánto antes necesitas el aviso y excluye esa franja.
- **Imágenes.** Diez fotos de la misma muestra de clínker van juntas en un solo lado.

## En banca

- **Buró de hoy para solicitudes de ayer.** Es la fuga más común. Pide el historial con la fecha de consulta.
- **Reprogramaciones.** Saber que un crédito fue reprogramado equivale a saber que tuvo problemas.
- **Cliente con varias operaciones.** Agrupa por cliente, no por cuenta.
- **Fuera de tiempo.** Es la prueba que más pesa en una validación. Mantén fuera al menos 6 a 12 meses recientes cuyo resultado ya maduró.
- **Qué pedirá un validador:** la fecha de cada variable, el código que arma la base y una réplica para un corte elegido por él.

## Errores comunes

1. **Celebrar un AUC de 0,98 sin buscar la variable que filtra la respuesta.**
2. **Escalar o imputar antes de partir.** El daño suele ser pequeño, pero el hábito termina en fugas grandes.
3. **Aplicar SMOTE antes de partir.** Los casos sintéticos del entrenamiento se parecen a los de la prueba.
4. **Usar la prueba para decidir** y seguir llamándola prueba.
5. **Partir por fila cuando la unidad es el cliente.**
6. **Confiar en el nombre de la columna.** «score_inicial» puede haberse recalculado ayer.

## Práctica guiada

Introduce a propósito tres fugas en un modelo y mide cuánto inflan el AUC.

1. Simula 5 000 clientes con 12 meses de historia y un objetivo a 6 meses.
2. Construye la versión correcta con partición temporal y por cliente, y un Pipeline.
3. Agrega una fuga por vez: variable posterior, selección con todos los datos, partición por fila.
4. Haz una tabla con AUC honesto, AUC con fuga y diferencia.
5. Escribe la prueba automática que habría detectado cada una.

Quedó bien si las tres pruebas fallan con la fuga y pasan sin ella.

## Preguntas de entrevista técnica

**1. Tu modelo tiene AUC de 0,97 en fraude. ¿Qué haces?** Busco la variable dominante, reviso cuándo se llena, comparo partición aleatoria con temporal y reconstruyo la base a una fecha pasada.

**2. ¿Para qué sirve la validación si ya tengo la prueba?** Para elegir. Si eliges con la prueba, deja de medir lo que pasará.

**3. ¿Cómo partes datos con clientes repetidos y tiempo?** Corto por fecha y además saco del entrenamiento a los clientes que están en la prueba, o reporto ambos casos: conocidos y nuevos.

**4. ¿Puede haber fuga sin usar el objetivo?** Sí. Escalar o hacer PCA con todos los datos usa la distribución de la prueba. Suele afectar poco, salvo con pocos datos.

## Dónde profundizar en tu cuaderno

- *evaluatingMachineLearningModels*: por su título, el más directo.
- *Mastering Machine Learning with Python in Six Steps*: por su título, para llevarlo a código.

## Comprueba que lo entendiste

1. Diseña la partición de un modelo que se aplicará cada mes a los clientes vigentes para predecir mora a 12 meses. ¿Cuánto hueco dejas?
2. Una variable «días desde la última actualización de datos» tiene mucha importancia. ¿Qué sospechas y cómo lo compruebas?
3. ¿Por qué el AUC con ruido puro no salió exactamente 0,50 en la versión correcta?
