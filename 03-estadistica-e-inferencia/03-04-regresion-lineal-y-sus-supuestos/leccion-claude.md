# Regresión lineal y sus supuestos

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y todos salen del código que está más abajo.

## La idea en una frase

La regresión lineal explica el promedio de una respuesta como una suma ponderada de variables, y elige los pesos que hacen mínima la suma de los errores al cuadrado. Lo difícil no es calcularla: es saber qué se puede concluir de ella.

## Intuición

Tienes cinco lotes de cemento. Cada uno se molió a una finura distinta y a cada uno se le midió la resistencia a 28 días. Si dibujas los puntos, parecen seguir una recta que sube. La regresión busca la recta que queda, en conjunto, más cerca de los puntos.

¿Por qué al cuadrado? Porque un error de 2 MPa preocupa más que dos errores de 1 MPa, y porque el cuadrado lleva a una solución exacta. El costo es que un solo lote raro puede arrastrar la recta.

En banca la lógica es la misma: el saldo de una tarjeta como función del ingreso, la línea y la antigüedad. El coeficiente del ingreso responde a una pregunta precisa: entre clientes con la misma línea y la misma antigüedad, ¿cuánto cambia en promedio el saldo por cada sol más de ingreso? No dice qué pasaría si le subieras el ingreso a alguien.

## Definición formal

Para n observaciones y k variables:

y = Xβ + ε

- y es el vector de respuestas (n × 1).
- X es la matriz de diseño (n × p), con p = k + 1 porque la primera columna son unos.
- β son los coeficientes que se estiman.
- ε es el error: todo lo que las variables no explican.

Los supuestos, del más importante al menos importante:

1. **Exogeneidad:** E[ε | X] = 0. El error no guarda relación con las variables. Si falla, los coeficientes salen sesgados y más datos no lo arreglan.
2. **Linealidad en los parámetros.** x² o log x están permitidos; lo que no puede ser curvo es la forma en que entra β.
3. **Rango completo.** Ninguna columna de X es combinación exacta de otras.
4. **Errores no correlacionados y con varianza constante:** Var(ε | X) = σ²I.
5. **Normalidad de ε.** Solo hace falta para que las pruebas t y F sean exactas con pocas observaciones.

Con 1 a 4, mínimos cuadrados es el estimador lineal insesgado de menor varianza (teorema de Gauss-Markov). La normalidad no interviene en ese resultado.

## Desarrollo paso a paso

**Paso 1. Plantear.** Se busca el b que hace mínimo S(b) = (y − Xb)ᵀ(y − Xb) = yᵀy − 2bᵀXᵀy + bᵀXᵀXb.

**Paso 2. Derivar e igualar a cero.** ∇S = −2Xᵀy + 2XᵀXb = 0. Salen las ecuaciones normales:

XᵀX b = Xᵀy  ⇒  b = (XᵀX)⁻¹Xᵀy

**Paso 3. Comprobar que es un mínimo.** El hessiano es 2XᵀX, definido positivo si X tiene rango completo. Hay un único mínimo.

**Paso 4. Leer la geometría.** Las ecuaciones dicen Xᵀ(y − Xb) = 0: los residuos son perpendiculares a cada variable. La predicción es la proyección de y sobre el espacio que generan las columnas de X.

**Paso 5. Obtener la varianza de b.** Sustituye y = Xβ + ε:

b = β + (XᵀX)⁻¹Xᵀε

Tomando esperanza, E[b] = β, así que b es insesgado. Y como Var(ε) = σ²I:

Var(b) = (XᵀX)⁻¹Xᵀ(σ²I)X(XᵀX)⁻¹ = σ²(XᵀX)⁻¹

**Paso 6. Estimar σ².** s² = SSE / (n − p), donde SSE es la suma de residuos al cuadrado. Se divide entre n − p porque ya se gastaron p grados de libertad en estimar los coeficientes.

**Paso 7. Inferir.** El error estándar de bⱼ es la raíz del elemento j de s²(XᵀX)⁻¹. El intervalo es bⱼ ± t · EE, con n − p grados de libertad. La prueba F compara el modelo con otro más simple.

**Paso 8. Medir la multicolinealidad.** Var(bⱼ) también se escribe σ² / [(1 − Rⱼ²) · Σ(xᵢⱼ − media de xⱼ)²], donde Rⱼ² sale de explicar xⱼ con las demás variables. El factor 1/(1 − Rⱼ²) es el VIF: un VIF de 9 triplica el error estándar.

**Cómo se lee un coeficiente:**

| Forma | Lectura de b |
|---|---|
| y con x | una unidad más de x se asocia con b unidades de y |
| log y con x | una unidad más de x se asocia con un cambio de 100·(e^b − 1) % en y |
| y con log x | 1 % más de x se asocia con b/100 unidades de y |
| log y con log x | 1 % más de x se asocia con b % de y |
| dummy | diferencia de medias contra la categoría de referencia |
| x·z | cuánto cambia el efecto de x cuando z sube una unidad |

## Ejemplo resuelto con números

Finura Blaine (m²/kg) y resistencia a 28 días (MPa) de cinco lotes:

| x | y | x − 340 | y − 46,4 | producto | cuadrado de x − 340 |
|---|---|---|---|---|---|
| 300 | 42 | −40 | −4,4 | 176 | 1600 |
| 320 | 44 | −20 | −2,4 | 48 | 400 |
| 340 | 47 | 0 | 0,6 | 0 | 0 |
| 360 | 48 | 20 | 1,6 | 32 | 400 |
| 380 | 51 | 40 | 4,6 | 184 | 1600 |

1. b₁ = 440 / 4000 = 0,11 MPa por cada m²/kg.
2. b₀ = 46,4 − 0,11 · 340 = 9,0.
3. Predicciones: 42; 44,2; 46,4; 48,6; 50,8. Residuos: 0; −0,2; 0,6; −0,6; 0,2.
4. SSE = 0 + 0,04 + 0,36 + 0,36 + 0,04 = 0,80. SST = 49,2. R² = 1 − 0,80/49,2 = 0,984.
5. s² = 0,80 / (5 − 2) = 0,267. EE(b₁) = √(0,267/4000) = 0,0082.
6. Con 3 grados de libertad, t = 3,182. Intervalo de b₁: 0,11 ± 0,026, es decir, de 0,084 a 0,136.

**Media contra predicción.** Para Blaine 350 la recta da 47,5 MPa. El promedio de muchos lotes con esa finura está entre 46,7 y 48,3. El próximo lote, uno solo, puede caer entre 45,7 y 49,3. El segundo intervalo es más ancho porque incluye la variación propia del lote.

## En Python

```python
import numpy as np
from scipy import stats

x = np.array([300, 320, 340, 360, 380.])    # finura Blaine, m²/kg
y = np.array([42, 44, 47, 48, 51.])         # resistencia a 28 días, MPa
n = len(x)
X = np.column_stack([np.ones(n), x])        # matriz de diseño con intercepto

b = np.linalg.solve(X.T @ X, X.T @ y)       # ecuaciones normales
e = y - X @ b
s2 = e @ e / (n - 2)                        # varianza del error
V = s2 * np.linalg.inv(X.T @ X)             # varianza de los coeficientes
ee = np.sqrt(np.diag(V))
t = stats.t.ppf(0.975, n - 2)
r2 = 1 - e @ e / ((y - y.mean()) @ (y - y.mean()))
print("b0, b1:", b.round(4), "| EE:", ee.round(4), "| R2:", round(r2, 4))
print("IC 95% de b1:", (b[1] - t * ee[1]).round(4), (b[1] + t * ee[1]).round(4))

x0 = np.array([1, 350.])                    # predicción para Blaine 350
media, em = x0 @ b, np.sqrt(x0 @ V @ x0)
ep = np.sqrt(s2 + em**2)                    # suma el error de la nueva observación
print("Media en 350:", media.round(2), "IC:", (media - t*em).round(2), (media + t*em).round(2))
print("Predicción  :", media.round(2), "IP:", (media - t*ep).round(2), (media + t*ep).round(2))

H = X @ np.linalg.inv(X.T @ X) @ X.T        # palanca y distancia de Cook
h = np.diag(H)
cook = e**2 / (2 * s2) * h / (1 - h)**2
print("Palanca:", h.round(2), "| Cook:", cook.round(2))
```

El lote 4 tiene la mayor distancia de Cook (0,41): es el que más movería la recta si lo quitaras. Los extremos tienen la mayor palanca (0,6), porque están lejos del centro de x.

## Supuestos, casos límite y cómo diagnosticarlos

Cuatro gráficos resuelven casi todo:

1. **Residuos contra predicción.** Una curva indica falta de linealidad. Un embudo indica varianza que crece.
2. **Cuantil-cuantil de residuos.** Colas que se separan de la recta indican valores extremos.
3. **Residuos contra tiempo u orden.** Rachas del mismo signo indican autocorrelación.
4. **Residuos contra palanca, con distancia de Cook.** Señala los puntos que deciden la recta.

| Falla | Consecuencia | Qué hacer |
|---|---|---|
| Variable omitida relacionada con x | b sesgado | agregarla, diseñar un experimento o usar un método causal |
| Curvatura | predicciones malas en los extremos | transformar, splines o interacción |
| Varianza no constante | b correcto, error estándar equivocado | errores robustos, mínimos cuadrados ponderados o log y |
| Errores correlacionados | intervalos demasiado angostos | errores por grupo, modelos mixtos o de series |
| Multicolinealidad | coeficientes inestables | combinar variables o usar Ridge; si solo predices, importa poco |
| Valores influyentes | la recta depende de un caso | revisar el dato, reportar con y sin él, regresión robusta |

## Comparación con alternativas

| Modelo | Conviene cuando |
|---|---|
| Mínimos cuadrados | quieres explicar un promedio, con efectos legibles e inferencia |
| Ridge o Lasso | hay muchas variables correlacionadas y te importa predecir |
| Regresión cuantílica | te interesa un percentil (el peor 10 %) y no la media |
| GAM | la relación es suave pero no recta y hay que explicarla |
| Boosting | hay muchos datos, interacciones y la explicación es secundaria |
| GLM | la respuesta es un conteo, una proporción o solo positiva |

## En minería y cemento

- **Resistencia a 28 días** contra finura, C3S y sulfatos. Sirve para corregir la dosificación sin esperar 28 días. Agrega el dato de 3 días como variable si ya lo tienes al decidir.
- **Consumo específico de energía** contra dureza y tonelaje. Los residuos graficados en el tiempo delatan el desgaste de forros mejor que el promedio mensual.
- Los datos de proceso vienen por campañas. Dos horas seguidas no son dos datos independientes: agrupa por campaña o usa errores por grupo.

## En banca

- **LGD, saldo y gasto** se modelan con regresión como línea base. Si la respuesta tiene muchos ceros o se amontona en 0 y 1, la recta predice valores imposibles: pasa a un modelo en dos etapas o a uno fraccional.
- **Pruebas de estrés.** La regresión de la tasa de default contra PBI y desempleo es el modelo satélite más común. Con series con tendencia aparece la regresión espuria: un R² alto sin relación real.
- **Validación.** Un validador pide lo mismo que un buen modelador: signos con sentido, residuos sin patrón, estabilidad de coeficientes entre periodos e intervalos, no solo un R².

## Errores comunes

1. **Leer un coeficiente como efecto causal porque «se controló» por otras variables.** Solo se controló por las que están. Si falta una causa común, el coeficiente la absorbe.
2. **Perseguir el R².** Sube siempre que agregas una variable, aunque sea ruido. Compara con validación o con R² ajustado.
3. **Quitar los valores atípicos para que ajuste mejor.** Primero averigua si son errores, casos reales o la noticia más importante de los datos.
4. **Interpretar un efecto principal cuando hay interacción.** El efecto de x ya no es un número: depende de z.
5. **Volver de logaritmos con e^predicción.** Eso estima la mediana; para la media hace falta una corrección.
6. **Confundir no significativo con sin efecto.** Un intervalo ancho dice que no sabes, no que sea cero.
7. **Extrapolar.** La recta vale en el rango que viste. Blaine 500 no está ahí.

## Práctica guiada

Modela la resistencia a 28 días con finura y composición, y explícale el resultado a un jefe de producción.

1. Simula 120 lotes: Blaine entre 300 y 420, C3S entre 50 y 65 %, SO₃ entre 2 y 3,5 %. Genera la resistencia con una recta en Blaine y C3S, un óptimo curvo en SO₃ y un error de 1,5 MPa.
2. Ajusta un modelo solo con términos lineales y mira los residuos contra SO₃.
3. Agrega SO₃² y compara residuos y R² ajustado.
4. Calcula VIF, palanca y Cook. Contamina un lote (súmale 10 MPa) y mide cuánto cambia cada coeficiente.
5. Escribe tres frases para el jefe: qué mover, cuánto se gana y con qué incertidumbre.

Sabrás que quedó bien si los intervalos contienen los valores que usaste para simular y si el gráfico de residuos del modelo final no muestra curva.

## Preguntas de entrevista técnica

**1. ¿Qué pasa con mínimos cuadrados si los errores no son normales?** Sigue siendo insesgado y el mejor lineal si se cumplen los demás supuestos. Con muestras grandes la inferencia también funciona por el teorema central del límite. Importa con pocos datos y colas pesadas.

**2. Dos variables tienen VIF de 20. ¿Las quitas?** Depende del uso. Para predecir, no hace falta. Para interpretar cada efecto, los datos no permiten separarlos: las combino, consigo más variación o lo digo con claridad.

**3. ¿Qué diferencia hay entre intervalo de confianza y de predicción?** El primero cubre la media de y para ese x; se cierra con más datos. El segundo cubre una observación nueva; nunca baja del ruido propio de los datos.

**4. Tu coeficiente cambia de signo al agregar una variable. ¿Qué revisas?** Que la variable nueva sea causa común de ambas (el signo anterior era engañoso), que no sea un efecto posterior (el nuevo es el engañoso) y que no sea solo multicolinealidad.

## Dónde profundizar en tu cuaderno

- *37 - Theory of Statistics (1995) - Mark J. Schervish*: por su título, para la teoría de estimación.
- *184 - Ecological Models and Data in R (2007) - Ben Bolker*: por su título, para el ajuste aplicado.
- En tu cuaderno 06 tienes *Applied Regression Analysis for Business*, que por su título es el más directo.

## Comprueba que lo entendiste

1. Parte de S(b) y llega a Var(b) = σ²(XᵀX)⁻¹. ¿En qué paso usaste cada supuesto?
2. En log(saldo) = 5 + 0,08·antigüedad + 0,30·premium − 0,02·antigüedad·premium, ¿cuánto cambia el saldo por un año más en un cliente premium y en uno que no lo es?
3. Los residuos forman un embudo y hay un punto con Cook de 2. ¿Qué corriges primero, por qué, y qué le reportas al usuario del modelo?
