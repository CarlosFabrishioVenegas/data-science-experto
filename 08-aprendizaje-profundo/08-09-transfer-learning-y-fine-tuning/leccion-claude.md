# Transfer learning y fine-tuning

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

En vez de enseñar desde cero, tomas un modelo que ya aprendió algo parecido y lo ajustas con tus pocos ejemplos. Se gana mucho cuando hay pocos datos, y se pierde todo si lo ajustas con brusquedad.

## Intuición

Contratas a una persona que manejó camiones diez años y le enseñas a manejar un cargador frontal. No empiezas por explicarle qué es un volante. Le enseñas lo distinto: los controles y el balance de la pala.

Si la presionas demasiado la primera semana, pasa algo raro: se confunde, pierde los reflejos que traía y no gana los nuevos. Y si al mes le pides que vuelva al camión, quizá esté torpe. Olvidó algo.

En una red es igual. Las primeras capas aprendieron cosas generales, como bordes y trazos. Las últimas, cosas específicas de la tarea vieja. Lo general se conserva y lo específico se cambia, despacio.

## Definición formal

**Modelo base:** entrenado en una tarea de origen con muchos datos. **Tarea de destino:** la tuya, con pocos.

**Formas de usarlo, de menos a más cambio:**

1. **Extraer características:** congelar todo y entrenar solo la salida.
2. **Descongelar por etapas:** la salida, luego la última capa oculta, y así.
3. **Ajuste fino completo** con tasa de aprendizaje baja, menor en las primeras capas.
4. **Adaptadores (LoRA, tema 14.16):** la base queda fija y se entrenan piezas pequeñas.

**Congelar:** tasa cero en esa capa.

**Olvido catastrófico:** al ajustar para lo nuevo, el modelo empeora en lo viejo. Se reduce con tasa baja, con adaptadores o con **repaso** (mezclar ejemplos viejos).

**Transferencia negativa:** el modelo base estorba, porque los dominios se parecen poco. Desde cero sale mejor.

## Desarrollo paso a paso

**Paso 1. Una línea base barata.** Regresión logística o boosting con tus pocos datos. Si nada la supera, terminaste.

**Paso 2. Probar el modelo base sin tocarlo** en tus datos. Te dice qué tan parecidos son los dominios.

**Paso 3. Preparar la entrada igual que en el original:** mismo tamaño, misma escala, mismos colores. Es la causa más común de malos resultados.

**Paso 4. Entrenar solo la salida.**

**Paso 5. Descongelar por etapas** y anotar cuánto gana cada una.

**Paso 6. Tasa baja:** entre 3 y 30 veces menor que la del entrenamiento original.

**Paso 7. Medir en lo nuevo y en lo viejo,** si el modelo seguirá usándose en ambos.

**Paso 8. Revisar licencia y origen** del modelo base antes de llevarlo a producción.

## Ejemplo resuelto con números

**Contar lo que se entrena.** La red tiene capas de 6 240, 4 656 y 490 parámetros. Descongelar solo la salida entrena 490 de 11 386: **4 %**. Con 20 fotos es lo razonable.

**Dos plantas.** El modelo lee números en fotos de la planta A y acierta 99 %. La planta B usa otra cámara: algo girada, con menos contraste y ruido. Ahí, sin tocarlo, baja a **66 %**.

Se etiquetan 2, 5 o 20 fotos por número en B:

| Estrategia | 2 fotos | 5 fotos | 20 fotos | Queda en A |
|---|---|---|---|---|
| Red desde cero | 63 % | 76 % | 86 % | |
| Regresión logística | 68 % | 80 % | 87 % | |
| Descongelar la salida | 75 % | 80 % | 82 % | 91 % |
| Descongelar dos capas | 78 % | 80 % | 86 % | 92 % |
| **Descongelar todo, tasa baja** | **81 %** | **84 %** | **89 %** | 95 % |
| Todo, con repaso de A | 82 % | 85 % | 88 % | **97 %** |
| Todo, tasa 30 veces mayor | 15 % | 13 % | 12 % | 11 % |

Qué se lee aquí:

- **La ventaja se encoge.** Con 2 fotos, transferir gana 18 puntos a empezar de cero. Con 20, tres.
- **La línea base es dura.** Con 20 fotos, una regresión logística le gana a dos de las formas de transferir. Quien no la prueba no se entera.
- **Congelar demasiado tiene techo.** La salida sola se estanca en 82 %: las capas congeladas nunca vieron esa cámara.
- **La tasa alta lo borra todo.** 12 % en diez clases es adivinar. Y tampoco queda nada en A.
- **El olvido.** Ajustar para B costó 4 puntos en A. Mezclar fotos viejas lo deja en 2.

**La trampa.** Con 5 fotos por número, un solo sorteo puede mover el resultado tres puntos. La tabla promedia 15 sorteos. Quien compara estrategias con una sola corrida está comparando suerte.

## En Python

```python
import numpy as np
from scipy.ndimage import rotate
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
rng = np.random.default_rng(4)

# Planta A: 900 fotos de números, bien tomadas. Planta B: otra cámara, algo girada, con menos contraste y ruido
X, y = load_digits(return_X_y=True); o = rng.permutation(len(y)); X, y = X[o]/16, y[o]
def camara_b(X):
    Z = np.array([rotate(x.reshape(8, 8), 12, reshape=False, order=1).ravel() for x in X])
    return .12 + .7*Z + rng.normal(0, .10, Z.shape)
XA, yA, XA1, yA1 = X[:900], y[:900], X[900:1100], y[900:1100]
XB, yB, XB1, yB1 = camara_b(X[1100:1400]), y[1100:1400], camara_b(X[1400:]), y[1400:]

class Red:                                       # 64 entradas, dos capas ocultas y 10 salidas
    def __init__(s):
        s.P = [(rng.normal(0, (2/a)**.5, (a, b)), np.zeros(b)) for a, b in ((64, 96), (96, 48), (48, 10))]
    def pasa(s, X):
        H = [X]
        for i, (W, b) in enumerate(s.P): z = H[-1] @ W + b; H.append(np.maximum(z, 0) if i < 2 else z)
        return H
    def entrena(s, X, y, tasas, pasos=400):      # una tasa por capa; 0 la congela
        m = [(0*W, 0*b) for W, b in s.P]
        for _ in range(pasos):
            i = rng.integers(0, len(X), 32); H = s.pasa(X[i]); z = np.exp(H[-1] - H[-1].max(1, keepdims=True))
            g = (z/z.sum(1, keepdims=True) - np.eye(10)[y[i]])/32
            for c in (2, 1, 0):
                gW, gb = H[c].T @ g, g.sum(0); g = (g @ s.P[c][0].T)*(H[c] > 0); (W, b), (u, v) = s.P[c], m[c]
                u, v = .9*u + gW, .9*v + gb; m[c] = (u, v); s.P[c] = (W - tasas[c]*u, b - tasas[c]*v)
        return s
    def copia(s): r = Red(); r.P = [(W.copy(), b.copy()) for W, b in s.P]; return r
    def score(s, X, y): return (s.pasa(X)[-1].argmax(1) == y).mean()
base = Red().entrena(XA, yA, [.03]*3, 2000)
print(f"modelo de A: {base.score(XA1, yA1):.0%} en A y {base.score(XB1, yB1):.0%} en B sin tocarlo")
params = [W.size + b.size for W, b in base.P]; print("parámetros por capa:", params)

# Formas de llevarlo a la planta B, según cuántas fotos se etiquetan por cada número
def pocas(n): return np.concatenate([rng.permutation(np.flatnonzero(yB == c))[:n] for c in range(10)])
def repaso(X, y):                                # mitad fotos de B y mitad fotos viejas de A
    i, j = rng.integers(0, len(X), 400), rng.integers(0, len(XA), 400)
    return base.copia().entrena(np.r_[X[i], XA[j]], np.r_[y[i], yA[j]], [.01]*3, 800)
F = {"red desde cero": lambda X, y: Red().entrena(X, y, [.03]*3),
     "regresión logística": lambda X, y: LogisticRegression(max_iter=3000).fit(X, y),
     "descongelar la salida": lambda X, y: base.copia().entrena(X, y, [0, 0, .01]),
     "descongelar dos capas": lambda X, y: base.copia().entrena(X, y, [0, .01, .01]),
     "descongelar todo": lambda X, y: base.copia().entrena(X, y, [.01]*3), "todo, con repaso de A": repaso,
     "todo, tasa 30 veces mayor": lambda X, y: base.copia().entrena(X, y, [.3]*3)}
print("acierto en B con 2, 5 y 20 fotos por número, y en A después del ajuste con 20:")
for q, f in F.items():
    r = []
    for n in (2, 5, 20):
        M = [f(XB[i], yB[i]) for i in (pocas(n) for _ in range(15))]
        r.append(np.mean([m.score(XB1, yB1) for m in M]))
    print(f"  {q:26s}", " · ".join(f"{a:.0%}" for a in r), f"| A {np.mean([m.score(XA1, yA1) for m in M]):.0%}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Los dominios se parecen.** Si el modelo base acierta en tus datos apenas más que el azar, espera poco. Con una cámara muy girada en este mismo ejemplo, transferir deja de ganar.
- **Normalización por lotes.** Al descongelar con lotes pequeños, sus promedios se arruinan. Congélala o usa otra normalización.
- **Fuga.** Tus fotos de prueba podrían estar en el conjunto con el que se entrenó el modelo base.
- **Sesgos heredados.** El modelo trae los de sus datos. Mide por segmento.
- **Licencia.** Algunos modelos prohíben el uso comercial o piden atribución.

## Comparación con alternativas

| Situación | Haz |
|---|---|
| Pocos datos, dominio parecido | congelar y entrenar la salida |
| Pocos datos, dominio algo distinto | todo, tasa baja y repaso |
| Muchos datos, dominio parecido | ajuste fino completo |
| Muchos datos, dominio lejano | desde cero, o base solo como inicio |
| Tablas con columnas propias | boosting |

## En minería y cemento

- **Granulometría por imagen en otra faja.** Modelo de la faja 1 y cien fotos de la faja 2. Es exactamente la tabla de arriba.
- **Clínker al microscopio.** Un modelo de imágenes generales y pocas muestras etiquetadas por el laboratorio. Reparte la prueba por muestra y no por foto (tema 8.11).
- **De un molino a otro.** En sensores también se transfiere: entrena con el molino que tiene historia y ajusta con un mes del nuevo.

## En banca

- **Textos.** Un codificador en español ajustado con mil reclamos etiquetados.
- **Scorecard de un producto nuevo.** La versión clásica es usar el puntaje del producto conocido como variable y agregar pocas más. Es transferencia sin red neuronal, y se explica en una página.
- **Validación.** Pide la línea base simple, el resultado sin ajustar, la tasa por capa y el efecto en los segmentos donde el modelo ya se usaba.

## Errores comunes

1. **Usar una tasa de aprendizaje alta** que borra lo aprendido.
2. **No comparar con una línea base simple.**
3. **Preparar las imágenes distinto** que en el entrenamiento original.
4. **Descongelar todo de golpe** con veinte ejemplos y sin parada temprana.
5. **Olvidarse del olvido:** ajustar para una planta y seguir usándolo en la otra.

## Práctica guiada

Afina un modelo de imágenes con 500 fotos propias y mide la ganancia al descongelar.

1. Corre el código y sube el giro de la cámara de 12 a 35 grados. ¿Qué estrategia gana ahora?
2. Prueba tasas de 0,001, 0,01 y 0,1 al descongelar todo. Dibuja la curva.
3. Con tus fotos: modelo preentrenado de torchvision en Colab, salida primero y luego dos bloques.
4. Reporta promedio y rango de cinco sorteos por estrategia.
5. Escribe una línea: cuántas fotos justifican el ajuste frente a la regresión logística.

Quedó bien si tu tabla incluye la fila «sin tocarlo» y la fila «línea base simple».

## Preguntas de entrevista técnica

**1. ¿Qué capas congelas?** Las primeras, si hay pocos datos y dominios parecidos. Cuanto más distinto el dominio, más descongelo, con tasa baja.

**2. ¿Qué es el olvido catastrófico?** Perder rendimiento en la tarea vieja al ajustar para la nueva. Se controla con tasa baja, repaso o adaptadores.

**3. ¿Cuándo la transferencia no ayuda?** Dominios lejanos o muchos datos propios. Se detecta comparando con entrenar desde cero.

**4. ¿Por qué tasas distintas por capa?** Porque lo general está al inicio y conviene moverlo poco; lo específico está al final.

## Dónde profundizar en tu cuaderno

- *294 - Deep Learning with Python*, en tu cuaderno 08: por su título, para la práctica con redes de imágenes.
- *155 - Understanding Deep Learning (2025)*, en el mismo cuaderno: por su título, para la base.

## Comprueba que lo entendiste

1. Tu modelo base acierta 30 % en diez clases de tu dominio. ¿Esperas mucho de la transferencia?
2. ¿Por qué descongelar solo la salida se queda en 82 % aunque agregues fotos?
3. ¿Qué harías si el modelo ajustado debe servir en las dos plantas?
