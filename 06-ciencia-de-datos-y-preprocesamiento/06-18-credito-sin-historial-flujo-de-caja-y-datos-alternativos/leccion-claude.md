# Crédito sin historial: flujo de caja y datos alternativos

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Lo legal lleva la marca [verificar].

## La idea en una frase

No tener historial de crédito no es tener mal historial. Los movimientos de una cuenta cuentan cómo maneja su dinero alguien a quien el buró no conoce, siempre que sepas quién te dio permiso para verlos y quién no.

## Intuición

Llega un cocinero nuevo al pueblo. Nadie puede recomendarlo. Tienes dos caminos: rechazarlo por falta de referencias, o pedirle que cocine.

Los movimientos de cuenta son verlo cocinar. ¿Entra dinero todas las semanas o a saltos? ¿Se queda en cero a mitad de mes? ¿Paga sus servicios a tiempo?

Hay una trampa sutil. Solo te dejan entrar a la cocina los que se sienten seguros. Los que prefieren no mostrarla cocinan peor en promedio. Si mides el método solo con los que abrieron la puerta, creerás que funciona para todo el pueblo.

## Definición formal

- **Cliente sin historial** (*no-hit*): el buró no lo tiene. **De historial delgado** (*thin file*): lo tiene con muy pocos datos.
- **Dato alternativo:** el que no viene del buró ni de la solicitud. Movimientos de cuenta, ventas con tarjeta, recibos de servicios, telefonía, conducta en la app.
- **Cobertura:** parte de las solicitudes que tiene el dato.
- **Aporte marginal:** cuánto mejora el modelo **sobre lo que ya tenías**, en toda la población.

Cinco variables que salen de los movimientos:

| Variable | Cómo se calcula | Qué dice |
|---|---|---|
| Ingreso | abonos al mes, sin transferencias propias | tamaño |
| Variación | desviación / promedio de los meses | estabilidad |
| Días en rojo | días con saldo negativo / días | orden |
| Saldo bajo | percentil 10 del saldo / ingreso | colchón |
| Margen | lo que quedó al final / ingreso | si le alcanza |

## Desarrollo paso a paso

**Paso 1. Permiso.** Qué dato, para qué, por cuánto tiempo y cómo se retira. En el Perú rige la Ley de Protección de Datos Personales, N.° 29733, con su reglamento [verificar versión vigente]. Sin esto, no hay paso 2.

**Paso 2. Clasificar movimientos.** Venta, sueldo, préstamo recibido, transferencia propia, servicio, juego, retiro. Es la parte más trabajosa y la que más cambia el resultado.

**Paso 3. Limpiar el ingreso.** Fuera préstamos, devoluciones y dinero que va y vuelve entre cuentas del mismo dueño.

**Paso 4. Reconstruir el saldo diario** y calcular las variables, todas con fecha anterior a la solicitud.

**Paso 5. Medir el aporte por grupos:** con buró y con dato, sin buró y con dato, sin dato. Y siempre la fila «todos».

**Paso 6. Revisar sesgos.** ¿El dato es un disfraz de la edad, el barrio o el idioma? (tema 7.22).

**Paso 7. Plan de caída.** ¿Qué decides el día que el proveedor no responde? El modelo sin ese dato debe existir y estar probado.

**Paso 8. Costo.** Precio por consulta contra lo que se gana por solicitud.

## Ejemplo resuelto con números

**Una cuenta a mano.** Empieza con S/ 300:

| Día | Movimiento | Monto | Saldo |
|---|---|---|---|
| 2 | ventas | +850 | 1 150 |
| 3 | mercadería | −600 | 550 |
| 7 | ventas | +420 | 970 |
| 8 | mercadería | −700 | 270 |
| 12 | luz y alquiler | −350 | **−80** |
| 15 | transferencia desde su otra cuenta | +1 000 | 920 |
| 16 | la devuelve | −1 000 | −80 |
| 20 | ventas | +900 | 820 |
| 28 | mercadería | −500 | 320 |

- Suma de abonos: 3 170. Ingreso real: 850 + 420 + 900 = **2 170**. La transferencia propia lo inflaba 46 %.
- Días en rojo: del 12 al 19, salvo el 15. Sin la transferencia propia serían 8 días.
- Margen: 320 − 300 = 20 soles en el mes. Vende y no le queda.

**6 000 microempresarios,** un poco más de un millón de movimientos en seis meses. 45 % no tiene historial y 31 % no comparte sus datos. Gini en la mitad que el modelo no vio:

| Cliente | Personas | Solo buró | Con flujo de caja |
|---|---|---|---|
| Con buró, comparte datos | 1 144 | 0,420 | **0,540** |
| Sin buró, comparte datos | 915 | 0,000 | **0,504** |
| No comparte | 941 | 0,184 | 0,184 |
| **Todos** | 3 000 | 0,258 | **0,436** |

Tres lecturas:

- **Donde no había nada, ahora hay un modelo.** Para quien no tiene buró, el Gini pasa de cero a 0,50.
- **Donde ya había buró, también suma** 12 puntos. Miran cosas distintas: una, si pagó; la otra, si le alcanza.
- **El titular honesto es la última fila.** Si anuncias 0,54, estás hablando de 38 % de los clientes.

Con la misma mora de 6 %, el banco pasa de aprobar 24 % a aprobar **57 %** de las solicitudes. Es un salto grande porque la simulación tiene muchos clientes sin historial. En una cartera con buró completo sería bastante menor.

**Quién comparte.** Los que dan permiso tienen mora de 9,8 %. Los que no, 16,8 %. No compartir ya dice algo, y usarlo en contra del cliente puede ser injusto o ilegal. Decide la política con el área legal antes de que el modelo la decida por ti.

**El que se infla.** El cliente 77 parece ganar S/ 3 251 al mes. Sin sus idas y vueltas, S/ 2 040.

## En Python

```python
import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score
rng = np.random.default_rng(17); n, MESES = 6000, 6; inv = lambda x: 1/(1 + np.exp(-x)); D = 30*MESES
gini = lambda y, s: 2*roc_auc_score(y, s) - 1
# ---------- 6 000 microempresarios: nivel de ventas, orden en la caja y hábito de pago ----------
nivel, orden, habito = rng.normal(size=(3, n)); habito = .5*orden + .87*habito
con_buro = rng.random(n) < .55                                            # los demás no tienen historial
buro = np.where(con_buro, 600 + 40*(.8*habito + .6*rng.normal(size=n)), 600)
acepta = rng.random(n) < inv(.9 + .8*orden)                               # comparte sus datos quien está mejor
infla = rng.random(n) < .08                                           # mueve su propio dinero para verse grande
cae = rng.random(n) < inv(-2.5 - .75*orden - .55*habito - .35*nivel + .5*infla)

# ---------- movimientos: una fila por abono o cargo ----------
k = 14*MESES; c = np.repeat(np.arange(n), k); N = n*k; dia = rng.integers(0, D, N)
floja = rng.random(N) < inv(-2 - .9*orden[c])                             # semanas malas
venta = np.exp(5.1 + .45*nivel[c] + rng.normal(0, .55, N))*np.where(floja, .25, 1)
gasto = -venta*np.exp(rng.normal(-.05 - .09*orden[c], .25, N))
luego = np.minimum(dia + rng.integers(0, 9, N), D - 1); q = np.repeat(np.where(infla)[0], 8)
d = rng.integers(0, D - 2, len(q)); m = np.exp(rng.normal(6.6, .3, len(q)))
PARTES = [(c, dia, venta, "venta"), (c, luego, gasto, "gasto"), (q, d, m, "propia"), (q, d + 1, -m, "propia")]
mov = pd.concat([pd.DataFrame({"id": i, "dia": f, "monto": x, "tipo": t}) for i, f, x, t in PARTES])
print(f"{len(mov):,} movimientos de {n:,} clientes en {MESES} meses")

# ---------- de movimientos a variables ----------
def variables(M):
    suma = lambda X, col: X.pivot_table(index="id", columns=col, values="monto", aggfunc="sum", fill_value=0)
    ab = M[M.monto > 0]; mes = suma(ab.assign(mes=ab.dia//30), "mes"); prom = mes.mean(axis=1)
    saldo = 300 + suma(M, "dia").reindex(columns=range(D), fill_value=0).cumsum(axis=1)
    return pd.DataFrame({"ingreso": prom, "variacion": mes.std(axis=1)/prom, "margen": saldo[D - 1]/prom,
                         "dias_en_rojo": (saldo < 0).mean(axis=1),
                         "saldo_bajo": saldo.quantile(.10, axis=1)/prom})
sucia, limpia = variables(mov), variables(mov[mov.tipo != "propia"]); i = np.where(infla & acepta)[0][0]
print(f"cliente {i}: ingreso al mes S/ {sucia.ingreso[i]:,.0f}; sin sus propias transferencias, "
      f"S/ {limpia.ingreso[i]:,.0f}")

# ---------- ¿cuánto agrega sobre el buró, y para quién? ----------
X = limpia.assign(ingreso=np.log(limpia.ingreso), buro=buro, sin_buro=(~con_buro)*1.0)
E = np.arange(n) % 2 == 0; todos = np.ones(n, bool)                       # E: mitad para entrenar
def modelo(cols, quien):
    j = E & quien; r = make_pipeline(StandardScaler(), LogisticRegression()).fit(X[cols][j], cae[j])
    return r.predict_proba(X[cols])[:, 1]
B = modelo(["buro", "sin_buro"], todos); A = np.where(acepta, modelo(list(X), acepta), B)
print("\ncliente                       en prueba  solo buró  con flujo de caja")
for q, g in [("con buró, comparte datos", con_buro & acepta), ("sin buró, comparte datos", ~con_buro & acepta),
             ("no comparte", ~acepta), ("TODOS", todos)]:
    g = g & ~E; print(f"{q:28s}{g.sum():10d}{gini(cae[g], B[g]):11.3f}{gini(cae[g], A[g]):15.3f}")
for q, s in [("solo buró", B[~E]), ("con flujo de caja", A[~E])]:
    o = np.argsort(s + 1e-9*rng.random(len(s))); mora = np.cumsum(cae[~E][o])/np.arange(1, len(o) + 1)
    print(f"{q:18s}: con mora de 6 % se aprueba {(np.where(mora[200:] <= .06)[0].max() + 201)/len(o):.0%}")
print(f"mora de quienes comparten {cae[acepta].mean():.1%}; de quienes no comparten {cae[~acepta].mean():.1%}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Una sola cuenta no es toda la vida.** Si cobra en efectivo o usa tres billeteras, ves un pedazo. Pregunta y compara con ventas declaradas.
- **Seis meses pueden caer en la temporada mala.** Una librería en octubre no es la misma que en marzo.
- **El dato cambia de formato.** Si el banco de origen renombra sus glosas, tu clasificador se rompe en silencio. Vigila la proporción de movimientos sin clasificar.
- **Ganancia que se evapora.** Una fuente que hoy suma 12 puntos puede sumar 3 cuando todos los competidores la usen y la gente aprenda a presentarla.
- **Datos que explican demasiado.** Modelo de celular, hora de la solicitud o batería predicen, y son difíciles de defender ante el cliente y ante el regulador.

## Comparación con alternativas

| Fuente | Cobertura | Aporta | Cuidado |
|---|---|---|---|
| Buró | alta donde hay crédito formal | conducta pasada | deja fuera a los nuevos |
| **Movimientos de cuenta** | media, con permiso | ingreso y orden | clasificar bien |
| Ventas con tarjeta | comercios | estacionalidad | no ve el efectivo |
| Servicios y telefonía | alta | regularidad | débil para montos |
| Huella digital | muy alta | fraude, sobre todo | privacidad y sesgo |
| Visita del analista | microcrédito | lo que ningún dato ve | costo y criterio |

## En minería y cemento

Un proveedor nuevo sin historial con la mina tiene el mismo problema. Se le puede pedir lo que ya genera su operación: facturas electrónicas, planilla, cumplimiento con otros clientes. Y la misma cautela: los que entregan todo sin que se lo pidan suelen ser los que están en orden.

## En banca

- **Norma en movimiento.** El [proyecto de la SBS de 2026](https://microfinanzas.pe/las-entidades-financieras-tendran-que-provisionar-mas-por-tarjetas-de-credito-bajo-el-nuevo-reglamento-de-la-sbs/) sobre clasificación y provisiones propone que la información transaccional pueda usarse para evaluar la capacidad de pago de micro y pequeñas empresas, con aprobación del directorio y un tope de 10 % de esa cartera [verificar si se aprobó].
- **Capacidad de pago.** El mismo dato sirve para el puntaje y para la cuota máxima (tema 12.32). Son dos usos y dos validaciones.
- **Validación.** Pide cobertura, aporte en toda la población, desempeño de quienes no comparten y prueba de caída del proveedor.
- **Anuncios de empleo.** Los de préstamos digitales piden justo esto: datos de cuenta, clientes con poco historial y pruebas antes de escalar.

## Errores comunes

1. **Medir la mejora solo en quienes tienen el dato** y prometerla para todos.
2. **Contar como ingreso** préstamos, devoluciones y transferencias propias.
3. **Tratar «sin historial» como «malo»,** o rellenarlo con el promedio sin una marca.
4. **Comprar el dato antes de definir** qué decisión cambia.
5. **Usar movimientos posteriores** a la solicitud.
6. **No tener modelo de respaldo.**

## Práctica guiada

Construye con movimientos simulados las variables de flujo de caja de 6 000 microempresarios y mide cuánto suben el Gini y la aprobación.

1. Corre el código. Usa las variables sin limpiar las transferencias propias. ¿Cuánto baja el Gini?
2. Quita las variables una por una. ¿Cuál aporta más?
3. Reduce la historia a dos meses. ¿Cuánto se pierde?
4. Calcula hasta cuánto pagarías por consulta si cada buen cliente adicional deja S/ 300.
5. Escribe el texto de permiso que verías justo como cliente: qué se lee, para qué, cuánto tiempo y cómo se cancela.

Quedó bien si tu resumen empieza con la fila «todos».

## Preguntas de entrevista técnica

**1. ¿Cómo evalúas una fuente de datos nueva?** Cobertura, permiso, aporte sobre lo que ya tengo en toda la población, estabilidad, sesgo, costo y qué pasa si falla.

**2. ¿Qué variables sacas de una cuenta?** Ingreso limpio, variación, días en rojo, colchón y margen. Primero clasifico los movimientos.

**3. El proveedor dice que su puntaje sube el Gini 12 puntos. ¿Le crees?** Pregunto en qué población, contra qué modelo base y con qué cobertura. Pido una prueba con mis solicitudes pasadas.

**4. ¿Penalizarías a quien no comparte sus datos?** No de forma automática. Caen más, pero la razón no es no compartir. Lo evalúo con el modelo sin ese dato y reviso la norma.

## Dónde profundizar en tu cuaderno

- *Python for Data Analysis* y *Mastering Machine Learning with Python in Six Steps*: por sus títulos, para agrupar movimientos y armar variables.
- Tus temas 6.11 (WoE), 7.3 (logística), 7.22 (equidad) y 13.16 (privacidad) completan este.
- Conviene agregar el estudio de FinRegLab *The Use of Cash-Flow Data in Underwriting Credit* (2019) y a Siddiqi, *Intelligent Credit Scoring*.

## Comprueba que lo entendiste

1. En la cuenta del ejemplo, ¿cuántos días en rojo ve quien no limpia la transferencia propia?
2. Una fuente cubre 40 % de las solicitudes y sube el Gini de 0,40 a 0,55 en ellas. ¿Por qué no puedes decir que tu Gini será 0,55?
3. ¿Qué harías si el proveedor de datos cae un viernes de campaña?
