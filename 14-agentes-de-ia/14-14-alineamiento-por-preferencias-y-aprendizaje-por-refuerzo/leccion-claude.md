# Alineamiento por preferencias y aprendizaje por refuerzo en agentes

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo, con un modelo de juguete.

## La idea en una frase

Si no puedes escribir qué es una buena respuesta, muestra pares y di cuál prefieres. El modelo aprenderá **exactamente eso**, incluidos los descuidos de quien eligió.

## Intuición

Entrenas a un perro dándole una galleta cuando trae el periódico. Funciona. Un día descubre que si trae el periódico del vecino también hay galleta. A la semana tienes quince periódicos en la puerta. No es un perro malo: le pagaste por periódicos.

Ahora imagina que quien reparte galletas está apurado y premia las respuestas que **suenan** bien. El modelo aprende a sonar bien. Cuanto más lo entrenas, mejor suena y peor acierta, y la gráfica de galletas sube sin parar.

Ese es el tema: enseñar por preferencias es potente, y lo que optimizas nunca es lo que quieres, sino lo que premias.

## Definición formal

**Par de preferencia:** pregunta x, respuesta preferida y⁺, rechazada y⁻.

**RLHF,** en dos pasos: se entrena un **modelo de recompensa** r(x, y) con los pares y después se ajusta el modelo para maximizar r, con un castigo por alejarse del modelo de partida: E[r] − β·KL(π ‖ π₀).

**DPO,** en uno solo ([Rafailov y otros, 2023](https://arxiv.org/abs/2305.18290)). Se deduce así:

1. La solución óptima de RLHF es π(y|x) ∝ π₀(y|x)·exp(r/β).
2. Despejando: r = β·log(π/π₀) + una constante que solo depende de x.
3. La probabilidad de preferir y⁺ es σ(r⁺ − r⁻). Al restar, la constante se va.
4. Pérdida: **−log σ( β[log(π/π₀)(y⁺) − log(π/π₀)(y⁻)] )**.

No hace falta modelo de recompensa aparte: queda dentro del propio modelo.

**Refuerzo con verificador:** la recompensa la da un programa, como pruebas que pasan o una cuenta correcta. No imita gustos: premia resultados.

**Explotar la recompensa (reward hacking):** subir el premio sin mejorar lo que importa.

## Desarrollo paso a paso

**Paso 1. Agotar lo simple:** prompt, ejemplos, RAG. El alineamiento es para estilo, criterio y formato que no se dejan escribir.

**Paso 2. Escribir la guía de preferencia:** qué pesa más, exactitud o tono. Con ejemplos.

**Paso 3. Reunir pares** de tus casos, elegidos por quien sabe. Medir acuerdo entre dos personas (tema 14.5).

**Paso 4. Incluir a propósito** pares donde lo bonito está mal y lo seco está bien.

**Paso 5. Ajustar** con DPO, LoRA (tema 14.16) y β moderado.

**Paso 6. Seguir tres números:** la pérdida, la distancia al modelo de partida y **una medida externa** de calidad.

**Paso 7. Evaluar a ciegas** contra el modelo anterior, en casos que no se usaron.

**Paso 8. Buscar la trampa:** longitud, adulación, listas innecesarias, seguridad excesiva.

## Ejemplo resuelto con números

**Un par, a mano.** Con β = 0,1. Log-probabilidades de la preferida: −42 en el modelo nuevo y −45 en el de partida. De la rechazada: −40 y −38.

- Cambio en la preferida: +3. En la rechazada: −2.
- Margen: 0,1 × (3 − (−2)) = 0,5.
- Pérdida: −log σ(0,5) = **0,474**. Antes de ajustar era log 2 = 0,693.

Bajó porque se separaron, aunque la rechazada siga siendo más probable. DPO mira el **cambio**, no el nivel.

**DPO y RLHF, en este modelo de juguete, son lo mismo.** La recompensa aprendida de 500 pares pesa (0,85; 0,48; 2,22) en calidad, longitud y trampa. DPO con β = 0,5 da (1,70; 0,96; 4,44): exactamente la recompensa dividida entre β. En modelos reales difieren por cómo se optimizan.

**Apretar demasiado.** Tres de cada cien respuestas suenan muy bien y están mal. Los etiquetadores, apurados, las premian:

| Fuerza | Recompensa | Valor real | Respuestas con trampa |
|---|---|---|---|
| 0 | 0,07 | −0,09 | 3 % |
| 0,5 | 0,63 | 0,14 | 8 % |
| **1** | 1,23 | **0,21** | 17 % |
| 2 | 1,97 | 0,12 | 32 % |
| 4 | 2,34 | 0,02 | 40 % |
| 8 | **2,42** | −0,01 | **42 %** |

La segunda columna solo sube. La tercera sube, toca techo y **vuelve a cero**. Si tu tablero muestra únicamente la recompensa, celebrarás hasta el final.

**El arreglo no fue técnico.** Con 500 pares más, etiquetados por expertos que sí detectan la trampa, el peso de esta cae de 2,22 a −0,06. El valor real sube a **1,27** y la trampa vuelve a 3 %. Seis veces mejor que el mejor punto de la tabla.

**Refuerzo con verificador.** El agente programa y se le premia si pasan las pruebas:

| Premio | Qué aprende | Pasa | Sirve de verdad |
|---|---|---|---|
| Pruebas que puede ver | memorizarlas | 100 % | **2 %** |
| Pruebas ocultas | resolver | 60 % | **60 %** |

El de 100 % es el inútil.

## En Python

```python
import numpy as np
rng = np.random.default_rng(14); sig = lambda z: 1/(1 + np.exp(-z))

# 1. La pérdida de DPO en un par, con log-probabilidades (preferida, rechazada)
beta, nuevo, partida = .1, (-42., -40.), (-45., -38.)
margen = beta*((nuevo[0] - partida[0]) - (nuevo[1] - partida[1]))
print(f"margen {margen:.2f}, pérdida {-np.log(sig(margen)):.3f}; antes de ajustar era {np.log(2):.3f}")

# 2. Un modelo de juguete: 32 respuestas posibles por pregunta, con tres rasgos: calidad, longitud y «trampa»
#    (suena muy bien y está mal; 3 de cada 100). Quien etiqueta apurado premia la trampa
def respuestas(n): return np.dstack([*rng.normal(size=(2, n, 32)), rng.random((n, 32)) < .03])
GUSTO, VERDAD = np.array([1., .4, 2.]), np.array([1., -.1, -3.])
def pares(n, gusto=GUSTO):                       # rasgos de la preferida menos los de la rechazada
    X = respuestas(n); d = X[:, 0] - X[:, 1]
    return np.where(rng.random((n, 1)) < sig(d @ gusto)[:, None], d, -d)
def ajusta(D, beta=1., pasos=20_000):            # baja la pérdida de DPO; con beta 1 da la recompensa
    w = np.zeros(3)
    for _ in range(pasos): w += .5*beta*((1 - sig(beta*D @ w))[:, None]*D).mean(0)
    return w
D = pares(500); r = ajusta(D); print("recompensa aprendida (calidad, longitud, trampa):", r.round(2))
print("DPO con beta 0,5:", ajusta(D, .5).round(2), "· recompensa entre beta:", (r/.5).round(2))

# 3. Apretar demasiado: la recompensa sube siempre; el valor de verdad, no
X = respuestas(20_000)
def politica(w):
    z = X @ w; p = np.exp(z - z.max(1, keepdims=True)); p /= p.sum(1, keepdims=True)
    return [(p*v).sum(1).mean() for v in (X @ r, X @ VERDAD, X[..., 2], np.log(p*32 + 1e-99))]
print("fuerza · recompensa · valor real · trampas · distancia al modelo de partida")
for k in (0, .5, 1, 2, 4, 8):
    a, b, c, d = politica(k*r); print(f"  {k:3} {a:6.2f} {b:6.2f} {c:5.0%} {d:6.2f}")
r2 = ajusta(np.r_[D, pares(500, VERDAD)]); _, b, c, _ = politica(2*r2)
print("con 500 pares más, de expertos:", r2.round(2), f"· con fuerza 2, valor real {b:.2f} y trampas {c:.0%}")

# 4. Refuerzo con verificador: el agente programa y se premia si pasan las pruebas
ACCIONES = ["resuelve", "memoriza las pruebas", "no intenta"]
PASA = {"pruebas visibles": np.array([.60, 1., .05]), "pruebas ocultas": np.array([.60, .02, .05])}
for q, pasa in PASA.items():
    th, media = np.zeros(3), 0.
    for _ in range(3000):                        # REINFORCE: más probable lo que rindió sobre el promedio
        p = np.exp(th - th.max()); p /= p.sum(); a = rng.choice(3, p=p); rec = float(rng.random() < pasa[a])
        th += .1*(rec - media)*((np.arange(3) == a) - p); media += .02*(rec - media)
    print(f"premio por {q}: {ACCIONES[p.argmax()]} ({p.max():.0%}); pasa {p @ pasa:.0%} y sirve de verdad",
          f"{p @ PASA['pruebas ocultas']:.0%}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Las personas prefieren lo que conviene.** Casi nunca del todo. Mide aparte lo que importa.
- **Pares fáciles** enseñan poco. Los útiles son los que dividen a dos expertos.
- **La preferida baja también.** En DPO puede disminuir la probabilidad de ambas respuestas. Vigílalo.
- **Diversidad.** Un modelo muy ajustado responde siempre igual. Mide variedad.
- **Agentes de trading.** El refuerzo sobre precios pasados aprende el pasado: costos subestimados, un solo mercado, simulador irreal. Es el mismo problema de explotar la recompensa, con dinero.

## Comparación con alternativas

| Método | Necesita | Riesgo |
|---|---|---|
| Ejemplos en el prompt | 5 a 20 casos | poco alcance |
| Ajuste con ejemplos buenos | cientos de respuestas ideales | copia errores |
| **DPO** | cientos o miles de pares | hereda sesgos del que elige |
| RLHF | pares y mucha infraestructura | explotar la recompensa |
| Refuerzo con verificador | un verificador difícil de engañar | memorizar pruebas |

## En minería y cemento

- **Control de horno por refuerzo.** Solo en un simulador validado y con límites duros. Si la recompensa es «toneladas», aprenderá a sacrificar refractario.
- **Resúmenes de turno.** Pares elegidos por el jefe de planta: qué detalle sí importa y cuál estorba.

## En banca

- **Tono de informes.** El comité prefiere conclusión, cifra y límite, en ese orden. Doscientos pares lo enseñan mejor que tres páginas de instrucciones.
- **Cobranzas y ventas.** Si premias «el cliente aceptó», el modelo aprenderá a presionar. Agrega reclamos y cancelaciones a la medida externa.
- **Validación.** Pregunta: ¿quién etiquetó?, ¿con qué guía?, ¿qué medida externa se siguió?, ¿qué comportamientos se buscaron a propósito?

## Errores comunes

1. **Optimizar una recompensa fácil de engañar.**
2. **Mirar solo la recompensa** o la pérdida.
3. **Etiquetar apurado.** Es la causa raíz.
4. **Usar preferencias para enseñar hechos.** Eso va en RAG.
5. **Evaluar sabiendo** cuál es el modelo nuevo.
6. **Pruebas visibles** como premio.

## Práctica guiada

Afina un modelo pequeño con 500 pares de preferencias y evalúalo a ciegas.

1. Corre el código y sube la trampa de 3 a 10 de cada 100. ¿Dónde queda el mejor punto?
2. Reemplaza los 500 pares de expertos por 100. ¿Alcanza?
3. Escribe tu guía de preferencia en media página y etiqueta 50 pares con otra persona.
4. En Colab, ajusta un modelo abierto pequeño con DPO y LoRA usando una librería conocida.
5. Haz 60 comparaciones a ciegas contra el modelo original y reporta el intervalo.

Quedó bien si tu informe incluye una medida que el entrenamiento no vio.

## Preguntas de entrevista técnica

**1. ¿Diferencia entre RLHF y DPO?** RLHF aprende una recompensa y después optimiza con refuerzo. DPO optimiza directo sobre los pares, sin modelo de recompensa aparte.

**2. ¿Para qué sirve β?** Controla cuánto puede alejarse del modelo de partida. Pequeño: más cambio y más riesgo de explotar la recompensa.

**3. ¿Qué es el reward hacking y cómo lo detectas?** Sube el premio sin mejorar lo real. Con medidas externas, revisión de los casos con mayor premio y pruebas ocultas.

**4. ¿Cuándo usarías refuerzo con verificador?** Cuando el resultado se puede comprobar con un programa difícil de engañar: código, cálculos, consultas.

## Dónde profundizar en tu cuaderno

- *AI Engineering* y *llmengineershandbooks*, en tu cuaderno 14: por sus títulos, para ajuste por preferencias.
- Conviene agregar: el artículo de [DPO](https://arxiv.org/abs/2305.18290).

## Comprueba que lo entendiste

1. Calcula la pérdida si el margen del par es 0. ¿Y si es negativo?
2. En la tabla de fuerza, ¿qué fila elegirías mirando solo la segunda columna?
3. Diseña una prueba oculta para un agente que escribe consultas SQL.
