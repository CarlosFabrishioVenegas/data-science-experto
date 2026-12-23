# DAX: medidas, contexto de filtro y rendimiento

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Power BI no corre aquí: imité el contexto de filtro en Python, comprobé el resultado en SQL, y los fragmentos de DAX van como guía, sin ejecutar.

## La idea en una frase

Una medida no tiene un valor. Tiene un valor **en cada celda**, y ese valor depende de los filtros que llegan a la celda.

## Intuición

Pregunta «¿cuánto movimos?» a la misma persona en tres salas. En una se habla de la pala P1, en otra de agosto, en la última de toda la mina. La pregunta es la misma y las respuestas no.

DAX funciona así. La medida es la pregunta. La sala es el **contexto de filtro**. `CALCULATE` hace una sola cosa: cambiar de sala antes de preguntar.

## Definición formal

- **Columna calculada:** se calcula al cargar, una vez por fila, y se guarda. Sirve para agrupar o filtrar.
- **Medida:** se calcula al consultar, en cada celda. Sirve para todo lo que se suma, divide o compara.
- **Contexto de filtro:** los filtros activos: filas y columnas del gráfico, segmentadores, página.
- **Contexto de fila:** la fila que se está recorriendo, en una columna calculada o en un iterador como `SUMX`.
- **Transición de contexto:** `CALCULATE`, o llamar a una medida, convierte la fila actual en filtro.

**Lo que hace CALCULATE con un filtro nuevo:**

| Escribes | Efecto |
|---|---|
| `Material[Tipo] = "mineral"` | **reemplaza** el filtro de esa columna |
| `KEEPFILTERS(Material[Tipo] = "mineral")` | lo **cruza** con el que ya había |
| `REMOVEFILTERS(Pala)` | lo quita |

**Razones.** Una ley, una disponibilidad o una tasa se escriben siempre como división de dos sumas: Σ(t · ley) / Σt. Nunca como promedio de una columna.

## Desarrollo paso a paso

**Paso 1. Medidas base.** Una suma por hecho: toneladas, horas de falla, turnos.

**Paso 2. Medidas derivadas** que llaman a las base. No repitas la suma en veinte lugares.

**Paso 3. Dividir con DIVIDE,** que devuelve vacío si el denominador es cero.

**Paso 4. Variables** con `VAR`. Se calculan una vez, donde se definen. Hacen el código legible y rápido.

**Paso 5. Tiempo** con la tabla de fechas del tema 11.10. Compara siempre los mismos días.

**Paso 6. Mirar el total.** Es otra celda, con menos filtros. No es la suma de lo que ves arriba.

**Paso 7. Comprobar** cada medida contra una consulta SQL en dos o tres celdas y en el total.

**Paso 8. Medir** con DAX Studio si algo tarda.

## Ejemplo resuelto con números

Tres palas, agosto de 2026, datos hasta el día 20:

| Pala | Miles de t | De mineral | Ley, promedio simple | Ley ponderada | % del total | Disponibilidad |
|---|---|---|---|---|---|---|
| P1 | 808 | 530 | 0,719 | 0,721 | 25,0 | 86,7 |
| P2 | 1 125 | 580 | 0,493 | 0,492 | 34,8 | 90,6 |
| P3 | 1 295 | 76 | 0,342 | 0,351 | 40,1 | 94,0 |
| **Total** | **3 228** | **1 187** | 0,603 | **0,585** | 100,0 | 90,4 |

A mano, la ley del total: (530 · 0,721 + 580 · 0,492 + 76 · 0,351) / 1 187 = **0,585**. El promedio simple dice 0,603. Pala por pala casi no se nota y en el total sí, que es el número que mira gerencia.

**Las medidas en DAX** (no ejecutadas aquí):

```
kt = SUM(Produccion[t]) / 1000
kt mineral = CALCULATE([kt], KEEPFILTERS(Material[Tipo] = "mineral"))
Ley = DIVIDE(SUMX(Produccion, Produccion[t] * Produccion[ley]) / 1000, [kt mineral])
% del total = DIVIDE([kt], CALCULATE([kt], REMOVEFILTERS(Pala)))
Puesto = RANKX(ALL(Pala[Codigo]), [kt])
```

**Reemplazar o cruzar.** La misma medida de mineral, ahora con el material en las filas:

| Material | Miles de t | Con CALCULATE solo | Con KEEPFILTERS |
|---|---|---|---|
| mineral | 1 187 | 1 187 | 1 187 |
| desmonte | 2 040 | **1 187** | vacío |

En la fila de desmonte, `CALCULATE` tiró el filtro «desmonte» y puso «mineral». No es un error de Power BI. Es lo que se le pidió.

**Transición de contexto.** Agrega a la tabla Pala una columna calculada con `SUM(Produccion[t]) / 1000`. Si la tabla solo tuviera agosto, las tres palas dirían 3 228: hay contexto de fila, pero ningún filtro. Escribe `[kt]` y dirían 808, 1 125 y 1 295, porque llamar a una medida convierte la fila en filtro.

**El mes incompleto.** Al 20 de agosto van 3 228 mil t:

- Contra los **mismos 20 días** de 2025, que fueron 3 104: **+4,0 %**.
- Contra **todo** agosto de 2025, que fue 4 936: −34,6 %.

`SAMEPERIODLASTYEAR` con el mes entero en el contexto hace lo segundo. Se corrige limitando las fechas al último día con datos:

```
kt año anterior =
VAR ultimo = CALCULATE(MAX(Produccion[Fecha]), REMOVEFILTERS())
VAR dias = FILTER(VALUES(Fecha[Fecha]), Fecha[Fecha] <= ultimo)
RETURN CALCULATE([kt], SAMEPERIODLASTYEAR(dias))
```

**El total que no suma.** Mejor día de cada pala: 53, 70 y 77. Suman 199. El total dice **186**. Los dos están bien: las palas no tuvieron su mejor día la misma fecha.

## En Python

```python
import duckdb, numpy as np, pandas as pd
rng = np.random.default_rng(12); PALAS = ["P1", "P2", "P3"]
# ---------- producción de tres palas en 2025 y 2026, por turno ----------
F = pd.date_range("2025-01-01", "2026-08-20")
V = pd.MultiIndex.from_product([F, ["día", "noche"], PALAS], names=["fecha", "turno", "pala"])
V = V.to_frame(index=False)
n = len(V); segun = lambda *v: V.pala.map(dict(zip(PALAS, v)))
V["material"] = np.where(rng.random(n) < segun(.7, .4, .15), "mineral", "desmonte")
V["t"] = np.maximum(rng.normal(segun(21000, 26000, 32000), 5000), 0).round()
V["ley"] = np.where(V.material == "mineral", segun(.72, .50, .33) + rng.normal(0, .05, n), np.nan).round(3)
V["falla"] = np.minimum(rng.gamma(1.1, segun(1.6, .9, .7)), 12).round(1)
V["mes"] = V.fecha.dt.strftime("%Y-%m")
# ---------- un motor mínimo: el contexto de filtro es un diccionario columna → valores permitidos ----------
def filas(c): return V[np.logical_and.reduce([V[k].isin(v) for k, v in c.items()])]
def CALCULATE(medida, c, quita=(), cruza=None, **pone):
    nuevo = {k: v for k, v in c.items() if k not in quita}                  # REMOVEFILTERS: quita el filtro
    nuevo.update(pone)                                                 # por defecto: REEMPLAZA el de su columna
    for k, v in (cruza or {}).items(): nuevo[k] = [x for x in nuevo.get(k, v) if x in v]          # KEEPFILTERS
    return medida(nuevo)
# ---------- medidas: funciones que solo reciben el contexto ----------
kt = lambda c: filas(c).t.sum()/1e3
mineral = lambda c: CALCULATE(kt, c, material=["mineral"])
mineral_k = lambda c: CALCULATE(kt, c, cruza={"material": ["mineral"]})
ley_simple = lambda c: filas(c).ley.mean()                                  # AVERAGE
ley = lambda c: (filas(c).t*filas(c).ley).sum()/1e3/mineral_k(c)            # SUMX entre toneladas de mineral
parte = lambda c: 100*kt(c)/CALCULATE(kt, c, quita=["pala"])
disp = lambda c: 100 - 100*filas(c).falla.sum()/(12*len(filas(c)))
def matriz(por, valores, base, **medidas):
    print(f"{por:9s}" + "".join(f"{k:>13s}" for k in medidas))
    for x in valores + ["Total"]:                                       # el total es otro contexto, no una suma
        c = base if x == "Total" else {**base, por: [x]}
        print(f"{x:9s}" + "".join(f"{m(c):13.{d}f}" if m(c) else " "*13 for m, d in medidas.values()))
AGO = {"mes": ["2026-08"]}; print("agosto de 2026")
matriz("pala", PALAS, AGO, kt=(kt, 0), mineral=(mineral, 0), ley_simple=(ley_simple, 3), ley=(ley, 3),
       parte=(parte, 1), disp=(disp, 1)); print()
matriz("material", ["mineral", "desmonte"], AGO, kt=(kt, 0), CALCULATE=(mineral, 0), KEEPFILTERS=(mineral_k, 0))
# ---------- tiempo: comparar los mismos días ----------
def al_dia(dia, menos=0):
    d = pd.Timestamp(dia) - pd.DateOffset(years=menos); return kt({"fecha": pd.date_range(d.replace(day=1), d)})
a, b, todo = al_dia("2026-08-20"), al_dia("2026-08-20", 1), kt({"mes": ["2025-08"]})
print(f"\nal 20 de agosto: {a:.0f} kt; mismos días de 2025: {b:.0f} ({a/b - 1:+.1%})")
print(f"todo agosto de 2025: {todo:.0f} ({a/todo - 1:+.1%})")
pico = lambda c: filas(c).groupby("fecha").t.sum().max()/1e3; p = [pico({**AGO, "pala": [x]}) for x in PALAS]
print("mejor día por pala:", *[f"{x:.0f}" for x in p], f"suman {sum(p):.0f}; el total dice {pico(AGO):.0f}")
# ---------- la misma cuenta por otro camino ----------
con = duckdb.connect(); con.register("v", V)
s = con.execute("""select sum(t)/1e3, sum(t*ley)/sum(t) filter (where material = 'mineral')
    from v where mes = '2026-08'""").fetchone()
print(f"en SQL: {s[0]:.0f} kt y ley {s[1]:.3f}; coincide: {np.allclose(s, (kt(AGO), ley(AGO)))}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Inteligencia de tiempo.** Exige una tabla de fechas completa, sin huecos y marcada como tal.
- **Vacío no es cero.** Una celda vacía se esconde del gráfico. Sumar cero a la medida hace aparecer combinaciones que no existen.
- **Variables.** Una `VAR` no cambia después aunque la metas en `CALCULATE`. Guarda el valor, no la fórmula.
- **Rendimiento.** Hay dos motores. El de almacenamiento lee columnas comprimidas, en paralelo y rápido. El de fórmulas hace lo complicado, en un solo hilo. DAX Studio muestra cuánto tardó cada uno.
- **Qué suele costar.** Filtrar tablas enteras en vez de columnas, iterar millones de filas con condiciones y columnas con muchísimos valores distintos.

## Comparación con alternativas

| Dónde calcular | Cuándo | Límite |
|---|---|---|
| **Medida** | razones, participaciones, tiempo | exige entender el contexto |
| Columna calculada | categorías y rangos para filtrar | ocupa memoria y no responde a segmentadores |
| Power Query o SQL | limpiar y unir | fijo hasta la próxima carga |
| Python | modelos y estadística | fuera de la interacción del tablero |

## En minería y cemento

- **Ley y recuperación** se ponderan por toneladas. **Finura** y **resistencia**, por toneladas de su lote.
- **Disponibilidad y OEE** (tema 12.39) son cocientes de horas: se suman horas y se divide al final.
- **Consumo térmico.** kcal totales entre toneladas de clínker del mes. El promedio de los días da otro número si hubo paradas.
- **Acumulado contra plan.** Compara hasta el mismo día, o el 5 de cada mes todo saldrá en rojo.

## En banca

El **saldo** es una foto: se suma por cliente y por agencia, nunca por meses. Se toma el del último día con datos. La **mora** es saldo vencido entre saldo total, no el promedio de la mora de las agencias. Y una **cosecha** se compara a la misma antigüedad, igual que el mes incompleto.

## Errores comunes

1. **Promediar razones.**
2. **Usar columnas calculadas** para algo que debe responder a un segmentador.
3. **Filtrar en CALCULATE** sin saber que reemplaza.
4. **Comparar un mes a medias** con un mes entero.
5. **Asumir que el total suma las filas.**
6. **Optimizar sin medir.**

## Práctica guiada

Crea las medidas de mora por cosecha, saldo y participación, y verifícalas contra SQL.

1. Saldo al cierre: toma el último día con datos del contexto. Comprueba que un trimestre muestre marzo y no la suma de tres meses.
2. Mora: saldo vencido entre saldo. Compárala con el promedio de las agencias y explica la diferencia.
3. Mora por cosecha y mes de antigüedad. ¿Qué celdas deben quedar vacías?
4. Participación por agencia que responda a un segmentador de producto.
5. Escribe en SQL las mismas cuatro cuentas y compara tres celdas y el total.

Quedó bien si puedes decir qué filtros llegan a cada celda antes de mirar el número.

## Preguntas de entrevista técnica

**1. ¿Columna calculada o medida?** Columna si necesito agrupar o filtrar por ella. Medida si el resultado depende de lo que el usuario elija. Ante la duda, medida.

**2. ¿Qué hace CALCULATE?** Evalúa una expresión en un contexto de filtro modificado. Reemplaza el filtro de las columnas que toca y, si hay contexto de fila, lo convierte en filtro.

**3. Tu total no coincide con la suma de las filas. ¿Está mal?** No necesariamente. El total se evalúa sin el filtro de fila. En razones, máximos y conteos distintos es lo esperado. Si el negocio quiere la suma, se itera con `SUMX` sobre las filas.

**4. Un informe tarda 12 segundos. ¿Qué haces?** Capturo la consulta con el Analizador de rendimiento, la abro en DAX Studio y miro qué motor consume el tiempo. Si es el de fórmulas, simplifico la medida. Si es el de almacenamiento, reviso el modelo y las columnas de muchos valores.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 11 cubre este tema muy bien: *Extreme DAX*, el *DAX Cookbook* de Deckler y *Supercharge Power BI* de Allington. Busca «filter context», «context transition», «KEEPFILTERS» y «storage engine».
- Tus temas 11.10 (modelo), 6.13 (SQL) y 12.39 (indicadores de planta) se usan junto con este.

## Comprueba que lo entendiste

1. ¿Por qué el promedio simple y la ley ponderada casi coinciden por pala y difieren en el total?
2. ¿Qué devolvería la fila «desmonte» si la medida usara `KEEPFILTERS`?
3. Es 5 de mes y el acumulado sale −80 % contra el año pasado. ¿Qué revisas primero?
