# Componentes, estacionariedad y raíz unitaria

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Antes de modelar una serie hay que saber si vuelve a su nivel después de un golpe o si se queda donde la dejó. De esa respuesta depende si puedes promediar, correlacionar y pronosticar con las herramientas usuales.

## Intuición

Un péndulo empujado oscila y vuelve al centro. Un bote sin ancla, empujado, se queda donde quedó y espera el próximo empujón. Ambos se mueven al azar, pero la foto de mañana es muy distinta: del péndulo puedes decir dónde estará en una hora; del bote, solo que estará cerca de donde está ahora, con una duda que crece.

La mora de un banco puede ser péndulo: sube en crisis y regresa. Un tipo de cambio se parece más al bote. Si tratas al bote como péndulo, pronosticarás que «ya va a volver». Si relacionas dos botes que no se conocen, encontrarás una relación convincente y falsa.

## Definición formal

**Componentes:** yₜ = Tₜ + Sₜ + Rₜ (aditiva) o yₜ = Tₜ · Sₜ · Rₜ (multiplicativa): tendencia, estacionalidad y resto. El ciclo es una oscilación sin periodo fijo.

**Estacionariedad débil:** media constante, varianza constante y covarianza que solo depende de la distancia k entre fechas, no de la fecha.

**Paseo aleatorio:** yₜ = yₜ₋₁ + εₜ. Tiene una **raíz unitaria**: cada golpe es permanente. Var(yₜ) = t·σ² crece sin límite.

**Dos tendencias distintas:**

- **Determinista:** yₜ = a + b·t + uₜ, con uₜ estacionario. Se corrige quitando la recta.
- **Estocástica:** yₜ = b + yₜ₋₁ + εₜ. Se corrige diferenciando: Δyₜ = yₜ − yₜ₋₁.

**Pruebas:**

| Prueba | Hipótesis nula | Valor p pequeño indica |
|---|---|---|
| ADF | hay raíz unitaria | estacionaria |
| KPSS | es estacionaria | raíz unitaria |

## Desarrollo paso a paso

**Paso 1. Mirar.** Grafica la serie, su logaritmo y sus cambios. Marca eventos: cambios de norma, crisis, compras de cartera. Ninguna prueba reemplaza esa mirada.

**Paso 2. Descomponer a mano.** Para datos trimestrales, la tendencia es una media móvil centrada de 4 periodos, con medio peso en los extremos: (½yₜ₋₂ + yₜ₋₁ + yₜ + yₜ₊₁ + ½yₜ₊₂)/4. Restas la tendencia, promedias por trimestre y obtienes la estacionalidad. STL hace lo mismo con suavizado flexible y resistencia a atípicos.

**Paso 3. De dónde sale la prueba de Dickey-Fuller.** Parte de yₜ = φyₜ₋₁ + εₜ y resta yₜ₋₁:

Δyₜ = (φ − 1)·yₜ₋₁ + εₜ = γ·yₜ₋₁ + εₜ

Si φ = 1, γ = 0: el nivel no ayuda a predecir el cambio. Se prueba γ = 0 contra γ < 0. El estadístico no sigue una t normal: tiene su propia tabla, con valores críticos más exigentes (cerca de −2,9 al 5 % con constante). La versión aumentada agrega rezagos de Δy para limpiar la autocorrelación.

**Paso 4. Leer ADF y KPSS juntas.**

| ADF rechaza | KPSS rechaza | Conclusión |
|---|---|---|
| sí | no | estacionaria |
| no | sí | raíz unitaria: diferencia |
| sí | sí | revisa quiebres o tendencia mal incluida |
| no | no | datos insuficientes para decidir |

**Paso 5. Incluir la tendencia correcta.** Si la serie crece, usa la versión con constante y tendencia. Sin ella, ADF confunde una recta con un paseo aleatorio.

**Paso 6. Transformar.** Logaritmo si la variación crece con el nivel. Diferencia si hay raíz unitaria. Diferencia estacional si el patrón anual cambia con el tiempo. Lo mínimo necesario: diferenciar de más mete ruido.

## Ejemplo resuelto con números

**Tres series de 200 datos:**

| Serie | ADF (valor p) | KPSS (valor p) | Conclusión |
|---|---|---|---|
| AR(1) con φ = 0,7 | 0,000 | 0,10 | estacionaria |
| Paseo aleatorio | 0,511 | 0,01 | raíz unitaria |
| Recta más ruido (con tendencia en la prueba) | 0,000 | 0,10 | estacionaria alrededor de una recta |

El paseo aleatorio, una vez diferenciado, pasa la prueba ADF.

**Regresión espuria.** Se simulan 2 000 pares de paseos aleatorios sin relación, de 100 datos cada uno, y se regresa uno contra otro:

- En niveles, la relación sale «significativa» en **77 %** de los casos, y en 35 % el R² supera 0,3.
- En diferencias, sale significativa en 5 %, lo que corresponde al azar.

Es decir: con dos series que se mueven solas, lo normal es encontrar una relación que no existe.

**Descomposición a mano.** Ventas trimestrales: 10, 14, 18, 12, 12, 16, 20, 14.

- Tendencia en el tercer dato: (5 + 14 + 18 + 12 + 6)/4 = 13,75.
- Los siguientes: 14,25; 14,75; 15,25. Sube 0,5 por trimestre.
- Serie menos tendencia: +4,25; −2,25; −2,75; +0,75. El tercer trimestre es el alto.

## En Python

```python
import numpy as np
from statsmodels.tsa.stattools import adfuller, kpss
import warnings
warnings.filterwarnings("ignore")                          # kpss avisa cuando el valor p sale de su tabla

rng = np.random.default_rng(10)
T = 200
e = rng.normal(size=(3, T)); t = np.arange(T)
ar = np.zeros(T)
for i in range(1, T): ar[i] = 0.7 * ar[i - 1] + e[0, i]
series = {"AR(1) estacionaria": ar, "paseo aleatorio": np.cumsum(e[1]),
          "tendencia fija + ruido": 0.05 * t + e[2]}
for n, y in series.items():
    r = "ct" if "tendencia" in n else "c"
    a, k = adfuller(y, regression=r)[1], kpss(y, regression=r)[1]
    print(f"{n:24s} ADF p = {a:.3f} (nula: raíz unitaria) | KPSS p = {k:.3f} (nula: estacionaria)")
y = series["paseo aleatorio"]
print("tras diferenciar: ADF p =", round(adfuller(np.diff(y))[1], 4))

# Regresión espuria: dos paseos sin relación, 2 000 veces
def t_y_r2(x, y):
    X = np.column_stack([np.ones(len(x)), x]); b = np.linalg.solve(X.T @ X, X.T @ y); u = y - X @ b
    s = u @ u / (len(x) - 2)
    t = b[1] / np.sqrt(s * np.linalg.inv(X.T @ X)[1, 1])
    return t, 1 - u @ u / ((y - y.mean()) ** 2).sum()
niv, dif = [], []
for _ in range(2000):
    a, b = np.cumsum(rng.normal(size=(2, 100)), axis=1)
    niv.append(t_y_r2(a, b)); dif.append(t_y_r2(np.diff(a), np.diff(b)))
niv, dif = np.array(niv), np.array(dif)
print(f"en niveles: |t| > 1,96 en {(np.abs(niv[:, 0]) > 1.96).mean():.0%} de los casos, "
      f"R2 mayor a 0,3 en {(niv[:, 1] > .3).mean():.0%}")
print(f"en diferencias: |t| > 1,96 en {(np.abs(dif[:, 0]) > 1.96).mean():.0%}")

# Descomposición aditiva a mano: cuatro trimestres, dos años
v = np.array([10, 14, 18, 12, 12, 16, 20, 14.])
cma = np.array([(0.5*v[i-2] + v[i-1] + v[i] + v[i+1] + 0.5*v[i+2]) / 4 for i in range(2, 6)])
print("tendencia:", cma, "| serie menos tendencia:", v[2:6] - cma)
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Quiebres.** Un salto de nivel (una norma nueva) hace que ADF vea una raíz unitaria que no hay. Prueba por tramos o usa versiones que admiten quiebre.
- **Muestras cortas.** Con 40 trimestres, ADF casi no puede rechazar cuando φ = 0,9. No rechazar no prueba que haya raíz.
- **Varianza cambiante.** Si la dispersión crece, usa logaritmos antes de probar.
- **Series acotadas.** Una tasa de mora no puede crecer sin límite, así que en sentido estricto no es un paseo aleatorio. En una muestra corta puede comportarse como si lo fuera: trabaja con logit y con prudencia.
- **Estacionalidad.** Quítala antes o inclúyela en la prueba.

## Comparación con alternativas

| Situación | Tratamiento |
|---|---|
| Tendencia determinista | restar la recta o incluir t en el modelo |
| Raíz unitaria | diferenciar o usar ARIMA con d = 1 |
| Dos series con raíz que se mueven juntas | cointegración, no diferenciar a ciegas |
| Estacionalidad fija | variables de temporada |
| Estacionalidad que cambia | diferencia estacional o STL |
| Cambio de nivel | variable escalón |

## En minería y cemento

- **Desgaste.** El consumo de energía de un molino sube con el desgaste del forro y cae al cambiarlo. No es tendencia ni estacionalidad: es un ciclo ligado a un evento. Modélalo con horas desde el último cambio.
- **Despachos de cemento.** Tienen estacionalidad anual y quiebres por obras grandes. Marca las obras antes de probar.

## En banca

- **Mora contra PBI.** Si ambas se modelan en niveles con tendencia, el riesgo de relación espuria es alto. Usa cambios, logit de la mora y prueba de cointegración.
- **Series de default.** Suelen ser cortas y con intervenciones (reprogramaciones, retiros). Documenta los tramos excluidos.
- **Tasas de interés.** Se comportan casi como paseos aleatorios en muestras cortas, aunque la teoría hable de reversión. Eso pesa en los modelos de ALM.
- **Validación.** Pedirá las pruebas, la versión usada (con o sin tendencia), los rezagos y qué hiciste cuando se contradijeron.

## Errores comunes

1. **Aplicar pruebas de raíz unitaria sin mirar quiebres.**
2. **Leer al revés la hipótesis nula.** ADF y KPSS la tienen opuesta.
3. **Diferenciar por costumbre.** Una serie ya estacionaria gana autocorrelación negativa que no tenía.
4. **Correlacionar niveles con tendencia** y publicar el R².
5. **Confundir ciclo con estacionalidad.** El ciclo no tiene periodo fijo ni se pronostica con el calendario.
6. **Usar la tendencia centrada para pronosticar.** Usa datos del futuro: sirve para describir.

## Práctica guiada

Analiza la morosidad mensual del sistema y documenta quiebres, estacionalidad y raíz unitaria.

1. Descarga la serie de morosidad por tipo de crédito de la SBS o del BCRP (o simula una de 120 meses con un quiebre).
2. Grafica nivel, logit y cambios. Marca los eventos que conozcas.
3. Descompón con STL. ¿La estacionalidad cambia?
4. Aplica ADF y KPSS en la serie completa y en dos tramos, con y sin tendencia.
5. Escribe media página: qué transformación usarás y por qué, y qué periodo excluyes.

Quedó bien si alguien puede reproducir tu decisión con tu texto y si no usaste ninguna prueba sin decir su hipótesis nula.

## Preguntas de entrevista técnica

**1. ¿Qué es una raíz unitaria en palabras simples?** Que los golpes no se olvidan. El nivel de hoy es el de ayer más algo nuevo.

**2. ¿Por qué no usar la tabla t en Dickey-Fuller?** Porque bajo la nula la variable explicativa no es estacionaria y el estadístico tiene otra distribución, corrida hacia la izquierda.

**3. ADF no rechaza y KPSS tampoco. ¿Qué concluyes?** Que los datos no alcanzan para decidir. Pruebo los dos modelos y comparo pronósticos.

**4. ¿Siempre hay que diferenciar series no estacionarias?** No. Si dos series están cointegradas, diferenciar borra su relación de largo plazo. Y si la tendencia es determinista, se resta.

## Dónde profundizar en tu cuaderno

- *49 - Time Series Analysis (1994) - James D. Hamilton*: por su título y autor, la referencia para raíces unitarias.
- *Análisis de Series Temporales - Daniel Peña* y *Time Series Analysis: Forecasting and Control*: por sus títulos, para la metodología.

## Comprueba que lo entendiste

1. Deduce Δyₜ = γyₜ₋₁ + εₜ y explica qué significa γ = −0,3.
2. Una serie tiene un salto de nivel en 2020. ¿Qué crees que dirá ADF y cómo lo tratarías?
3. Encuentras R² de 0,85 entre el precio del cobre y la mora hipotecaria. Nombra las tres primeras cosas que harías.
