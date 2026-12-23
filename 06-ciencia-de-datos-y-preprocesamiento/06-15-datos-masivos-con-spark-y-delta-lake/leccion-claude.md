# Datos masivos con Spark y Delta Lake

> Nota: esta lección no parte de un informe de NotebookLM. Los números salen del código que está más abajo, corrido con PySpark 4.3 en una máquina de dos núcleos. Los tiempos cambian de una máquina a otra; lo que importa es la proporción.

## La idea en una frase

Spark reparte una tabla enorme entre muchas máquinas y espera a que pidas un resultado para trabajar. Casi todo su costo está en mover datos de una máquina a otra, así que aprender Spark es aprender a no moverlos.

## Intuición

Tienes que contar los votos de todo un país. No traes las urnas a Lima. Pides que cada local cuente lo suyo y te mande un número. Eso es barato.

Ahora te piden los votos por apellido. Los Quispe están en todos los locales. Hay que juntar a cada apellido en un sitio, y eso sí obliga a mandar papeles de un lado a otro. Ese traslado se llama **shuffle**.

Y si 60 % de los votantes se apellidara Quispe, el local que recibió a los Quispe seguiría contando de madrugada mientras los demás ya se fueron a dormir. Eso es el **sesgo de datos**.

## Definición formal

- **Driver:** el programa que escribes; arma el plan. **Ejecutores:** los procesos que hacen el trabajo.
- **Partición:** un pedazo de la tabla. Es la unidad de trabajo en paralelo.
- **Transformación:** describe un paso (select, filter, join). No calcula nada. **Acción:** pide un resultado (count, collect, escribir) y dispara el plan.
- **Shuffle:** redistribuir filas entre particiones según una llave. Lo provocan groupBy, join, distinct, orderBy y las ventanas.
- **Unión por difusión** (*broadcast*): copiar la tabla chica completa a cada ejecutor para no mover la grande.
- **Delta Lake:** archivos Parquet más un registro de cambios. Permite transacciones, corregir filas con MERGE y leer versiones anteriores.
- **Bronce, plata y oro:** datos como llegaron; limpios y sin duplicados; listos para usar.

**Tiempo de una etapa** ≈ tiempo de su partición más lenta, no el promedio.

## Desarrollo paso a paso

**Paso 1. Leer solo lo necesario.** Columnas y particiones. Una tabla de pagos partida por mes permite abrir un mes sin tocar los otros 119.

**Paso 2. Filtrar antes de unir.** Spark suele reordenarlo solo, pero no siempre puede.

**Paso 3. Unir bien.** Si una tabla cabe en memoria, difusión. Si ambas son grandes, la misma llave en las dos y una sola vez.

**Paso 4. Mirar el plan** con explain(). Cada «Exchange» es un shuffle. Cuéntalos.

**Paso 5. Buscar sesgo.** Filas por llave: si una tiene 60 %, ya sabes qué tarea se quedará al final.

**Paso 6. Repartir la llave pesada.** Se le agrega un número al azar, la «sal», para dividirla en varias. Después se agrupa otra vez. Desde Spark 3 hay una ayuda automática que parte las particiones grandes en las uniones.

**Paso 7. Escribir en Delta** y cargar cada mes con MERGE, de modo que correr dos veces dé lo mismo que correr una.

**Paso 8. Traer a pandas solo el final:** un resumen o una muestra, nunca la tabla.

## Ejemplo resuelto con números

**A mano: por qué manda la partición más grande.** Ocho particiones. Una tiene 3 053 976 filas y las otras siete, entre 183 504 y 299 184. Si cada millón tarda 10 segundos:

- Repartido parejo: 600 000 filas por partición, **6 s**.
- Como está: la grande tarda **30,5 s**. Las otras siete terminan en 3 y esperan.

Agregar máquinas no ayuda. Con cien ejecutores, la etapa seguiría tardando 30,5 s.

**4,8 millones de filas:** 200 000 clientes por 24 meses, con 60 % en la agencia digital.

| Operación | Resultado |
|---|---|
| Definir la tabla | cerca de medio segundo; no calculó nada |
| Unir con agencias ordenando y mezclando | 3 movimientos de datos, 4 a 6 s |
| Unir con agencias por difusión | 1 movimiento, **menos de 2 s** |

La tabla de agencias tiene 200 filas. Copiarla a todos cuesta nada. Mover 4,8 millones para encontrarla cuesta el triple de tiempo.

**El sesgo y la sal:**

| Reparto por | Partición más grande | Más chica |
|---|---|---|
| agencia | 3 053 976 | 183 504 |
| agencia y sal (16 pedazos para la digital) | **1 010 352** | 373 776 |

La etapa pasa de 30,5 a 10,1 segundos con la misma cuenta.

**La base de comportamiento.** Una ventana de seis meses por cliente (tema 7.23) da 200 000 filas para el mes 23, y 21,5 % tuvo algún mes con más de 30 días. En 500 clientes elegidos, el resultado es idéntico al de pandas. Esa comprobación es la primera que hay que hacer.

**Delta y las correcciones.** El mes 23 llega con tres clientes. Después llega una corrección: el cliente 3 tenía 15 días y no 45, y faltaba el cliente 4.

| Momento | Clientes y días |
|---|---|
| Carga inicial | 1: 0 · 2: 12 · 3: **45** |
| Después de MERGE, corrido dos veces | 1: 0 · 2: 12 · 3: **15** · 4: 0 |
| Versión 0, leída después | 1: 0 · 2: 12 · 3: 45 |

Con «agregar» en vez de MERGE habría dos filas del cliente 3 y, al repetir la corrida, tres. Y la versión 0 permite responder con qué dato se decidió el mes pasado.

## En Python

Se instala con pip install pyspark deltalake y necesita Java. La librería deltalake escribe el mismo formato sin Spark; en Databricks usarías MERGE INTO.

```python
import shutil, time
import pandas as pd, pyarrow as pa
from pyspark.sql import SparkSession, Window, functions as F
from deltalake import DeltaTable, write_deltalake
s = SparkSession.builder.master("local[2]").getOrCreate(); s.sparkContext.setLogLevel("ERROR"); C = F.col
s.conf.set("spark.sql.shuffle.partitions", 8)                     # sin ayudas automáticas, para ver el problema
s.conf.set("spark.sql.adaptive.enabled", "false"); s.conf.set("spark.sql.autoBroadcastJoinThreshold", -1)
def mide(f): t = time.time(); x = f(); return x, time.time() - t
def cruces(df): return df._jdf.queryExecution().executedPlan().toString().count("Exchange hashpartitioning")

# ---------- 4,8 millones de filas: 200 000 clientes por 24 meses; 60 % es de la agencia digital (0) ----------
def tabla():
    d = s.range(4_800_000).withColumn("cliente", C("id") % 200_000).withColumn("mes", F.floor(C("id")/200_000))
    d = d.withColumn("agencia", F.when(C("cliente") % 10 < 6, 0).otherwise(C("cliente") % 199 + 1))
    d = d.withColumn("dias", F.when(F.rand(7) < .06, (F.rand(8)*90).cast("int")).otherwise(0))
    return d.withColumn("saldo", F.round(F.exp(8 + F.randn(9)*.6), 2)).drop("id")
s.range(1).count(); pagos, t1 = mide(tabla); x, t2 = mide(pagos.agg(F.count("*"), F.sum("saldo")).first)
print(f"definir la tabla: {t1:.2f} s; sumar el saldo de sus {x[0]:,} filas: {t2:.1f} s")

# ---------- uniones: mover la tabla grande o repartir la chica ----------
ag = s.createDataFrame([(i, f"zona {i % 7}") for i in range(200)], ["agencia", "zona"])
for q, chica in [("ordenar y mezclar", ag), ("repartir la chica", F.broadcast(ag))]:
    r = pagos.join(chica, "agencia").groupBy("zona").agg(F.sum("saldo")); x, t = mide(r.collect)
    print(f"{q:18s} mueve datos {cruces(r)} veces, {t:.1f} s")
# ---------- datos sesgados: una partición hace casi todo el trabajo ----------
def filas(df): return sorted((r[1] for r in df.groupBy(F.spark_partition_id()).count().collect()), reverse=True)
sal = pagos.withColumn("sal", F.when(C("agencia") == 0, F.pmod(F.hash("cliente"), F.lit(16))).otherwise(0))
print("filas por partición, por agencia:    ", filas(pagos.repartition(8, "agencia")))
print("filas por partición, agencia más sal:", filas(sal.repartition(8, "agencia", "sal")))

# ---------- la base de comportamiento: seis meses hacia atrás por cliente ----------
w = Window.partitionBy("cliente").orderBy("mes").rowsBetween(-5, 0)
comp = (pagos.withColumn("mora_6m", F.max("dias").over(w))
        .withColumn("meses_graves", F.sum((C("dias") > 30).cast("int")).over(w)).filter("mes = 23"))
x, t = mide(comp.agg(F.count("*"), F.avg((C("meses_graves") > 0).cast("int"))).first)
print(f"\nbase del mes 23: {x[0]:,} clientes, {x[1]:.1%} con algún mes grave, {t:.1f} s")
m = pagos.filter("cliente < 500 AND mes >= 18").toPandas().groupby("cliente").dias.max()
c = comp.filter("cliente < 500").toPandas().set_index("cliente").mora_6m
print("igual que pandas en 500 clientes:", m.eq(c).all())

# ---------- Delta: cargar un mes, corregirlo y volver a correr sin duplicar ----------
RUTA = "/tmp/leccion_delta"; shutil.rmtree(RUTA, ignore_errors=True)
def filas_de(v):
    return pa.Table.from_pandas(pd.DataFrame(v, columns=["cliente", "mes", "dias"]), preserve_index=False)
def ver(v=None):
    return DeltaTable(RUTA, version=v).to_pandas(engine="datafusion").sort_values("cliente").values.tolist()
write_deltalake(RUTA, filas_de([(1, 23, 0), (2, 23, 12), (3, 23, 45)]))
llega = filas_de([(3, 23, 15), (4, 23, 0)])                              # corrige al 3 y trae al 4, que faltaba
for vez in (1, 2):                                                        # la segunda corrida no cambia nada
    u = DeltaTable(RUTA).merge(llega, "a.cliente = b.cliente AND a.mes = b.mes", source_alias="b",
                               target_alias="a")
    u.when_matched_update_all().when_not_matched_insert_all().execute()
print("tras fusionar dos veces:", ver(), "\ncomo estaba al inicio:  ", ver(0)); s.stop()
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Con datos chicos, Spark pierde.** Por debajo de unos cuantos millones de filas, pandas, Polars o SQL terminan antes. El costo de coordinar es fijo.
- **Demasiadas particiones.** Doscientas tareas para 10 MB pasan más tiempo organizándose que trabajando. Con muy pocas se acaba la memoria.
- **Miles de archivos chicos.** Una tabla que se carga cada hora los junta. Compáctala de vez en cuando.
- **Difusión de una tabla que creció.** Lo que cabía en memoria el año pasado puede tumbar a los ejecutores hoy.
- **Azar no repetible.** Una columna con números al azar puede recalcularse distinta si una tarea se repite. Guarda el resultado antes de usarlo dos veces.

## Comparación con alternativas

| Herramienta | Hasta dónde | Cuándo |
|---|---|---|
| pandas | lo que cabe en memoria | análisis y prototipos |
| Polars o DuckDB | decenas de GB en una máquina | rapidez sin clúster |
| SQL en el almacén | lo que dé el motor | datos que ya viven ahí |
| **Spark** | de GB a PB, varias máquinas | cargas pesadas y repetidas |

## En minería y cemento

Con cien camiones que mandan un registro por segundo, un año son más de tres mil millones de filas: ahí Spark se justifica. El sesgo también aparece. La pala principal concentra la mayoría de los ciclos y su partición es la que retrasa todo.

## En banca

- **Dónde lo vas a usar.** Bases de comportamiento de millones de clientes por 24 o 36 meses, cálculo mensual de provisión y monitoreo de modelos. El anuncio de modelador de riesgo de crédito del BCP de diciembre de 2026 pide PySpark a nivel intermedio o superior.
- **Fecha de corte.** Con Delta puedes leer la tabla «como estaba» el día de la decisión. Sirve para evitar fuga (tema 6.9) y para responder a auditoría.
- **Validación.** Recalcula una muestra en pandas. Si un clúster y tu laptop no dan lo mismo en 500 clientes, no sigas.

## Errores comunes

1. **Traer todo al driver** con collect() o toPandas().
2. **Llamar count() después de cada línea** para mirar: cada llamada recalcula todo desde el inicio.
3. **Agregar máquinas** cuando el problema es una llave con 60 % de los datos.
4. **Usar funciones de Python fila por fila** donde ya existe una función de Spark.
5. **Cargar con «agregar»** y duplicar cada vez que se repite la corrida.
6. **Partir una tabla por cliente** y crear un millón de carpetas.

## Práctica guiada

Construye una tabla bronce, plata y oro con cargas incrementales y mide el efecto de particionar.

1. Corre el código. Vuelve a activar la ejecución adaptativa y la difusión automática. ¿Qué cambia en los tiempos y en el plan?
2. Cambia la sal de 16 a 4 y a 64 pedazos. ¿Cuándo deja de mejorar?
3. Guarda los pagos en Parquet partidos por mes y mide cuánto tarda leer un mes contra leer todo.
4. Agrega una segunda corrección que llegue tarde y léela junto con la versión anterior.
5. Escribe la base de comportamiento completa con las seis variables del tema 7.23 y compárala con pandas en 500 clientes.

Quedó bien si puedes señalar en el plan cada movimiento de datos y decir por qué está ahí.

## Preguntas de entrevista técnica

**1. ¿Qué diferencia hay entre transformación y acción?** La transformación describe; la acción ejecuta. Por eso Spark puede ver el plan completo y optimizarlo antes de trabajar.

**2. ¿Qué provoca un shuffle y cómo lo reduces?** Agrupar, unir, ordenar y las ventanas. Lo reduzco con difusión de tablas chicas, filtros tempranos y usando la misma llave en pasos seguidos.

**3. Una tarea tarda diez veces más que las demás. ¿Qué haces?** Miro filas por llave. Si hay sesgo, separo la llave pesada, le agrego sal o dejo actuar a la ejecución adaptativa.

**4. ¿Qué te da Delta que no te da Parquet?** Transacciones, MERGE, control de esquema e historia de versiones. Puedo corregir, repetir una carga sin duplicar y leer el pasado.

## Dónde profundizar en tu cuaderno

- *Python for Data Analysis*: por su título, para la parte de pandas con la que se compara.
- Tus temas 6.13 (SQL), 6.14 (pandas y Polars), 7.23 (comportamiento) y 13.14 (Azure ML y Databricks) completan este.
- Conviene agregar a Chambers y Zaharia, *Spark: The Definitive Guide*, y a Damji y otros, *Learning Spark*.

## Comprueba que lo entendiste

1. Una etapa tiene 100 tareas de 5 segundos y una de 4 minutos. ¿Cuánto dura con 100 núcleos? ¿Y con 1 000?
2. ¿Por qué unir pagos con una tabla de 200 agencias no debería mover los pagos?
3. Tu carga mensual falló a la mitad y la vuelves a correr. ¿Qué tiene que cumplir para que no importe?
