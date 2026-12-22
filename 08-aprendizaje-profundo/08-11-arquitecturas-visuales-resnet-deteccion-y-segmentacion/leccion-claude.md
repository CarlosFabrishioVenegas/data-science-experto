# Arquitecturas visuales: ResNet, detección y segmentación

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

Clasificar dice qué hay en la foto, detectar dice dónde y segmentar dice exactamente qué píxeles. La red de base se reutiliza; lo que decide el proyecto es la tarea bien elegida, las etiquetas y la luz.

## Intuición

Le muestras a alguien una foto de una faja con mineral. «¿Hay rocas grandes?» Sí. Eso es clasificar. «¿Dónde?» Dibuja recuadros. Eso es detectar. «Pinta cada roca sin salirte del borde». Eso es segmentar, y toma veinte veces más tiempo de etiquetar.

Empieza preguntando qué decisión sigue. Si solo vas a parar la faja ante una roca enorme, basta clasificar. Si quieres el tamaño medio del material, necesitas segmentar.

Sobre la profundidad: una red de cien capas es un teléfono malogrado de cien personas. El mensaje de corrección llega al primero convertido en nada. Las **conexiones residuales** le dan a cada persona una copia del mensaje original además de lo que le susurró el anterior.

## Definición formal

**Bloque residual:** y = x + F(x). La red aprende la **corrección** a la identidad. El gradiente tiene un camino directo: ∂y/∂x = I + ∂F/∂x.

**De una idea a otra:** LeNet (dígitos) → AlexNet y VGG (más profundas) → **ResNet** (atajos) → EfficientNet (equilibrar ancho, fondo y resolución) → Vision Transformer (parches con atención, tema 8.7).

**IoU** = área de la intersección/área de la unión entre la caja propuesta y la real.

**Supresión de no máximos (NMS):** entre cajas que se pisan, queda la de mayor confianza.

**Precisión media (AP):** área bajo la curva de precisión y recuperación al bajar el umbral. **mAP:** promedio entre clases. mAP@0,5 cuenta como acierto un IoU ≥ 0,5.

**Dice** = 2·|A ∩ B|/(|A| + |B|), para máscaras. Es el F1 de los píxeles.

**Detectores.** Dos etapas (propone regiones y clasifica): precisos. Una etapa (familia YOLO): rápidos. **Segmentación:** U-Net, que baja de resolución para entender y sube con atajos para dibujar.

## Desarrollo paso a paso

**Paso 1. Escribir la decisión** y elegir la tarea más simple que la responde.

**Paso 2. Fijar la cámara y la luz.** Un soporte firme, un foco constante y limpieza semanal valen más que cambiar de arquitectura.

**Paso 3. Etiquetar con una guía.** Dos personas etiquetan las mismas 50 imágenes. Si su Dice es 0,85, tu modelo no pasará mucho de ahí.

**Paso 4. Partir por muestra o fecha.**

**Paso 5. Base simple:** umbral de gris o rasgos con un bosque. A veces termina el proyecto ahí.

**Paso 6. Modelo preentrenado** y ajuste fino. ResNet o ViT pequeños para clasificar, una familia YOLO para detectar, U-Net para segmentar.

**Paso 7. Evaluar con la medida de la decisión:** no solo Dice, también el error en % de alita o en el tamaño medio.

**Paso 8. Llevar al borde:** reducir precisión numérica (tema 14.13), medir latencia en el equipo real, registrar imágenes dudosas.

## Ejemplo resuelto con números

**Atajos.** Gradiente que llega a la primera de 60 capas: sin atajos, **0,0006**; con atajos, **4,2**. Con el primero, las capas iniciales no aprenden nunca.

**IoU a mano.** Cajas (10, 10, 50, 50) y (20, 20, 60, 60). Intersección = 30·30 = 900. Unión = 1 600 + 1 600 − 900 = 2 300. IoU = **0,39**: con umbral de 0,5 es un error, aunque a ojo se vea cerca.

**AP a mano.** Seis detecciones ordenadas por confianza: acierto, acierto, falla, acierto, falla, acierto. Hay 5 rocas reales.

- Recuperación tras cada acierto: 0,2, 0,4, 0,6, 0,8. Precisión (suavizada): 1, 1, 0,75, 0,67.
- AP = 0,2·(1 + 1 + 0,75 + 0,67) = **0,68**. La quinta roca nunca se encontró y por eso no puede llegar a 1.

**Micrografías simuladas de clínker** (alita, belita y fase intersticial). Se entrena con cuatro muestras de luz pareja y se prueba con seis muestras nuevas y peor iluminadas:

| Método | Dice alita | Dice belita | Error en % de alita |
|---|---|---|---|
| Solo nivel de gris | 0,70 | 0,66 | 9,1 puntos |
| Bosque con textura, luz sin corregir | 0,90 | 0,87 | 3,5 |
| **Bosque con textura y luz corregida** | **0,96** | **0,95** | **1,1** |

Restar la sombra lenta del microscopio, **una línea de código**, bajó el error a un tercio. Ningún cambio de arquitectura habría dado eso tan barato.

**La trampa.** El modelo sin corregir, medido en píxeles de la **misma** foto, da Dice de 0,99. En muestras nuevas, 0,90. El píxel vecino es casi el mismo dato.

## En Python

```python
import numpy as np
from scipy.ndimage import gaussian_filter, uniform_filter
from scipy.spatial import cKDTree
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestClassifier
rng = np.random.default_rng(11)

# 1. ¿Por qué ayudan las conexiones residuales? Gradiente que llega a la primera de 60 capas
def gradiente(residual, L=60, d=64):
    x = rng.normal(size=d); J = np.eye(d)
    for _ in range(L):
        W = rng.normal(0, np.sqrt(1.6/d), (d, d))*(0.12 if residual else 1); h = W @ x; D = (h > 0)[:, None]*W
        x, J = (x + np.maximum(h, 0), J + D @ J) if residual else (np.maximum(h, 0), D @ J)
    return np.linalg.norm(J)/np.sqrt(d)
print("gradiente típico en la capa 1: sin atajos {:.1e}, con atajos {:.1f}".format(
    *(np.median([gradiente(r) for _ in range(9)]) for r in (False, True))))

# 2. IoU, supresión de no máximos y precisión media, a mano. Cajas x1, y1, x2, y2
def iou(a, b):
    w = max(0, min(a[2], b[2]) - max(a[0], b[0])); h = max(0, min(a[3], b[3]) - max(a[1], b[1])); i = w*h
    return i/((a[2] - a[0])*(a[3] - a[1]) + (b[2] - b[0])*(b[3] - b[1]) - i)
print(f"IoU de (10,10,50,50) y (20,20,60,60): {iou((10, 10, 50, 50), (20, 20, 60, 60)):.2f}")
def nms(cajas, conf, u=0.5):
    q, orden = [], list(np.argsort(conf)[::-1])
    while orden: k = orden.pop(0); q.append(int(k)); orden = [j for j in orden if iou(cajas[k], cajas[j]) < u]
    return q
print("quedan tras NMS:", nms([(10, 10, 50, 50), (12, 11, 52, 49), (70, 20, 95, 60)], [0.9, 0.8, 0.7]))
def ap(aciertos, n_reales):                      # detecciones ordenadas de mayor a menor confianza
    tp = np.cumsum(aciertos); pr = tp/np.arange(1, len(tp) + 1); rc = tp/n_reales
    pr = np.maximum.accumulate(pr[::-1])[::-1]; return float(np.sum(np.diff(np.r_[0, rc])*pr))
print(f"AP con aciertos 1,1,0,1,0,1 y 5 rocas reales: {ap([1, 1, 0, 1, 0, 1], 5):.2f}")

# 3. Micrografías simuladas de clínker: alita (0), belita (1) y fase intersticial (2)
def micrografia(luz, n=140):
    p = rng.uniform(0, n, (70, 2)); fase = rng.choice(2, 70, p=[0.68, 0.32]); yy, xx = np.mgrid[:n, :n]
    d, i = cKDTree(p).query(np.c_[yy.ravel(), xx.ravel()], k=2)
    m = np.where(d[:, 1] - d[:, 0] < 2.2, 2, fase[i[:, 0]]).reshape(n, n)       # entre granos queda la matriz
    g = np.choose(m, [118., 100., 165.]) + (m == 1)*9*np.sin(xx*1.3 + yy*0.6)   # la belita tiene estrías
    sombra = luz*((xx - n/2)*np.cos(luz) + (yy - n/2)*np.sin(luz))/n            # iluminación despareja
    return gaussian_filter(g, 0.7) + sombra + rng.normal(0, 7, (n, n)), m
def rasgos(g, corrige=True):
    z = g - gaussian_filter(g, 30) if corrige else g             # quita la sombra lenta del microscopio
    r = [z] + [gaussian_filter(z, s) for s in (1, 2, 4)]
    r += [np.sqrt(np.maximum(uniform_filter(z**2, w) - uniform_filter(z, w)**2, 0)) for w in (5, 11)]
    return np.stack(r, -1).reshape(-1, 6)
dice = lambda a, b, k: 2*((a == k) & (b == k)).sum()/((a == k).sum() + (b == k).sum())
tr = [micrografia(rng.uniform(-25, 25)) for _ in range(4)]       # luz casi pareja
te = [micrografia(rng.uniform(-60, 60)) for _ in range(6)]       # otras muestras, con peor luz
def bosque(corrige):
    X = np.concatenate([rasgos(g, corrige) for g, _ in tr]); y = np.concatenate([m.ravel() for _, m in tr])
    i = rng.choice(len(X), 16_000, replace=False)
    return RandomForestClassifier(120, min_samples_leaf=4, random_state=0, n_jobs=2).fit(X[i], y[i])
def grises(g):                                   # solo el nivel de gris: tres grupos ordenados
    k = KMeans(3, n_init=3, random_state=0).fit(g.reshape(-1, 1)); o = np.argsort(k.cluster_centers_.ravel())
    return np.array([1, 0, 2])[np.argsort(o)][k.labels_]
R1, R2 = bosque(False), bosque(True)
alita = lambda p: 100*(p == 0).sum()/(p < 2).sum()               # % de alita entre los silicatos
for q, f in [("solo nivel de gris", grises),
             ("bosque, luz sin corregir", lambda g: R1.predict(rasgos(g, False))),
             ("bosque, luz corregida", lambda g: R2.predict(rasgos(g)))]:
    P = [(f(g), m.ravel()) for g, m in te]; D = [np.mean([dice(p, m, k) for p, m in P]) for k in (0, 1)]
    e = np.mean([abs(alita(p) - alita(m)) for p, m in P])
    print(f"{q:25s} Dice alita {D[0]:.2f}, belita {D[1]:.2f} · error en % de alita: {e:.1f} puntos")
g, m = tr[0]; X, y = rasgos(g, False), m.ravel(); i = rng.permutation(len(X)); a, b = i[:9000], i[9000:]
f = RandomForestClassifier(120, random_state=0, n_jobs=2).fit(X[a], y[a])
print(f"luz sin corregir, medido en píxeles de la misma foto: Dice alita {dice(f.predict(X[b]), y[b], 0):.2f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Objetos pequeños.** Si la grieta mide 5 píxeles y la red reduce 32 veces, desaparece. Recorta en mosaicos o usa más resolución.
- **Objetos pegados.** La segmentación por clase une rocas vecinas. Necesitas segmentación por instancia o separar bordes.
- **Lente sucio, polvo, vapor.** Entrena un aviso de «no veo bien» y no fuerces una respuesta.
- **Etiquetas inconsistentes.** Si dos personas no coinciden, arregla la guía antes que el modelo.
- **NMS con objetos amontonados.** Borra rocas reales. Sube el umbral o usa variantes suaves.

## Comparación con alternativas

| Necesidad | Opción |
|---|---|
| ¿hay o no hay? | clasificador preentrenado |
| contar y ubicar | detector de una etapa |
| medir área o tamaño | U-Net o segmentación por instancia |
| pocas etiquetas | rasgos y bosque; modelos que segmentan con un clic |
| video en tiempo real | una etapa, precisión reducida |
| textura mineral | microscopía con difracción como referencia |

## En minería y cemento

- **Espuma de flotación.** Una revisión de 2026 la considera la medición sin contacto más madura y detalla qué le falta a un modelo para ser un sensor industrial ([Sensors, 2026](https://www.mdpi.com/1424-8220/26/17/5560), revisión).
- **Rocas en la faja.** En una planta de cal alemana, cámaras permitieron aceptar 3 % más material para chancar ([OreScanner, Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato del proveedor).
- **Combustible alterno.** Con cámaras visibles e infrarrojas, lo que quedaba sin quemar bajó de 6 % a 3 % (Ripik.AI, misma conferencia, dato del proveedor).
- **Tu proyecto natural.** Si contaste alita y belita al microscopio, sabes algo que casi ningún científico de datos sabe: cuándo la etiqueta está mal.

## En banca

Lectura de documentos: detectar dónde está cada campo, segmentar firmas, encontrar zonas retocadas. La decisión también manda: para saber si falta una firma basta clasificar. Y las imágenes de clientes son datos personales: minimiza, cifra y define cuándo se borran.

## Errores comunes

1. **Medir con imágenes casi iguales a las de entrenamiento.**
2. **Segmentar cuando bastaba clasificar.**
3. **Reportar mAP** y no lo que le importa a la operación.
4. **Cambiar de red** cuando el problema era la luz.
5. **Olvidar la clase «no se ve».**

## Práctica guiada

Segmenta fases de clínker en micrografías o detecta rocas en una faja con un modelo preentrenado.

1. Corre el código y sube la sombra a 100. ¿Cuál método aguanta?
2. Entrena con una sola muestra en vez de cuatro.
3. Calcula el error en % de alita según el área analizada: 25 %, 50 % y 100 % de la foto.
4. Ajusta un U-Net pequeño en Colab con tus micrografías y compáralo con el bosque.
5. Escribe la guía de etiquetado con diez ejemplos difíciles.

Quedó bien si dos personas que usan tu guía coinciden con Dice mayor que 0,9.

## Preguntas de entrevista técnica

**1. ¿Por qué ayudan las conexiones residuales?** Dan un camino directo al gradiente y facilitan que una capa extra no empeore el resultado: le basta aprender cero.

**2. ¿Qué diferencia hay entre IoU y Dice?** Miden lo mismo con otra escala: Dice = 2·IoU/(1 + IoU). Dice es más alto para el mismo resultado.

**3. ¿Detector de una o dos etapas?** Una, si manda la latencia. Dos, si los objetos son pequeños y manda la precisión.

**4. ¿Cómo validarías un sistema de visión en planta?** Con días y turnos completos no vistos, midiendo la decisión final y con un plan para cuando la cámara se ensucie.

## Dónde profundizar en tu cuaderno

- *155 - Understanding Deep Learning (2025)*, en tu cuaderno 08: por su título, para redes residuales y arquitecturas.
- Conviene agregar: Szeliski, *Computer Vision: Algorithms and Applications*, con versión de acceso libre.

## Comprueba que lo entendiste

1. Calcula el IoU de (0, 0, 10, 10) y (5, 0, 15, 10).
2. Si el Dice es 0,80, ¿cuánto vale el IoU?
3. Quieres el P80 del material en la faja. ¿Qué tarea eliges y por qué?
