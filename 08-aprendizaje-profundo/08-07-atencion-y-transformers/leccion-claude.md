# Atención y Transformers

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Cada palabra le pregunta a las demás «¿quién tiene algo que me sirva?» y se queda con un promedio de lo que responden, dando más peso a las que encajan. Un Transformer es esa pregunta repetida muchas veces.

## Intuición

Estás en una reunión de veinte personas y necesitas saber por qué paró el horno. No escuchas a todos por igual. Llevas una **consulta** en la cabeza: «parada del horno». Cada persona tiene un cartel con su tema, su **clave**: «mantenimiento», «ventas», «laboratorio». Comparas tu consulta con los carteles y prestas 70 % de atención a mantenimiento, 25 % a laboratorio y casi nada a ventas. Lo que te cuentan es el **valor**.

En una red recurrente (tema 8.6) el mensaje pasa de boca en boca y llega gastado. Aquí preguntas directo, sin importar quién esté lejos.

Dos detalles. Primero: los carteles no dicen quién habló antes, así que hay que agregar el orden aparte. Segundo: si el modelo debe **adivinar** la siguiente palabra, no puede escuchar a quien todavía no habla. Esa es la máscara causal.

## Definición formal

**Atención:** A = softmax(QKᵀ/√d), salida = A·V.

- Q (consultas), K (claves) y V (valores) salen de multiplicar la entrada por tres matrices que se aprenden.
- Cada fila de A suma 1.
- **Máscara causal:** antes del softmax, −∞ donde la columna es posterior a la fila.

**Varias cabezas:** la dimensión d se reparte en h grupos y cada uno hace su propia atención. Una cabeza puede mirar al sujeto y otra al número.

**Posición:** se suma un vector que depende del lugar, o se giran Q y K según la posición (rotatoria, la más usada hoy).

**Bloque:** normalizar → atención → sumar la entrada → normalizar → red de dos capas → sumar la entrada.

**Tres familias:** codificador (mira a ambos lados), decodificador (causal) y ambos (tema 8.13).

**Costo:** la matriz A tiene n² números. El doble de texto, cuatro veces más.

## Desarrollo paso a paso

**Paso 1. Calcular una atención con tres vectores a mano.** Ver abajo.

**Paso 2. Programarla** en cinco líneas y comprobar que cada fila suma 1.

**Paso 3. Probar la máscara:** cambia la última palabra y verifica que las salidas anteriores no se muevan.

**Paso 4. Agregar posición** y comprobar que ahora el orden importa.

**Paso 5. Contar parámetros:** 4d² para la atención y 8d² para la red. Un bloque tiene unos 12d².

**Paso 6. Quitar piezas y medir.** Sin posición, sin máscara, sin la suma de la entrada. Es la mejor forma de entender para qué sirve cada una.

**Paso 7. Recién entonces,** usar una librería.

## Ejemplo resuelto con números

**A mano.** La primera palabra consulta con Q = (1, 0). Las claves son (1, 0), (0, 1) y (2, 0); los valores, (10, 0), (0, 10) y (5, 5).

1. Productos: 1, 0 y 2.
2. Entre √2: 0,71, 0 y 1,41.
3. Exponencial: 2,03, 1,00 y 4,11. Suma 7,14.
4. Pesos: **0,28, 0,14 y 0,58**.
5. Salida: 0,28·(10, 0) + 0,14·(0, 10) + 0,58·(5, 5) = **(5,7 ; 4,3)**.

Con máscara causal, esa primera palabra solo puede mirarse a sí misma: pesos 1, 0, 0.

**¿Por qué √d?** Peso que se lleva el más alto entre 10 candidatos al azar:

| Dimensión | Sin dividir | Dividiendo |
|---|---|---|
| 4 | 50 % | 31 % |
| 64 | 87 % | 33 % |
| 1 024 | **96 %** | 32 % |

Con vectores largos, los productos crecen y el softmax elige a uno solo desde el primer día. Ahí el gradiente es casi cero y el modelo no aprende. Dividir lo mantiene abierto.

**El orden no existe hasta que lo agregas.** Al barajar la frase, la salida se baraja igual y nada más cambia. Para la atención sola, «el banco presta al cliente» y «el cliente presta al banco» son lo mismo.

**Contar parámetros.** Un bloque de 768 tiene 7,09 millones: 2,36 de atención y 4,72 de la red. Doce bloques, 50 257 fichas y 1 024 posiciones dan **124 439 808**. Es el tamaño de GPT-2 pequeño, y te salió con una multiplicación.

**Entrenarla.** Una lista de seis pares clave-valor y una pregunta: ¿qué valor tenía esta clave?

| Modelo | Acierta |
|---|---|
| Al azar | 8 % |
| Promediar los seis valores | 31 % |
| **Con atención** | **100 %** |

El que promedia ve los mismos datos y no sabe **a quién** preguntarle. El que atiende pone 91 % de su peso en la clave correcta, y nadie le dijo que lo hiciera.

**La trampa: leer los pesos como explicación.** Valores 10, 10 y 0. Con pesos 0,6, 0,1 y 0,3 la salida es 7. Con pesos 0,1, 0,6 y 0,3 también es 7. Dos «explicaciones» opuestas para la misma respuesta.

## En Python

```python
import numpy as np
rng = np.random.default_rng(7)
def softmax(x): e = np.exp(x - x.max(-1, keepdims=True)); return e/e.sum(-1, keepdims=True)
def atencion(Q, K, V, causal=False):
    P = Q @ K.T/np.sqrt(K.shape[-1])
    if causal: P = np.where(np.tril(np.ones(P.shape, bool)), P, -np.inf)         # nadie mira hacia adelante
    A = softmax(P); return A @ V, A

# 1. Tres palabras a mano, con vectores de dos números
Q = np.array([[1., 0], [0, 2], [1, 1]]); K = np.array([[1., 0], [0, 1], [2, 0]])
V = np.array([[10., 0], [0, 10], [5, 5]]); S, A = atencion(Q, K, V)
print("pesos de atención:\n", A.round(2)); print("salidas:\n", S.round(2))
print("con máscara causal:\n", atencion(Q, K, V, True)[1].round(2))

# 2. ¿Por qué dividir entre √d? Peso del más alto entre 10 candidatos al azar
for d in (4, 64, 1024):
    P = np.array([rng.normal(size=d) @ rng.normal(size=(10, d)).T for _ in range(2000)])
    a, b = (softmax(x).max(1).mean() for x in (P, P/np.sqrt(d)))
    print(f"d = {d:4d}: sin dividir el más alto se lleva {a:.0%}; dividiendo, {b:.0%}")

# 3. Sin posición, el orden no existe
def posicion(n, d):
    p, i = np.arange(n)[:, None], np.arange(0, d, 2); return np.c_[np.sin(p/1e4**(i/d)), np.cos(p/1e4**(i/d))]
yo = lambda Z: atencion(Z, Z, Z)[0]              # autoatención
X = rng.normal(size=(5, 8)); o = np.array([4, 2, 0, 1, 3]); R = posicion(5, 8)
print("desordenar la frase solo desordena la salida:", np.allclose(yo(X)[o], yo(X[o])),
      "· con la posición sumada:", np.allclose(yo(X + R)[o], yo(X[o] + R)))

# 4. Parámetros de un bloque y de un modelo del tamaño de GPT-2 pequeño
def bloque(d): return dict(atencion=4*(d*d + d), red=2*4*d*d + 5*d, normas=2*2*d)
B = bloque(768); print("un bloque de 768:", B, f"= {sum(B.values()):,d}")
total = 12*sum(B.values()) + 50257*768 + 1024*768 + 2*768
print(f"12 bloques + 50 257 fichas + 1 024 posiciones: {total:,d}")

# 5. Entrenar atención: una lista de pares clave-valor y una pregunta por una de las claves
C, N, D = 12, 6, 16                              # 12 claves, 12 valores, 6 pares por frase, vectores de 16
def lote(n):
    k = np.argsort(rng.random((n, C)), 1)[:, :N]; v = rng.integers(0, C, (n, N)); j = rng.integers(0, N, n)
    return k, v, k[np.arange(n), j], v[np.arange(n), j]
W0 = {q: rng.normal(0, .3, s) for q, s in dict(Eq=(C, D), Ek=(C, D), Ev=(C, D), U=(D, C)).items()}
def paso(W, k, v, q, y, usa):                    # acierto, gradientes y pesos de atención
    P = np.einsum("nd,nid->ni", W["Eq"][q], W["Ek"][k])/np.sqrt(D); A = softmax(P if usa else P*0)
    h = np.einsum("ni,nid->nd", A, W["Ev"][v]); p = softmax(h @ W["U"]); n = len(y)
    e = p.copy(); e[np.arange(n), y] -= 1; e /= n; gh = e @ W["U"].T
    G = {c: np.zeros_like(w) for c, w in W.items()}; G["U"] = h.T @ e
    np.add.at(G["Ev"], v, A[..., None]*gh[:, None]); s = np.einsum("nid,nd->ni", W["Ev"][v], gh)
    gP = A*(s - (A*s).sum(1, keepdims=True))/np.sqrt(D)*usa
    np.add.at(G["Eq"], q, np.einsum("ni,nid->nd", gP, W["Ek"][k]))
    np.add.at(G["Ek"], k, gP[..., None]*W["Eq"][q][:, None])
    return (p.argmax(1) == y).mean(), G, A
for usa, nombre in ((False, "promediando todo"), (True, "con atención")):
    W = {q: w.copy() for q, w in W0.items()}; m, s2 = ({q: 0*w for q, w in W0.items()} for _ in "ab")
    for t in range(1, 1501):                     # Adam
        _, G, _ = paso(W, *lote(256), usa)
        for q in W:
            m[q] = .9*m[q] + .1*G[q]; s2[q] = .999*s2[q] + .001*G[q]**2
            W[q] -= .01*(m[q]/(1 - .9**t))/(np.sqrt(s2[q]/(1 - .999**t)) + 1e-8)
    k, v, q, y = lote(5000); ac, _, A = paso(W, k, v, q, y, usa)
    print(f"{nombre}: acierta {ac:.0%} (al azar 8 %); peso en la correcta {A[k == q[:, None]].mean():.0%}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Contexto largo.** Con 8 192 fichas, 12 cabezas y 2 bytes por número, la matriz A de un bloque ocuparía 1,6 GB. Las librerías la calculan por partes sin guardarla, pero el tiempo sigue creciendo al cuadrado.
- **Pocos datos.** Un Transformer supone poco sobre el problema, así que necesita muchos ejemplos. Con unos miles de filas de una tabla, el boosting suele ganar.
- **Máscara mal puesta.** La pérdida baja sospechosamente rápido. Prueba: cambia el futuro y mira si cambia el pasado.
- **Relleno.** Las frases cortas llevan fichas vacías. Si no las enmascaras, el modelo les presta atención.
- **Longitudes no vistas.** Un modelo entrenado con 512 fichas puede fallar con 2 000.

## Comparación con alternativas

| Arquitectura | Mira lejos | En paralelo | Datos que pide |
|---|---|---|---|
| Recurrente (8.6) | le cuesta | no | medio |
| Convolucional (8.5) | por capas | sí | medio |
| **Transformer** | directo | sí | muchos |
| Atención por ventanas | dentro de la ventana | sí | muchos |

## En minería y cemento

- **Series de sensores.** Funciona con años de datos de varios equipos. Con una campaña de horno, prueba antes rezagos con boosting (tema 12.2).
- **Bitácoras de mantenimiento.** Textos cortos con jerga: conviene partir de un modelo ya entrenado y ajustarlo (temas 8.9 y 8.13).
- **No uses los pesos de atención** para decirle al operador qué sensor causó la alarma. Quita ese sensor y mira si la predicción cambia: eso sí es evidencia.

## En banca

- **Secuencias de transacciones.** Cada movimiento es una ficha: comercio, monto, hora. Útil en fraude con millones de casos.
- **Documentos largos.** Entender el costo cuadrático explica por qué se fragmenta y se busca antes de preguntar (tema 14.2).
- **Validación.** Si el equipo presenta un mapa de atención como explicación, pide una prueba de borrado: quitar lo «importante» debe mover la salida más que quitar algo al azar.
- **Motivo de rechazo de un crédito:** nunca desde pesos de atención.

## Errores comunes

1. **Tomar los pesos de atención como explicación.**
2. **Olvidar la máscara causal** o la del relleno.
3. **No agregar posición.**
4. **Usar un Transformer desde cero** con cinco mil filas.
5. **Confundir consulta y clave** al programar atención cruzada: la consulta viene de quien pregunta.

## Práctica guiada

Programa un bloque de atención con máscara causal y entrénalo en un corpus pequeño.

1. Repite a mano la segunda fila del ejemplo y compárala con la salida del código.
2. En la tarea de pares, sube de 6 a 11 pares. ¿Cuántos pasos más necesita?
3. Quita el √d y mira la velocidad de aprendizaje con vectores de 16 y de 128.
4. Haz la prueba de la máscara: cambia la última ficha y compara las salidas anteriores.
5. Sigue con el GPT mínimo del tema 8.13, que usa este mismo bloque.

Quedó bien si puedes decir qué se rompe al quitar cada pieza, y lo comprobaste.

## Preguntas de entrevista técnica

**1. Explica consulta, clave y valor.** La consulta es lo que busco, la clave es cómo se anuncia cada uno y el valor lo que entrega. El peso sale de comparar consulta y clave.

**2. ¿Por qué dividir entre √d?** El producto de vectores al azar tiene varianza d. Sin escalar, el softmax se satura y el gradiente desaparece.

**3. ¿Por qué varias cabezas?** Para mirar relaciones distintas a la vez con el mismo costo total.

**4. ¿Qué limita el largo del contexto?** El costo cuadrático en tiempo y la memoria de claves y valores al generar (tema 14.13).

## Dónde profundizar en tu cuaderno

- *155 - Understanding Deep Learning (2025)*, en tu cuaderno 08: por su título, para la deducción con figuras.
- *294 - Deep Learning with Python*, en el mismo cuaderno: por su título, para la programación.
- Conviene agregar: Vaswani y otros, *Attention Is All You Need* (2017).

## Comprueba que lo entendiste

1. ¿Cuántos números tiene la matriz de atención de una frase de 200 fichas?
2. ¿Qué pasa con la salida si todas las claves son iguales?
3. ¿Cuántos parámetros tiene, aproximadamente, un bloque de dimensión 1 024?
