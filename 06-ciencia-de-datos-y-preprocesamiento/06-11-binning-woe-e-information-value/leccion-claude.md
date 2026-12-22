# Binning, WoE e Information Value

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

El WoE reemplaza cada tramo de una variable por el logaritmo de cuánto más se ven ahí los buenos que los malos. Esa escala es justo la que necesita la regresión logística, y el IV resume en un número cuánto separa la variable completa.

## Intuición

Un operador experimentado no dice «la temperatura es 1 452 °C». Dice «está en zona normal» o «está alta, cuidado». Trabaja por tramos, y a cada tramo le asigna una alarma.

El binning hace eso con la antigüedad laboral, el ingreso o el uso de la línea. El WoE pone número a la alarma. Si en el tramo «menos de 1 año» está el 20 % de los buenos y el 40 % de los malos, ahí los malos están sobrerrepresentados al doble. El logaritmo de 20/40 es −0,69: señal negativa. Un tramo con la misma proporción de ambos vale 0: no informa. Un tramo con el doble de buenos vale +0,69.

¿Por qué usar el logaritmo? Porque las evidencias se combinan multiplicando odds, y el logaritmo convierte ese producto en suma. Una scorecard es una suma de puntos por eso.

## Definición formal

Para el tramo i de una variable, con Bᵢ buenos y Mᵢ malos, y totales B y M:

- pᵢ = Bᵢ / B es la proporción de los buenos que cae en el tramo.
- qᵢ = Mᵢ / M es la proporción de los malos que cae en el tramo.

**Weight of Evidence:** WoEᵢ = ln(pᵢ / qᵢ)

**Information Value:** IV = Σᵢ (pᵢ − qᵢ) · WoEᵢ

Convención de signo: aquí un WoE positivo significa mejor que el promedio. Hay libros y programas que usan ln(malos/buenos). No está mal, pero mezclar convenciones invierte la scorecard.

## Desarrollo paso a paso

**Paso 1. De los odds al WoE.** Los odds de bueno en el tramo son Bᵢ / Mᵢ. Multiplica y divide por los totales:

Bᵢ / Mᵢ = (B / M) · (Bᵢ/B) / (Mᵢ/M) = (B / M) · (pᵢ / qᵢ)

Toma logaritmos:

ln(odds del tramo) = ln(odds de la población) + WoEᵢ

El WoE es lo que el tramo le suma a la creencia inicial. Es el teorema de Bayes en escala logarítmica.

**Paso 2. Por qué encaja con la logística.** La regresión logística supone que el logaritmo de los odds es lineal en las variables. Con la variable expresada en WoE, eso se cumple exactamente: el ajuste con una sola variable da intercepto ln(B/M) y pendiente 1. Con varias variables, las pendientes bajan de 1 porque comparten información.

**Paso 3. De dónde sale el IV.** La divergencia de Kullback-Leibler de p respecto de q es Σ pᵢ ln(pᵢ/qᵢ), y la inversa es Σ qᵢ ln(qᵢ/pᵢ). Súmalas:

Σ pᵢ ln(pᵢ/qᵢ) − Σ qᵢ ln(pᵢ/qᵢ) = Σ (pᵢ − qᵢ) ln(pᵢ/qᵢ) = IV

El IV es la suma de las dos divergencias. Nunca es negativo, y vale 0 solo si buenos y malos se reparten igual. El PSI es la misma fórmula aplicada a dos fechas en lugar de a buenos y malos.

**Paso 4. Hacer los tramos.**

1. Binning fino: 20 grupos de tamaño similar. Los faltantes van en su propio tramo.
2. Calcula tasa de malos y WoE de cada uno.
3. Une tramos vecinos con WoE parecido o con pocos casos. Como guía, al menos 5 % de la muestra y varias decenas de malos por tramo.
4. Busca una forma con sentido: creciente, decreciente o en U si hay una razón de negocio.
5. Comprueba que el orden se mantiene en la muestra fuera de tiempo.

Los algoritmos de binning óptimo resuelven los pasos 3 y 4 como un problema de optimización con restricciones. El criterio final sigue siendo tuyo.

**Paso 5. Celdas en cero.** Si un tramo no tiene malos, el WoE es infinito. Une el tramo con el vecino o suma 0,5 a cada conteo.

**Paso 6. Leer el IV.** Umbrales de uso común, no una ley:

| IV | Lectura habitual |
|---|---|
| menos de 0,02 | casi no informa |
| 0,02 a 0,10 | débil |
| 0,10 a 0,30 | medio |
| 0,30 a 0,50 | fuerte |
| más de 0,50 | revisar: puede ser fuga de datos |

## Ejemplo resuelto con números

Antigüedad laboral, 1 000 buenos y 100 malos:

| Tramo | Buenos | Malos | Tasa de malos | p | q | WoE | Aporte al IV |
|---|---|---|---|---|---|---|---|
| < 1 año | 200 | 40 | 16,7 % | 0,20 | 0,40 | −0,693 | 0,139 |
| 1 a 3 | 300 | 30 | 9,1 % | 0,30 | 0,30 | 0,000 | 0,000 |
| 3 a 7 | 300 | 20 | 6,2 % | 0,30 | 0,20 | 0,405 | 0,041 |
| > 7 | 200 | 10 | 4,8 % | 0,20 | 0,10 | 0,693 | 0,069 |

1. WoE del primer tramo: ln(0,20/0,40) = ln 0,5 = −0,693.
2. Su aporte: (0,20 − 0,40) · (−0,693) = 0,139.
3. IV = 0,139 + 0 + 0,041 + 0,069 = **0,249**: poder medio.
4. Comprobación con los odds del primer tramo: ln(200/40) = 1,609. Por el otro camino: ln(1000/100) + (−0,693) = 2,303 − 0,693 = 1,609 ✓.
5. La tasa de malos baja en cada tramo: el orden tiene sentido.
6. En la muestra fuera de tiempo, con malos de 34, 33, 21 y 12, el IV cae a 0,150. Sigue siendo útil y conserva el orden, pero ya sabes que parte del 0,249 era propio de la muestra.

## En Python

```python
import numpy as np
import pandas as pd

t = pd.DataFrame({"tramo": ["< 1 año", "1 a 3", "3 a 7", "> 7"],
                  "buenos": [200, 300, 300, 200], "malos": [40, 30, 20, 10]})

def tabla_woe(t, ajuste=0.0):
    b, m = t.buenos + ajuste, t.malos + ajuste      # ajuste 0.5 si hay celdas en cero
    pb, pm = b / b.sum(), m / m.sum()
    woe = np.log(pb / pm)
    return t.assign(tasa_malos=m / (b + m), pb=pb, pm=pm, woe=woe, iv=(pb - pm) * woe)

r = tabla_woe(t)
print(r.round(4).to_string(index=False))
print("IV:", round(r.iv.sum(), 4))

# El IV es la suma de las dos divergencias de Kullback-Leibler
kl = lambda p, q: (p * np.log(p / q)).sum()
print("KL(b||m) + KL(m||b):", round(kl(r.pb, r.pm) + kl(r.pm, r.pb), 4))

# Log-odds del tramo = log-odds de la población + WoE
odds = np.log(t.buenos / t.malos)
print("log-odds:", odds.round(4).tolist())
print("base+WoE:", (np.log(t.buenos.sum() / t.malos.sum()) + r.woe).round(4).tolist())

# IV en otra muestra: ¿se sostiene?
t2 = t.assign(malos=[34, 33, 21, 12])
print("IV fuera de tiempo:", round(tabla_woe(t2).iv.sum(), 4))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Cada tramo tiene suficientes malos.** El error estándar del WoE es aproximadamente √(1/Bᵢ + 1/Mᵢ). Con 10 malos es 0,32: un WoE de 0,2 no se distingue de cero.
- **El orden es estable.** Calcula WoE por trimestre. Si dos tramos intercambian su lugar, únelos.
- **Los faltantes informan.** Un tramo propio para «sin dato» muestra si la ausencia se asocia con riesgo. Si el motivo del faltante cambia, ese tramo deja de valer.
- **Los extremos no aportan ruido.** Una ventaja del binning es que un ingreso de S/ 1 000 000 cae en el último tramo y ya.
- **El IV no ve interacciones ni redundancia.** Dos variables con IV de 0,3 pueden contar lo mismo.

## Comparación con alternativas

| Forma de entrar al modelo | A favor | En contra |
|---|---|---|
| WoE por tramos | lineal en el logit, fácil de explicar, maneja faltantes y extremos | pierde detalle dentro del tramo, depende de los cortes |
| Variable continua | usa toda la información | supone linealidad |
| Dummies por tramo | flexible | un parámetro por tramo, menos estable |
| Splines o GAM | suaves y flexibles | más difíciles de llevar a puntos |
| Árboles o boosting | encuentran cortes e interacciones | explicación indirecta |

## En minería y cemento

La idea sirve cuando un modelo logístico debe explicarse en planta. Agrupa la vibración en cuatro tramos, calcula cuántas veces más frecuentes son las fallas en cada uno y tendrás una tabla de puntos que un operador puede usar en papel.

## En banca

- **Scorecards.** El WoE es la entrada estándar. El coeficiente multiplicado por el WoE da los puntos de cada tramo.
- **Selección de variables.** El IV sirve como primer filtro entre cientos de candidatas. Después miran la correlación, la estabilidad y el sentido.
- **Monitoreo.** Con los tramos fijos, el PSI por característica dice qué variable cambió.
- **Validación.** Pide la tabla de binning completa con conteos, el WoE en desarrollo y fuera de tiempo, y la razón de negocio de cada forma que no sea monótona.

## Errores comunes

1. **Definir los tramos con toda la muestra, incluida la fuera de tiempo.** El modelo ya vio el examen.
2. **Celebrar un IV de 0,9.** Casi siempre es una variable que contiene la respuesta, como «días de atraso al cierre».
3. **Crear muchos tramos para subir el IV.** El IV siempre crece al partir más; lo que sube es ruido.
4. **Forzar monotonía donde el negocio no la espera.** La edad puede tener forma de U.
5. **Mezclar convenciones de signo** entre el cálculo y el software.
6. **Poner los faltantes en el tramo del promedio** sin mirar su tasa de malos.

## Práctica guiada

Agrupa la antigüedad laboral en cuatro tramos y calcula WoE e IV a mano.

1. Simula 5 000 clientes con antigüedad de 0 a 20 años y una probabilidad de malo que baja con ella. Agrega 8 % de faltantes con más riesgo que el promedio.
2. Haz 20 tramos finos y grafica la tasa de malos.
3. Une hasta llegar a cuatro tramos más el de faltantes.
4. Calcula a mano p, q, WoE e IV de cada uno y compáralos con la función del código.
5. Ajusta una logística con el WoE como única variable. La pendiente debe salir 1 y el intercepto ln(B/M).

Quedó bien si el paso 5 se cumple hasta el cuarto decimal y si el orden de los tramos se repite en una segunda muestra.

## Preguntas de entrevista técnica

**1. ¿Por qué WoE y no la tasa de malos?** Porque la logística es lineal en el logaritmo de los odds, y el WoE está en esa escala. La tasa no.

**2. Un tramo tiene WoE de −1,2 con 6 malos. ¿Confías?** No. Su error estándar es cercano a 0,4 o más. Lo uno con el vecino o busco más datos.

**3. ¿Qué relación tienen IV y PSI?** Son la misma medida, la suma de las dos divergencias de Kullback-Leibler. El IV compara buenos con malos; el PSI, dos poblaciones.

**4. Una variable tiene IV bajo y el modelo mejora al incluirla. ¿Es posible?** Sí. El IV mira la variable sola. Puede aportar junto con otra o corregir su efecto.

## Dónde profundizar en tu cuaderno

- *Data_Science_for_Business*: por su título, para la ganancia de información, que es pariente cercana.
- *Applied Regression Analysis for Business*: por su título, para la parte del modelo.
- Conviene agregar a Siddiqi, *Intelligent Credit Scoring* (2.ª ed.): es la referencia clásica del tema.

## Comprueba que lo entendiste

1. Demuestra que el logaritmo de los odds de un tramo es el de la población más su WoE.
2. Une los dos últimos tramos del ejemplo. ¿Cuánto vale el nuevo WoE y cuánto IV se pierde?
3. Una variable tiene IV de 0,75. Nombra tres comprobaciones que harías antes de usarla.
