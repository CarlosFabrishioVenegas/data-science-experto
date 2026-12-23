# Ajuste eficiente de LLM: LoRA, QLoRA y destilación

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo, con un modelo de juguete en lugar de un LLM.

## La idea en una frase

En vez de reescribir un modelo enorme, se le agrega una corrección pequeña. Cabe en una GPU modesta, se guarda aparte y se quita cuando quieras.

## Intuición

Tienes un libro de mil páginas y tu empresa usa otros términos. Puedes reimprimirlo completo, o pegarle una hoja con notas al inicio: «donde dice cliente, léase socio». La hoja cambia el sentido de todo el libro y pesa nada. Si mañana vas a otra empresa, cambias la hoja.

Eso es LoRA. La **hoja** es una matriz pequeña que se suma a la grande.

QLoRA va más lejos: además imprime el libro en letra chica para que quepa en la mochila. Un poco menos nítido, casi igual de útil.

Y la destilación es otra cosa: el profesor resuelve miles de ejercicios y un alumno aprende de sus soluciones. El alumno termina siendo pequeño y rápido.

Antes de cualquiera, la pregunta honesta: ¿hacía falta? Quizá bastaba explicárselo bien.

## Definición formal

**LoRA** ([Hu y otros, 2021](https://arxiv.org/abs/2106.09685)): la matriz W (d × k) queda congelada y se entrena W + (α/r)·A·B, con A (d × r) y B (r × k). El **rango** r es pequeño: 4 a 64.

- Parámetros entrenables: r·(d + k) en vez de d·k.
- B empieza en cero: al inicio el modelo es idéntico al original.
- **Fusionar:** sumar A·B a W. Sin costo extra al responder.

**Cuantizar:** guardar cada peso con pocos bits. En grupos: se anota una escala y cada número se redondea a uno de 2ᵇ niveles.

**QLoRA** ([Dettmers y otros, 2023](https://arxiv.org/abs/2305.14314)): base en 4 bits, congelada, con LoRA encima en mayor precisión.

**Destilación:** un modelo pequeño aprende de las **probabilidades** del grande y no solo de su respuesta. «80 % transporte, 15 % servicios» enseña más que «transporte».

## Desarrollo paso a paso

**Paso 1. Decidir si ajustar.** Primero prompt con ejemplos (14.1). Si falta conocimiento, RAG (14.2). Ajusta si buscas formato, tono o una tarea repetida a gran volumen.

**Paso 2. Línea base simple:** TF-IDF con regresión logística en los mismos datos.

**Paso 3. Datos.** Cientos o pocos miles de ejemplos **buenos**. Quitar duplicados y separar la prueba por cliente o por fecha, no al azar.

**Paso 4. Elegir modelo base** por tamaño, idioma y licencia.

**Paso 5. LoRA con r = 8 o 16,** tasa de aprendizaje moderada, pocas pasadas.

**Paso 6. Seguir la prueba,** no solo la pérdida de entrenamiento.

**Paso 7. Medir lo viejo:** ¿sigue haciendo bien lo que ya hacía?

**Paso 8. Fusionar o servir el adaptador aparte,** y guardar versión de datos, base y adaptador.

## Ejemplo resuelto con números

**Contar a mano.** Una matriz de 4 096 × 4 096 tiene 16,8 millones de números. Con r = 8: 8 × (4 096 + 4 096) = 65 536. Es **0,39 %**.

**La memoria,** para 8 mil millones de parámetros, sin contar activaciones:

| Método | Cuenta | GB |
|---|---|---|
| Completo, con Adam | 8 × (2 de pesos + 2 de gradiente + 8 de Adam) | **96** |
| LoRA, base a 16 bits | 8 × 2 | 16 |
| QLoRA, base a 4 bits | 8 × 0,5 | **4** |

**Clasificar glosas del banco** en ocho rubros. El modelo base acierta 97 % en textos comunes y **55 %** en las del banco, llenas de códigos propios:

| Forma | 40 glosas | 160 | 1 600 | Textos comunes |
|---|---|---|---|---|
| Solo tus glosas, logística | 44 % | 85 % | **96 %** | 91 % |
| Ajuste completo | **68 %** | **90 %** | 97 % | 97 % |
| LoRA rango 1 | 46 % | 61 % | **79 %** | 91 % |
| LoRA rango 4 | 62 % | 85 % | 95 % | 93 % |
| LoRA rango 8 | 64 % | 87 % | 96 % | 94 % |

Léela despacio:

- **Con 40 glosas,** partir de un modelo que ya sabe da 20 puntos más que empezar de cero.
- **Con 1 600,** una regresión logística de tres líneas empata. Si ya tienes 1 600 etiquetas, quizá no necesitas nada de esto.
- **El rango importa.** Con rango 1 no hay forma de escribir ocho rubros nuevos: se estanca en 79 % aunque agregues datos. Con 8 casi iguala al ajuste completo, con 17 % de los pesos. En matrices grandes, el mismo rango es menos de 1 %.
- **Se olvida algo.** El base tenía 97 % en textos comunes y con LoRA queda en 94 %.

**Cuantizar:** a 8 y 4 bits el modelo base no pierde nada (97 %). A 2 bits baja a 91 %. Con LoRA encima, los tres llegan a 96 % en el banco.

**Destilar:** un modelo cinco veces menor, entrenado con 80 etiquetas, acierta 66 %. El mismo, entrenado con 4 000 glosas **sin etiqueta** que respondió el maestro, llega a **97 %**. Suele ser la mejor relación entre costo y resultado: el grande trabaja una vez y el chico, todos los días.

## En Python

```python
import numpy as np
from sklearn.linear_model import LogisticRegression
rng = np.random.default_rng(16)

# 1. Cuánto se entrena en una matriz de 4 096 × 4 096, y la memoria para 8 mil millones de parámetros
for r in (4, 8, 16, 64): print(f"rango {r:2d}: {r*(4096 + 4096):7,d} de {4096**2:,d} = {2*r/4096:.2%}")
print("GB sin activaciones: completo con Adam", 8*(2 + 2 + 8), "· LoRA a 16 bits", 8*2, "· QLoRA a 4 bits", 8/2)

# 2. Glosas de juguete en 8 rubros. El modelo base conoce palabras comunes; el banco usa además códigos propios
K, COM, COD, RUI = 8, 25, 12, 60; V = K*COM + K*COD + RUI
def glosas(n, banco=True):
    y = rng.integers(0, K, n); X = np.zeros((n, V)); f = np.arange(n)
    for _ in range(3):                           # tres palabras del rubro, casi siempre códigos si es del banco
        comun, codigo = y*COM + rng.integers(0, COM, n), K*COM + y*COD + rng.integers(0, COD, n)
        X[f, np.where(rng.random(n) < .70*banco, codigo, comun)] = 1
    for _ in range(4): X[f, K*(COM + COD) + rng.integers(0, RUI, n)] = 1         # relleno
    return X, np.where(rng.random(n) < .03, rng.integers(0, K, n), y)            # 3 % mal etiquetado
def softmax(z): e = np.exp(z - z.max(1, keepdims=True)); return e/e.sum(1, keepdims=True)
def pasa(W, X): h = np.maximum(X @ W[0], 0); return h, h @ W[1]
def acierta(W, D): return (pasa(W, D[0])[1].argmax(1) == D[1]).mean()
def entrena(W, X, Y, r=None, pasos=600, tasa=.3):
    """Ajuste completo si r es None; si no, LoRA de rango r. Y: una fila de probabilidades por glosa."""
    W = [w.copy() for w in W]
    if r: A, B = [rng.normal(0, .1, (len(w), r)) for w in W], [np.zeros((r, w.shape[1])) for w in W]
    unir = lambda: [w + a @ b for w, a, b in zip(W, A, B)] if r else W
    for _ in range(pasos):
        i = rng.integers(0, len(X), 32); E = unir(); h, z = pasa(E, X[i]); g = (softmax(z) - Y[i])/32
        for c, G in enumerate((X[i].T @ ((g @ E[1].T)*(h > 0)), h.T @ g)):
            if r: a, b = G @ B[c].T, A[c].T @ G; A[c] -= tasa*a; B[c] -= tasa*b
            else: W[c] -= tasa*G
    return unir()
uno = np.eye(K); X, y = glosas(8000, False)
base = entrena([rng.normal(0, .1, (V, 64)), rng.normal(0, .1, (64, K))], X, uno[y], pasos=4000)
COMUN, BANCO = glosas(4000, False), glosas(4000)
print(f"modelo base: {acierta(base, COMUN):.0%} en textos comunes, {acierta(base, BANCO):.0%} en los del banco")

# 3. Cuatro formas de adaptarlo, según cuántas glosas etiquetes
def logistica(X, y):
    L = LogisticRegression(max_iter=3000, C=10).fit(X, y); return L.score(*BANCO), L.score(*COMUN)
def ajuste(X, y, r=None, de=base): W = entrena(de, X, uno[y], r); return acierta(W, BANCO), acierta(W, COMUN)
print("con 40, 160 y 1 600 glosas · acierto en textos comunes con 1 600")
F = {"solo tus glosas, logística": logistica, "ajuste completo": ajuste}
for r in (1, 4, 8):
    F[f"LoRA rango {r}, {r*(V + 128 + K)/(V*64 + 64*K):.0%} de pesos"] = lambda X, y, r=r: ajuste(X, y, r)
for q, f in F.items():
    R = np.array([np.mean([f(*glosas(n)) for _ in range(6)], 0) for n in (40, 160, 1600)])
    print(f"  {q:30s}", " ".join(f"{a:4.0%}" for a in R[:, 0]), f"· {R[2, 1]:.0%}")

# 4. Cuantizar: cada grupo de 32 pesos se guarda con pocos niveles
def cuantiza(w, bits):
    v = np.pad(w.ravel(), (0, -w.size % 32)).reshape(-1, 32)
    esc = np.abs(v).max(1, keepdims=True)/(2**(bits - 1) - 1)
    return (np.round(v/esc)*esc).ravel()[:w.size].reshape(w.shape)
for b in (8, 4, 2):
    Q = [cuantiza(w, b) for w in base]; X, y = glosas(1600)
    print(f"  a {b} bits, {acierta(Q, COMUN):.0%} en común; con LoRA, {ajuste(X, y, 8, Q)[0]:.0%} en banco")

# 5. Destilar: un modelo grande etiqueta 4 000 glosas sin etiqueta y uno chico aprende de sus probabilidades
X, y = glosas(1600); maestro = entrena(base, X, uno[y]); X1, y1 = glosas(80); X2, _ = glosas(4000)
chico = lambda: [rng.normal(0, .1, (V, 12)), rng.normal(0, .1, (12, K))]
a = entrena(chico(), X1, uno[y1], pasos=3000)
b = entrena(chico(), X2, softmax(pasa(maestro, X2)[1]), pasos=3000)
print(f"maestro {acierta(maestro, BANCO):.0%}; chico (5 veces menor) con 80 etiquetas {acierta(a, BANCO):.0%},",
      f"destilado {acierta(b, BANCO):.0%}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Los hechos cambian.** Ajustar para enseñar la tasa vigente obliga a reentrenar cada mes. Eso va en RAG.
- **Respuestas del maestro con errores.** El alumno los copia. Filtra por confianza y revisa una muestra.
- **Términos de uso.** Algunos proveedores prohíben usar sus respuestas para entrenar otros modelos. Léelos antes.
- **Memorizar datos personales.** Un modelo ajustado puede repetir un nombre o un monto de entrenamiento. Anonimiza antes.
- **Rango demasiado alto** con pocos datos: sobreajuste. Sube solo si la prueba mejora.

## Comparación con alternativas

| Necesidad | Camino |
|---|---|
| Un formato que se puede explicar | prompt |
| Datos propios que cambian | RAG |
| **Tarea fija, muchas veces al día** | LoRA, o destilar |
| Clasificar con miles de etiquetas | TF-IDF, codificador |
| Preferencias difíciles de escribir | DPO (14.14) |
| Idioma o dominio muy distinto | preentrenar más, y mucho presupuesto |

## En minería y cemento

- **Órdenes de trabajo.** Un modelo grande etiqueta 5 000 órdenes históricas por tipo de falla, una persona revisa 200 y un modelo pequeño queda corriendo en la planta, sin internet.
- **Jerga propia.** Ajustar ayuda a que entienda «atoro», «chute» o los códigos de equipo.

## En banca

- **Clasificar glosas** es el caso clásico. La tabla de arriba te dice cuándo vale la pena.
- **Un adaptador por producto** sobre una misma base: se actualizan, se prueban y se retiran por separado.
- **Validación.** Un ajuste es una modificación del modelo: datos usados, línea base, prueba por fecha, efecto en lo que ya hacía y licencia de la base.

## Errores comunes

1. **Ajustar para enseñar hechos** que cambian cada mes.
2. **No compararlo** con un buen prompt y con TF-IDF.
3. **Separar la prueba al azar** cuando hay glosas casi repetidas.
4. **Subir el rango** para arreglar datos malos.
5. **Ignorar la licencia** de la base o del maestro.
6. **No medir el olvido.**

## Práctica guiada

Ajusta un modelo abierto pequeño para clasificar glosas y compáralo con prompt y con TF-IDF.

1. Corre el código y prueba rangos 2, 6 y 16. ¿Desde cuál deja de mejorar?
2. Reduce las glosas sin etiqueta de la destilación de 4 000 a 400.
3. Prepara 1 000 glosas propias anonimizadas, con duplicados fuera y prueba del último mes.
4. Haz la tabla con tres filas: TF-IDF, prompt con diez ejemplos y LoRA.
5. Agrega costo por mil glosas y segundos por glosa a la tabla.

Quedó bien si tu conclusión pudo haber sido «no hacía falta ajustar».

## Preguntas de entrevista técnica

**1. ¿Qué es LoRA y por qué funciona?** Una corrección de bajo rango sumada a pesos congelados. Funciona porque adaptar a una tarea suele requerir pocas direcciones de cambio.

**2. ¿Qué agrega QLoRA?** La base en 4 bits, con lo que el ajuste cabe en una sola GPU.

**3. ¿Ajuste o RAG?** RAG para conocimiento que cambia o necesita cita. Ajuste para comportamiento, formato y volumen.

**4. ¿Qué es destilar?** Entrenar un modelo pequeño con las probabilidades de uno grande, normalmente sobre muchos datos sin etiqueta.

## Dónde profundizar en tu cuaderno

- *llmengineershandbooks* y *handonlargelanguamodels*, en tu cuaderno 14: por sus títulos, para ajuste y puesta en marcha.
- *Generative AI with Transformers and Dif fusion Models*, en el mismo cuaderno: por su título, para la práctica con modelos abiertos.

## Comprueba que lo entendiste

1. ¿Cuántos parámetros entrena LoRA de rango 16 en una matriz de 2 048 × 2 048?
2. ¿Por qué el rango 1 se estanca aunque agregues datos?
3. Tienes 300 glosas etiquetadas y 50 000 sin etiqueta. ¿Qué harías primero?
