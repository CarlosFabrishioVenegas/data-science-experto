# SQL para análisis: ventanas, CTE y rendimiento

> Nota: esta lección no parte de un informe de NotebookLM. Las tablas son inventadas y todas las consultas se ejecutaron en SQLite; en otro motor puede cambiar algún detalle de sintaxis.

## La idea en una frase

En un proyecto de datos casi todo se decide en SQL: qué es una fila, qué se sabía en cada fecha y si los montos están contados una sola vez. Dominar el grano, las uniones y las funciones de ventana evita la mayoría de los errores que después parecen del modelo.

## Intuición

Piensa en tres cuadernos: uno con los créditos (una línea por crédito), otro con los pagos (una línea por crédito y mes) y otro con las llamadas de cobranza (una línea por llamada). Si pones cada pago al lado de cada llamada del mismo crédito, un crédito con 3 pagos y 2 llamadas ocupa 6 líneas. Sumas los pagos y te sale el doble.

Nadie te avisa. La consulta corre, el número parece razonable y el error aparece meses después, cuando contabilidad no cuadra.

La regla que lo evita cabe en una línea: **lleva cada tabla a su grano y recién después une.**

## Definición formal

- **Grano:** qué representa una fila. Se demuestra con una clave que no se repite.
- **Unión:** A JOIN B devuelve todos los pares de filas que cumplen la condición. Si una clave aparece a veces en A y b veces en B, salen a·b filas.
- **CTE** (WITH nombre AS …): una consulta con nombre que se usa en las siguientes. Ordena el razonamiento por pasos.
- **Función de ventana:** f() OVER (PARTITION BY g ORDER BY o marco). Calcula sobre un grupo de filas relacionadas sin colapsarlas, a diferencia de GROUP BY.
- **Marco:** qué filas entran. ROWS BETWEEN 2 PRECEDING AND CURRENT ROW toma la fila actual y las dos anteriores.
- **Tabla a fecha de corte:** una fila por unidad y fecha, con lo que se sabía en esa fecha.

## Desarrollo paso a paso

**Paso 1. El orden en que se ejecuta.** Se escribe SELECT primero, pero el motor sigue este orden: FROM y JOIN, WHERE, GROUP BY, HAVING, ventanas, SELECT, ORDER BY, LIMIT. Por eso no puedes filtrar una ventana en WHERE: todavía no existe. Se calcula en una CTE y se filtra afuera.

**Paso 2. Las uniones y sus trampas.**

- INNER JOIN pierde los créditos sin pagos. A veces eso es justo lo que quieres ver.
- LEFT JOIN los conserva con NULL. Si luego filtras la tabla derecha en WHERE, lo conviertes en INNER sin darte cuenta: esa condición va en ON.
- NULL = NULL no es verdadero. Para comparar nulos usa IS NOT DISTINCT FROM (en SQLite, IS).
- `COUNT(*)` cuenta filas y `COUNT(col)` cuenta valores no nulos.

**Paso 3. Agregar antes de unir.** Cada tabla «de muchos» se resume a una fila por crédito en su propia CTE. Después de eso, unir ya no puede multiplicar.

**Paso 4. Ventanas que resuelven casi todo.**

| Pregunta | Función |
|---|---|
| ¿Cuál fue el valor del mes anterior? | LAG(x) OVER w |
| ¿Cuánto lleva acumulado? | SUM(x) OVER (w ROWS UNBOUNDED PRECEDING) |
| ¿Cuál es el registro más reciente por cliente? | ROW_NUMBER() OVER (PARTITION BY cliente ORDER BY fecha DESC) y quedarse con 1 |
| ¿Cuál es el promedio de los últimos 3 meses? | AVG(x) OVER (w ROWS 2 PRECEDING) |
| ¿En qué decil está? | NTILE(10) OVER (ORDER BY x) |

**Paso 5. La base del modelo.** Elige la fecha de corte t₀. En una CTE calcula las variables con fecha ≤ t₀. En otra, el objetivo con fecha > t₀ y ≤ t₀ + horizonte. Une ambas por la clave. Las dos condiciones de fecha son la frontera que impide la fuga de datos.

**Paso 6. Probar.** Tres pruebas después de cada tabla: que la clave sea única, que el número de filas sea el esperado y que un total conocido cuadre con la fuente.

**Paso 7. Rendimiento.** Lee el plan de ejecución (EXPLAIN). Busca recorridos completos de tablas grandes y uniones que producen muchas más filas de las que entran. Los remedios, en orden: filtrar antes, elegir solo las columnas necesarias, filtrar por la columna de partición sin aplicarle funciones, crear índices en las claves de unión y materializar un paso que se repite.

## Ejemplo resuelto con números

Dos créditos. El crédito 1 pagó 100, 100 y 0; tuvo atrasos de 0, 12 y 40 días y dos llamadas. El crédito 2 pagó 200 cada mes, sin atrasos ni llamadas.

**Mal:** unir créditos, pagos y gestiones de una vez.

| id | pagado_mal |
|---|---|
| 1 | 400 |
| 2 | 600 |

El crédito 1 pagó 200, no 400: sus 3 pagos por 2 llamadas dieron 6 filas. El crédito 2 está bien porque no tiene llamadas. Ese es el peligro: el error aparece solo en algunos.

**Bien:** resumir primero.

| id | pagado | peor atraso | gestiones |
|---|---|---|---|
| 1 | 200 | 40 | 2 |
| 2 | 600 | 0 | 0 |

**Ventanas** sobre el crédito 1:

| mes | atraso | atraso anterior | pagado acumulado | peor hasta hoy |
|---|---|---|---|---|
| 2025-02 | 0 | NULL | 100 | 0 |
| 2025-03 | 12 | 0 | 200 | 12 |
| 2025-04 | 40 | 12 | 200 | 40 |

**Base a fecha de corte marzo de 2025:** las variables miran hasta marzo (peor atraso 12) y el objetivo mira después (en abril llegó a 40, así que malo = 1). Si hubieras usado el peor atraso de toda la historia, la variable valdría 40 y ya contendría la respuesta.

## En Python

```python
import sqlite3
import pandas as pd

con = sqlite3.connect(":memory:")
con.executescript("""
CREATE TABLE creditos(id INT, cliente INT, desembolso TEXT, monto REAL);
CREATE TABLE pagos(credito INT, mes TEXT, atraso INT, pagado REAL);
CREATE TABLE gestiones(credito INT, fecha TEXT);
INSERT INTO creditos VALUES (1,10,'2025-01-15',1000),(2,11,'2025-01-20',2000);
INSERT INTO pagos VALUES (1,'2025-02',0,100),(1,'2025-03',12,100),(1,'2025-04',40,0),
                         (2,'2025-02',0,200),(2,'2025-03',0,200),(2,'2025-04',0,200);
INSERT INTO gestiones VALUES (1,'2025-03-20'),(1,'2025-04-18');
""")
q = lambda s: pd.read_sql(s, con)

# 1) La trampa: unir dos tablas "de muchos" multiplica las filas
print(q("""SELECT c.id, SUM(p.pagado) AS pagado_mal
           FROM creditos c JOIN pagos p ON p.credito = c.id
           LEFT JOIN gestiones g ON g.credito = c.id GROUP BY c.id"""))

# 2) La forma correcta: agregar cada tabla a su grano y recién unir
print(q("""WITH p AS (SELECT credito, SUM(pagado) pagado, MAX(atraso) peor FROM pagos GROUP BY credito),
                g AS (SELECT credito, COUNT(*) gestiones FROM gestiones GROUP BY credito)
           SELECT c.id, p.pagado, p.peor, COALESCE(g.gestiones, 0) gestiones
           FROM creditos c LEFT JOIN p ON p.credito = c.id LEFT JOIN g ON g.credito = c.id"""))

# 3) Ventanas: rezago, acumulado y peor atraso hasta la fecha
print(q("""SELECT credito, mes, atraso,
             LAG(atraso) OVER w AS atraso_ant,
             SUM(pagado) OVER (w ROWS UNBOUNDED PRECEDING) AS pagado_acum,
             MAX(atraso) OVER (w ROWS UNBOUNDED PRECEDING) AS peor_hasta_hoy
           FROM pagos WINDOW w AS (PARTITION BY credito ORDER BY mes)"""))

# 4) Base a fecha de corte: variables hasta marzo, objetivo después de marzo
base = q("""WITH v AS (SELECT credito, MAX(atraso) peor, COUNT(*) meses
                       FROM pagos WHERE mes <= '2025-03' GROUP BY credito),
                 o AS (SELECT credito, MAX(atraso >= 30) malo
                       FROM pagos WHERE mes > '2025-03' GROUP BY credito)
            SELECT c.id, v.peor, v.meses, o.malo
            FROM creditos c JOIN v ON v.credito = c.id JOIN o ON o.credito = c.id""")
print(base)
assert base.id.is_unique and len(base) == 2      # el grano es el crédito
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La clave es única.** Compruébalo: `SELECT clave, COUNT(*) FROM t GROUP BY clave HAVING COUNT(*) > 1` debe salir vacío.
- **El orden de la ventana no tiene empates.** Con fechas repetidas, ROW_NUMBER elige cualquiera y el resultado cambia entre corridas. Agrega una columna que desempate.
- **El marco por defecto es el que crees.** Con ORDER BY y sin marco, SQL estándar usa RANGE hasta la fila actual, que incluye los empates. Escribe el marco siempre.
- **La fecha es la de disponibilidad.** Un pago del 31 de marzo cargado el 4 de abril no se conocía el 31. Usa la fecha de carga si el modelo decide a diario.
- **Los periodos sin movimiento existen.** Si un cliente no tuvo pagos en marzo, no hay fila de marzo y LAG salta a febrero. Une contra un calendario.

## Comparación con alternativas

| Herramienta | Conviene cuando |
|---|---|
| SQL en el motor | los datos ya viven ahí y son grandes: mueve la consulta, no los datos |
| pandas | cabe en memoria y estás explorando |
| Polars | cabe en una máquina y pandas se queda corto |
| Spark SQL | no cabe en una máquina o ya está en el lago de datos |
| dbt | hay muchas consultas que dependen entre sí y necesitan pruebas |

## En minería y cemento

- **Datos de sensores.** La tabla tiene una fila por etiqueta y segundo. Para unir temperatura con análisis de laboratorio cada 4 horas, resume el sensor a la ventana previa a cada muestra: el promedio de las 4 horas anteriores, no el valor del mismo instante.
- **Paradas.** Con LAG del estado del equipo encuentras cada cambio de «operando» a «parado». Un SUM acumulado de esos cambios numera cada parada, y con eso calculas duración y frecuencia.

## En banca

- **Cosechas.** Una CTE con el mes de desembolso, otra con los meses transcurridos y un MAX acumulado del indicador de 90+ dan la tabla de cosechas completa.
- **Variables de comportamiento.** Peor atraso de los últimos 6 meses, uso promedio de la línea y meses desde el último atraso son tres ventanas sobre la misma tabla.
- **Cuadre.** El saldo de tu base tiene que coincidir con el balance del mismo cierre. Si no cuadra, encuentra la diferencia antes de modelar; un validador empezará por ahí.
- **Accesos.** Trabaja con claves seudonimizadas y pide solo las columnas que usas.

## Errores comunes

1. **Unir dos tablas de muchos a muchos e inflar los montos.** Se arregla agregando antes, no con DISTINCT.
2. **Poner DISTINCT para tapar duplicados.** Esconde el problema y puede borrar pagos iguales que sí ocurrieron.
3. **Filtrar la tabla derecha en WHERE** después de un LEFT JOIN.
4. **Usar BETWEEN con fecha y hora.** «Hasta el 31» excluye lo que pasó el 31 después de medianoche. Usa >= inicio y < día siguiente.
5. **Promediar promedios.** La mora media de las agencias no es la mora del banco: pondera o vuelve al detalle.
6. **Aplicar funciones a la columna de partición** en el filtro: el motor deja de saltarse particiones y lee todo.

## Práctica guiada

Arma la base de un modelo con 12 meses de historia y un objetivo a 12 meses.

1. Simula 5 000 clientes con 30 meses de pagos en SQLite, con algunos meses sin fila.
2. Crea un calendario cliente-mes y únelo para que no falten meses.
3. Toma tres fechas de corte y calcula seis variables de comportamiento con ventanas.
4. Calcula el objetivo: 90+ días en los 12 meses siguientes a cada corte.
5. Escribe tres pruebas (clave única, filas esperadas, total de pagos cuadrado) que detengan el proceso si fallan.
6. Agrega a propósito una tabla de gestiones sin resumir y comprueba que tus pruebas lo detectan.

Quedó bien si la base tiene una fila por cliente y corte, y si la prueba falla cuando rompes el grano.

## Preguntas de entrevista técnica

**1. ¿Diferencia entre RANK, DENSE_RANK y ROW_NUMBER?** Con empates, ROW_NUMBER numera sin repetir, RANK repite y salta (1, 1, 3) y DENSE_RANK repite sin saltar (1, 1, 2).

**2. ¿Cómo obtienes el último registro por cliente?** ROW_NUMBER particionado por cliente y ordenado por fecha descendente, en una CTE, y filtro igual a 1. Con una columna que rompa los empates.

**3. La consulta tarda 40 minutos. ¿Qué haces?** Leo el plan, busco el paso que más filas produce, verifico que filtre particiones, reduzco columnas, agrego antes de unir y recién después pienso en índices o en materializar.

**4. ¿Cómo evitas la fuga de datos en SQL?** Separo variables y objetivo en dos CTE con la misma fecha de corte y condiciones opuestas, y uso la fecha en que el dato estuvo disponible.

## Dónde profundizar en tu cuaderno

- *Python for Data Analysis*: por su título, para el paso siguiente en pandas.
- *Data_Analytics_Book_1638257789*: por su título, para el trabajo de análisis.
- En tu cuaderno 11 tienes *Learning_MySQL*, que por su título trata SQL directamente.

## Comprueba que lo entendiste

1. Un crédito tiene 12 pagos, 3 llamadas y 2 garantías. ¿Cuántas filas salen si unes las cuatro tablas de una vez? ¿Por cuánto se multiplica la suma de pagos?
2. Escribe la ventana que calcula los meses transcurridos desde el último atraso mayor a 30 días.
3. Tu consulta usa WHERE año(fecha) = 2025 y recorre toda la tabla particionada por fecha. ¿Cómo la reescribes y por qué cambia el tiempo?
