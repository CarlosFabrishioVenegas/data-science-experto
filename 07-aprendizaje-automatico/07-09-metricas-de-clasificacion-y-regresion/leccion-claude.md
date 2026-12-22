# Métricas de clasificación y regresión

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Una métrica es una opinión sobre qué error duele más. Elegirla después de ver los resultados es la forma más fácil de engañarse; elegirla desde el costo de la decisión es la correcta.

## Intuición

Dos vigilantes. Uno da la alarma ante cualquier ruido: no se le escapa ningún ladrón y nadie duerme. El otro avisa solo si está seguro: cuando suena, es cierto, pero se le escapan varios. ¿Cuál es mejor? Depende de lo que cuesta un robo y de lo que cuesta una noche sin dormir.

La sensibilidad premia al primero. La precisión, al segundo. El AUC no toma partido: pregunta si, puestos un ladrón y un gato, el vigilante sospecha más del ladrón. Y ninguna de las tres dice si cuando el vigilante dice «70 % seguro» acierta 70 de cada 100 veces.

## Definición formal

Con verdaderos y falsos positivos y negativos (VP, FP, VN, FN):

- **Precisión** = VP/(VP + FP): de los que marqué, cuántos eran.
- **Sensibilidad (recall)** = VP/(VP + FN): de los que eran, cuántos marqué.
- **Especificidad** = VN/(VN + FP).
- **F1** = 2·P·R/(P + R).
- **ROC:** sensibilidad contra 1 − especificidad, para todos los umbrales. **AUC:** área bajo esa curva. **Gini** = 2·AUC − 1.
- **KS:** máxima distancia entre las acumuladas de positivos y negativos.
- **Log-loss** = −promedio[ y·ln p + (1 − y)·ln(1 − p) ]. **Brier** = promedio (y − p)².

Regresión, con error e = y − ŷ:

- **MAE** = promedio |e|. **RMSE** = √promedio e². **MAPE** = promedio |e/y|.
- **Pinball al cuantil q** = q·e si e ≥ 0; (q − 1)·e si e < 0.

## Desarrollo paso a paso

**Paso 1. El AUC es una probabilidad.** Toma un positivo y un negativo al azar. El AUC es la probabilidad de que el positivo tenga mayor puntaje, contando los empates como medio. Se puede calcular contando pares, y es igual al estadístico de Mann-Whitney dividido entre el número de pares.

**Paso 2. ROC o precisión-recall.** La ROC no cambia con la prevalencia. Eso es bueno para comparar poblaciones y malo para saber qué verás: con 0,1 % de fraude, un AUC de 0,95 puede dar 4 % de precisión. Con clases muy raras, mira precisión-recall o la captura en los primeros casos.

**Paso 3. Qué optimiza cada una.** El RMSE se minimiza prediciendo la media. El MAE, la mediana. El pinball, el cuantil q. Si evalúas con MAE un modelo entrenado para la media, lo castigas por hacer lo que le pediste.

**Paso 4. Reglas propias.** Log-loss y Brier son mínimas en promedio solo si dices la probabilidad verdadera. Por eso sirven para comparar probabilidades. El AUC y la F1 no tienen esa propiedad.

**Paso 5. Pasar a dinero.** Costo total = FP·C_fp + FN·C_fn. Es la única métrica que se puede discutir con quien decide.

**Paso 6. Poner intervalo.** Toda métrica es una estimación. Para comparar dos modelos usa la misma muestra y un bootstrap pareado: remuestrea casos y calcula la diferencia cada vez.

## Ejemplo resuelto con números

Diez casos ordenados por probabilidad:

| p | 0,90 | 0,80 | 0,70 | 0,60 | 0,55 | 0,50 | 0,40 | 0,30 | 0,20 | 0,10 |
|---|---|---|---|---|---|---|---|---|---|---|
| y | 1 | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |

**AUC contando pares.** 4 positivos por 6 negativos = 24 pares. El 0,90 gana a los 6; el 0,80, a 6; el 0,60, a 5 (pierde con 0,70); el 0,40, a 3. Total: 20. AUC = 20/24 = **0,833**. Gini = 0,667.

**KS.** Al llegar a 0,60 llevas 3 de 4 positivos y 1 de 6 negativos: 0,75 − 0,167 = **0,583**.

**Dos umbrales:**

| Umbral | Precisión | Sensibilidad | F1 |
|---|---|---|---|
| 0,50 | 3/6 = 0,50 | 3/4 = 0,75 | 0,60 |
| 0,65 | 2/3 = 0,67 | 2/4 = 0,50 | 0,57 |

**¿Es real la mejora?** Dos modelos con 347 eventos tienen AUC de 0,700 y 0,720. La diferencia es de 0,020, con intervalo de −0,010 a 0,049. No alcanza para decir que el segundo es mejor.

**Regresión.** Real: 100, 120, 80, 5. Predicho: 110, 90, 85, 10.

- MAE = (10 + 30 + 5 + 5)/4 = 12,5. RMSE = 16,2. MAPE = 35,3 %.
- El último caso erró por 5 unidades y aporta 100 % al MAPE. El segundo erró por 30 y aporta 25 %. El MAPE se fija en lo pequeño; el RMSE, en lo grande.
- Pinball al 90 % = 7,25; al 50 % = 6,25. Quedarse corto por 30 pesa mucho más cuando buscas el cuantil alto.

## En Python

```python
import numpy as np

# Diez casos: probabilidad predicha y resultado
p = np.array([.90, .80, .70, .60, .55, .50, .40, .30, .20, .10])
y = np.array([1, 1, 0, 1, 0, 0, 1, 0, 0, 0])
M, B = y.sum(), (1 - y).sum()

pares = [(a > b) + 0.5 * (a == b) for a in p[y == 1] for b in p[y == 0]]   # AUC = pares bien ordenados
tpr, fpr = np.cumsum(y) / M, np.cumsum(1 - y) / B
print(f"AUC {np.mean(pares):.4f} ({sum(pares):.0f} de {len(pares)} pares) | "
      f"Gini {2*np.mean(pares)-1:.4f} | KS {max(tpr - fpr):.4f}")
for c in (0.5, 0.65):
    d = p >= c; vp, fp = (d & (y == 1)).sum(), (d & (y == 0)).sum()
    pr, se = vp / d.sum(), vp / M
    print(f"umbral {c}: precisión {pr:.3f}, sensibilidad {se:.3f}, F1 {2*pr*se/(pr+se):.3f}")
print(f"log-loss {-np.mean(y*np.log(p)+(1-y)*np.log(1-p)):.4f} | Brier {np.mean((y-p)**2):.4f}")

# ¿La diferencia entre dos modelos es real? Bootstrap pareado
rng = np.random.default_rng(4)
n = 3000
s = rng.normal(size=n); Y = rng.random(n) < 1 / (1 + np.exp(2.6 - 1.2 * s))
A, C = s + rng.normal(0, 0.9, n), s + rng.normal(0, 0.8, n)       # dos puntajes parecidos
def auc(y, s):
    r = np.empty(len(s)); r[np.argsort(s)] = np.arange(1, len(s) + 1)
    m = y.sum(); return (r[y].sum() - m * (m + 1) / 2) / (m * (len(y) - m))
d = []
for _ in range(2000):
    i = rng.integers(0, n, n); d.append(auc(Y[i], C[i]) - auc(Y[i], A[i]))
print(f"AUC A {auc(Y, A):.4f}, C {auc(Y, C):.4f}, diferencia IC 95% "
      f"({np.quantile(d,.025):.4f}, {np.quantile(d,.975):.4f}) con {Y.sum()} eventos")

# Regresión: el mismo error visto por tres métricas
real, pred = np.array([100, 120, 80, 5]), np.array([110, 90, 85, 10])
e = pred - real
print(f"MAE {np.abs(e).mean():.2f} | RMSE {np.sqrt((e**2).mean()):.2f} | "
      f"MAPE {np.mean(np.abs(e)/real):.1%}")
pin = lambda q: np.where(real >= pred, q * (real - pred), (1 - q) * (pred - real)).mean()
print(f"pinball al 90 %: {pin(.9):.2f}, al 50 %: {pin(.5):.2f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La muestra de prueba se parece al uso.** Una métrica en datos balanceados o de otro periodo no se traslada.
- **Los casos son independientes.** Con clientes repetidos, remuestrea clientes y no filas.
- **Valores cercanos a cero.** El MAPE explota. Usa WAPE (suma de errores entre suma de reales) o MASE.
- **Empates.** Un modelo con pocos puntajes distintos tiene AUC que depende de cómo cuentas los empates.
- **Curvas que se cruzan.** Dos modelos con igual AUC pueden ser muy distintos en la zona donde decides. Mira esa zona.

## Comparación con alternativas

| Quieres saber | Usa |
|---|---|
| si ordena bien | AUC, Gini, KS |
| si ordena bien donde decides | captura en el 10 % superior, AUC parcial |
| si la probabilidad es correcta | log-loss, Brier, curva de calibración |
| cuánto cuesta equivocarse | costo esperado, curva de ganancia |
| error típico en unidades | MAE |
| error que castiga desastres | RMSE |
| faltar y sobrar no cuestan igual | pinball |
| comparar series de distinta escala | MASE |

## En minería y cemento

- **Pronóstico de consumo de repuestos.** Quedarse corto para la planta. Usa pinball al 90 % y no MAE.
- **Resistencia a 28 días.** RMSE en MPa, contra la repetibilidad del ensayo: si el laboratorio tiene 1 MPa de error, un modelo con 1,2 ya está cerca del límite.
- **Alarmas de falla.** Precisión y horas de anticipación. Un AUC alto con aviso de 10 minutos no sirve.

## En banca

- **Riesgo** habla en Gini y KS. **Fraude**, en captura con capacidad fija. **Provisiones**, en calibración. **Marketing**, en ganancia sobre el azar.
- **Traducir.** 3 puntos de Gini se vuelven «con la misma aprobación, 0,4 puntos menos de mora, S/ X al año». Haz esa cuenta con la tabla de cortes.
- **Gini entre aprobados.** Es más bajo que en toda la población: la política ya quitó a los peores. No compares uno con otro.
- **Validación** pedirá intervalos, métricas por segmento y que la métrica elegida corresponda al uso.

## Errores comunes

1. **Usar la exactitud con 2 % de eventos o el MAPE con valores cercanos a cero.**
2. **Elegir la métrica que favorece a tu modelo** después de probar varias.
3. **Comparar AUC de muestras distintas.**
4. **Celebrar 0,01 de mejora sin intervalo.**
5. **Optimizar F1 sin pensar.** Supone que precisión y sensibilidad valen lo mismo.
6. **Mirar solo el promedio.** Un modelo puede mejorar en total y empeorar en el segmento que más importa.

## Práctica guiada

Calcula a mano ROC, AUC y KS con diez casos.

1. Inventa diez pares de probabilidad y resultado con 3 positivos.
2. Dibuja la ROC punto por punto y calcula el área por trapecios.
3. Cuenta los pares y comprueba que da lo mismo.
4. Ponle costos a los errores y encuentra el umbral de menor costo.
5. Cambia un solo resultado y mira cuánto se mueve el AUC. ¿Qué te dice sobre muestras chicas?

Quedó bien si las dos formas de calcular el AUC coinciden y si puedes explicarle a alguien qué significa sin decir «área».

## Preguntas de entrevista técnica

**1. ¿Qué significa un AUC de 0,80?** Que si tomo un malo y un bueno al azar, en 80 de cada 100 parejas el modelo le da peor puntaje al malo.

**2. ¿Cuándo prefieres precisión-recall?** Cuando los positivos son raros y me importa qué tan útil es la lista de alertas.

**3. ¿RMSE o MAE?** RMSE si un error grande es mucho peor que varios chicos. MAE si quiero algo robusto y fácil de contar. El que elija debe coincidir con lo que optimiza el modelo.

**4. ¿Cómo comparas dos modelos con seriedad?** Misma muestra fuera de tiempo, diferencia pareada con intervalo, por segmento, y traducida a dinero.

## Dónde profundizar en tu cuaderno

- *Hands-On Machine Learning with Scikit-Learn, Keras and TensorFlow - Aurélien Géron*: por su título, para calcularlas con código.
- *Building Machine Learning Powered Applications*: por su título, para conectar métricas y producto.

## Comprueba que lo entendiste

1. En el ejemplo, cambia el caso de 0,40 a negativo. ¿Cuánto vale ahora el AUC?
2. Un modelo de demanda tiene MAE de 12 y RMSE de 40. ¿Qué te dice esa distancia?
3. Fraude: 1 000 000 de transacciones, 0,1 % de fraude, capacidad de 500 revisiones diarias. ¿Qué métrica pones en el tablero y por qué no el AUC?
