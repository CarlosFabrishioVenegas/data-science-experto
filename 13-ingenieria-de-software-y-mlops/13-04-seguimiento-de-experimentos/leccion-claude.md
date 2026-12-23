# Seguimiento de experimentos

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Registrar experimentos es poder responder, seis meses después, con qué datos, qué código y qué parámetros salió este modelo, y por qué se eligió ese y no otro. Y sirve para algo más incómodo: recordar cuántos intentos hubo antes de encontrar al ganador.

## Intuición

Una cocinera prueba treinta salsas en una tarde y sirve la que más gustó. Si no anotó nada, no puede repetirla. Si solo cuenta que «quedó buenísima», esconde que probó treinta: con tantas, alguna iba a gustar por suerte.

El cuaderno de recetas resuelve las dos cosas.

## Definición formal

- **Ejecución (run):** un entrenamiento, con todo lo que hace falta para repetirlo.
- **Experimento:** grupo de ejecuciones que responden una misma pregunta.
- **Artefacto:** archivo que produce: modelo, gráfico, informe.
- **Registro de modelos:** lista de versiones aprobadas, con su historia.
- **Alias:** nombre que apunta a una versión, como «vigente» o «retador». Producción carga el alias, no el número.
- **Huella de los datos:** resumen de su contenido (hash). Si cambia un solo valor, cambia la huella.

**Lo mínimo por ejecución:** huella de datos, versión de código, parámetros, métrica **con su error**, entorno y quién la hizo.

**Regla de un error estándar:** entre los modelos que quedan a menos de un error estándar del mejor, se elige el más simple.

## Desarrollo paso a paso

**Paso 1. Escribir la pregunta y la métrica** antes de correr nada. Y la regla con la que se elegirá.

**Paso 2. Separar los datos en tres:** entrenar, validar y **prueba**. La de prueba se usa una vez.

**Paso 3. Registrar automáticamente** desde el código. Lo que depende de acordarse no se registra.

**Paso 4. Guardar la métrica con su error estándar.** Sin él, 0,718 y 0,717 parecen distintos.

**Paso 5. Ordenar y elegir con la regla,** no con el primer lugar.

**Paso 6. Mirar la prueba** una sola vez, con el elegido.

**Paso 7. Registrar la versión,** con quién la aprobó y por qué. Ponerle alias.

**Paso 8. Comprobar que se puede recargar** y da las mismas predicciones.

**Paso 9. Limpiar.** Definir cuánto se guarda y qué se borra. Los modelos descartados se resumen, no se acumulan.

## Ejemplo resuelto con números

**Treinta ejecuciones** de un modelo de probabilidad de default: 5 logísticas, 18 de boosting y 7 bosques. Entrena con 5 000 créditos, valida con 2 000 y prueba con otros 2 000.

| Posición | Tipo | Validación | Prueba |
|---|---|---|---|
| 1 | Boosting | **0,718** ± 0,021 | 0,670 |
| 2 | Logística | 0,717 ± 0,019 | **0,696** |
| 17 | Bosque | 0,701 ± 0,022 | 0,667 |
| 30 | Bosque | 0,660 ± 0,023 | 0,651 |

- La primera le gana a la segunda por 0,001, con un error de 0,021. **Es un empate.**
- Límite de la regla: 0,718 − 0,021 = 0,697. La logística, con 0,717, entra. Es más simple y se queda con el puesto.
- En la prueba, la ganadora cae de 0,718 a 0,670. La logística, de 0,717 a 0,696.

**¿Fue mala suerte de la ganadora?** En parte es lo esperable. Si treinta modelos fueran iguales de verdad, el mejor saldría **2,05 errores estándar** por encima solo por azar: 2,05 · 0,021 = 0,043 puntos de AUC regalados. Los modelos de aquí se parecen entre sí, así que infla menos, pero infla.

Lo repetí con ocho semillas, fuera de este código. El boosting ganó cuatro veces en validación. En las cuatro, la logística rindió igual o mejor en la prueba. Con cinco variables que actúan casi por separado, tiene sentido. Con otra relación entre variables, puede ganar el otro.

**Registrar.** La logística queda como versión 1 de «pd-consumo», con alias «vigente» y nota de aprobación. Al cargarla por su alias da **las mismas probabilidades**, bit por bit. Sin esa comprobación, un registro es una carpeta con esperanza.

## En Python

```python
import os, time, hashlib, logging, tempfile, warnings
os.environ.update(MLFLOW_DISABLE_AGENT_HINT="1", MLFLOW_DISABLE_TELEMETRY="true")   # sin telemetría
import numpy as np, mlflow
from sklearn.ensemble import HistGradientBoostingClassifier as Boosting, RandomForestClassifier as Bosque
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score as auc
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
warnings.filterwarnings("ignore")
for k in ("mlflow", "alembic"): logging.getLogger(k).setLevel(logging.ERROR)
# ---------- datos: 9 000 créditos en orden de fecha; 12 variables, 5 con señal ----------
rng = np.random.default_rng(6); n = 9000; X = rng.normal(size=(n, 12))
z = -2.8 + X[:, :5]@[.6, -.45, .35, .25, -.2] + .45*X[:, 0]*X[:, 1]
y = (rng.random(n) < 1/(1 + np.exp(-z))).astype(int)
entrena, valida, prueba = slice(0, 5000), slice(5000, 7000), slice(7000, n)
HUELLA = hashlib.sha256(X.tobytes() + y.tobytes()).hexdigest()[:12]      # si cambia un dato, cambia la huella
CONF = [("logística", dict(C=c)) for c in (.01, .03, .1, .3, 1.)]
CONF += [("boosting", dict(max_depth=d, learning_rate=l, max_iter=k))
         for d in (2, 3, 5) for l in (.05, .1, .2) for k in (60, 200)]
CONF += [("bosque", dict(max_depth=d, n_estimators=100)) for d in (3, 4, 5, 6, 8, 10, 12)]
def modelo(tipo, p):
    if tipo == "logística": return make_pipeline(StandardScaler(), LogisticRegression(**p))
    return (Boosting if tipo == "boosting" else Bosque)(random_state=0, **p)
def ee(y, p, B=200):                                                    # error estándar del AUC, por remuestreo
    i = np.random.default_rng(1).integers(0, y.size, (B, y.size)); return np.std([auc(y[j], p[j]) for j in i])
mlflow.set_tracking_uri(f"sqlite:///{tempfile.mkdtemp()}/mlflow.db"); mlflow.set_experiment("pd-consumo")
M = {}
for tipo, p in CONF:
    with mlflow.start_run(run_name=tipo) as run:
        t0 = time.time(); m = M[run.info.run_id] = modelo(tipo, p).fit(X[entrena], y[entrena])
        q = m.predict_proba(X[valida])[:, 1]; mlflow.log_params(p)
        mlflow.set_tags({"tipo": tipo, "datos": HUELLA, "codigo": "a1b2c3d", "entrena": "filas 0 a 4999"})
        mlflow.log_metrics({"auc": auc(y[valida], q), "ee": ee(y[valida], q), "segundos": time.time() - t0})
R = mlflow.search_runs(order_by=["metrics.auc DESC"]); print(len(R), "ejecuciones; huella de los datos", HUELLA)
en_prueba = lambda i: auc(y[prueba], M[i].predict_proba(X[prueba])[:, 1])
print("\nposición  tipo        validación        prueba"); tipos = R["tags.tipo"].tolist()
for k in sorted(tipos.index(t) for t in set(tipos)) + [29]:                # la mejor de cada tipo y la última
    r = R.iloc[k]; print(f"{k + 1:5d}     {r['tags.tipo']:10s}{r['metrics.auc']:.3f} ± {r['metrics.ee']:.3f}"
                         f"{en_prueba(r['run_id']):11.3f}")
g, S = R.iloc[0], R.iloc[tipos.index("logística")]
cerca = S["metrics.auc"] >= g["metrics.auc"] - g["metrics.ee"]
print("¿la logística queda a menos de un error estándar de la primera?", "sí" if cerca else "no")
# ---------- registrar la elegida y cargarla por su alias, como haría producción ----------
with mlflow.start_run(run_id=S["run_id"]):
    info = mlflow.sklearn.log_model(M[S["run_id"]], name="modelo", registered_model_name="pd-consumo",
                                    pip_requirements=["scikit-learn"])
c = mlflow.MlflowClient(); v = info.registered_model_version
c.set_registered_model_alias("pd-consumo", "vigente", v)
c.set_model_version_tag("pd-consumo", v, "aprobado_por", "comité del 23 de diciembre")
w = mlflow.sklearn.load_model("models:/pd-consumo@vigente")
a, b = w.predict_proba(X[prueba]), M[S["run_id"]].predict_proba(X[prueba])
print(f"\npd-consumo@vigente es la versión {v}; da las mismas probabilidades: {np.array_equal(a, b)}")
G = np.random.default_rng(0).normal(size=(20_000, 30)).max(1).mean()
print(f"el mejor de 30 modelos iguales sale {G:.2f} errores estándar por encima, solo por azar")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La huella cubre los datos usados,** no la consulta que los trajo. Guarda también la consulta y su fecha.
- **El código está en un commit.** Si corriste con cambios sin guardar, regístralo como tal. Aquí el valor es de ejemplo.
- **Azar controlado.** Fija semillas. En redes neuronales con GPU, dos corridas iguales pueden diferir un poco: registra varias.
- **Mirar la prueba dos veces** la convierte en validación. Si pasó, necesitas datos nuevos.
- **Datos personales en artefactos.** Un gráfico o una muestra guardada puede tener nombres. Revísalo antes de compartir (tema 13.16).
- **Telemetría.** La versión de MLflow usada aquí (3.19) intentó conectarse a un servicio externo al correr. En una red corporativa se apaga con la variable del código.

## Comparación con alternativas

| Herramienta | Ventaja | Límite |
|---|---|---|
| Hoja de cálculo | cualquiera la lee | se llena a mano y se abandona |
| Nombres de archivo («modelo_final_v3_ok») | ninguna | ya sabes cómo termina |
| **MLflow** | abierto, local o en Databricks | hay que administrarlo |
| Servicios en la nube | gráficos y equipos grandes | costo y datos fuera |
| Git con archivos de métricas | todo junto con el código | incómodo con cientos de corridas |

## En minería y cemento

- **Sensor virtual de cal libre.** Registra también la campaña del horno, el tipo de crudo y el retardo usado. Son los datos que más cambian y los primeros que se olvidan.
- **Varias plantas.** Una etiqueta con la planta y otra con la versión del mapa de señales (tema 13.20).
- **Qué piden los anuncios.** El de científico de datos para una minera en Chile pide reproducibilidad, versiones con MLflow, criterios de despliegue y vigilar la degradación, además de Databricks.
- **Auditoría interna.** Cuando un recomendador baja la producción un turno, la primera pregunta es qué versión corría. Se responde con el alias y la fecha.

## En banca

- **Validación de modelos** pide esto por norma interna: datos, código, supuestos y alternativas descartadas. El registro ahorra semanas de arqueología (temas 13.9 y 13.17).
- **Cuántos intentos hubo** también es un hallazgo. Un modelo elegido entre 400 sin conjunto de prueba merece una pregunta.
- **Campeón y retador** son dos alias del mismo modelo registrado (tema 12.33).

## Errores comunes

1. **Elegir el primer lugar** sin mirar el error.
2. **Registrar solo los buenos.** Los malos también enseñan y muestran cuántos intentos hubo.
3. **Guardar la métrica y no la huella de los datos.**
4. **Usar la prueba para elegir.**
5. **Cargar en producción «la última versión»** en lugar de un alias aprobado.
6. **No probar la recarga.** Falla el día que hace falta.

## Práctica guiada

Registra 30 ejecuciones de un modelo de PD y justifica cuál se promueve.

1. Corre el código con otras tres semillas de datos. ¿Cuántas veces la primera en validación es la mejor en prueba?
2. Agrega como parámetro la lista de variables. ¿Cómo la guardarías para poder compararla?
3. Sube la validación a 4 000 casos. ¿Cuánto baja el error estándar y cuántos modelos siguen empatados?
4. Registra una versión 2 con alias «retador» y escribe el código que compara ambas con datos nuevos.
5. Escribe la nota de promoción en cinco líneas: qué se eligió, contra qué, con qué regla, qué falta y quién aprueba.

Quedó bien si alguien de otra área puede repetir tu resultado sin preguntarte.

## Preguntas de entrevista técnica

**1. ¿Qué registras como mínimo?** Huella de los datos, commit, parámetros, métrica con error, entorno y artefacto del modelo. Con eso cualquiera lo repite.

**2. ¿Por qué no promover siempre la mejor métrica?** Porque es la mejor de muchas con ruido. Está inflada. Si hay empate dentro del error, elijo la más simple y más fácil de explicar.

**3. ¿Para qué sirve un alias?** Para que producción pida «vigente» y yo cambie la versión en un solo lugar, con aprobación y vuelta atrás inmediata.

**4. ¿Cómo sabes que un modelo guardado sigue siendo el mismo?** Lo recargo en un entorno limpio y comparo sus predicciones con las guardadas. Deben coincidir.

## Dónde profundizar en tu cuaderno

- En tu cuaderno 13 están *Introducing MLOps* (Treveil y otros), *Practical MLOps* y *Designing Machine Learning Systems* (Huyen). Busca «reproducibilidad», «registro de modelos» y «versionado».
- Tus temas 13.2 (código y pruebas), 13.5 (despliegue), 13.8 (monitoreo) y 7.1 (validación cruzada) son la base.
- Conviene agregar la documentación oficial de MLflow sobre seguimiento y registro de modelos, que además sirve para las certificaciones de Databricks.

## Comprueba que lo entendiste

1. Dos modelos dan 0,742 ± 0,015 y 0,731 ± 0,014. El segundo tiene 4 variables y el primero 60. ¿Cuál propones?
2. Encuentras un modelo en producción sin huella de datos ni commit. ¿Qué haces primero?
3. ¿Por qué registrar 30 intentos y no solo el ganador protege a quien lo presenta?
