# Scorecard de crédito: de la logística al puntaje

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Una scorecard es una regresión logística escrita como una suma de puntos. La escala se elige con dos decisiones: qué puntaje corresponde a unos odds conocidos y cuántos puntos duplican esos odds.

## Intuición

Un termómetro puede marcar en Celsius o en Fahrenheit. La temperatura es la misma; cambian el cero y el tamaño del grado. Con el riesgo pasa igual: la logística da un logaritmo de odds, que nadie quiere leer, y la escala lo convierte en un número como 640.

Decir «600 puntos equivalen a 30 buenos por cada malo, y cada 20 puntos más duplican esa relación» basta para que cualquiera en el banco sepa qué significa 620: 60 buenos por cada malo.

La forma de suma tiene otra ventaja. Cuando alguien pregunta por qué rechazaste a un cliente, miras qué característica le quitó más puntos. Un modelo que responde eso en una línea es más fácil de operar, auditar y corregir.

## Definición formal

Modelo sobre variables en WoE, con WoE = ln(% de buenos / % de malos):

ln(odds de bueno) = a + Σⱼ bⱼ · WoEⱼ, con odds = P(bueno)/P(malo) = (1 − PD)/PD

Puntaje: S = offset + factor · ln(odds)

- **PDO** (points to double the odds): puntos que duplican los odds.
- **Puntaje base S₀** y **odds base O₀**: el ancla de la escala.

## Desarrollo paso a paso

**Paso 1. Ajustar el modelo.** Logística sobre las variables en WoE. Con esta convención, todos los coeficientes deben ser positivos. Uno negativo significa que, dadas las demás, la variable empuja al revés que por sí sola: casi siempre es multicolinealidad.

**Paso 2. Obtener el factor.** Dos condiciones: S₀ = offset + factor · ln O₀ y S₀ + PDO = offset + factor · ln(2·O₀). Resta:

PDO = factor · ln 2  ⇒  factor = PDO / ln 2

**Paso 3. Obtener el offset.** offset = S₀ − factor · ln O₀

**Paso 4. Repartir en puntos.** Sustituye el modelo en S y divide las constantes entre las n variables:

S = Σⱼ [ factor · (bⱼ · WoEⱼ + a/n) + offset/n ]

Lo que está entre corchetes son los puntos de un tramo. Se redondean a enteros.

**Paso 5. Volver del puntaje a la PD.** ln(odds) = (S − offset)/factor, y PD = 1 / (1 + e^ln(odds)).

**Paso 6. Elegir el corte.** Con margen M por bueno y pérdida P por malo, conviene aprobar mientras PD < M/(M + P). Con capacidad o apetito de riesgo limitados, el corte sale de la tabla de aprobación, mora y resultado.

**Paso 7. Dar razones.** Para cada característica, resta los puntos obtenidos del máximo posible. Las dos o tres diferencias más grandes son los motivos del rechazo.

**Paso 8. Documentar y vigilar.** Tabla de puntos, muestra, fechas, corte, y un plan con PSI por característica, Gini y calibración por banda.

## Ejemplo resuelto con números

**La escala.** S₀ = 600 con odds 30:1 y PDO = 20.

1. factor = 20 / 0,6931 = 28,854.
2. offset = 600 − 28,854 · ln 30 = 600 − 28,854 · 3,4012 = 501,86.

**El modelo.** a = 2,3026 (odds de la población 10:1). Coeficientes: antigüedad 0,90; atraso en 12 meses 1,05; uso de línea 0,75. Son tres variables, así que cada tramo recibe a/3 y offset/3.

Puntos de «3 a 7 años» (WoE 0,4055): 28,854 · (0,90 · 0,4055 + 0,7675) + 167,29 = 28,854 · 1,1325 + 167,29 = 199,97 → **200**.

| Característica | Tramo | Puntos |
|---|---|---|
| Antigüedad | < 1 año | 171 |
|  | 1 a 3 | 189 |
|  | 3 a 7 | 200 |
|  | > 7 | 207 |
| Atraso en 12 meses | 0 días | 205 |
|  | 1 a 30 | 171 |
|  | > 30 | 145 |
| Uso de línea | < 30 % | 199 |
|  | 30 a 70 % | 191 |
|  | > 70 % | 174 |

**Dos clientes:**

- 3 a 7 años, sin atraso, uso medio: 200 + 205 + 191 = **596** puntos. PD = 3,7 %.
- Menos de 1 año, atraso de 1 a 30, uso alto: 171 + 171 + 174 = **516** puntos. PD = 37,8 %. Pierde 36 puntos por antigüedad, 34 por atraso y 25 por uso: los dos primeros son sus motivos de rechazo.

**El corte.** 10 000 solicitudes, S/ 900 de margen por bueno y S/ 4 800 de pérdida por malo:

| Corte | Aprueba | Malos entre aprobados | Resultado |
|---|---|---|---|
| sin corte (540) | 100 % | 8,3 % | S/ 4 257 600 |
| 560 | 85 % | 5,9 % | **S/ 4 788 600** |
| 580 | 63 % | 3,8 % | S/ 4 313 400 |
| 600 | 37 % | 2,2 % | S/ 2 862 600 |

El corte de 560 es el mejor. Coincide con la regla: el tramo de 540 a 559 tiene 22 % de malos, más que el límite de 900/5 700 = 15,8 %, y resta valor. El de 560 a 579 tiene 12 % y todavía suma. Pedir la mora más baja (corte 600) cuesta casi dos millones.

## En Python

```python
import numpy as np

# Escala: 600 puntos equivalen a odds 30:1 y 20 puntos duplican los odds
PDO, base, odds_base = 20, 600, 30
factor = PDO / np.log(2)
offset = base - factor * np.log(odds_base)
print(f"factor = {factor:.4f}, offset = {offset:.4f}")

# Modelo: ln(odds de bueno) = a + suma de b_j * WoE_j
a = 2.3026
modelo = {                          # b_j y WoE de cada tramo
    "antiguedad": (0.90, {"< 1 año": -0.6931, "1 a 3": 0.0, "3 a 7": 0.4055, "> 7": 0.6931}),
    "atraso_12m": (1.05, {"0 días": 0.52, "1 a 30": -0.61, "> 30": -1.48}),
    "uso_linea":  (0.75, {"< 30 %": 0.44, "30 a 70 %": 0.05, "> 70 %": -0.72})}
k = len(modelo)

puntos = {v: {t: round(factor * (b * w + a / k) + offset / k) for t, w in tr.items()}
          for v, (b, tr) in modelo.items()}
for v, d in puntos.items():
    print(v, d)

def evaluar(cliente):
    pts = sum(puntos[v][t] for v, t in cliente.items())
    lo = a + sum(modelo[v][0] * modelo[v][1][t] for v, t in cliente.items())
    return pts, offset + factor * lo, 1 / (1 + np.exp(lo))

for c in ({"antiguedad": "3 a 7", "atraso_12m": "0 días", "uso_linea": "30 a 70 %"},
          {"antiguedad": "< 1 año", "atraso_12m": "1 a 30", "uso_linea": "> 70 %"}):
    p, exacto, pd = evaluar(c)
    print(f"{list(c.values())}: {p} puntos (exacto {exacto:.1f}), PD {pd:.4f}")

# Cortes: aprobación, mora y resultado con una cartera por tramos de puntaje
sc = np.array([540, 560, 580, 600, 620, 640])       # límite inferior del tramo
n = np.array([1500, 2200, 2600, 2000, 1100, 600])
m = np.array([330, 264, 156, 60, 17, 5])            # malos de cada tramo
for corte in (560, 580, 600):
    s = sc >= corte
    N, M = n[s].sum(), m[s].sum()
    print(f"corte {corte}: aprueba {N/n.sum():.0%}, malos {M/N:.2%}, resultado {(N-M)*900 - M*4800:,.0f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Linealidad en WoE.** Si agregar dummies de un tramo mejora de forma clara, el binning perdió información.
- **Sin interacciones importantes.** Si la relación cambia entre asalariados e independientes, usa dos scorecards o una variable combinada.
- **Coeficientes estables.** Reajusta por periodos. Un coeficiente que se duplica entre trimestres no está listo.
- **La muestra se parece a la población.** Si se construyó solo con aprobados o se balanceó, el intercepto está corrido: corrige la PD antes de escalar.
- **El redondeo no cambia el orden.** Compara el Gini con puntos enteros y con decimales; la diferencia debe ser mínima.

## Comparación con alternativas

| Modelo | Discriminación | Explicación | Gobierno |
|---|---|---|---|
| Scorecard con WoE | buena | directa, en puntos | sencillo |
| Logística con splines o GAM | igual o mejor | curvas | medio |
| Boosting con restricciones | suele ganar algunos puntos de Gini | SHAP, indirecta | exigente |
| Reglas expertas | menor | total | sencillo, pero no aprende |

La comparación honesta se hace fuera de tiempo, con las mismas variables disponibles, y traduce los puntos de Gini a soles. A veces el boosting gana 4 puntos en desarrollo y 1 fuera de tiempo.

## En minería y cemento

La misma construcción sirve para una «cartilla de riesgo» de equipos: puntos por vibración, temperatura y horas desde el último mantenimiento, con un corte que activa la inspección. El operador la suma sin computadora.

## En banca

- **Admisión** usa datos de la solicitud y de buró. **Comportamiento** usa pagos, uso y antigüedad del cliente. **Cobranza** usa contacto, promesas y tramo de atraso. Son scorecards distintas porque deciden cosas distintas.
- **Excepciones.** Registra cuántas aprobaciones se dan por debajo del corte y su mora. Si superan un pequeño porcentaje, el corte real no es el que está escrito.
- **Transparencia.** El cliente puede pedir explicación de la decisión; guarda la versión de la scorecard y los puntos de cada solicitud [verificar los plazos y el contenido que exige la norma vigente].
- **Validación** revisará signos, correlaciones, estabilidad por característica, calibración por banda y el sustento económico del corte.

## Errores comunes

1. **Aceptar un coeficiente con signo contrario al WoE.** La tabla mostrará que tener más atrasos suma puntos.
2. **Confundir puntos con probabilidad.** 600 no es «el doble de bueno» que 300. Lo que se duplica son los odds, cada 20 puntos.
3. **Copiar el corte de otro producto.** El corte depende del margen y de la pérdida de ese producto.
4. **Cambiar la escala sin avisar.** Si 600 pasa a significar otros odds, las políticas escritas con 600 dejan de valer.
5. **Medir solo el Gini.** Una scorecard que ordena bien pero está mal calibrada cobra mal y provisiona mal.
6. **Meter una variable que nadie puede explicar** porque sube medio punto de Gini.

## Práctica guiada

Construye una scorecard de cinco variables y presenta tres cortes con su efecto.

1. Simula 20 000 solicitudes con cinco variables y una tasa de malos cercana a 8 %.
2. Haz el binning y calcula WoE solo con el 70 % de entrenamiento.
3. Ajusta la logística, revisa signos y correlaciones, y deja las variables que se sostienen.
4. Escala con 600 puntos a 30:1 y PDO de 20. Verifica con un cliente que la suma de puntos lleva a la misma PD.
5. Arma la tabla de cortes con aprobación, mora y resultado, y recomienda uno en tres líneas.

Quedó bien si al sumar 20 puntos los odds observados se duplican de forma aproximada en la muestra de prueba.

## Preguntas de entrevista técnica

**1. Deriva el factor.** Se pide que S suba PDO cuando los odds se duplican: factor · ln(2) = PDO, y de ahí factor = PDO/ln 2.

**2. Tienes un coeficiente negativo con WoE. ¿Qué haces?** Miro la correlación con las demás. Si es redundancia, dejo la variable más estable o más barata. No publico una tabla que contradice el sentido del riesgo.

**3. ¿Por qué no usar directamente la PD?** La PD sirve para precio y provisiones. El puntaje sirve para operar: es estable, entero y permite sumar por característica. Ambos salen del mismo modelo.

**4. El boosting gana 3 puntos de Gini. ¿Lo pones en producción?** Traduzco los 3 puntos a mora evitada con la misma aprobación, resto el costo de explicarlo, monitorearlo y validarlo, y compruebo que la ventaja se mantiene fuera de tiempo.

## Dónde profundizar en tu cuaderno

- *Hands-On Machine Learning with Scikit-Learn, Keras and TensorFlow - Aurélien Géron*: por su título, para la parte de código.
- *11 - Generalized Additive Models - Simon Wood (2017)*: por su título, para la alternativa suave.
- Conviene agregar a Siddiqi, *Intelligent Credit Scoring* (2.ª ed.), y a Thomas, Crook y Edelman, *Credit Scoring and Its Applications*.

## Comprueba que lo entendiste

1. Calcula factor y offset si 500 puntos equivalen a odds 15:1 y PDO es 40. ¿Qué PD tiene un cliente con 580?
2. Calcula los puntos de un tramo con WoE −0,30 en una variable con coeficiente 0,80, en la scorecard del ejemplo.
3. El margen baja a S/ 600 y la pérdida sube a S/ 5 400. ¿Qué corte recomiendas con la misma cartera y por qué?
