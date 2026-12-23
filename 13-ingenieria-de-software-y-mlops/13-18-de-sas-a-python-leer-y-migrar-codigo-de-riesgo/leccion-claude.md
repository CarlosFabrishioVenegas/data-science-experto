# De SAS a Python: leer y migrar código de riesgo

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. SAS no se ejecuta aquí: sus reglas de cálculo se reproducen en Python. Compruébalas en tu instalación antes de cerrar una migración.

## La idea en una frase

Migrar no es traducir líneas: es demostrar que el número sigue siendo el mismo, crédito por crédito, y explicar cada diferencia que quede.

## Intuición

Heredas un cuaderno de recetas en otro idioma. Traducir «taza» es fácil. Lo difícil es enterarte de que allá la taza mide 200 ml y aquí 240, y de que cuando la receta no dice nada sobre la sal, allá se sobreentiende que lleva.

SAS y Python tienen sobreentendidos distintos. En SAS, un puntaje vacío es **menor que cualquier número**. En Python no es menor que nada. Nadie escribió esa regla en el programa, así que nadie te la va a contar.

Y la torta puede pesar lo mismo aunque te hayas equivocado dos veces, si un error agregó harina y el otro la quitó.

## Definición formal

**Las piezas que vas a encontrar** en un programa de riesgo:

| SAS | Qué hace | En Python |
|---|---|---|
| Paso DATA con SET | recorre la tabla fila por fila | operaciones por columna |
| BY id con FIRST. y LAST. | sabe dónde empieza y termina cada crédito | groupby |
| RETAIN | recuerda un valor de la fila anterior | cumsum, shift o un bucle |
| MERGE con BY | une por llave ya ordenada | merge |
| PROC SQL | consulta | SQL o merge más groupby |
| PROC MEANS | resumen por grupo | groupby y agg |
| PROC LOGISTIC | logística | statsmodels |
| %macro y %let | plantillas de texto | funciones y parámetros |

**Lo que cambia el resultado sin avisar:**

| Tema | SAS | Python |
|---|---|---|
| Faltante en una comparación | menor que todo: «. < 500» es verdadero | NaN < 500 es falso |
| Redondear 2,5 | 3 | 2 (al par más cercano) |
| Percentiles | promedia dos valores en algunos casos | interpola |
| Fechas | días desde el 1 de enero de 1960 | desde 1970 si se lee mal |
| Suma con faltantes | a + b da faltante; sum(a, b) lo ignora | a + b da NaN; .sum() lo ignora |
| PROC LOGISTIC con y de 0 y 1 | modela y = 0 si no le dices EVENT | modela y = 1 |
| Variable de categorías (CLASS) | codifica para que sumen cero | compara con una referencia |
| Texto | se corta a la longitud definida | crece lo que haga falta |

## Desarrollo paso a paso

**Paso 1. Inventario.** Qué programas hay, qué producen, quién usa el resultado y cada cuánto. Muchos ya no los usa nadie: esos no se migran, se apagan.

**Paso 2. Leer antes de escribir.** Este programa calcula la mora máxima y la racha de meses malos:

```sas
proc sort data=meses; by id fecha; run;
data mora;
  set meses; by id;
  retain racha peor maxima;
  if first.id then do; racha = 0; peor = 0; maxima = 0; end;
  if atraso > 30 then racha = racha + 1; else racha = 0;
  peor = max(peor, racha);
  maxima = max(maxima, atraso);
  if last.id then output;
run;
data provision;
  merge mora credito; by id;
  if puntaje < 500 then tasa = 0.08; else tasa = 0.02;
  prov = round(saldo * tasa, 0.01);
run;
```

Se lee así: ordena; al entrar a un crédito pone los contadores en cero; mes a mes actualiza; al salir, guarda una fila. Después une el puntaje y provisiona 8 % o 2 %.

**Paso 3. Guardar entradas y salidas** del original para una fecha fija. Sin una foto congelada no hay comparación posible.

**Paso 4. Reescribir** por bloques, con pruebas pequeñas para cada uno (tema 13.2).

**Paso 5. Conciliar por registro.** Unir las dos salidas por llave y contar iguales, diferentes y los que están en una sola.

**Paso 6. Clasificar diferencias por causa.** Busca qué tienen en común los créditos que no coinciden.

**Paso 7. Correr en paralelo** dos o tres cierres. El de fin de año trae casos que marzo no tiene.

**Paso 8. Cerrar** con un criterio escrito antes: 100 % dentro de un céntimo, o cada excepción explicada y aceptada por el dueño.

## Ejemplo resuelto con números

**Los sobreentendidos,** uno por uno:

| Prueba | SAS | Python |
|---|---|---|
| Redondear 0,5; 1,5; 2,5 | 1, 2, 3 | 0, 2, 2 |
| Percentil 25 de 1, 2, 3, 4, 10, 12 | 2,0 | 2,25 |
| La fecha 24106 | 31 dic 2025 | 1 ene 2036 si se lee desde 1970 |
| Faltante < 500 | verdadero | falso |

**Una migración de 5 000 créditos.** Se reescribió el programa y se comparó el total:

| | Provisión |
|---|---|
| Original | S/ 1 509 040 |
| Copia | S/ 1 499 144 |
| Diferencia | **−0,66 %** |

Con una tolerancia de 1 % sobre el total, se aprueba y todos felices. Ahora crédito por crédito:

- Mora máxima: iguales 100 %. Racha: iguales 100 %. La parte difícil quedó bien.
- Provisión a ±1 céntimo: iguales **75,7 %**. Uno de cada cuatro está mal.

¿Qué tienen en común los que fallan?

| Causa | Créditos | Diferencia |
|---|---|---|
| Sin puntaje | 283 | S/ −193 424 |
| Dos garantías | 864 | S/ +213 650 |
| Las dos cosas | 66 | S/ −30 121 |

- **Sin puntaje.** En SAS el faltante es menor que 500 y paga 8 %. En la copia pagó 2 %.
- **Dos garantías.** Al unir la tabla de garantías, el crédito salió dos veces y se provisionó doble.

Dos errores grandes y opuestos dejaron un total casi perfecto. El mes que lleguen más clientes sin puntaje, la diferencia aparecerá sola y nadie sabrá por qué.

Queda una pregunta que no es técnica: ¿el programa original **quería** castigar a quien no tiene puntaje, o le salió así? Quizá llevaba doce años siendo un error. Se migra igual, se avisa y se decide aparte.

**La logística.** El mismo modelo da tres juegos de coeficientes:

| Cómo se corre | Mora | Consumo | Pyme | Primer cliente |
|---|---|---|---|---|
| Python con referencia | +0,0304 | +0,067 | +0,415 | 0,2242 |
| SAS con EVENT='1' | +0,0304 | −0,094 | +0,255 | **0,2242** |
| SAS sin EVENT | −0,0304 | +0,094 | −0,255 | 0,7758 |

Las dos primeras filas predicen exactamente lo mismo: solo cambia contra qué se compara cada categoría. La tercera modela lo contrario. **Compara predicciones, no coeficientes.**

## En Python

```python
import numpy as np, pandas as pd, statsmodels.api as sm
rng = np.random.default_rng(14); n = 5000
# ---------- lo que cambia sin avisar entre SAS y Python ----------
sas_round = lambda x: np.floor(np.abs(x) + .5)*np.sign(x)                 # en SAS, el medio se aleja de cero
v = [1, 2, 3, 4, 10, 12]; dia = lambda base: (pd.Timestamp(base) + pd.Timedelta(days=24106)).date()
print("redondear 0,5 1,5 2,5   SAS", sas_round(np.array([.5, 1.5, 2.5])), " Python", np.round([.5, 1.5, 2.5]))
q5 = np.quantile(v, .25, method="averaged_inverted_cdf")                  # la definición 5, la que SAS usa
print("percentil 25            SAS", q5, " numpy", np.quantile(v, .25))
print("la fecha 24106          SAS", dia("1960-01-01"), " si se lee como fecha de Unix", dia("1970-01-01"))
print("faltante < 500          SAS True  pandas", bool(pd.Series([np.nan]).lt(500)[0]))

# ---------- 5 000 créditos: 12 meses de atraso, puntaje con faltantes y garantías ----------
r = rng.gamma(.6, 1, n); m = np.repeat(np.arange(n), 12); atraso = rng.random(12*n) < .12*r[m]
meses = pd.DataFrame({"id": m, "fecha": np.tile(np.arange(12), n), "atraso": atraso*rng.integers(1, 95, 12*n)})
cred = pd.DataFrame({"id": np.arange(n), "saldo": np.exp(rng.normal(9, .8, n)).round(2),
                     "puntaje": np.where(rng.random(n) < .07, np.nan, 620 - 45*r + rng.normal(0, 45, n)),
                     "producto": rng.choice(["consumo", "pyme", "vehículo"], n, p=[.5, .3, .2])})
gar = pd.Series(rng.choice(n, 2400, replace=False)); gar = pd.DataFrame({"id": pd.concat([gar, gar[:930]])})

# ---------- el programa original, tal como lo calcula SAS: DATA con BY, RETAIN y LAST. ----------
def original():
    fila = []
    for i, g in meses.sort_values(["id", "fecha"]).groupby("id"):         # by id;
        racha = peor = maxima = 0                                         # if first.id then do; ... end;
        for a in g.atraso:                                                # retain racha peor maxima;
            racha = racha + 1 if a > 30 else 0; peor = max(peor, racha); maxima = max(maxima, a)
        fila.append((i, maxima, peor))                                    # if last.id then output;
    x = pd.DataFrame(fila, columns=["id", "mora", "racha"]).merge(cred, on="id")
    x["alto"] = (x.puntaje < 500) | x.puntaje.isna()                      # faltante < 500 es verdadero
    x["prov"] = sas_round(x.saldo*np.where(x.alto, .08, .02)*100)/100; return x
# ---------- la copia rápida, con dos errores ----------
def copia():
    grave = meses.atraso > 30; tramo = (~grave).cumsum()                  # rachas sin recorrer fila por fila
    x = pd.DataFrame({"mora": meses.groupby("id").atraso.max(),
                      "racha": grave.groupby([meses.id, tramo]).sum().groupby("id").max()}).reset_index()
    x = x.merge(cred, on="id").merge(gar, on="id", how="left")           # error 1: duplica si hay dos garantías
    x["prov"] = (x.saldo*np.where(x.puntaje < 500, .08, .02)).round(2); return x     # error 2: ignora faltantes
O, K = original(), copia(); a, b = O.prov.sum(), K.prov.sum()
print(f"\ntotal: SAS S/ {a:,.0f}, copia S/ {b:,.0f}, diferencia {b/a - 1:+.2%}")
G = K.groupby("id").agg(filas=("id", "size"), prov2=("prov", "sum"), mora2=("mora", "max"),
                        racha2=("racha", "max"))
J = O.merge(G, on="id"); J["dif"] = J.prov2 - J.prov; falta, doble = J.puntaje.isna(), J.filas > 1
print(f"iguales por crédito: mora {np.mean(J.mora == J.mora2):.0%}, racha {np.mean(J.racha == J.racha2):.0%}, "
      f"provisión a ±1 céntimo {np.mean(J.dif.abs() <= .011):.1%}")
CAUSA = {"sin puntaje": falta & ~doble, "dos garantías": doble & ~falta, "las dos cosas": falta & doble}
for q, s in CAUSA.items():
    print(f"  {q:14s}{s.sum():5d} créditos, diferencia S/ {J.dif[s].sum():+10,.0f}")

# ---------- PROC LOGISTIC: mismo modelo, otros coeficientes ----------
D = pd.get_dummies(O.producto, dtype=float); refer = D[["consumo", "pyme"]]               # referencia: vehículo
efecto = refer.sub(D["vehículo"], axis=0)                        # así codifica CLASS si no se le dice otra cosa
y = (rng.random(n) < 1/(1 + np.exp(3.2 - .03*O.mora - .5*D["pyme"]))).astype(int)
for q, Z, yy in [("Python con referencia", refer, y), ("SAS con EVENT='1'", efecto, y),
                 ("SAS sin EVENT", efecto, 1 - y)]:
    X = sm.add_constant(pd.concat([O[["mora"]], Z], axis=1)); f = sm.Logit(yy, X).fit(disp=0); b = f.params
    print(f"{q:22s} mora {b['mora']:+.4f}  consumo {b['consumo']:+.3f}  pyme {b['pyme']:+.3f}  "
          f"primer cliente {f.predict(X)[0]:.4f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La foto congelada se mueve.** Si el original lee tablas vivas, mañana dará otra cosa. Copia las entradas.
- **Orden de empate.** Si hay dos pagos el mismo día, SAS y Python pueden ordenarlos distinto. Agrega una segunda llave.
- **Precisión.** Ambos usan números de doble precisión. Diferencias en la cifra 14 son normales; en el céntimo, no.
- **Formatos que esconden.** Un campo mostrado como «12 %» puede guardar 0,1234. Compara el valor guardado.
- **Macros que generan código.** Pide el registro de ejecución: ahí está el programa ya expandido.

## Comparación con alternativas

| Camino | A favor | En contra |
|---|---|---|
| **Reescribir y conciliar** | código limpio y entendido | toma tiempo |
| Traductor automático o IA | borrador rápido | reproduce la sintaxis, no los sobreentendidos |
| Llamar a SAS desde Python | cero cambios de cálculo | sigues pagando y dependiendo |
| Dejarlo como está | sin riesgo hoy | cada año lo entiende menos gente |

Un asistente de IA ayuda mucho a leer y a escribir el primer borrador. La conciliación la haces tú.

## En minería y cemento

Pasa igual al cambiar de sistema de despacho o de laboratorio. El nuevo redondea la ley a dos decimales antes de promediar y el anterior, después. La producción del mes cuadra; los turnos, no. Se concilia camión por camión.

## En banca

- **Dónde está.** Provisiones, reportes regulatorios y scorecards antiguos son los sitios típicos. Son también los que no pueden fallar.
- **Gobierno.** Cambiar de lenguaje puede contar como modificación del modelo y pasar por aprobación (tema 13.9). Pregunta antes, no después.
- **Validación.** Una migración es una réplica (tema 13.17): documento, tolerancia fijada antes y diferencias explicadas.
- **Empleo.** De los 33 anuncios revisados para esta especialización, 12 mencionan SAS o R. Saber leerlo ya suma, aunque programes en Python.

## Errores comunes

1. **Comparar solo el total de la cartera,** donde dos errores opuestos se cancelan.
2. **Traducir la condición y no el faltante.**
3. **Unir tablas sin contar filas** antes y después.
4. **Comparar coeficientes** con codificaciones distintas y creer que el modelo cambió.
5. **Corregir errores del original en silencio** durante la migración.
6. **Fijar la tolerancia** después de ver la diferencia.

## Práctica guiada

Migra un cálculo de mora máxima y una PD logística, y explica cada diferencia entre el original y la copia.

1. Corre el código. Corrige los dos errores de la copia hasta llegar a 100 %.
2. Agrega un tercer error: redondea con la función de Python. ¿Cuántos créditos cambian y cuánto suma?
3. Deja solo el error de los faltantes y cambia su proporción de 7 % a 1 %. ¿Tu control sobre el total lo detecta?
4. Escribe una función que reciba dos tablas y una llave, y devuelva iguales, distintos, faltantes en cada lado y suma de diferencias.
5. Toma un programa real de 50 líneas, propio o de un manual, y escribe en una frase qué hace cada paso.

Quedó bien si tu tabla de conciliación termina en «explicado» en todas sus filas.

## Preguntas de entrevista técnica

**1. ¿Qué hacen RETAIN y FIRST. en un paso DATA?** RETAIN conserva el valor de una variable al pasar a la fila siguiente. FIRST. avisa que empieza un grupo nuevo. Juntos permiten contadores por cliente.

**2. ¿Cómo trata SAS los faltantes en una comparación?** Como el menor valor posible. «puntaje < 500» incluye a quienes no tienen puntaje. En pandas hay que escribirlo de forma explícita.

**3. Los coeficientes no coinciden entre SAS y Python. ¿Qué revisas?** Qué valor de y se modela, la codificación de las categorías y la referencia. Después comparo predicciones.

**4. ¿Cómo cierras una migración?** Con entradas congeladas, comparación por registro, diferencias clasificadas por causa, corrida en paralelo y un criterio fijado antes.

## Dónde profundizar en tu cuaderno

- *Practical MLOps: Operationalizing Machine Learning Models* y *282 - Introducing MLOps (2020) - Mark Treveil et al.*: por sus títulos, para el paso a producción y el control de cambios.
- Tus temas 13.17 (réplica), 13.2 (pruebas) y 6.13 (SQL) son la base.
- Conviene agregar a Baesens, Roesch y Scheule, *Credit Risk Analytics*, que trae sus ejemplos en SAS, y la página *Comparison with SAS* de la documentación oficial de pandas.

## Comprueba que lo entendiste

1. Un programa dice «if ingreso < 1000 then segmento = 'bajo'». ¿Dónde queda en SAS un cliente sin ingreso? ¿Y en una traducción directa a pandas?
2. El total difiere en 0,02 %. ¿Por qué no basta para cerrar?
3. En tu copia, el coeficiente de la mora sale negativo y en SAS positivo. ¿Cuál es la primera causa que revisas?
