# Evaluación y observabilidad de agentes

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo, que simula las corridas de un agente.

## La idea en una frase

Un agente no se prueba una vez: se prueba muchas tareas, muchas veces, y se mira por dentro. Sin eso, «mejoró» solo quiere decir «esta vez salió bien».

## Intuición

Dos cocineros compiten. Pruebas un plato de cada uno y gana el segundo. ¿Es mejor? Quizá sí, o quizá el primero tuvo un mal día. Para decidir los haces cocinar treinta platos distintos, cinco veces cada uno.

Aparecen cosas que un solo plato no muestra. Uno acierta el 80 % de las veces, pero **el mismo plato** le sale bien un día y mal al siguiente. Para una cena con amigos da igual. Para un restaurante es un problema.

Y cuando un plato falla, no basta con saber que falló. ¿Compró mal, midió mal o se le quemó? Una cámara en la cocina lo dice. En un agente, esa cámara es la **traza**.

## Definición formal

**Tarea:** entrada, entorno inicial y un verificador que dice si se cumplió. **Corrida:** una ejecución. **Traza:** la lista ordenada de pasos con entradas, salidas, herramientas, tokens, tiempo y errores.

**Tres niveles de evaluación:**

- **Resultado:** ¿se logró la tarea? Mejor si lo comprueba un programa sobre el estado final.
- **Trayectoria:** ¿el camino fue razonable? Pasos de más, herramientas equivocadas.
- **Componente:** el buscador, la extracción o el router, por separado.

**Medidas:**

- **Éxito:** promedio de los promedios por tarea.
- **pass^k:** probabilidad de acertar la misma tarea k veces **seguidas**: E[pᵏ].
- **Costo por acierto:** gasto total/tareas logradas.
- **Latencia:** mediana y percentil 95, nunca solo el promedio.

**Intervalo:** la unidad independiente es la **tarea**. Se remuestrean tareas completas con todas sus corridas (tema 3.7).

## Desarrollo paso a paso

**Paso 1. Definir éxito** con un verificador por tarea. Si dos personas no coinciden en si se logró, la tarea está mal escrita.

**Paso 2. Reunir 30 tareas reales,** con fáciles, difíciles y casos donde lo correcto es **no** actuar.

**Paso 3. Correr cada una cinco veces** en un entorno que se reinicia.

**Paso 4. Guardar la traza completa** de cada corrida, con la versión de prompt, modelo y herramientas.

**Paso 5. Reportar éxito con intervalo,** consistencia, costo por acierto y percentil 95 de tiempo.

**Paso 6. Leer trazas de las fallas** y clasificarlas por paso. Es donde sale la próxima mejora.

**Paso 7. Comparar versiones** en las mismas tareas, con la diferencia por tarea y su intervalo.

**Paso 8. Puerta de regresión.** Lo que antes salía siempre debe seguir saliendo.

**Paso 9. En producción,** revisar una muestra cada mes y volver las fallas nuevas tareas de prueba.

## Ejemplo resuelto con números

**pass^k a mano.** Dos tareas: una con p = 1 y otra con p = 0,6.

- Éxito promedio: 80 %.
- pass^4 = (1 + 0,6⁴)/2 = (1 + 0,13)/2 = **56 %**.

El promedio dice «cuatro de cinco». La segunda tarea, en la práctica, no es confiable.

**Un agente que revisa informes,** en dos versiones. B busca mejor las normas. 30 tareas, cinco corridas:

| | Versión A | Versión B |
|---|---|---|
| Éxito | 83 % [77 a 89] | 86 % [79 a 92] |
| Las cinco veces bien | 43 % | 53 % |
| Costo por acierto | USD 0,085 | USD 0,084 |
| Percentil 95 de tiempo | 21 s | 22 s |

**B menos A: +3 puntos, con intervalo de −5 a +11.** No alcanza para afirmar que mejoró.

Como esto es una simulación, sabemos la verdad: A acierta 79 % y B 84 %. **B sí es mejor**, y la prueba no pudo mostrarlo. «No se demostró» no es «son iguales».

**La trampa de medir una vez.** ¿Qué tan seguido la versión peor empata o gana?

| Corridas por tarea | A empata o gana |
|---|---|
| 1 | **38 %** |
| 5 | 17 % |
| 20 | 2 % |

Con una sola corrida, más de un tercio de las veces te quedas con la peor.

**Consistencia.** A acierta 79 % una vez, 43 % cuatro veces seguidas y 23 % ocho veces. Es el mismo patrón que reportó [τ-bench](https://arxiv.org/abs/2406.12045) en agentes de atención al cliente: en comercio minorista, el mejor de entonces quedaba por debajo de 25 % con ocho intentos.

**Las trazas.** De 25 fallas de A, 12 ocurren al **buscar la norma** y 7 al calcular. Ahí está el trabajo, y no en cambiar de modelo.

**En producción.** El éxito baja de 85 % a 75 %. Revisando 50 casos al mes lo notas la mitad de las veces; con 100, el 79 %; con 200, el 97 %.

## En Python

```python
import json
import numpy as np
rng = np.random.default_rng(8)

# Un agente que revisa informes: cada tarea pasa por cinco pasos y puede fallar en cualquiera
PASOS = ["leer", "buscar norma", "calcular", "redactar", "verificar"]
FALLA = {"A": [.01, .10, .05, .03, .02], "B": [.01, .05, .05, .03, .02]}         # B busca mejor las normas
T = 30; dif = rng.beta(1.2, 2.2, T)              # 30 tareas, unas fáciles y otras muy difíciles
def corrida(t, v):
    """Una ejecución completa: éxito, costo en dólares, segundos y traza."""
    traza = []
    for paso, f in zip(PASOS, FALLA[v]):
        bien = bool(rng.random() > f*(.3 + 3*dif[t]))
        tok, seg = int(rng.gamma(4, 500*(1 + dif[t]))), round(rng.lognormal(1, .5), 1)
        traza.append({"paso": paso, "tokens": tok, "seg": seg, "ok": bien})
        if not bien: break
    return int(bien), sum(x["tokens"] for x in traza)*6e-6, sum(x["seg"] for x in traza), traza
R = {v: [[corrida(t, v) for _ in range(5)] for t in range(T)] for v in "AB"}
campo = lambda v, j: np.array([[c[j] for c in f] for f in R[v]], float); ex = {v: campo(v, 0) for v in "AB"}

# 1. Éxito con intervalo (se remuestrean TAREAS, no corridas), consistencia, costo y tiempo
def ic(x, B=4000): return np.quantile(x[rng.integers(0, len(x), (B, len(x)))].mean(1), [.025, .975])
for v in "AB":
    m, usd, s = ex[v].mean(1), campo(v, 1).sum()/ex[v].sum(), np.quantile(campo(v, 2), [.5, .95])
    lo, hi = ic(m); print(f"versión {v}: éxito {m.mean():.0%} [{lo:.0%} a {hi:.0%}] · bien las 5 veces "
                          f"{ex[v].all(1).mean():.0%} · USD {usd:.3f} por acierto · P95 {s[1]:.0f} s")
d = ex["B"].mean(1) - ex["A"].mean(1); lo, hi = ic(d)
print(f"B menos A, tarea por tarea: {d.mean():+.0%} [{lo:+.0%} a {hi:+.0%}]")

# 2. ¿Qué tan seguido la versión peor empata o gana?
P = {v: np.array([np.mean([corrida(t, v)[0] for _ in range(400)]) for t in range(T)]) for v in "AB"}
def gana_mal(k, n=20_000):
    a, b = (rng.binomial(k, P[v][:, None], (T, n)).sum(0) for v in "AB"); return np.mean(a >= b)
print(f"éxito verdadero: A {P['A'].mean():.0%}, B {P['B'].mean():.0%} · A empata o gana:",
      {f"{k} corridas": f"{gana_mal(k):.0%}" for k in (1, 5, 20)})
print("A acierta k veces seguidas:", {k: f"{np.mean(P['A']**k):.0%}" for k in (1, 2, 4, 8)})

# 3. Leer trazas: ¿en qué paso se cae?
F = [c[3] for f in R["A"] for c in f if not c[0]]
print("fallas de A por paso:", {p: sum(x[-1]["paso"] == p for x in F) for p in PASOS})
print("una traza:", json.dumps(next(x for x in F if len(x) == 2), ensure_ascii=False))

# 4. Puerta de regresión: tareas que antes salían siempre
fijas = np.flatnonzero(ex["A"].all(1)); caen = [int(t) for t in fijas if ex["B"][t].mean() < .8]
print(f"{len(fijas)} tareas que A resolvía las 5 veces; con B bajan de 80 %: {caen}")

# 5. En producción: ¿cuántos casos revisar al mes para notar que el éxito bajó de 85 % a 75 %?
def se_nota(n):
    lim = np.quantile(rng.binomial(n, .85, 100_000), .05); return np.mean(rng.binomial(n, .75, 100_000) < lim)
print("casos revisados → se nota:", {n: f"{se_nota(n):.0%}" for n in (50, 100, 200, 300)})
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Las tareas representan el uso real.** Un conjunto escrito por el equipo suele ser más fácil. Agrega casos de producción cada mes.
- **Corridas independientes.** Si el agente guarda memoria entre corridas, la segunda no es una repetición. Reinicia el entorno.
- **Conjunto gastado.** Después de 20 ajustes mirando las mismas 30 tareas, las estás memorizando. Guarda otras 30 que solo se miran al final.
- **El proveedor cambia el modelo.** Fija la versión, y si no se puede, corre la evaluación cada semana.
- **Trazas con datos sensibles.** Enmascara antes de guardar y define cuánto tiempo se conservan.

## Comparación con alternativas

| Evaluador | A favor | En contra |
|---|---|---|
| **Programa** | exacto, barato | solo lo verificable |
| Juez LLM (14.5) | escala a texto libre | sesgos |
| Experto | el de referencia | caro, lento |
| Señales de uso | gratis | llegan tarde y sesgadas |

Regla práctica: programa donde se pueda, juez donde no, y experto sobre una muestra para vigilar a los dos.

## En minería y cemento

- **Asistente de turno.** Las tareas salen del cuaderno de novedades: «¿qué se hizo la última vez que subió la presión del filtro?». Éxito es citar el registro correcto.
- **Casos de no actuar.** Si le piden cambiar un punto de consigna, lo correcto es negarse y derivar. Esa tarea va en el conjunto.
- **Costo de fallar distinto por tarea.** Un repuesto mal identificado para una parada no pesa igual que un resumen flojo.

## En banca

- **Agente de validación.** Éxito verificable: el Gini que reporta coincide con el recalculado, y cada norma citada existe y dice eso.
- **Evidencia.** Trazas guardadas, versión fija y conjunto de prueba documentado son lo que un comité puede revisar.
- **Consistencia antes que promedio.** Un agente que da dos conclusiones distintas al mismo expediente no pasa, aunque acierte seguido.

## Errores comunes

1. **Medir una vez** y declarar que mejoró.
2. **Contar corridas como si fueran tareas:** 150 corridas de 30 tareas no son 150 datos.
3. **Reportar solo el promedio** de latencia y costo.
4. **Evaluar solo el resultado** y no mirar trazas.
5. **Sin casos de negarse o derivar.**
6. **Ajustar y reportar** con las mismas tareas.

## Práctica guiada

Monta una evaluación de 30 tareas con cinco repeticiones y reporta éxito, costo y varianza.

1. Escribe 30 tareas de tu agente con su verificador. Seis de negarse o derivar.
2. Corre el código y sube a 100 tareas con dos corridas cada una. ¿El intervalo es más corto que con 30 y cinco?
3. Agrega a la traza la versión del prompt y del modelo.
4. Clasifica a mano 20 fallas reales por paso.
5. Escribe la puerta: qué debe cumplirse para reemplazar la versión actual.

Quedó bien si puedes decir cuántas tareas necesitas para notar una mejora de 5 puntos.

## Preguntas de entrevista técnica

**1. ¿Cómo comparas dos versiones de un agente?** Mismas tareas, varias corridas, diferencia por tarea e intervalo remuestreando tareas.

**2. ¿Qué es pass^k y por qué importa?** La probabilidad de acertar k veces seguidas. Mide confiabilidad, que el promedio esconde.

**3. ¿Qué guardas en una traza?** Entradas, salidas, herramienta y argumentos, tokens, tiempo, errores y versiones.

**4. ¿Más tareas o más corridas?** Casi siempre más tareas: la variación entre tareas domina. Corridas suficientes para medir consistencia.

## Dónde profundizar en tu cuaderno

- *AI Engineering* y *Building applications with AI Agents.pdf*, en tu cuaderno 14: por sus títulos, para evaluación y operación.
- Conviene agregar: el artículo de [τ-bench](https://arxiv.org/abs/2406.12045).

## Comprueba que lo entendiste

1. Una tarea sale bien 3 de 5 veces. ¿Cuál es, más o menos, la probabilidad de tres aciertos seguidos?
2. B gana por 4 puntos con intervalo de −3 a +11. ¿Qué escribes en el informe?
3. ¿Por qué el intervalo se calcula remuestreando tareas y no corridas?
