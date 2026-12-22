# Redes convolucionales

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

Una red convolucional busca el mismo patrón en todas partes con una sola plantilla que se desliza. Aprende pocas cosas, las aplica en muchos sitios y por eso funciona con menos datos que una red densa.

## Intuición

Pasas una lupa sobre una foto buscando grietas. No necesitas una lupa distinta para cada esquina: la grieta es grieta arriba o abajo. Donde la lupa encuentra algo, anotas una marca.

Después haces una segunda pasada, ahora sobre las marcas: «dos grietas que se cruzan». Y una tercera: «una malla de cruces, esto es un grano fracturado». De simple a complejo, capa por capa.

Eso es todo. Las lupas son los **filtros**, las marcas son los **mapas de activación** y lo que la red aprende son las lupas.

Con una señal de vibración ocurre igual, solo que la lupa se mueve en el tiempo y no sobre una imagen.

## Definición formal

**Convolución 2D** (en la práctica, correlación): S(i, j) = Σₘ Σₙ I(i + m, j + n)·K(m, n) + b.

**Tamaño de salida:** (n + 2p − k)/s + 1, con n el lado de entrada, k el filtro, p el relleno y s el paso.

**Parámetros de una capa:** (k·k·canales de entrada + 1)·canales de salida. No depende del tamaño de la imagen.

**Campo receptivo:** cuántos píxeles originales ve una neurona. Crece con cada capa: R ← R + (k − 1)·(producto de los pasos anteriores).

**Agrupación (pooling):** resumir una zona por su máximo o promedio. Reduce tamaño y da tolerancia a pequeños corrimientos.

**Equivarianza:** si el patrón se mueve, la marca se mueve igual. La **invarianza** (que no importe dónde está) la agrega la agrupación.

**Bloque habitual:** convolución → normalización → activación (ReLU, GELU), con un atajo residual (tema 8.11).

## Desarrollo paso a paso

**Paso 1. Mirar los datos.** Treinta imágenes o señales a ojo, con sus etiquetas. Los errores de etiqueta aparecen aquí.

**Paso 2. Partir por muestra, máquina o fecha.** Nunca por recorte.

**Paso 3. Calcular tamaños en papel.** Salida, parámetros y campo receptivo. Si el defecto mide 60 píxeles y el campo es de 18, la red no puede verlo completo.

**Paso 4. Partir de un modelo preentrenado** si son imágenes (tema 8.9). Desde cero, solo con miles de ejemplos o con señales.

**Paso 5. Aumentar datos con sentido:** giros, brillo, ruido. No des vuelta algo cuya orientación importa.

**Paso 6. Sobreajustar a propósito diez ejemplos.** Si no lo logra, hay un error en el código.

**Paso 7. Entrenar, mirar errores uno por uno** y agruparlos: mala luz, etiqueta dudosa, clase rara.

**Paso 8. Interpretar:** mapa de calor de dónde miró y espectro de los filtros si es señal.

## Ejemplo resuelto con números

**Convolución a mano.** Imagen de 5 × 5 con filas 0, 0, 9, 9, 9 y filtro de Sobel vertical (−1, 0, 1; −2, 0, 2; −1, 0, 1).

- Primera posición: (9 − 0) + 2·(9 − 0) + (9 − 0) = **36**.
- Segunda: columnas 0, 9, 9 → 36. Tercera: columnas 9, 9, 9 → 0.

El filtro grita en el borde y calla donde todo es igual. La salida mide (5 − 3)/1 + 1 = 3. Con relleno 1 y paso 2 también da 3: (5 + 2 − 3)/2 + 1.

**Una red para imágenes de 224 × 224:**

| Capa | Salida | Parámetros | Campo receptivo |
|---|---|---|---|
| conv 3×3, 16 | 224×224×16 | 160 | 3 |
| agrupa 2×2 | 112×112×16 | 0 | 4 |
| conv 3×3, 32 | 112×112×32 | 4 640 | 8 |
| agrupa 2×2 | 56×56×32 | 0 | 10 |
| conv 3×3, 64 | 56×56×64 | 18 496 | 18 |

Total: **23 296**. Una sola capa densa de 64 neuronas sobre la misma imagen: 3 211 328. Son 138 veces más.

**Vibraciones de rodamientos.** Cada máquina tiene su propio zumbido, y la falla agrega golpes cortos en momentos cualesquiera. Entrenando con 24 máquinas y probando con 40 distintas:

| Modelo | Acierto en máquinas nuevas |
|---|---|
| Bosque aleatorio sobre la señal cruda | 57,9 % |
| **Red 1D con 217 parámetros** | **99,4 %** |

El bosque mira la posición 57 de la señal y la compara con otra posición 57. El golpe nunca cae en el mismo sitio, así que no aprende nada. La red busca la forma donde sea. Y su filtro más fuerte responde a la frecuencia **0,31**, exactamente el sonido del golpe: aprendió física sin que nadie se la contara.

**La trampa.** Con ocho máquinas y tramos repartidos al azar, un bosque sobre el espectro bajo acierta **100 %**. En máquinas nuevas, **51 %**: una moneda. Aprendió a reconocer a cada máquina por su zumbido, y como cada máquina tenía una sola etiqueta, parecía saber de fallas.

## En Python

```python
import numpy as np
from sklearn.ensemble import RandomForestClassifier
rng = np.random.default_rng(3)

# 1. Convolución a mano: imagen 5×5 con un borde vertical y filtro de Sobel
I = np.array([[0, 0, 9, 9, 9]]*5); K = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
def conv2(I, K, paso=1, rell=0):
    I = np.pad(I, rell); k = len(K); m = (len(I) - k)//paso + 1
    return np.array([[(I[i*paso:i*paso + k, j*paso:j*paso + k]*K).sum() for j in range(m)] for i in range(m)])
print("sin relleno:", conv2(I, K).tolist(), "· con relleno 1 y paso 2:", conv2(I, K, 2, 1).shape)

# 2. Tamaños, parámetros y campo receptivo de una red pequeña para una imagen de 224×224×1
capas = [("conv 3×3, 16", 3, 1, 16), ("agrupa 2×2", 2, 2, None), ("conv 3×3, 32", 3, 1, 32),
         ("agrupa 2×2", 2, 2, None), ("conv 3×3, 64", 3, 1, 64)]        # nombre, tamaño, paso y canales
lado, can, campo, salto, tot = 224, 1, 1, 1, 0
for nom, k, p, c in capas:
    pad = k//2 if c else 0; par = (k*k*can + 1)*c if c else 0; tot += par
    lado = (lado + 2*pad - k)//p + 1; campo += (k - 1)*salto; salto *= p; can = c or can
    print(f"  {nom:13s} salida {lado}×{lado}×{can}, parámetros {par:6,d}, campo receptivo {campo}")
print(f"total {tot:,}; una capa densa de 64 neuronas sobre la imagen: {(224*224 + 1)*64:,}")

# 3. Red 1D para vibraciones: golpes de rodamiento de 40 muestras en un lugar cualquiera de la señal
def senal(maq, falla, n=256):                    # cada máquina tiene su propio zumbido de fondo
    t = np.arange(n); x = maq["a"]*np.sin(2*np.pi*maq["f"]*t + rng.uniform(0, 6.28)) + rng.normal(0, 0.5, n)
    if falla:
        for s in np.arange(rng.integers(0, 60), n - 40, 60):
            u = np.arange(40); x[s:s + 40] += 1.6*np.exp(-u/9)*np.sin(2*np.pi*0.31*u)
    return x
def datos(maqs, m):
    X, y, g = [], [], []
    for i, q in enumerate(maqs):
        for _ in range(m): X.append(senal(q, q["falla"])); y.append(q["falla"]); g.append(i)
    return np.array(X), np.array(y), np.array(g)
maquina = lambda f: {"a": rng.uniform(0.5, 1.5), "f": rng.uniform(0.01, 0.08), "falla": f}
class Conv1D:
    """Convolución 1D, ReLU, máximo global y salida logística, con derivadas escritas a mano y Adam."""
    def __init__(s, F=12, k=16):
        s.k = k; s.p = [rng.normal(0, 0.15, (F, k)), np.zeros(F), rng.normal(0, 0.15, F), np.zeros(1)]
        s.m, s.v, s.t = [0*q for q in s.p], [0*q for q in s.p], 0
    def sigue(s, X):
        V = np.lib.stride_tricks.sliding_window_view(X, s.k, axis=1); Z = V @ s.p[0].T + s.p[1]
        j = Z.argmax(1); H = np.maximum(np.take_along_axis(Z, j[:, None], 1)[:, 0], 0)
        return V, j, H, 1/(1 + np.exp(-(H @ s.p[2] + s.p[3])))
    def paso(s, X, y, lr=0.01):
        V, j, H, q = s.sigue(X); e = (q - y)/len(y); A = e[:, None]*s.p[2]*(H > 0)
        W = V[np.arange(len(X))[:, None], j]     # la ventana que ganó en cada filtro
        G = [np.einsum("nf,nfk->fk", A, W), A.sum(0), H.T @ e, e.sum(keepdims=True)]; s.t += 1
        for i, g in enumerate(G):
            s.m[i] = .9*s.m[i] + .1*g; s.v[i] = .999*s.v[i] + .001*g*g
            s.p[i] = s.p[i] - lr*s.m[i]/(1 - .9**s.t)/(np.sqrt(s.v[i]/(1 - .999**s.t)) + 1e-8)
    def entrena(s, X, y, ep=60, b=64):
        for _ in range(ep):
            for q in np.array_split(rng.permutation(len(X)), len(X)//b): s.paso(X[q], y[q])
        return s
    def acierta(s, X, y): return ((s.sigue(X)[3] > 0.5) == y).mean()
tr, te = [maquina(i % 2) for i in range(24)], [maquina(i % 2) for i in range(40)]
X, y, g = datos(tr, 40); Xn, yn, _ = datos(te, 20); red = Conv1D().entrena(X, y)
rf = RandomForestClassifier(300, random_state=0, n_jobs=2).fit(X, y)
print(f"máquinas nuevas: red de {sum(q.size for q in red.p)} parámetros {red.acierta(Xn, yn):.1%}; "
      f"bosque sobre la señal cruda {rf.score(Xn, yn):.1%}")
Fz = np.abs(np.fft.rfft(red.p[0][np.abs(red.p[2]).argmax()], 256))
print(f"el filtro más fuerte responde a la frecuencia {Fz.argmax()/256:.2f}; el golpe suena a 0.31")

# 4. La trampa: tramos de la misma máquina en entrenamiento y en prueba, con solo ocho máquinas
esp = lambda X: np.abs(np.fft.rfft(X))[:, :40]   # el zumbido delata a la máquina
X, y, g = datos([maquina(i % 2) for i in range(8)], 100); i = rng.permutation(len(X)); a, b = i[:600], i[600:]
f = lambda A, u: RandomForestClassifier(200, random_state=0, n_jobs=2).fit(esp(A), u)
print(f"bosque con espectro bajo: al azar {f(X[a], y[a]).score(esp(X[b]), y[b]):.0%}; "
      f"en máquinas nuevas {f(X, y).score(esp(Xn), yn):.0%}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **El patrón es local.** Si importan relaciones entre extremos lejanos, usa más profundidad, filtros dilatados o atención.
- **La posición no importa.** Si importa (el borde superior de un horno), agrega las coordenadas como canal.
- **Escala parecida.** Una cámara más cercana cambia el tamaño del defecto. Entrena con varias escalas.
- **Cambio de cámara o de luz.** Es la causa más común de caída en producción. Guarda imágenes de cada turno.
- **Clases desbalanceadas.** Con 2 % de fallas, el acierto engaña: usa precisión y recuperación.

## Comparación con alternativas

| Opción | Cuándo |
|---|---|
| Rasgos a mano más boosting | pocos datos, física conocida |
| **Convolucional 1D o 2D** | patrones locales, posición libre |
| Preentrenada ajustada | imágenes, cientos de ejemplos |
| Transformer visual | muchos datos o preentrenado |
| Recurrente | secuencias largas y ordenadas |

## En minería y cemento

- **Cal libre con cámara.** Una red temporal sobre imágenes infrarrojas del cabezal del horno reporta cerca de 3 % de error ([ci-tec, Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato del proveedor).
- **Fatiga de conductores.** Un estudio en minas peruanas con redes ligeras detectó más de 72 % de los síntomas ([IEEE, 2022](https://ieeexplore.ieee.org/document/9870046/), artículo). Pregunta siempre cuántas falsas alarmas por turno.
- **Clínker al microscopio.** Clasificar alita y belita por textura es un proyecto natural si tienes láminas etiquetadas. La segmentación está en el tema 8.11.
- **Con rasgos conocidos,** la envolvente del tema 9.14 puede bastar. Compara antes de elegir la red.

## En banca

Lectura de cheques y documentos, verificación de identidad, detección de documentos adulterados. En series de pagos, una red 1D encuentra formas (tres retrasos seguidos y un pago grande) sin importar el mes. El riesgo es el mismo: que reconozca la agencia que escaneó y no el fraude.

## Errores comunes

1. **Partir al azar imágenes de la misma muestra** entre entrenamiento y prueba.
2. **No calcular el campo receptivo.**
3. **Entrenar desde cero con 300 imágenes.**
4. **Aumentar datos antes de partir:** la misma imagen girada queda a los dos lados.
5. **Confiar en el mapa de calor** como explicación completa. Es una pista.

## Práctica guiada

Clasifica imágenes de clínker o señales de rodamientos con una red pequeña y revisa sus errores.

1. Corre el código y cambia el filtro de 16 a 6 muestras. ¿Qué acierto queda?
2. Usa 4 máquinas para entrenar en lugar de 24. ¿Desde cuántas generaliza?
3. Reescribe la red en PyTorch con `Conv1d` y compara el resultado.
4. Agrega una falla nueva con otro sonido y mira la matriz de confusión.
5. Guarda las 20 peores predicciones y clasifícalas por causa.

Quedó bien si tu partición es por máquina y puedes demostrarlo.

## Preguntas de entrevista técnica

**1. ¿Por qué una convolucional tiene menos parámetros que una densa?** Porque comparte el mismo filtro en todas las posiciones y solo conecta vecinos.

**2. ¿Equivarianza o invarianza?** La convolución es equivariante: el mapa se mueve con el patrón. La agrupación global vuelve invariante la respuesta.

**3. ¿Cómo aumentas el campo receptivo?** Más capas, pasos o agrupación, filtros más grandes o dilatados.

**4. Tu modelo tiene 99 % en prueba y falla en planta. ¿Qué sospechas?** Fuga por muestra o máquina, o un cambio de cámara, luz o equipo que no estaba en los datos.

## Dónde profundizar en tu cuaderno

- *155 - Understanding Deep Learning (2025)* y *294 - Deep Learning with Python*, en tu cuaderno 08: por sus títulos, para la teoría y la práctica de las convolucionales.
- El entrenamiento con PyTorch está en el tema 8.10 y la transferencia en el 8.9.

## Comprueba que lo entendiste

1. ¿Qué salida da una imagen de 128 con filtro 5, relleno 2 y paso 2?
2. ¿Cuántos parámetros tiene una convolución 3×3 de 32 a 64 canales?
3. ¿Por qué el bosque sobre la señal cruda acierta apenas más que una moneda?
