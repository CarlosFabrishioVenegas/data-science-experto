# Probabilidad condicional y teorema de Bayes

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

El teorema de Bayes dice cómo cambiar una creencia cuando llega evidencia: se parte de lo frecuente que era algo y se multiplica por cuánto más probable es la evidencia si ese algo es cierto.

## Intuición

Suena la alarma de vibración de un molino. ¿Está fallando? La mayoría contesta con la calidad de la alarma: «acierta el 95 % de las veces, así que sí». Falta una pregunta: ¿cada cuánto falla un molino en un turno cualquiera? Si es una vez en mil, de cada mil turnos hay una falla que la alarma detecta y unas veinte alarmas por ruido. Lo más probable es que sea ruido.

No es que la alarma sea mala. Es que lo que busca es raro. Ese es el error más común al leer probabilidades: olvidar la frecuencia de base.

La salida tampoco es ignorarla. Una alarma lleva la probabilidad de 1 en 1 000 a 1 en 22. Una segunda señal independiente la lleva a casi la mitad. Las evidencias se acumulan.

## Definición formal

**Probabilidad condicional:** P(A | B) = P(A ∩ B) / P(B), con P(B) > 0.

**Regla del producto:** P(A ∩ B) = P(A | B) · P(B).

**Probabilidad total:** si H₁, …, Hₖ cubren todos los casos sin repetirse, P(E) = Σᵢ P(E | Hᵢ) · P(Hᵢ).

**Bayes:** P(H | E) = P(E | H) · P(H) / P(E)

**En odds:** odds(H | E) = odds(H) · LR, con LR = P(E | H) / P(E | no H), la razón de verosimilitud.

**Independencia condicional:** A y B son independientes dado C si P(A ∩ B | C) = P(A | C) · P(B | C). No implica ni es implicada por la independencia a secas.

## Desarrollo paso a paso

**Paso 1. Deducir Bayes.** Escribe la intersección de dos maneras: P(H | E)·P(E) = P(E | H)·P(H). Despeja P(H | E).

**Paso 2. Pasar a odds.** Escribe Bayes para H y para «no H» y divide. P(E) se cancela:

P(H | E) / P(no H | E) = [P(H) / P(no H)] · [P(E | H) / P(E | no H)]

La forma en odds separa dos cosas: lo que ya creías y lo que dice la evidencia. LR = 1 no informa. LR = 10 multiplica los odds por diez.

**Paso 3. Encadenar evidencias.** Si E₁ y E₂ son independientes dado H y dado «no H», se multiplican sus LR. En logaritmos, se suman:

ln odds final = ln odds inicial + ln LR₁ + ln LR₂

Esta suma es la base de Naive Bayes, del WoE y de la regresión logística.

**Paso 4. Usar tablas de frecuencias.** Para no confundirse, imagina un millón de casos y cuéntalos. Es Bayes sin fórmulas.

**Paso 5. Revisar la independencia.** Dos alarmas conectadas al mismo sensor no son dos evidencias. Si se equivocan juntas, multiplicar sus LR exagera la certeza.

## Ejemplo resuelto con números

**Alerta de fraude.** 1 de cada 1 000 transacciones es fraude. La regla detecta 95 % de los fraudes y se dispara en 2 % de las legítimas.

Un millón de transacciones:

|  | Alerta | Sin alerta | Total |
|---|---|---|---|
| Fraude | 950 | 50 | 1 000 |
| Legítima | 19 980 | 979 020 | 999 000 |
| Total | 20 930 | 979 070 | 1 000 000 |

- P(fraude | alerta) = 950 / 20 930 = **4,5 %**.
- De cada 22 alertas, 21 son falsas.

**En odds.** Inicial: 0,001/0,999 = 0,001001. LR = 0,95/0,02 = 47,5. Final: 0,04755, que es 4,5 %.

**Segunda señal.** Otra revisión acierta en 90 % de los fraudes y se equivoca en 5 % de los legítimos. LR = 18. Odds: 0,04755 · 18 = 0,856, es decir **46 %**.

Si la segunda sale negativa, LR = 0,10/0,95 = 0,105 y la probabilidad baja a 0,5 %.

**Cuando los errores se comparten.** Si la mitad de las veces ambas señales se equivocan por la misma causa, dos alertas dan 7,8 % y no 46 %. La segunda señal casi no agregó nada.

**En crédito.** Un tramo tiene 30 % de los malos y 10 % de los buenos. LR de malo = 3. Un cliente con PD inicial de 5 % pasa a 13,6 %. El WoE del tramo es ln(0,10/0,30) = −1,10: el mismo LR, en logaritmo y del lado de los buenos.

## En Python

```python
import numpy as np

# Una alerta de fraude: prevalencia, sensibilidad y falsos positivos
prev, sens, fp = 0.001, 0.95, 0.02
p_alerta = sens * prev + fp * (1 - prev)
print(f"P(alerta) = {p_alerta:.5f} | P(fraude | alerta) = {sens * prev / p_alerta:.4f}")
N = 1_000_000
print("de un millón:", round(N * prev * sens), "fraudes detectados y",
      round(N * (1 - prev) * fp), "alertas falsas")

# En odds: prior por razón de verosimilitud
def actualizar(p, lr):
    o = p / (1 - p) * lr
    return o / (1 + o)
p1 = actualizar(prev, sens / fp)
p2 = actualizar(p1, 0.90 / 0.05)                       # segunda revisión, independiente
print(f"tras la alerta {p1:.4f} | tras una segunda señal positiva {p2:.4f}")
print(f"si la segunda sale negativa {actualizar(p1, 0.10 / 0.95):.4f}")

# ¿Y si las dos pruebas se equivocan juntas? Simulación
rng = np.random.default_rng(0)
n = 20_000_000
fraude = rng.random(n) < prev
comun = rng.random(n) < 0.5                            # la mitad de los errores comparte causa
u1 = rng.random(n); u2 = np.where(comun, u1, rng.random(n))
a1 = np.where(fraude, u1 < sens, u1 < fp)
a2 = np.where(fraude, u2 < 0.90, u2 < 0.05)
print(f"dos alertas con errores compartidos: {fraude[a1 & a2].mean():.4f}")

# El WoE es la razón de verosimilitud en logaritmos
print("30 % de los malos y 10 % de los buenos en un tramo: WoE", round(np.log(0.10 / 0.30), 3))
print("PD de 5 % pasa a", round(actualizar(0.05, 0.30 / 0.10), 4))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La frecuencia de base corresponde a tu población.** La tasa de fraude en comercio electrónico no es la de cajeros. Usa la del grupo al que aplicas la regla.
- **Sensibilidad y falsos positivos no cambian.** Si el defraudador aprende, la sensibilidad cae. Vuelve a medir.
- **Independencia condicional.** Compara la frecuencia con que ambas señales fallan juntas con el producto de sus errores. Si es mucho mayor, no son independientes.
- **Prior cero.** Si asignas probabilidad 0 a algo, ninguna evidencia lo cambia. Reserva el cero para lo imposible.
- **Selección.** Si solo miras casos que ya tuvieron alerta, todas las probabilidades son condicionales a eso.

## Comparación con alternativas

| Forma | Conviene cuando |
|---|---|
| Fórmula de Bayes | una sola evidencia |
| Tabla de frecuencias | hay que explicarlo a otra persona |
| Odds y LR | se acumulan varias evidencias |
| Naive Bayes | muchas evidencias, independencia aproximada |
| Regresión logística | las evidencias se correlacionan y hay datos para ajustarlas |
| Red bayesiana | se conoce la estructura de dependencias |

## En minería y cemento

- **Inspección.** Una alarma con 95 % de sensibilidad en un equipo que casi no falla produce sobre todo falsas alarmas. Antes de comprar otra, agrega una verificación independiente y barata.
- **Exploración.** Una anomalía geofísica cambia los odds de encontrar mineral, pero parte de una base muy baja. Varias señales de origen distinto valen más que una muy precisa.

## En banca

- **WoE y scorecards.** El puntaje es una suma de logaritmos de razones de verosimilitud sobre los odds de la población. Es Bayes escrito en puntos.
- **Reglas en serie.** Una regla barata filtra y una revisión cara confirma. El orden baja costos sin perder detección, si los errores no se comparten.
- **Lavado de activos.** Prevalencia muy baja: el valor de una alerta depende más de los falsos positivos que de la sensibilidad.
- **Comunicación al comité.** Di «de 100 alertas, 5 son fraude», no «la regla acierta el 95 %».

## Errores comunes

1. **Confundir P(alerta | fraude) con P(fraude | alerta).** Es la falacia del fiscal.
2. **Olvidar la frecuencia de base.**
3. **Multiplicar evidencias que dependen entre sí.**
4. **Decir «el modelo acierta 95 %»** sin aclarar en cuál de los dos grupos.
5. **Creer que independencia implica independencia condicional.** Dos síntomas independientes pueden volverse dependientes al saber el diagnóstico, y al revés.
6. **Usar como prior la tasa de la muestra balanceada** con que se entrenó el modelo.

## Práctica guiada

Calcula la precisión de una alerta de fraude con 0,1 % de prevalencia y el efecto de una segunda verificación.

1. Arma la tabla del millón de casos a mano.
2. Repite con prevalencias de 0,01 %, 1 % y 10 %. Grafica la precisión.
3. Agrega la segunda verificación independiente y calcula cuántos casos llegan a revisión.
4. Ponle costo: S/ 6 por revisión y S/ 400 por fraude no detectado. ¿Qué diseño conviene?
5. Simula errores compartidos en 0, 25, 50 y 75 % y mide la precisión final.

Quedó bien si puedes explicar el resultado del paso 5 sin fórmulas.

## Preguntas de entrevista técnica

**1. Una prueba con 99 % de sensibilidad y 99 % de especificidad sale positiva. La enfermedad afecta a 1 de 1 000. ¿Cuál es la probabilidad?** Cerca de 9 %: 0,99 verdaderos contra 9,99 falsos por cada mil.

**2. ¿Qué es una razón de verosimilitud?** Cuántas veces más probable es la evidencia si la hipótesis es cierta que si es falsa. Multiplica los odds.

**3. ¿Qué relación tiene la regresión logística con Bayes?** Es la misma suma de evidencias en escala logarítmica, con pesos ajustados para corregir que las evidencias se repiten.

**4. ¿Por qué Naive Bayes da probabilidades tan extremas?** Porque multiplica evidencias correlacionadas como si fueran independientes. El orden suele ser bueno; la probabilidad, no.

## Dónde profundizar en tu cuaderno

- *275 - A Basic Course in Probability Theory (2016) - Bhattacharya y Waymire*: por su título, para la formalización.
- *28 - The Drunkard's Walk - Leonard Mlodinow*: por su título, para la intuición.

## Comprueba que lo entendiste

1. Con 2 % de fraude y la misma regla del ejemplo, ¿cuál es la precisión? ¿Y tras la segunda señal?
2. Deriva la forma en odds a partir de la fórmula de Bayes.
3. Tienes dos alertas que se alimentan de la misma base de datos con errores. ¿Qué medirías antes de combinarlas?
