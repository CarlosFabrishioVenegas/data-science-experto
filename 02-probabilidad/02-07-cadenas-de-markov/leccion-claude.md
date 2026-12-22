# Cadenas de Markov

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Una cadena de Markov describe algo que salta entre estados con probabilidades que solo dependen de dónde está ahora. Con una tabla de esas probabilidades puedes decir dónde estará en un año, cuánto tardará en llegar y si terminará cayendo.

## Intuición

Un camión puede estar operando, esperando o en reparación. Cada hora cambia o se queda. Para saber qué hará en la próxima hora te basta saber qué hace ahora: no importa cómo llegó ahí.

Esa simplificación, olvidar el pasado, es lo que hace posible el cálculo. También es su punto débil. Un camión recién reparado puede volver a fallar más que uno que nunca falló, aunque ambos estén «operando». Cuando eso pasa, no se tira el modelo: se agrega un estado, «recién reparado», y el olvido vuelve a ser razonable.

Un crédito se comporta igual: al día, con atraso leve, con atraso serio, castigado. La tabla mensual de pasos entre tramos ya la calculan todos los bancos. La cadena la pone a trabajar.

## Definición formal

**Propiedad de Markov:** P(Xₙ₊₁ = j | Xₙ = i, todo lo anterior) = P(Xₙ₊₁ = j | Xₙ = i) = pᵢⱼ.

**Matriz de transición P:** entradas no negativas y cada fila suma 1.

**Chapman-Kolmogorov:** las probabilidades a n pasos son Pⁿ. Si v es la distribución inicial (fila), a n pasos es v·Pⁿ.

**Clases de estados:** transitorio (puede no volver), recurrente (vuelve seguro) y absorbente (no sale, pᵢᵢ = 1).

**Distribución estacionaria:** π = π·P con Σπᵢ = 1. Si la cadena es irreducible y aperiódica, Pⁿ converge a π desde cualquier inicio.

**Cadena absorbente:** ordena los estados como P = [[Q, R], [0, I]]. La matriz fundamental es N = (I − Q)⁻¹.

- Nᵢⱼ: visitas esperadas a j empezando en i.
- Pasos esperados hasta la absorción: N·1.
- Probabilidad de terminar en cada absorbente: B = N·R.

## Desarrollo paso a paso

**Paso 1. Por qué Pⁿ.** Para ir de i a j en dos pasos hay que pasar por algún k: Σₖ pᵢₖ·pₖⱼ. Es la entrada (i, j) de P². Se repite.

**Paso 2. Por qué N = (I − Q)⁻¹.** Las visitas esperadas a j son la suma, sobre todos los pasos, de la probabilidad de estar en j: I + Q + Q² + … Esa serie es (I − Q)⁻¹, porque Qⁿ tiende a cero.

**Paso 3. Encontrar π.** π es un autovector por la izquierda de P con autovalor 1. Con pocos estados se resuelve el sistema a mano. Con muchos, se multiplica v·P hasta que deje de cambiar (método de la potencia). La velocidad depende del segundo autovalor: si es 0,35, el recuerdo del inicio se reduce a la tercera parte en cada paso.

**Paso 4. Estimar P.** El estimador de máxima verosimilitud es la frecuencia: pᵢⱼ estimada = nᵢⱼ / nᵢ. Su error estándar es √(p(1 − p)/nᵢ). Las filas con pocos casos son las más inciertas, y suelen ser las de peor riesgo.

**Paso 5. Probar homogeneidad.** ¿La matriz de este semestre es la del anterior? Se compara cada fila con una χ² de conteos observados contra esperados con la matriz conjunta.

**Paso 6. Probar memoria.** Compara pᵢⱼ entre quienes llegaron a i desde distintos lugares. Si difieren, amplía el estado.

## Ejemplo resuelto con números

**Cartera, matriz mensual:**

| De \ a | Al día | 1–30 | 31–90 | Castigo |
|---|---|---|---|---|
| Al día | 0,95 | 0,05 | 0 | 0 |
| 1–30 | 0,55 | 0,25 | 0,20 | 0 |
| 31–90 | 0,15 | 0,10 | 0,45 | 0,30 |
| Castigo | 0 | 0 | 0 | 1 |

**Dos meses a mano**, de al día a 31–90: el único camino es pasar por 1–30: 0,05 · 0,20 = 0,01. Con 1 000 clientes al día, 10 estarán en 31–90 en dos meses.

**Doce meses (P¹²):**

- Quien hoy está al día: 85,6 % al día, 6,1 % castigado.
- Quien hoy está en 31–90: 37,2 % al día, **59,2 % castigado**.

**Tiempo esperado hasta el castigo:** 143 meses desde al día, 123 desde 1–30, 63 desde 31–90. El último parece alto porque muchos se curan y tardan años en volver a caer. Un promedio así no describe a los que caen pronto.

**Equipo, matriz horaria.** Operando, en espera, en reparación, con π = (0,845; 0,085; 0,070). Se comprueba con la espera: entra 6 % de lo que opera y sale 60 % de lo que espera, así que π de espera = 0,1 · π de operando ✓. La disponibilidad de largo plazo es 84,5 %, sin importar cómo empezó el turno.

**¿Cambió la matriz?** Dos semestres. En 1–30, el paso a 31–90 sube de 20 % a 25 %. La prueba conjunta da χ² = 6,29 con 5 grados de libertad y p = 0,28. Con 200 casos en esa fila, la subida puede ser azar.

## En Python

```python
import numpy as np
from scipy.stats import chi2

# Estados: al día, 1-30, 31-90, castigo. Matriz mensual
P = np.array([[.95, .05, .00, .00],
              [.55, .25, .20, .00],
              [.15, .10, .45, .30],
              [.00, .00, .00, 1.0]])
P12 = np.linalg.matrix_power(P, 12)
print("a 12 meses desde al día:", P12[0].round(4), "| desde 31-90:", P12[2].round(4))

# Destino final y tiempo hasta el castigo: matriz fundamental
Q = P[:3, :3]; N = np.linalg.inv(np.eye(3) - Q)
print("meses esperados hasta el castigo:", N.sum(axis=1).round(1))

# Sin estado absorbente: distribución estacionaria de un equipo (operando, espera, reparación)
E = np.array([[.90, .06, .04], [.50, .40, .10], [.60, .00, .40]])
w, V = np.linalg.eig(E.T); pi = np.real(V[:, np.argmax(np.real(w))]); pi /= pi.sum()
print("estacionaria:", pi.round(4), "| comprobación:", (pi @ E).round(4))
print("velocidad: segundo autovalor", np.sort(np.abs(w))[-2].round(3))

# Estimar P con conteos y probar si dos semestres tienen la misma matriz
A = np.array([[950, 50, 0], [110, 50, 40], [15, 10, 75]])
B = np.array([[930, 70, 0], [100, 50, 50], [10, 10, 80]])
Pa, Pb, Pt = (M / M.sum(1, keepdims=True) for M in (A, B, A + B))
print("fila 1-30: semestre 1", Pa[1], "semestre 2", Pb[1])
esperado = lambda M: (M.sum(1, keepdims=True) * Pt)[Pt > 0]
g = sum(((M[Pt > 0] - esperado(M)) ** 2 / esperado(M)).sum() for M in (A, B))
gl = sum((Pt[i] > 0).sum() - 1 for i in range(3))
print(f"chi2 = {g:.2f} con {gl} grados de libertad, p = {chi2.sf(g, gl):.3f}")

# ¿Hay memoria? Probabilidad de empeorar según de dónde se viene
rng = np.random.default_rng(1)
viene_de_atraso, mejora = rng.random(20_000) < 0.4, rng.random(20_000)
recae = mejora < np.where(viene_de_atraso, 0.12, 0.04)
print(f"recae quien venía de atraso {recae[viene_de_atraso].mean():.3f}, "
      f"quien siempre estuvo al día {recae[~viene_de_atraso].mean():.3f}")
```

En la última línea, quien viene de un atraso recae 11,4 % de las veces, contra 4,2 % de quien siempre estuvo al día. «Al día» son dos estados distintos.

## Supuestos, casos límite y cómo diagnosticarlos

- **Homogeneidad en el tiempo.** Hay meses mejores y años peores. Usa matrices por periodo o condicionadas a la economía. Multiplicar doce veces la matriz de diciembre exagera.
- **Sin memoria.** Prueba del paso 6. Los remedios: más estados o modelos semimarkovianos, donde importa el tiempo en el estado.
- **Población cerrada.** Los créditos nuevos entran y los cancelados salen. Agrega «cancelado» como estado absorbente o la mora saldrá inflada.
- **Pasar de anual a mensual.** La raíz doceava de una matriz puede dar entradas negativas. Se trabaja con generadores en tiempo continuo (tema 10.11).
- **Periodicidad.** Si la cadena alterna entre dos grupos de estados, Pⁿ no converge, aunque π exista.
- **Celdas en cero.** Cero observado no es cero posible. Suaviza con un prior de Dirichlet si importa.

## Comparación con alternativas

| Modelo | Conviene cuando |
|---|---|
| Cadena de Markov | pocos estados, interesa el flujo de la cartera |
| Tasas de paso simples | seguimiento mensual, sin proyecciones largas |
| Supervivencia | importa cuándo ocurre un evento y con qué variables |
| Logística multinomial por estado | la transición depende del cliente |
| Tiempo continuo | cambios en cualquier momento, varios horizontes |
| Modelo oculto de Markov | el estado real no se observa |

## En minería y cemento

- **Disponibilidad.** Con la matriz de estados de un equipo obtienes la disponibilidad y el efecto de acelerar la reparación: sube la probabilidad de salir de «reparación» y recalcula π.
- **Desgaste por niveles.** Estados de condición (1 a 5) con inspección mensual. N dice cuántos meses quedan en promedio y ayuda a fijar cuándo intervenir.

## En banca

- **PD multiperiodo.** La columna de default de Pᵏ da la PD acumulada a k periodos. Es la base de las curvas de NIIF 9 (tema 10.9).
- **Cobranza.** Las tasas de paso y N dimensionan gestores y priorizan tramos (tema 12.14).
- **Migración de calificaciones** en cartera corporativa, con matrices anuales.
- **Validación.** Proyecta con la matriz de hace un año y compara con lo ocurrido por estado. Revisa homogeneidad, memoria, tratamiento de cancelados y filas con pocos casos.

## Errores comunes

1. **Multiplicar matrices mensuales sin revisar si son estables en el tiempo.**
2. **Olvidar a los que salen.** Sin ellos las filas no suman lo que deberían.
3. **Leer π cuando hay un estado absorbente.** A largo plazo todos terminan ahí; lo útil es N.
4. **Usar el tiempo medio hasta el castigo como si fuera típico.** La distribución tiene cola muy larga.
5. **Confundir filas con columnas** al multiplicar. Con estados en filas se usa v·P.
6. **Agregar estados sin datos.** Con 20 estados y pocas observaciones, la matriz es ruido.

## Práctica guiada

Construye una matriz de tramos de atraso, proyéctala 12 meses y compárala con lo observado.

1. Simula 10 000 créditos durante 24 meses con la matriz del ejemplo, más un estado «cancelado».
2. Estima P con los primeros 12 meses y sus errores estándar.
3. Proyecta los 12 siguientes y compara por estado.
4. Agrega memoria: quien se curó recae el triple. Repite y mide el error de la proyección.
5. Divide «al día» en dos estados y comprueba si el error baja.

Quedó bien si el paso 5 recupera la precisión del paso 3.

## Preguntas de entrevista técnica

**1. ¿Qué es la propiedad de Markov?** Que, sabiendo el presente, el pasado no agrega información sobre el futuro.

**2. ¿Cómo calculas la probabilidad de llegar a default en 24 meses?** Con default absorbente, la entrada correspondiente de P²⁴, o multiplicando matrices distintas si cambian en el tiempo.

**3. ¿Cuándo existe una única distribución estacionaria?** Cuando todos los estados se comunican. Para que además Pⁿ converja, no debe haber periodicidad.

**4. Tus proyecciones subestiman la mora de largo plazo. ¿Qué revisas?** Memoria (curados que recaen), cambio de la economía, cartera nueva más riesgosa y cancelaciones mal tratadas.

## Dónde profundizar en tu cuaderno

- *275 - A Basic Course in Probability Theory (2016) - Bhattacharya y Waymire*: por su título, para la teoría.
- *32 - Foundations of Modern Probability - Olav Kallenberg*: por su título, para un tratamiento avanzado.

## Comprueba que lo entendiste

1. Calcula a mano la probabilidad de pasar de 1–30 a castigo en exactamente dos meses.
2. Con la matriz del equipo, ¿cuánto sube la disponibilidad si la salida de reparación pasa de 0,60 a 0,80?
3. ¿Qué estado agregarías a una cartera de tarjetas para que la propiedad de Markov sea razonable, y con qué prueba lo justificas?
