# Power BI: modelo estrella, relaciones y Power Query

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Power BI no corre aquí: las cuentas se hicieron en SQL con DuckDB, y los fragmentos de Power Query y DAX van como guía, sin ejecutar.

## La idea en una frase

Un tablero que da mal casi nunca tiene un problema de gráficos. Tiene un problema de **modelo**: tablas unidas donde no se debía, dimensiones que olvidaron su historia o días que no existen.

## Intuición

En una bodega bien ordenada hay un cuaderno donde se anota cada venta y aparte una ficha por producto, por cliente y por día. Si quieres saber qué se vendió en julio al cliente López, cruzas el cuaderno con tres fichas.

Si en vez de eso copias los datos del cliente y las visitas del repartidor en cada línea de venta, cada venta aparece tantas veces como visitas hubo. Sumas y el mes salió buenísimo.

## Definición formal

- **Hecho:** algo que pasó y se mide. Una hora de un camión, una parada, un pago.
- **Grano:** qué representa **una fila** del hecho. Se escribe en una frase antes de cargar nada.
- **Dimensión:** por qué se quiere filtrar o agrupar. Fecha, equipo, fase, cliente.
- **Modelo estrella:** hechos al centro, dimensiones alrededor. Los hechos **no** se relacionan entre sí.
- **Relación:** de uno (dimensión) a muchos (hecho). El filtro va de la dimensión al hecho.
- **Dimensión que cambia en el tiempo:** guarda desde y hasta cuándo valió cada atributo.
- **Plegado de consultas:** Power Query traduce tus pasos a SQL y el trabajo lo hace la base.

**El modelo de esta lección:**

| Tabla | Tipo | Grano |
|---|---|---|
| Producción | hecho | un camión, una hora |
| Paradas | hecho | una parada |
| Camión | dimensión | un camión, un periodo en una fase |
| Fecha | dimensión | un día, haya datos o no |

## Desarrollo paso a paso

**Paso 1. Preguntas primero.** ¿Toneladas por fase y mes? ¿Horas perdidas por causa? De ahí salen hechos y dimensiones.

**Paso 2. Escribir el grano** de cada hecho. Si no cabe en una frase, son dos tablas.

**Paso 3. Limpiar en Power Query:** tipos correctos, nombres claros, solo las columnas que se usan. Filtrar temprano para que el plegado funcione.

**Paso 4. Crear la tabla de fechas** completa y marcarla como tal.

**Paso 5. Relacionar** dimensión con hecho, uno a muchos, filtro en un solo sentido.

**Paso 6. Buscar huérfanos.** Filas del hecho sin dimensión: en Power BI salen como «(en blanco)».

**Paso 7. Seguridad por filas** sobre la dimensión, y comprobar **cada** tabla de hechos con un usuario de prueba.

**Paso 8. Elegir modo.** Import para casi todo. DirectQuery si el dato debe ser del minuto. Direct Lake si ya está en Fabric.

## Ejemplo resuelto con números

**Unir dos hechos cuenta dos veces.** Tres meses de una mina: 12 camiones y 1 500 paradas.

- Toneladas reales: **16 073 445**.
- Con producción y paradas en una sola tabla: 26 163 019. **Un 63 % de más.**

A mano: hay 1 500 paradas en 90 días · 12 camiones = 1,39 por camión y día. Cada hora de ese día se repite una vez por parada; si no hubo, queda una. En promedio, 1,39 + 0,25 (los días sin paradas) = 1,64 copias. El código dio 1,63.

**Promediar un promedio.** Ley del mineral: promedio simple de las filas 0,559 %. Ponderada por toneladas: **0,539 %**. Son 16 Mt en tres meses y 40 % es mineral: 26 Mt al año. Por 0,02 %, unas **5 mil toneladas de cobre** al año que no existen. Una ley, una disponibilidad o una tasa nunca se promedian fila por fila.

**Lo que cambió en el tiempo.** Tres camiones pasaron de la Fase 3 a la Fase 5 el 15 de julio. Miles de toneladas:

| Fase | Cómo se une | Junio | Julio | Agosto |
|---|---|---|---|---|
| Fase 3 | **la fase de cada fecha** | **3 141** | 2 354 | 1 841 |
| Fase 3 | la fase de hoy | 1 792 | 1 730 | 1 841 |
| Fase 5 | **la fase de cada fecha** | **2 231** | 2 816 | 3 361 |
| Fase 5 | la fase de hoy | 3 580 | 3 440 | 3 361 |

Con la fase de hoy, junio cambia solo. El informe que mandaste en junio ya no coincide con el tablero y nadie tocó nada.

**Huérfanos.** Un camión nuevo, C13, no se dio de alta. Sus **329 mil toneladas** de agosto salen en «(en blanco)». Si alguien oculta esa fila porque se ve fea, desaparecen.

**Días que no existen.** Julio tuvo dos días sin operación. Producción por día: 167 mil t de calendario o 178 mil si se promedian solo los días con datos. Sin tabla de fechas, Power BI da 178.

**Seguridad.** Un usuario de la Fase 3 ve 46 % de las toneladas y 519 horas de parada. Si la tabla de paradas quedó sin relación con la dimensión, ve las **1 183** de toda la mina. La regla estaba bien escrita. El modelo la dejó pasar.

**En Power Query,** la tabla de fechas (no ejecutado aquí):

```
let
  Inicio = #date(2026, 6, 1),
  Dias = List.Dates(Inicio, 92, #duration(1, 0, 0, 0)),
  Tabla = Table.FromList(Dias, Splitter.SplitByNothing(), {"Fecha"}),
  Tipo = Table.TransformColumnTypes(Tabla, {{"Fecha", type date}}),
  Mes = Table.AddColumn(Tipo, "Mes", each Date.ToText([Fecha], "yyyy-MM"))
in
  Mes
```

## En Python

```python
import duckdb, numpy as np, pandas as pd
rng = np.random.default_rng(11); con = duckdb.connect(); T = pd.Timestamp
# ---------- hechos de una mina, junio a agosto de 2026 ----------
H = pd.date_range("2026-06-01", "2026-08-31 23:00", freq="h"); CAM = [f"C{k:02d}" for k in range(1, 13)]
P = pd.MultiIndex.from_product([H, CAM], names=["hora", "camion"]).to_frame(index=False)  # grano: camión y hora
P = P[(P.hora < "2026-07-28") | (P.hora >= "2026-07-30")]; n = len(P)                        # dos días sin mina
P["t"] = np.maximum(rng.normal(620, 120, n), 0).round()
P["ley"] = np.where(rng.random(n) < .4, rng.lognormal(np.log(.55), .2, n) - .0008*(P.t - 620), np.nan).round(3)
P.loc[(P.camion == "C12") & (P.hora >= "2026-08-10"), "camion"] = "C13"                 # nuevo, sin dar de alta
S = pd.DataFrame({"camion": rng.choice(CAM, 1500), "ini": rng.choice(P.hora.values, 1500),   # grano: una parada
                  "h": rng.gamma(2, .4, 1500).round(2)})
# ---------- dimensiones: el camión guarda en qué fase estuvo y desde cuándo ----------
D = pd.DataFrame({"camion": CAM, "fase": ["Fase 3"]*7 + ["Fase 5"]*5, "desde": T("2026-01-01"),
                  "hasta": T("2099-01-01")})
mueve = D[D.camion.isin(["C05", "C06", "C07"])].assign(desde=T("2026-07-15"), fase="Fase 5")
D.loc[mueve.index, "hasta"] = T("2026-07-15"); D = pd.concat([D, mueve], ignore_index=True)
F = pd.DataFrame({"dia": pd.date_range("2026-06-01", "2026-08-31")})
for nombre, tabla in dict(prod=P, paradas=S, dcam=D, fecha=F).items(): con.register(nombre, tabla)
uno = lambda s: con.execute(s).fetchone()
# ---------- 1. unir dos tablas de hechos cuenta dos veces ----------
real, = uno("select sum(t) from prod"); mal, = uno("""select sum(p.t) from prod p left join paradas s
    on p.camion = s.camion and date_trunc('day', p.hora) = date_trunc('day', s.ini)""")
print(f"toneladas: {real:,.0f}; con producción y paradas en una sola tabla: {mal:,.0f} ({mal/real - 1:+.0%})")
a, b = uno("select avg(ley), sum(t*ley)/sum(t) from prod where ley is not null")
print(f"ley del mineral: promedio simple {a:.3f} %, ponderada por toneladas {b:.3f} %")
# ---------- 2. la fase de entonces o la de hoy ----------
def por_fase(titulo, une):
    r = con.execute(f"""select strftime(p.hora, '%Y-%m') mes, coalesce(d.fase, '(en blanco)') fase,
        sum(p.t)/1e3 kt from prod p left join dcam d on p.camion = d.camion and {une} group by all""").fetchdf()
    print(f"\nmiles de t, {titulo}")
    print(r.pivot(index="fase", columns="mes", values="kt").round(0).to_string())
por_fase("con la fase de cada fecha", "p.hora >= d.desde and p.hora < d.hasta")
por_fase("con la fase de hoy", "d.hasta > '2090-01-01'")
# ---------- 3. tabla de fechas: los días sin registros también existen ----------
a, b, f = uno("""select avg(coalesce(x.t, 0)), avg(x.t), count(*) - count(x.t) from fecha f
    left join (select date_trunc('day', hora) dia, sum(t) t from prod group by 1) x using (dia)
    where f.dia between '2026-07-01' and '2026-07-31'""")
print(f"\njulio, miles de t por día: {a/1e3:.0f} de calendario; {b/1e3:.0f} si hay datos; faltan {f} días")
# ---------- 4. seguridad por filas: alguien que solo debe ver la Fase 3 ----------
VE = "join dcam d on x.camion = d.camion and d.fase = 'Fase 3' and x.{0} >= d.desde and x.{0} < d.hasta"
t, = uno("select sum(x.t) from prod x " + VE.format("hora"))
h, = uno("select sum(x.h) from paradas x " + VE.format("ini"))
print(f"Fase 3 ve {t/real:.0%} de las toneladas y {h:,.0f} horas de parada")
print(f"si la tabla de paradas quedó sin relación, ve las {S.h.sum():,.0f} horas de toda la mina")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Clave única en la dimensión.** Con historia, «C05» aparece dos veces. Se crea una clave por periodo y se lleva al hecho al cargar.
- **Relación de muchos a muchos.** Es posible y casi siempre avisa de un grano mal definido.
- **Filtro en ambos sentidos.** Resuelve un caso y crea resultados ambiguos en otros. Úsalo en una medida puntual, no en el modelo.
- **Plegado roto.** Un paso como agregar un índice puede obligar a bajar toda la tabla. Revisa «Ver consulta nativa».
- **Zona horaria.** Una guardia que empieza a las 19:00 cruza de día. Define día operativo y no solo calendario.

## Comparación con alternativas

| Diseño | Ventaja | Límite |
|---|---|---|
| Una tabla plana | rápido para empezar | repite, pesa y suma mal con dos hechos |
| **Estrella** | medidas simples y rápidas | hay que pensarlo antes |
| Copo de nieve | menos repetición en dimensiones | más relaciones y más lento |
| Vista en la base de datos | la regla vive en un solo lugar | depende de otro equipo |

## En minería y cemento

- **Es de lo más pedido.** Quince de los 37 anuncios revisados nombran Power BI o tableros, desde practicantes hasta un superintendente de producción.
- **Granos típicos:** ciclo de camión, hora de equipo, muestra de laboratorio, orden de trabajo. Cada uno es su propio hecho.
- **Cemento.** La molienda se mide por lote de producto y el horno por hora. No se unen: comparten fecha, planta y producto.
- **Día operativo.** Si el reporte cierra a las 7 de la mañana, la tabla de fechas debe saberlo.

## En banca

Créditos, pagos y clientes. Saldo es una **foto** por mes: sumar tres meses de saldo no significa nada. Pago es un evento. Son dos hechos con grano distinto y comparten cliente, agencia y fecha. Y la agencia de un cliente también cambia en el tiempo.

## Errores comunes

1. **Unir hechos en una sola tabla.**
2. **No escribir el grano.**
3. **Usar la fecha automática** de Power BI en lugar de una tabla propia.
4. **Sobrescribir la dimensión** y perder la historia.
5. **Ocultar «(en blanco)».**
6. **Probar la seguridad en un gráfico** y no en todas las tablas.

## Práctica guiada

Modela créditos, pagos y clientes con tabla de fechas y seguridad por agencia.

1. Escribe el grano de saldo y de pago. ¿Cuál se puede sumar en el tiempo?
2. Dibuja la estrella: dos hechos y cuatro dimensiones. Marca las relaciones y su sentido.
3. Cambia de agencia a un cliente en marzo y comprueba que enero no cambia.
4. Repite en SQL los cuatro errores de esta lección con tus tablas y anota cuánto se desvía cada uno.
5. Entra como usuario de una agencia y revisa saldo, pagos y conteo de clientes.

Quedó bien si los totales de Power BI coinciden con una consulta SQL escrita aparte.

## Preguntas de entrevista técnica

**1. ¿Qué es el grano y por qué va primero?** Lo que representa una fila. Define qué se puede sumar y con qué dimensiones se cruza. Si es ambiguo, todo lo demás falla.

**2. Tu tablero muestra más toneladas que el sistema. ¿Qué revisas?** Si se unieron dos hechos, si hay claves repetidas en una dimensión y si alguna relación es de muchos a muchos.

**3. ¿Cómo guardas que un equipo cambió de área?** Con una fila por periodo en la dimensión, fechas de vigencia y una clave propia que se asigna al hecho según la fecha.

**4. ¿Import o DirectQuery?** Import por defecto: rápido y completo. DirectQuery cuando el dato debe ser del momento o no cabe, aceptando que será más lento y con menos funciones.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 11 tiene justo esto: *Expert Data Modeling with Power BI*, el *Power Query Cookbook* de Janicijevic y la guía de certificación de analista de datos de Power BI. Busca «star schema», «grain», «role-playing» y «query folding».
- Tus temas 6.13 (SQL), 11.11 (DAX) y 12.39 (tiempos e indicadores) continúan este.

## Comprueba que lo entendiste

1. Un hecho tiene «cliente, mes, saldo» y otro «cliente, pago, fecha». ¿Qué pasa si los unes por cliente?
2. ¿Por qué cambió junio si nadie tocó los datos de junio?
3. Un usuario ve bien las toneladas y mal las paradas. ¿Dónde buscas?
