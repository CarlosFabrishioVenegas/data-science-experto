# Preentrenamiento de lenguaje: BERT, GPT y T5

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Un modelo de lenguaje aprende tapando partes del texto y adivinándolas. Según **qué** tape, sirve para entender (BERT), para escribir (GPT) o para convertir un texto en otro (T5).

## Intuición

Tres formas de aprender un idioma con un libro:

- **Llenar huecos.** «El horno ___ por falta de carga». Miras lo de antes y lo de después. Así aprende BERT. Termina siendo buen lector.
- **Continuar la frase.** Lees «El horno paró por…» y sigues. Nunca ves lo que viene. Así aprende GPT. Termina siendo buen escritor.
- **Transformar.** Te dan un texto con pedazos borrados y escribes los pedazos. Así aprende T5: entra texto, sale texto.

Nadie etiquetó nada. El propio texto trae la respuesta, y por eso se puede aprender de miles de millones de páginas.

¿Y cómo se sabe si aprendió? Se mide cuánto se sorprende. Si ante cada letra duda entre 20 opciones, no sabe nada. Si duda entre 1,2, casi siempre sabe qué viene. Ese número se llama **perplejidad**.

## Definición formal

**Ficha (token):** el pedazo de texto que ve el modelo. **BPE** une una y otra vez el par más frecuente hasta tener el vocabulario deseado.

**Objetivos:**

- Enmascarado: maximizar log P(ficha tapada | todo lo demás). Se tapa cerca de 15 %.
- Causal: maximizar Σ log P(xₜ | x₁, …, xₜ₋₁).
- Texto a texto: entrada con tramos borrados → los tramos.

**Perplejidad:** exp(−promedio de log P). Se interpreta como «entre cuántas opciones duda».

**Decodificación:**

- **Temperatura T:** P ∝ exp(z/T). Baja: repite lo seguro. Alta: arriesga.
- **Top-p:** conserva las opciones más probables hasta sumar p y sortea entre ellas.
- **Búsqueda en haz:** mantiene varias frases candidatas. Buena para traducir, sosa para redactar.

**Después del preentrenamiento:** ajuste con instrucciones y con preferencias (tema 14.14).

**Leyes de escala:** la pérdida baja de forma predecible al crecer datos, parámetros y cómputo. Una regla muy citada es de unas 20 fichas de texto por parámetro (Hoffmann y otros, 2022) [verificar].

## Desarrollo paso a paso

**Paso 1. Reunir y limpiar.** Quitar duplicados, plantillas y textos basura. Aquí se gana más que en la arquitectura.

**Paso 2. Separar la prueba antes de todo** y revisar que no haya copias entre ambos lados.

**Paso 3. Entrenar el tokenizador** y mirar cómo parte tus palabras. «Clínker» en cinco pedazos cuesta más y se aprende peor.

**Paso 4. Tener un punto de comparación:** contar qué sigue a las últimas k letras.

**Paso 5. Entrenar siguiendo dos perplejidades,** la de lo visto y la de lo nuevo.

**Paso 6. Parar** cuando la segunda deja de bajar.

**Paso 7. Elegir la familia según la tarea,** no según la moda.

## Ejemplo resuelto con números

**BPE a mano.** Tres palabras: *molino, molinos, molienda*. El par «o l» está en las tres, así que se une en «ol». Luego «ol i» → «oli», «m oli» → «moli». Con nueve uniones sobre ocho palabras, *molienda* queda en dos fichas: «molie» + «nda_». El algoritmo encontró la raíz sin saber gramática.

**Perplejidad a mano.** Cuatro letras con probabilidades 0,5, 0,5, 1 y 0,25. El promedio de los logaritmos es −0,69, y exp(0,69) = **2**: dudó, en promedio, entre dos.

**Un idioma de 72 frases,** como «el horno bajó hoy por polvo». La causa depende del sujeto: un horno no baja «por mora». Se aprende con 52 y se prueba con 20 nuevas.

| Modelo | Perplejidad en lo nuevo | Frases bien escritas |
|---|---|---|
| Última letra | 3,62 | 0 % |
| Últimas 4 | **1,24** | 17 % |
| Últimas 8 | 1,29 | 24 % |
| Últimas 20 | 2,28 | 9 % |

Con cuatro letras escribe «el horno bajó hoy por mora»: cada pedazo suena bien y el conjunto no. Con veinte recuerda todo lo que vio y se pierde ante lo nuevo.

**Un GPT de 20 304 parámetros,** con un solo bloque de atención:

| Paso | Perplejidad en lo visto | En lo nuevo | Bien escritas |
|---|---|---|---|
| 1 | 23,35 | 23,48 | 0 % |
| 200 | 1,17 | **1,40** | 50 % |
| 500 | 1,14 | 1,46 | 93 % |
| 2 000 | 1,13 | 1,62 | **96 %** |

Aprendió a mirar al sujeto, a veinte letras de distancia. Pero lee la tercera columna: desde el paso 200 **empeora** en lo nuevo. Con 52 frases y 20 mil parámetros, está memorizando. De lo que escribe bien al final, solo 1 % son frases que no había visto.

Dos lecciones en una tabla: la atención resuelve lo que contar no puede, y con pocos datos un modelo grande se convierte en una grabadora.

**Temperatura.** Con 0,5 escribe bien 100 % y repite. Con 2, solo 53 %: «el eorno mejoró hoy por polvo».

## En Python

```python
import collections
import numpy as np
rng = np.random.default_rng(3)
def softmax(x): e = np.exp(x - x.max(-1, keepdims=True)); return e/e.sum(-1, keepdims=True)

# 1. Fichas por subpalabras (BPE): unir una y otra vez el par más frecuente
def bpe(palabras, k):
    V = {tuple(p) + ("_",): n for p, n in collections.Counter(palabras).items()}; U = []
    for _ in range(k):
        C = collections.Counter()
        for p, n in V.items():
            for par in zip(p, p[1:]): C[par] += n
        a, b = max(C, key=lambda c: (C[c], c)); U.append(a + b); W = {}
        for p, n in V.items():
            q, i = [], 0
            while i < len(p): j = p[i:i + 2] == (a, b); q.append(a + b if j else p[i]); i += 1 + j
            W[tuple(q)] = n
        V = W
    return U, V
U, V = bpe("molino molinos molienda molienda molienda horno hornos hornada".split(), 9)
print("uniones:", U); print("palabras:", [" ".join(p) for p in V])

# 2. Elegir la ficha siguiente: temperatura y top-p
z = np.array([2., 1, .5, -1]); p = softmax(z); si = np.cumsum(p) - p < .8
print("temperatura:", {t: softmax(z/t).round(2).tolist() for t in (.5, 1, 2)})
print("top-p 0.8:", (p*si/p[si].sum()).round(2))

# 3. Un idioma de 72 frases. La causa depende del sujeto, que quedó muchas letras atrás
S = [["el horno", "el molino"], ["la cartera", "la agencia"]]
C = [["por carga", "por polvo"], ["por mora", "por campaña"]]
F = [f"^{s} {v} {t} {c}." for g in (0, 1) for s in S[g] for v in ("subió", "bajó", "mejoró")
     for t in ("ayer", "hoy", "el lunes") for c in C[g]]
rng.shuffle(F); ent, pru = F[:52], F[52:]        # 52 para aprender, 20 que nunca verá
L = sorted(set("".join(F))); ix = {c: i for i, c in enumerate(L)}; Nv = len(L); n = max(map(len, F)) - 1

# 4. Contar qué letra sigue a las últimas k
def ngrama(k):
    T = collections.defaultdict(lambda: np.full(Nv, .01)); lp, bien = [], 0
    for f in ent:
        for i in range(1, len(f)): T[("^"*k + f)[i:i + k]][ix[f[i]]] += 1
    for f in pru: lp += [np.log((w := T[("^"*k + f)[i:i + k]])[ix[f[i]]]/w.sum()) for i in range(1, len(f))]
    for _ in range(1000):
        s = "^"*(k + 1)
        while s[-1] != "." and len(s) < 60: w = T[s[-k:]]; s += L[rng.choice(Nv, p=w/w.sum())]
        bien += s[k:] in F
    return f"últimas {k} letras: perplejidad en lo nuevo {np.exp(-np.mean(lp)):.2f}, bien {bien/1000:.0%}"
for k in (1, 4, 8, 20): print(ngrama(k))

# 5. Un GPT mínimo: un bloque con atención causal que predice la letra siguiente
d = 48; ini = lambda *s: rng.normal(0, .08, s).astype("f4"); M = np.tril(np.ones((n, n), bool))
uno = np.eye(Nv, dtype="f4")
P = dict(E=ini(Nv, d), R=ini(n, d), U=ini(d, Nv), a=ini(d, 2*d), b=ini(2*d, d), **{c: ini(d, d) for c in "qkv"})
def gpt(x, y=None, w=None):                      # sin y devuelve probabilidades; con y, los gradientes
    m = x.shape[1]; h0 = P["E"][x] + P["R"][:m]; Q, K, V = h0 @ P["q"], h0 @ P["k"], h0 @ P["v"]
    A = softmax(np.where(M[:m, :m], Q @ K.swapaxes(1, 2)/d**.5, -1e9)); h1 = h0 + A @ V
    r = np.maximum(h1 @ P["a"], 0); h2 = h1 + r @ P["b"]; p = softmax(h2 @ P["U"])
    if y is None: return p
    e = (p - uno[y])*w[..., None]/np.float32(w.sum()); por = lambda a, b: np.tensordot(a, b, ((0, 1), (0, 1)))
    g2 = e @ P["U"].T; gr = (g2 @ P["b"].T)*(r > 0); g1 = g2 + gr @ P["a"].T; gA = g1 @ V.swapaxes(1, 2)
    gP = A*(gA - (A*gA).sum(2, keepdims=True))/d**.5
    gQ, gK, gV = gP @ K, gP.swapaxes(1, 2) @ Q, A.swapaxes(1, 2) @ g1
    g0 = g1 + gQ @ P["q"].T + gK @ P["k"].T + gV @ P["v"].T; gE = np.zeros_like(P["E"]); np.add.at(gE, x, g0)
    return dict(U=por(h2, e), b=por(r, g2), a=por(h1, gr), q=por(h0, gQ), k=por(h0, gK), v=por(h0, gV),
                R=g0.sum(0), E=gE)
def matriz(F): X = np.array([[ix[c] for c in f.ljust(n + 1, ".")] for f in F]); return X, X[:, :-1] != ix["."]
def perplejidad(F): X, w = matriz(F); return np.exp(-np.log((gpt(X[:, :-1])*uno[X[:, 1:]]).sum(2))[w].mean())
def escribe(T, N=1000):
    X = np.full((N, 1), ix["^"])
    for _ in range(n):
        p = gpt(X)[:, -1]**(1/T); p /= p.sum(1, keepdims=True)
        X = np.c_[X, (p.cumsum(1) > rng.random((N, 1))).argmax(1)]
    return ["".join(L[i] for i in x).split(".")[0] + "." for x in X]
X, w = matriz(ent); m, s = ({c: 0*v for c, v in P.items()} for _ in "ab")
for t in range(1, 2001):
    i = rng.integers(0, len(X), 32); G = gpt(X[i, :-1], X[i, 1:], w[i])
    for c in P:                                  # Adam
        m[c] = .9*m[c] + .1*G[c]; s[c] = .99*s[c] + .01*G[c]**2
        P[c] -= .003*(m[c]/(1 - .9**t))/(np.sqrt(s[c]/(1 - .99**t)) + 1e-8)
    if t in (1, 200, 500, 2000):
        x = escribe(1); bien, nueva = np.mean([f in F for f in x]), np.mean([f in pru for f in x])
        print(f"GPT, paso {t}: perplejidad {perplejidad(ent):.2f} visto, {perplejidad(pru):.2f} nuevo;",
              f"escribe bien {bien:.0%} (nuevas {nueva:.0%})")
print("parámetros:", sum(v.size for v in P.values()))
for T in (.5, 1, 2):
    x = escribe(T); print(f"temperatura {T}: bien {np.mean([f in F for f in x]):.0%} · {x[0][1:]} {x[1][1:]}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Perplejidades de modelos distintos** solo se comparan con el mismo tokenizador y el mismo texto.
- **Fuga.** Si el texto de prueba está en internet, el modelo quizá ya lo vio. Usa textos posteriores a su fecha de corte.
- **Baja perplejidad no es verdad.** Mide qué tan probable suena, no si es cierto.
- **Dominio lejano.** En informes de planta la perplejidad de un modelo general sube. Es la señal para ajustar (tema 14.16) o dar contexto (14.2).
- **Repetición.** Con temperatura muy baja, bucles. Sube un poco o penaliza repetir.

## Comparación con alternativas

| Tarea | Familia | Ejemplo |
|---|---|---|
| Clasificar textos cortos | codificador pequeño, o TF-IDF | tipo de falla en una orden |
| Extraer campos fijos | codificador | fechas y montos |
| Medir parecido | codificador para vectores | buscar normas |
| Redactar, conversar | decodificador | borrador de informe |
| Traducir, resumir | mixto o decodificador | resumen de turno |

## En minería y cemento

- **Órdenes de trabajo.** Clasificar 50 mil órdenes por tipo de falla: primero TF-IDF con regresión logística, después un codificador pequeño. El generativo enorme cuesta mucho más y en tareas así suele empatar: mídelo.
- **Vocabulario propio.** Revisa cómo tokeniza «crusher», «clínker», «P80» y los códigos de equipo.
- **Textos de turno** llenos de abreviaturas: limpiar y armar un glosario rinde más que cambiar de modelo.

## En banca

- **Glosas y reclamos.** La misma regla: codificador pequeño, corrido dentro del banco, sin enviar datos afuera.
- **Informes.** Un generativo con fuentes (RAG) y verificación por código.
- **Validación.** Pide fecha de corte, idioma y licencia del modelo base, y una prueba con textos posteriores a esa fecha.

## Errores comunes

1. **Usar un modelo generativo enorme** para una clasificación que resuelve un codificador pequeño.
2. **Mirar solo la pérdida de entrenamiento.**
3. **Comparar perplejidades** con tokenizadores distintos.
4. **Creer que baja perplejidad es veracidad.**
5. **Saltarse el modelo de contar,** que a veces basta.

## Práctica guiada

Entrena un GPT mínimo de caracteres y sigue su perplejidad.

1. Corre el código y grafica las dos perplejidades por paso. Marca dónde pararías.
2. Quita la mitad de las frases de entrenamiento. ¿Qué columna empeora más?
3. Reemplaza el idioma de juguete por 200 frases tuyas de informes, sin datos sensibles.
4. Entrena BPE con ellas y revisa cómo parte cinco términos técnicos.
5. Toma una clasificación real de textos y compara TF-IDF con un codificador preentrenado.

Quedó bien si paraste antes de que memorizara y puedes mostrar por qué.

## Preguntas de entrevista técnica

**1. ¿Diferencia entre BERT y GPT?** BERT mira a ambos lados y rellena huecos; sirve para entender. GPT mira solo hacia atrás y continúa; sirve para generar.

**2. ¿Qué es la perplejidad?** La exponencial de la pérdida promedio por ficha: entre cuántas opciones duda el modelo.

**3. ¿Temperatura o top-p?** La temperatura cambia toda la distribución; top-p recorta la cola. Para extraer datos, temperatura cero.

**4. ¿Cuándo no usarías un LLM?** Cuando la tarea es una clasificación con ejemplos y un modelo pequeño alcanza.

## Dónde profundizar en tu cuaderno

- *155 - Understanding Deep Learning (2025)*, en tu cuaderno 08: por su título, para Transformers y preentrenamiento.
- *handonlargelanguamodels* y *llmengineershandbooks*, en tu cuaderno 14: por sus títulos, para uso y puesta en marcha.
- Conviene agregar: Raschka, *Build a Large Language Model (From Scratch)*.

## Comprueba que lo entendiste

1. ¿Cuál es la perplejidad de un modelo que siempre da 25 % a la letra correcta?
2. ¿Qué familia usarías para detectar si un reclamo menciona fraude?
3. En la segunda tabla, ¿en qué paso te quedarías y por qué?
