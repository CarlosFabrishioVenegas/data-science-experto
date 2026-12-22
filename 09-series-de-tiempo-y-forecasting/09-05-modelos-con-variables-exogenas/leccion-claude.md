# Modelos con variables exógenas

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Una variable externa mejora un pronóstico solo si la vas a conocer, o a pronosticar bien, el día que lo necesites. La mitad del trabajo es estimar su efecto; la otra mitad es ser honesto con lo que no sabrás.

## Intuición

La demanda de electricidad sube con el calor. Con la temperatura de cada hora de 2024 puedes explicar casi todo 2024. ¿Sirve para la próxima semana? Solo tanto como sirva el pronóstico del clima. Y para el próximo verano, casi nada más que el calendario.

Hay tres clases de variables externas. Las que ya se saben: feriados, paradas programadas, cambio de tarifa. Las que hay que pronosticar: temperatura, precio, PBI. Y las que tú decides: precio, promoción, dosificación. Cada una se usa distinto.

Lo segundo que hay que entender es el error. En una serie, si ayer te quedaste corto, hoy probablemente también. Si ignoras eso, el modelo cree que tiene 130 datos independientes cuando tiene bastantes menos, y se confía demasiado.

## Definición formal

**Regresión con errores ARMA:**

yₜ = β₀ + β₁x₁ₜ + … + uₜ, con uₜ = φuₜ₋₁ + εₜ (caso AR(1))

**Rezagos distribuidos:** yₜ = α + Σₖ βₖ·xₜ₋ₖ + uₜ. El efecto total es Σ βₖ.

**Intervención:** variable construida para un evento.

- Pulso: 1 en la fecha y 0 en las demás (una huelga de un día).
- Escalón: 0 antes y 1 desde la fecha (un cambio de tarifa).
- Rampa: crece desde la fecha (una adopción gradual).

**Causalidad de Granger:** x ayuda a predecir y más allá del pasado de y. Es capacidad predictiva, no causa.

**Pronóstico condicional:** el que supone una trayectoria de x. Es la respuesta a «¿qué pasa si…?».

## Desarrollo paso a paso

**Paso 1. Clasificar.** Para cada variable: ¿conocida, pronosticable o decidida por mí? ¿Con cuánta anticipación se publica? El PBI del trimestre llega dos meses después.

**Paso 2. Qué falla con mínimos cuadrados.** Si uₜ está autocorrelacionado, b sigue siendo insesgado (si x es exógena), pero la fórmula s²(XᵀX)⁻¹ es falsa. Para variables que cambian despacio, el error estándar real es mayor.

El estadístico Durbin-Watson vale cerca de 2(1 − φ): 2 si no hay autocorrelación, cerca de 0 si es fuerte.

**Paso 3. Corregir.** Sustituye uₜ = φuₜ₋₁ + εₜ y resta φ veces la ecuación de ayer:

yₜ − φyₜ₋₁ = β₀(1 − φ) + β₁(xₜ − φxₜ₋₁) + εₜ

El error que queda es independiente. Las rutinas de ARIMA con exógenas estiman φ y β a la vez.

**Paso 4. Elegir rezagos.** Primero por razonamiento: el desempleo no genera mora el mismo día. Después por correlación cruzada de las series ya blanqueadas, y por validación.

**Paso 5. Cuidar la lectura.** En «regresión con errores ARIMA», β es el efecto de x sobre y. En un modelo que incluye yₜ₋₁ como variable (ARX), β es solo el efecto inmediato: el de largo plazo es β/(1 − φ).

**Paso 6. Evaluar como se usará.** En el backtesting usa la x que habrías tenido: el pronóstico de esa fecha y no el valor real. Reporta los dos: la diferencia es lo que te cuesta no conocer x.

## Ejemplo resuelto con números

Demanda semanal de tres años: 130 semanas para ajustar y 26 para probar. Efectos verdaderos: 4 por grado, −18 por feriado y −12 desde un cambio de tarifa. El error tiene φ = 0,75.

|  | Temperatura | Feriado | Tarifa |
|---|---|---|---|
| Mínimos cuadrados | 3,90 (EE 0,09) | −17,97 (1,19) | −10,92 (0,77) |
| Con errores AR(1) | 3,98 (0,14) | −17,54 (0,83) | −10,28 (1,52) |

1. Las estimaciones se parecen. La confianza no.
2. Para la tarifa, que cambia una sola vez, mínimos cuadrados reporta la mitad del error real: 0,77 contra 1,52. Su intervalo (−12,4 a −9,4) parece mucho más preciso de lo que es.
3. Para los feriados pasa lo contrario: son golpes sueltos, y el modelo que entiende la autocorrelación los mide mejor.
4. Durbin-Watson de 0,71: señal clara de que faltaba modelar el error.

**Pronosticar 26 semanas:**

| Qué se sabe de la temperatura | MAE |
|---|---|
| El valor real (imposible) | 4,9 |
| Un pronóstico climático | 9,7 |
| Nada: modelo sin temperatura | 16,2 |

La temperatura sirve, pero la mejora honesta es de 16,2 a 9,7. Quien reporta 4,9 está evaluando con el futuro.

**Rezagos.** Un efecto repartido en 1, 2 y 3 semanas se recupera como 0,49; 0,32 y 0,08. Total: 0,9 por unidad. Mirar solo la misma semana daría 0,01 y la conclusión de que x no importa.

## En Python

```python
import numpy as np
import statsmodels.api as sm
from statsmodels.tsa.arima.model import ARIMA
import warnings
warnings.filterwarnings("ignore")

rng = np.random.default_rng(6)
T, H = 156, 26                          # tres años de semanas; las últimas 26 para probar
t = np.arange(T)
temp = 20 + 5 * np.sin(2 * np.pi * t / 52) + rng.normal(0, 1.5, T)
feriado = (rng.random(T) < 0.10).astype(float)
tarifa = (t >= 90).astype(float)        # una intervención: escalón desde la semana 90
u = np.zeros(T)
for i in range(1, T): u[i] = 0.75 * u[i - 1] + rng.normal(0, 3)
dem = 300 + 4 * temp - 18 * feriado - 12 * tarifa + u
X = np.column_stack([temp, feriado, tarifa]); n = T - H

ols = sm.OLS(dem[:n], sm.add_constant(X[:n])).fit()
arx = ARIMA(dem[:n], exog=X[:n], order=(1, 0, 0)).fit()
print("reales            : [4, -18, -12]")
print("mínimos cuadrados :", ols.params[1:].round(2), "EE", ols.bse[1:].round(2),
      "| Durbin-Watson", round(sm.stats.durbin_watson(ols.resid), 2))
print("errores AR(1)     :", arx.params[1:4].round(2), "EE", arx.bse[1:4].round(2),
      "| rho", round(arx.params[4], 2))

# Pronóstico con la temperatura real, con la pronosticada y sin temperatura
real = dem[n:]
clima = 20 + 5 * np.sin(2 * np.pi * t[n:] / 52)            # lo que se sabe con meses de anticipación
Xp = X[n:].copy(); Xp[:, 0] = clima + rng.normal(0, 2.0, H)
Xp[:, 1] = X[n:, 1]                                        # los feriados sí se conocen
mae = lambda f: np.abs(real - f).mean()
sin = ARIMA(dem[:n], exog=X[:n, 1:], order=(1, 0, 0)).fit()
print(f"MAE con temperatura real {mae(arx.forecast(H, exog=X[n:])):.2f} | con temperatura pronosticada "
      f"{mae(arx.forecast(H, exog=Xp)):.2f} | sin temperatura {mae(sin.forecast(H, exog=X[n:, 1:])):.2f}")

# Rezagos distribuidos: el efecto llega repartido en el tiempo
x = rng.normal(size=400); y = np.zeros(400)
for i in range(3, 400): y[i] = 0.5 * x[i - 1] + 0.3 * x[i - 2] + 0.1 * x[i - 3] + rng.normal(0, 0.3)
L = np.column_stack([x[3 - k:400 - k] for k in range(4)])
b = sm.OLS(y[3:], sm.add_constant(L)).fit().params[1:]
print("efecto por rezago 0 a 3:", b.round(2), "| efecto total", b.sum().round(2))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **x es exógena.** Si bajas el precio porque la demanda cayó, el efecto estimado del precio estará mezclado. Hace falta un experimento o un instrumento.
- **La relación es estable.** Reestima por ventanas. Si el efecto de la temperatura crece cada año (más aire acondicionado), agrégalo.
- **La forma es correcta.** Con frío también sube el consumo: usa grados de calor y de frío o un spline.
- **Variables con tendencia.** Dos series que crecen darán relación espuria. Revisa raíz unitaria y cointegración.
- **Fuera de rango.** Si el escenario pide un desempleo de 15 % y solo viste hasta 9 %, la proyección es un supuesto.
- **Muchos candidatos.** Con 40 variables y 60 datos, alguna funcionará por azar. Limita por teoría y valida fuera de muestra.

## Comparación con alternativas

| Modelo | Conviene cuando |
|---|---|
| Regresión con errores ARIMA | pocas exógenas, efectos legibles |
| ARX o rezagos distribuidos | el efecto se reparte en el tiempo |
| Espacio de estados | los efectos cambian con el tiempo |
| VAR | las variables se afectan entre sí |
| Boosting con rezagos | muchas series, efectos no lineales |
| Solo la propia historia | x no se conocerá ni se pronostica bien |

## En minería y cemento

- **Demanda de cemento:** inversión pública, licencias de construcción, lluvias y calendario. La licencia de hoy es cemento en seis meses: el rezago la vuelve una variable conocida.
- **Consumo de energía:** tonelaje planeado, dureza del plan de minado, paradas programadas. Son variables que decides, así que el pronóstico es condicional a tu plan.
- **Intervenciones:** un cambio de aditivo o de separador se mide con un escalón y su intervalo honesto.

## En banca

- **Proyección de mora** con PBI, desempleo y tasas, en logit y con rezagos. Es el modelo satélite del tema 9.11.
- **Pruebas de estrés.** Son pronósticos condicionales. Lo importante es que la trayectoria de las variables sea coherente entre sí.
- **Captaciones y retiros:** días de pago, gratificaciones, CTS y feriados son conocidos y explican gran parte del patrón.
- **Efecto de una norma.** Un tope de tasas o una reprogramación masiva se trata con intervenciones. Si no, contamina las demás estimaciones.
- **Validación** pedirá las fechas de publicación de cada variable, los signos, la autocorrelación residual y el backtesting con exógenas pronosticadas.

## Errores comunes

1. **Evaluar con los valores reales futuros de la exógena.**
2. **Leer los errores estándar de mínimos cuadrados** con residuos autocorrelacionados.
3. **Usar la fecha del dato y no la de publicación.**
4. **Decir «Granger demuestra que causa».**
5. **Poner una variable por cada mes raro.** El ajuste mejora y el pronóstico no.
6. **Olvidar que el intervalo debe incluir la incertidumbre de x.**

## Práctica guiada

Pronostica demanda eléctrica con temperatura y feriados, y repítelo con temperatura pronosticada.

1. Usa una serie diaria real de demanda (el COES la publica) o la simulación del código ampliada a tres años diarios.
2. Construye grados de calor, feriados y puentes.
3. Ajusta regresión con errores ARIMA y revisa residuos con ACF.
4. Haz 12 orígenes de backtesting a 7 y 28 días, con temperatura real, pronosticada y promedio histórico.
5. Dibuja el error por horizonte de los tres casos y del modelo sin temperatura.

Quedó bien si puedes decir desde qué horizonte la temperatura deja de aportar.

## Preguntas de entrevista técnica

**1. ¿Qué pasa si ignoras la autocorrelación del error?** Los coeficientes siguen centrados, pero los intervalos son falsos: demasiado angostos para variables lentas. Se declaran efectos que no existen.

**2. ¿Diferencia entre ARIMAX y regresión con errores ARIMA?** En la primera, el pasado de y entra como variable y β cambia de significado. En la segunda, β es el efecto directo de x. Muchos programas llaman ARIMAX a la segunda.

**3. ¿Cómo mides el efecto de un cambio de tarifa?** Con una intervención tipo escalón y errores autocorrelacionados, y mejor aún con una serie de control que no tuvo el cambio.

**4. ¿Cuándo dejas fuera una variable que sí influye?** Cuando no podré conocerla ni pronosticarla mejor que su promedio, o cuando su aporte fuera de muestra no compensa mantenerla.

## Dónde profundizar en tu cuaderno

- *Forecasting: Principles and Practice - Hyndman y Athanasopoulos*: por su título, para regresión dinámica.
- *Introduction to Time Series Analysis and Forecasting* y *Análisis de Series Temporales - Daniel Peña*: por sus títulos, para intervenciones y función de transferencia.

## Comprueba que lo entendiste

1. Deduce la ecuación transformada del paso 3 y di qué pasa con β si φ = 0.
2. Tu modelo usa el precio del cobre del mismo mes para proyectar mora a 12 meses. ¿Qué dos problemas tiene?
3. En un modelo con yₜ₋₁ (φ = 0,6) y β = 2, ¿cuál es el efecto de largo plazo de una unidad de x?
