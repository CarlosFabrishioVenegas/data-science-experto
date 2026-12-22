# Validación temporal y backtesting

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Un pronóstico se prueba como se usará: parado en una fecha, con lo que se sabía ese día, mirando adelante. Y muchas veces, no una.

## Intuición

Un amigo dice que su método habría ganado todas las apuestas del mundial pasado. Le preguntas: «¿Con los datos de antes de cada partido o con los de todo el torneo?». Se queda callado.

Eso es validar al azar una serie. El modelo aprende de octubre y de diciembre, y le preguntas por noviembre. Claro que acierta: tiene a los vecinos de ambos lados.

La prueba justa es más incómoda. Te sientas el 31 de enero, borras el futuro, pronosticas doce meses y guardas el papel. Avanzas al 28 de febrero y repites. Al final tienes muchos papeles y los comparas con lo que pasó.

## Definición formal

**Origen:** la fecha desde la que se pronostica. **Horizonte h:** cuántos pasos adelante. **Origen móvil:** repetir para muchos orígenes.

**Ventana creciente** (usa toda la historia) o **deslizante** (solo los últimos años, si lo viejo ya no aplica).

**Hueco:** periodos entre el último dato usable y el origen, por demora de los datos o por ventanas de resultado.

**Medidas:**

- MAE y RMSE: en unidades de la serie;
- **MASE** = MAE/MAE del ingenuo dentro del entrenamiento. Menor que 1 es mejor que repetir lo del año pasado;
- **Pinball:** para cuantiles.

**Prueba de Diebold-Mariano.** Con d_t la diferencia de errores entre dos modelos en cada origen: DM = D/√(var D), con D el promedio de d_t. Los errores a h pasos se traslapan, así que la varianza incluye h − 1 autocovarianzas. Con pocos orígenes se ajusta (Harvey, Leybourne y Newbold).

**Datos en su versión de entonces (vintage):** el PBI de marzo que conocías en mayo no es el que figura hoy.

## Desarrollo paso a paso

**Paso 1. Describir la producción.** ¿Cada cuánto se pronostica, a qué horizonte, con qué demora llegan los datos, cada cuánto se reentrena?

**Paso 2. Imitarla exactamente.** Mismos rezagos, mismo hueco, mismo reentrenamiento.

**Paso 3. Poner un ingenuo.** El último valor, o el mismo mes del año pasado.

**Paso 4. Elegir orígenes** que cubran épocas distintas: al menos 12 y ojalá una crisis.

**Paso 5. Guardar todos los errores** en una tabla: modelo, origen, horizonte.

**Paso 6. Mirar por horizonte,** por época y por segmento. El promedio general esconde lo importante.

**Paso 7. Probar si la diferencia es real** con Diebold-Mariano.

**Paso 8. Decidir** y congelar el protocolo para el seguimiento posterior.

## Ejemplo resuelto con números

**MASE a mano.** El ingenuo se equivocó 0,40, 0,20 y 0,30 en el entrenamiento: MAE = 0,30. Tu modelo, 0,24 en la prueba. MASE = 0,24/0,30 = **0,80**: 20 % mejor que no hacer nada.

**Una cartera con 12 años de mora mensual.** 24 orígenes, uno por mes, hasta 12 meses adelante:

| Modelo | 1 mes | 3 meses | 6 meses | 12 meses | MASE |
|---|---|---|---|---|---|
| Ingenuo estacional | 0,30 | 0,31 | **0,31** | 0,36 | 1,15 |
| Ridge con rezagos | 0,17 | 0,26 | **0,31** | **0,30** | **1,03** |
| Boosting con rezagos | **0,14** | **0,21** | 0,41 | 0,52 | 1,28 |

¿Cuál es el mejor? **Depende del horizonte.** El boosting gana a uno y tres meses y es el peor a doce. Quien solo mire la última columna usará ridge para todo; quien solo pruebe a un mes usará boosting para la provisión anual y se equivocará el doble.

Y el MASE de 1,03 es un baño de humildad: en promedio, el mejor modelo apenas empata con el error histórico del ingenuo.

**¿Son diferencias de verdad?**

| Comparación | DM | p | p sin ajuste |
|---|---|---|---|
| Ingenuo contra boosting, 1 mes | +3,3 | 0,003 | 0,003 |
| Ingenuo contra ridge, 3 meses | +0,9 | 0,40 | 0,19 |
| Boosting contra ridge, 6 meses | +1,2 | **0,26** | **0,07** |
| Boosting contra ridge, 12 meses | +2,7 | 0,013 | 0,000 |

Sin ajustar, la tercera fila parecía casi significativa. Los errores a seis meses de enero y de febrero comparten cinco meses de futuro: no son dos pruebas, son casi la misma.

**La trampa.** El mismo bosque, a seis meses: validado al azar, error de **0,26**. En orden, **0,44**. El azar promete 40 % menos error del que habrá.

**Un solo corte engaña.** El error de ridge según el año en que se prueba: 0,33, 0,20, **0,64**, 0,30, 0,36, 0,29. El año 9 tuvo un golpe. Si tu única prueba cae en el año 8 prometes 0,20; si cae en el 9, descartas un buen modelo.

## En Python

```python
import numpy as np
from scipy.stats import t as tstud
from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import RidgeCV
from sklearn.model_selection import KFold, cross_val_score
rng = np.random.default_rng(4)

# Mora a 30 días de una cartera, 12 años por mes: tendencia, estacionalidad, ciclo y un golpe en el año 9
n, H = 144, 12; t = np.arange(n); c = np.zeros(n); w = rng.normal(0, .10, n)
for k in range(1, n): c[k] = 0.93*c[k - 1] + w[k]
y = 4.0 + 0.006*t + 0.45*np.sin(2*np.pi*(t - 1)/12) + 0.2*np.cos(4*np.pi*t/12) + c + rng.normal(0, .08, n)
y[96:108] += 1.1*np.exp(-np.arange(12)/5)

def fila(h, s, k):                               # lo que se sabe en el mes s para pronosticar el mes s + k
    a = 2*np.pi*(s + k)/12
    return np.r_[h[s - np.array([0, 1, 2, 11])], h[s - 11:s + 1].mean(), h[s + k - 12], np.sin(a), np.cos(a)]
def tabla(h, k):                                 # todas las filas cuya respuesta ya se conocía al final de h
    s = np.arange(12, len(h) - k); return np.array([fila(h, i, k) for i in s]), h[s + k]
def directo(mod):                                # un modelo por horizonte; predice el cambio contra hoy
    def f(h, k):
        X, z = tabla(h, k); x = fila(h, len(h) - 1, k)[None]
        return h[-1] + mod().fit(X, z - X[:, 0]).predict(x)[0]
    return f
ridge = lambda: RidgeCV(np.logspace(-3, 3, 13))
gbm = lambda: HistGradientBoostingRegressor(max_iter=80, max_depth=3, min_samples_leaf=8)
MOD = {"ingenuo estacional": lambda h, k: h[len(h) - 1 + k - 12], "ridge con rezagos": directo(ridge),
       "boosting con rezagos": directo(gbm)}

# 1. Backtesting con 24 orígenes, uno por mes, y ventana creciente
ORI = np.arange(n - H - 24, n - H); HOR = np.arange(1, H + 1)
E = {q: np.array([[y[o + k] - f(y[:o + 1], k) for k in HOR] for o in ORI]) for q, f in MOD.items()}
esc = np.abs(y[12:ORI[0]] - y[:ORI[0] - 12]).mean()              # error del ingenuo dentro del entrenamiento
for q, e in E.items():
    a = np.abs(e).mean(0)
    print(f"{q:21s} MAE a 1, 3, 6 y 12 meses:", a[[0, 2, 5, 11]].round(2), f"· MASE {a.mean()/esc:.2f}")

# 2. Diebold-Mariano con ajuste por errores que se traslapan y por pocos orígenes (Harvey, Leybourne y Newbold)
def dm(a, b, h):
    d = np.abs(E[a][:, h - 1]) - np.abs(E[b][:, h - 1]); m = len(d); u = d - d.mean()
    v = u @ u/m + 2*sum((1 - k/h)*(u[k:] @ u[:-k])/m for k in range(1, h))
    p = lambda z: 2*tstud.sf(abs(z), m - 1)
    z = d.mean()/np.sqrt(v/m)*np.sqrt((m + 1 - 2*h + h*(h - 1)/m)/m)
    return z, p(z), p(d.mean()/np.sqrt(d.var(ddof=1)/m))
N = list(MOD)
for a, b, h in [(N[0], N[2], 1), (N[0], N[1], 3), (N[2], N[1], 6), (N[2], N[1], 12)]:
    z, p, p0 = dm(a, b, h)
    print(f"{a} contra {b}, {h} meses: DM {z:+.1f}, p = {p:.3f} (sin ajuste {p0:.3f})")

# 3. La trampa: el mismo bosque a 6 meses, validado al azar y en orden
bosque = lambda: RandomForestRegressor(300, random_state=0); X, z = tabla(y, 6)
cv = KFold(5, shuffle=True, random_state=0)
az = -cross_val_score(bosque(), X, z, cv=cv, scoring="neg_mean_absolute_error").mean()
def adelante(o):
    A, b = tabla(y[:o + 1], 6); return abs(bosque().fit(A, b).predict(fila(y, o, 6)[None])[0] - y[o + 6])
print(f"bosque a 6 meses: MAE al azar {az:.2f}, en orden {np.mean([adelante(o) for o in ORI]):.2f}")

# 4. Un solo corte engaña: MAE de ridge a 6 meses según el año en que se prueba
o2 = np.arange(66, n - 6); f = directo(ridge); e = np.array([abs(y[o + 6] - f(y[:o + 1], 6)) for o in o2])
anio = (o2 + 6)//12 + 1
print("MAE por año de prueba:", {int(a): round(float(e[anio == a].mean()), 2) for a in range(7, 13)})
```

## Supuestos, casos límite y cómo diagnosticarlos

- **El futuro se parece a las épocas probadas.** Si no hubo crisis en tus orígenes, dilo.
- **Reentrenas como dices.** Si en producción se reentrena cada año, no lo hagas cada mes en la prueba.
- **Hiperparámetros elegidos con toda la serie.** Es fuga. Elígelos dentro de cada origen o en un tramo anterior a todos.
- **Resultados que maduran.** Un default a 12 meses se conoce 12 meses después. El entrenamiento debe terminar un año antes del origen.
- **Muy pocos orígenes a horizonte largo.** Con 24 orígenes y h = 12 hay apenas dos periodos independientes. Los p-valores valen poco: mira gráficos y sentido económico.

## Comparación con alternativas

| Esquema | A favor | En contra |
|---|---|---|
| Un corte | rápido | depende de la fecha |
| **Origen móvil, ventana creciente** | imita la producción | más cómputo |
| Ventana deslizante | olvida lo viejo | menos datos |
| Validación cruzada por bloques con hueco | usa más datos | mezcla pasado y futuro |
| Al azar | ninguna, en series | optimista |

## En minería y cemento

- **Sensores virtuales:** origen móvil por semanas y campañas; el ingenuo es repetir el último ensayo (tema 12.2).
- **Demanda de cemento:** el ingenuo estacional es duro de vencer. Prueba por separado los meses de lluvia.
- **Precio de metales:** a un mes, casi nada le gana al último precio. Reportarlo con honestidad vale más que un modelo complicado.

## En banca

- **PD y provisiones.** El backtesting compara lo pronosticado en cada fecha con lo que ocurrió, por tramo y por cosecha (temas 6.10 y 13.10).
- **Modelos de depósitos y prepago.** Pregunta siempre: ¿con qué curva de tasas se probó, la que se conocía o la que ocurrió? Son dos pruebas distintas: del modelo de comportamiento y del pronóstico completo.
- **VaR.** El backtesting cuenta excepciones: días en que la pérdida superó al VaR (tema 10.8).
- **Regla para el informe:** toda tabla de error lleva horizonte, orígenes, ingenuo y si los datos eran los de entonces.

## Errores comunes

1. **Validar con particiones aleatorias.**
2. **Probar un solo corte.**
3. **Reportar un error promedio** sin separar horizontes.
4. **Olvidar el ingenuo.**
5. **Usar datos revisados** que no existían en la fecha.
6. **Elegir el modelo con los mismos orígenes** con los que reportas su error.

## Práctica guiada

Construye un backtesting de 12 orígenes con tres modelos y grafica el error por horizonte.

1. Corre el código con 12 orígenes en vez de 24. ¿Cambia el ganador a 12 meses?
2. Dibuja una línea por modelo: horizonte en el eje horizontal, MAE en el vertical.
3. Agrega un cuarto modelo: el promedio de ridge y boosting. ¿Le gana a los dos?
4. Agrega una demora de dos meses en los datos y mide cuánto se pierde.
5. Escribe la recomendación: qué modelo usar para cada horizonte y con qué error esperado.

Quedó bien si tu recomendación no es un solo modelo para todo.

## Preguntas de entrevista técnica

**1. ¿Por qué no usar validación cruzada común en series?** Porque entrena con el futuro. El error sale optimista y elige modelos que memorizan vecinos.

**2. ¿Qué es MASE?** El error absoluto dividido entre el del ingenuo. No depende de la escala y dice si el modelo aporta.

**3. ¿Para qué sirve Diebold-Mariano?** Para saber si la diferencia de error entre dos pronósticos supera al azar, considerando que los errores se parecen entre sí.

**4. ¿Ventana creciente o deslizante?** Pruebo las dos. Si la deslizante gana, algo cambió en el proceso y conviene investigar qué.

## Dónde profundizar en tu cuaderno

- *Forecasting: Principles and Practice - Hyndman y Athanasopoulos*, en tu cuaderno 09: por su título, para la evaluación de pronósticos.
- *Análisis de Series Temporales - Daniel Peña*, en el mismo cuaderno: por su título, para la teoría.

## Comprueba que lo entendiste

1. El ingenuo falla 0,5 y tu modelo 0,6. ¿Cuál es el MASE y qué haces?
2. Pronosticas defaults a 12 meses desde enero de 2026. ¿Hasta qué fecha puede llegar tu entrenamiento?
3. ¿Por qué los errores a 6 meses de dos orígenes seguidos se parecen?
