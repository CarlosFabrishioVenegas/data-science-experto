# PD point-in-time, through-the-cycle y escenarios macro

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Lo regulatorio va marcado con [verificar].

## La idea en una frase

La PD de un cliente depende también del año. La PD through-the-cycle promedia años buenos y malos; la point-in-time mira el momento actual. Pasar de una a otra exige medir en qué parte del ciclo estamos y adónde puede ir.

## Intuición

La probabilidad de que un camión se atrase no es la misma en temporada de lluvias que en seca. Si preguntas por el año entero, das un promedio. Si preguntas por mañana, miras el cielo.

El banco necesita las dos respuestas. Para capital quiere un número estable, que no lo obligue a pedir más dinero justo cuando es más difícil: usa el promedio del ciclo. Para provisiones quiere la mejor estimación de lo que viene: usa la de mañana, y considera varios pronósticos del tiempo.

Aquí aparece un detalle que sorprende. La pérdida del pronóstico medio no es el promedio de las pérdidas de cada pronóstico. Un mal año hace más daño que el bien que hace uno bueno, así que promediar escenarios da más que mirar el escenario promedio.

## Definición formal

- **PD TTC:** promedio de largo plazo de la tasa de default de un grado de riesgo, a lo largo de un ciclo completo.
- **PD PIT:** probabilidad en los próximos 12 meses dado el estado actual de la economía.
- **Factor sistémico Z:** resume la economía en una escala normal estándar. Aquí Z > 0 es un buen año.
- **Correlación ρ:** cuánto del riesgo de cada cliente viene de Z.

Modelo de un factor:

PD(Z) = Φ( [Φ⁻¹(PD_TTC) − √ρ · Z] / √(1 − ρ) )

Φ es la acumulada normal estándar. Al promediar PD(Z) sobre todos los Z se recupera PD_TTC.

- **Modelo satélite:** regresión que relaciona la tasa de default (en logit o probit) con variables macro.
- **PD con escenarios:** Σ wₛ · PD(escenario s), con pesos que suman 1.

## Desarrollo paso a paso

**Paso 1. De dónde sale la fórmula.** El cliente i cae si su «capacidad de pago» Aᵢ = √ρ · Z + √(1 − ρ) · εᵢ queda por debajo de un umbral c. Z y εᵢ son normales estándar e independientes, así que Aᵢ también lo es, y P(Aᵢ < c) = PD_TTC implica c = Φ⁻¹(PD_TTC). Si Z ya se conoce:

P(caer | Z) = P(εᵢ < (c − √ρ·Z)/√(1 − ρ)) = Φ( (c − √ρ·Z)/√(1 − ρ) )

**Paso 2. Extraer Z de la historia.** En una cartera grande, la tasa observada DRₜ es casi PD(Zₜ). Despeja:

Zₜ = [ Φ⁻¹(PD_TTC) − √(1 − ρ) · Φ⁻¹(DRₜ) ] / √ρ

**Paso 3. Construir el modelo satélite.**

1. Transforma la tasa: logit(DR) = ln(DR/(1 − DR)). Así la predicción queda entre 0 y 1.
2. Usa rezagos con sentido: el desempleo golpea la mora con uno o dos trimestres de retraso.
3. Prueba raíz unitaria. Dos series con tendencia dan un R² alto aunque no tengan relación. Usa variaciones, no niveles, o prueba cointegración.
4. Exige signos: más PBI, menos mora; más desempleo, más mora.
5. Limita variables. Con 40 trimestres, dos o tres, no ocho.
6. Reserva los últimos trimestres para comprobar.

**Paso 4. Definir escenarios.** Base, adverso y favorable, con trayectorias trimestrales y un peso cada uno. Los pesos se sustentan con la distribución histórica o con pronósticos externos, no con el resultado que se busca.

**Paso 5. Traducir a cada grado.** El modelo satélite mueve la tasa total. Para llevarlo a cada grado de riesgo, se convierte en Z y se aplica la fórmula a la PD TTC de cada uno.

**Paso 6. Volver a la media.** Nadie pronostica PBI a 10 años. Tras 2 a 5 años, la PD converge a la TTC de forma gradual y documentada.

## Ejemplo resuelto con números

**De TTC a PIT.** PD TTC = 3 %, ρ = 0,10. Φ⁻¹(0,03) = −1,8808; √0,10 = 0,3162; √0,90 = 0,9487.

| Z | Lectura | Cálculo dentro de Φ | PD PIT |
|---|---|---|---|
| −2 | recesión fuerte | (−1,8808 + 0,6325)/0,9487 = −1,316 | 9,4 % |
| −1 | año malo | (−1,8808 + 0,3162)/0,9487 = −1,649 | 5,0 % |
| 0 | año típico | −1,8808/0,9487 = −1,983 | 2,4 % |
| +1 | año bueno | (−1,8808 − 0,3162)/0,9487 = −2,316 | 1,0 % |

El año típico tiene 2,4 %, no 3 %. El promedio lo suben los años malos.

**Leer la historia.** Con tasas de 2,1 %, 2,4 %, 3,1 %, 4,7 %, 3,8 % y 2,7 %, los Z implícitos son 0,15; −0,02; −0,35; −0,92; −0,62; −0,17. El cuarto año fue el peor, casi una desviación por debajo de lo normal.

**Escenarios.** El modelo satélite estimado con 47 trimestres simulados es logit(DR) = −3,248 − 0,101 · PBI rezagado + 0,140 · (desempleo − 6,5):

| Escenario | PBI | Desempleo | Peso | PD |
|---|---|---|---|---|
| Base | 3 % | 6,5 % | 50 % | 2,79 % |
| Adverso | −2 % | 9,0 % | 30 % | 6,31 % |
| Favorable | 5 % | 5,8 % | 20 % | 2,09 % |

- PD ponderada: 0,5 · 2,79 + 0,3 · 6,31 + 0,2 · 2,09 = **3,71 %**.
- PD del escenario medio (PBI 1,9 %, desempleo 7,11 %): **3,38 %**.

La diferencia, un 10 %, es la no linealidad. Usar solo el escenario medio deja la provisión corta.

## En Python

```python
import numpy as np
from scipy.stats import norm

F, Q = norm.cdf, norm.ppf
pit = lambda ttc, z, rho: F((Q(ttc) - np.sqrt(rho) * z) / np.sqrt(1 - rho))   # z > 0: buen año

ttc, rho = 0.03, 0.10
for z in (-2, -1, 0, 1):
    print(f"z = {z:+d}: PD puntual {pit(ttc, z, rho):.4f}")

# Extraer el factor z de una serie de tasas de default observadas
dr = np.array([0.021, 0.024, 0.031, 0.047, 0.038, 0.027])
z = (Q(ttc) - np.sqrt(1 - rho) * Q(dr)) / np.sqrt(rho)
print("z implícito por año:", z.round(2))

# Modelo satélite: logit de la tasa de default contra PBI rezagado y desempleo
rng = np.random.default_rng(4)
T = 48
pbi = 3 + rng.normal(0, 1.8, T); des = 6.5 - 0.35 * (pbi - 3) + rng.normal(0, 0.5, T)
logit = -3.3 - 0.09 * np.r_[pbi[0], pbi[:-1]] + 0.12 * (des - 6.5) + rng.normal(0, 0.08, T)
X = np.column_stack([np.ones(T - 1), pbi[:-1], des[1:] - 6.5])
b, *_ = np.linalg.lstsq(X, logit[1:], rcond=None)
e = logit[1:] - X @ b
ee = np.sqrt(np.diag(e @ e / (T - 4) * np.linalg.inv(X.T @ X)))
print("coeficientes:", b.round(3), "| t:", (b / ee).round(1))

# Escenarios: PBI, desempleo y peso
esc = {"base": (3.0, 6.5, 0.5), "adverso": (-2.0, 9.0, 0.3), "favorable": (5.0, 5.8, 0.2)}
pds, medio = [], np.zeros(2)
for n, (g, u, w) in esc.items():
    p = 1 / (1 + np.exp(-(b @ [1, g, u - 6.5])))
    pds.append((p, w)); medio += w * np.array([g, u]); print(f"{n:9s} PD {p:.4f}")
pond = sum(p * w for p, w in pds)
p_medio = 1 / (1 + np.exp(-(b @ [1, medio[0], medio[1] - 6.5])))
print(f"PD ponderada {pond:.4f} | PD del escenario medio {p_medio:.4f}")
```

Los estadísticos t de la simulación son muy altos porque el ruido es pequeño. Con datos reales y series cortas, espera valores cercanos a 2 y mucha más duda.

## Supuestos, casos límite y cómo diagnosticarlos

- **La cartera es la misma en el tiempo.** Si en 2020 cambió la política, la tasa mezcla economía y cartera. Corrige por composición o usa grados fijos.
- **ρ es constante.** Suele subir en crisis. Prueba la sensibilidad.
- **La relación macro se mantiene.** Congelamientos, reprogramaciones masivas o retiros de fondos rompen el vínculo entre desempleo y mora. Marca esos periodos y justifica su trato.
- **Residuos sin autocorrelación.** Míralos con ACF. Si hay, los errores estándar están subestimados.
- **El ciclo observado es completo.** Si tu historia empieza después de la última crisis, tu TTC es una PIT de años buenos.

## Comparación con alternativas

| Enfoque | A favor | En contra |
|---|---|---|
| Satélite logit con macro | simple, explicable | series cortas, sensible a la especificación |
| Factor Z y Vasicek | coherente con capital, mueve todos los grados | depende de ρ y de la TTC |
| Matrices de transición ajustadas a Z | da la PD multiperiodo | más parámetros |
| VAR con variables macro | captura dinámica conjunta | demasiados parámetros para pocos datos |
| Supervivencia con macro | usa datos por cliente | necesita panel largo |
| Escalar por un factor experto | siempre disponible | difícil de defender |

## En minería y cemento

La demanda de cemento sigue a la inversión pública y al PBI de construcción con rezago. El mismo procedimiento (rezagos, signos, escenarios ponderados) sirve para planificar producción y stock de clínker, y la no linealidad aparece al llegar al límite de capacidad.

## En banca

- **NIIF 9** pide información prospectiva y resultados ponderados por probabilidad, no el escenario más probable [verificar el texto aplicable].
- **Basilea (IRB)** pide PD basada en promedios de largo plazo [verificar].
- **Pruebas de estrés.** El escenario adverso regulatorio o interno se traduce con el mismo satélite. Debe ser severo y coherente: no puede caer el PBI y bajar el desempleo.
- **Perú.** Piensa en PBI no primario, empleo formal, tasa de política, precio del cobre y El Niño como candidatos, y elige por evidencia y no por lista.
- **Validación** pedirá el sustento de los pesos, la sensibilidad a cada variable, el backtesting del satélite y la conciliación entre PIT y TTC.

## Errores comunes

1. **Ajustar un modelo macro con 20 trimestres y ocho variables.** Explica el pasado a la perfección y no predice nada.
2. **Usar el escenario medio en lugar del promedio de escenarios.**
3. **Aceptar un signo al revés** porque el R² es alto.
4. **Regresar niveles contra niveles** con tendencia en ambos lados.
5. **Usar la macro del mismo trimestre** cuando se publica con meses de retraso.
6. **Contar el ciclo dos veces:** variables macro en el modelo de PD y otro ajuste encima.

## Práctica guiada

Proyecta la PD de una cartera en tres escenarios y calcula la ponderada.

1. Simula 60 trimestres de PBI y desempleo con una crisis de cuatro trimestres, y una tasa de default que responde con dos rezagos.
2. Prueba la especificación correcta y dos incorrectas (sin rezago; con cinco variables de ruido). Compara el error en los últimos 12 trimestres.
3. Extrae Z y grafícalo contra el PBI.
4. Define tres escenarios a 8 trimestres con reversión a la media y sus pesos.
5. Aplica Z a tres grados con PD TTC de 1 %, 3 % y 8 %. ¿Cuál se mueve más en puntos y cuál en proporción?

Quedó bien si el modelo con cinco variables de ruido gana dentro de la muestra y pierde fuera de ella.

## Preguntas de entrevista técnica

**1. ¿Por qué el capital usa TTC y la provisión PIT?** El capital busca estabilidad y cubre lo inesperado; la provisión debe reflejar la mejor estimación actual de la pérdida.

**2. ¿Por qué la PD con Z = 0 es menor que la TTC?** Porque PD(Z) es convexa en la zona relevante. El promedio incluye años malos que pesan más que los buenos.

**3. El desempleo sale con signo negativo. ¿Qué revisas?** Rezagos, colinealidad con PBI, periodos con medidas de alivio, quiebres y la calidad de la serie. No lo dejo así por el ajuste.

**4. ¿Cómo sustentas los pesos de los escenarios?** Ubico cada escenario en la distribución histórica de errores de pronóstico o de Z, y muestro cuánto cambia la provisión al mover los pesos.

## Dónde profundizar en tu cuaderno

- *49 - Time Series Analysis (1994) - James D. Hamilton*: por su título, para raíz unitaria y modelos multivariados.
- *Análisis de Series Temporales - Daniel Peña* y *Forecasting: Principles and Practice - Hyndman y Athanasopoulos*: por sus títulos, para regresión con series.
- Conviene agregar a Bellini, *IFRS 9 and CECL Credit Risk Modelling and Validation*.

## Comprueba que lo entendiste

1. Calcula la PD PIT de un grado con TTC de 8 % y ρ = 0,10 cuando Z = −1. Compárala en proporción con la del ejemplo.
2. ¿Qué pasa con la PD ponderada si el adverso sube a 40 % y el base baja a 40 %? ¿Por qué el cambio es mayor que el que daría el favorable?
3. Tu satélite tiene R² de 0,95 con tasas de mora y PBI en niveles. Nombra dos pruebas que harías antes de creerle.
