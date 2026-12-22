# Calibración de probabilidades

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Un modelo está calibrado si, entre todos los casos a los que les dio 10 %, ocurre en 10 de cada 100. Ordenar bien no lo garantiza, y sin eso la probabilidad no sirve para poner precio ni para provisionar.

## Intuición

Un pronosticador dice «70 % de lluvia» muchos días. Si llovió en 70 de cada 100, está calibrado. Si llovió en 40, ordena quizá muy bien (cuando dice 70 llueve más que cuando dice 30), pero sus números no se pueden usar para decidir si cancelas la voladura.

Muchos modelos flexibles exageran: cuando están seguros, dicen 99 % y aciertan 85. Es el resultado de ajustarse demasiado a los datos de entrenamiento. La calibración es un traductor que se pone al final: no cambia el orden, corrige la escala.

## Definición formal

- **Calibración:** entre los casos a los que el modelo les da p, la fracción con Y = 1 es p. Se escribe P(Y = 1 | puntaje = p) = p, para todo p.
- **Curva de confiabilidad:** en cada grupo de casos, probabilidad media predicha contra frecuencia observada. La diagonal es lo perfecto.
- **ECE (error de calibración esperado):** promedio, ponderado por tamaño de grupo, de |observado − predicho|.
- **Brier** = calibración − resolución + incertidumbre. La primera parte se corrige con recalibración; la segunda mide cuánto separa el modelo; la tercera depende solo de la prevalencia.

Métodos sobre el puntaje s o su logit:

- **Platt:** p = σ(a + b·s). Dos parámetros.
- **Beta:** tres parámetros, admite asimetría.
- **Isotónica:** función escalonada que no decrece. Sin forma fija.
- **Solo intercepto:** mueve todas las probabilidades a una nueva media.

## Desarrollo paso a paso

**Paso 1. Separar datos.** El calibrador se ajusta con casos que el modelo no vio. Si usas los de entrenamiento, aprenderá que el modelo es perfecto.

**Paso 2. Dibujar.** Agrupa en 10 o 20 grupos con la misma cantidad de casos. Pon intervalos: con 50 casos y p = 0,05, el margen es de ± 6 puntos y casi cualquier curva parece aceptable.

**Paso 3. Leer Platt.** Trabaja sobre el logit de la probabilidad original: logit(p nueva) = a + b·logit(p vieja).

- b < 1: el modelo exageraba. Acerca los extremos al centro.
- b > 1: era tímido.
- a ≠ 0: el nivel general estaba corrido.

**Paso 4. Elegir el método.** Con menos de unos mil eventos, Platt o beta. Con muchos, isotónica. La isotónica crea empates, y por eso puede bajar un poco el AUC.

**Paso 5. Recalibrar solo el nivel.** Si la mora general cambia y el orden no, se mueve el intercepto:

logit(p nueva) = logit(p vieja) + [ logit(π nueva) − logit(π vieja) ]

Es exacto en promedio cuando todas las p son bajas y muy cercano en general; para que la media quede justo en π se busca el desplazamiento con una raíz.

**Paso 6. Revisar por segmento.** Un modelo puede estar calibrado en total y fallar por el doble en independientes. Se revisan los segmentos que se usan para decidir, no todos los cruces posibles.

**Paso 7. Vigilar en el tiempo.** La calibración es lo primero que se rompe cuando cambia la economía. El AUC puede seguir igual.

## Ejemplo resuelto con números

Un boosting con muchas iteraciones, 15 000 casos para entrenar, 10 000 para calibrar y 20 000 para probar:

| | AUC | Brier | Log-loss | ECE |
|---|---|---|---|---|
| Sin calibrar | 0,755 | 0,0871 | 0,3128 | 0,028 |
| Platt | 0,755 | 0,0862 | 0,2998 | 0,011 |
| Isotónica | 0,754 | 0,0863 | 0,3023 | 0,008 |

Por quintos de riesgo:

| Grupo | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Predicha, sin calibrar | 0,3 % | 1,8 % | 4,5 % | 9,8 % | 30,9 % |
| Predicha, con Platt | 1,8 % | 4,8 % | 8,2 % | 12,8 % | 25,2 % |
| Observada | 2,5 % | 4,6 % | 7,7 % | 12,1 % | 27,5 % |

1. Sin calibrar, el grupo más seguro dice 0,3 % y cae 2,5 %: ocho veces más. El más riesgoso dice 30,9 % y cae 27,5 %. Exagera en los dos extremos.
2. La pendiente de Platt es 0,58, menor que 1: lo mismo dicho en un número.
3. El AUC no cambia, porque Platt conserva el orden.
4. Si pusieras precio con el modelo original, regalarías crédito al grupo 1.

**Mover el nivel a mano.** La mora media pasa de 2 % a 3 %. Desplazamiento: logit(0,03) − logit(0,02) = −3,476 + 3,892 = 0,416.

- Un cliente con 0,5 % pasa a 0,76 %. Uno con 8 % pasa a 11,6 %.
- No se multiplica todo por 1,5: 8 % · 1,5 sería 12 %. En los extremos la diferencia crece, y multiplicar puede dar más de 100 %.

## En Python

```python
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.isotonic import IsotonicRegression
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import brier_score_loss, log_loss, roc_auc_score

rng = np.random.default_rng(14)
n = 45_000
X = rng.normal(size=(n, 6))
eta = -2.6 + 0.9*X[:, 0] - 0.6*X[:, 1] + 0.5*X[:, 0]*X[:, 2] + 0.3*X[:, 3]
y = rng.random(n) < 1 / (1 + np.exp(-eta))
a, b, c = np.split(np.arange(n), [15_000, 25_000])          # entrenar, calibrar, probar
gb = HistGradientBoostingClassifier(max_iter=250, learning_rate=0.1, early_stopping=False,
                                    random_state=0).fit(X[a], y[a])
pb, pc = gb.predict_proba(X[b])[:, 1], gb.predict_proba(X[c])[:, 1]
lg = lambda p: np.log(p.clip(1e-6, 1 - 1e-6) / (1 - p.clip(1e-6, 1 - 1e-6)))

platt = LogisticRegression(C=1e6).fit(lg(pb)[:, None], y[b])
iso = IsotonicRegression(out_of_bounds="clip").fit(pb, y[b])
P = {"sin calibrar": pc, "Platt": platt.predict_proba(lg(pc)[:, None])[:, 1], "isotónica": iso.predict(pc)}

def ece(p, y, k=10):                                        # error de calibración esperado
    g = np.array_split(np.argsort(p), k)
    return sum(len(i) * abs(p[i].mean() - y[i].mean()) for i in g) / len(p)
for k, p in P.items():
    print(f"{k:13s} AUC {roc_auc_score(y[c], p):.4f} | Brier {brier_score_loss(y[c], p):.4f} | "
          f"log-loss {log_loss(y[c], p.clip(1e-4, 1-1e-4)):.4f} | ECE {ece(p, y[c]):.4f}")
print("Platt: intercepto y pendiente", platt.intercept_.round(2), platt.coef_[0].round(2))
for nombre in ("sin calibrar", "Platt"):
    p = P[nombre]; g = np.array_split(np.argsort(p), 5)
    print(nombre, "predicha:", [round(float(p[i].mean()), 3) for i in g],
          "observada:", [round(float(y[c][i].mean()), 3) for i in g])

# Mover la PD media de 2 % a 3 % cambiando solo el intercepto
q = np.array([.005, .02, .08])
d = lg(np.array([.03]))[0] - lg(np.array([.02]))[0]
print("desplazamiento", d.round(4), "->", (1 / (1 + np.exp(-(lg(q) + d)))).round(4))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La muestra de calibración es reciente y representativa.** Calibrar con datos de hace tres años fija la economía de hace tres años.
- **La relación es monótona.** Si la curva de confiabilidad baja en algún tramo, el problema es el modelo y no la escala.
- **Hay eventos en cada grupo.** Junta grupos hasta tener varias decenas.
- **El ECE depende del número de grupos.** Compara siempre con la misma agrupación.
- **Pesos o submuestreo previos** descalibran a propósito. Corrige la prevalencia antes de culpar al modelo.

## Comparación con alternativas

| Método | Datos necesarios | A favor | En contra |
|---|---|---|---|
| Solo intercepto | pocos | corrige el nivel, fácil de explicar | no arregla la forma |
| Platt | cientos de eventos | estable | supone forma sigmoide |
| Beta | cientos | más flexible que Platt | menos conocida |
| Isotónica | miles | sin forma fija | empates, sobreajuste con pocos |
| Escalar temperatura (redes) | cientos | un parámetro | solo para salidas softmax |
| Regularizar mejor el modelo | ninguno extra | ataca la causa | no siempre alcanza |

## En minería y cemento

Si un modelo dice que hay 15 % de probabilidad de falla en la semana, el planificador compara 0,15 por el costo de la parada con el costo de intervenir. Esa cuenta exige calibración. Con pocas fallas, calibra solo el intercepto y agrupa equipos parecidos.

## En banca

- **PD por grado.** Se calibra a una tendencia central: el promedio de largo plazo para capital, la mejor estimación actual para provisiones.
- **Boosting en producción.** Casi siempre lleva una capa de calibración. Es parte del modelo: se versiona, se valida y se monitorea.
- **Precio.** Un punto de error en la PD con LGD de 60 % son 0,6 puntos de tasa.
- **Conservadurismo.** Si agregas un margen de prudencia, hazlo aparte y visible. Mezclarlo en la calibración impide saber si el modelo está bien.
- **Validación.** Prueba binomial por grado, curva por segmento y calibración fuera de tiempo.

## Errores comunes

1. **Calibrar con los mismos datos del entrenamiento.**
2. **Creer que un buen AUC implica buenas probabilidades.**
3. **Multiplicar todas las PD por un factor.** Usa el logit.
4. **Usar isotónica con 60 eventos.** Memoriza.
5. **Mirar la curva con diez grupos de ancho fijo** cuando el 95 % de los casos está por debajo de 10 %.
6. **Calibrar una vez y olvidarlo.**

## Práctica guiada

Calibra un modelo de PD con tres métodos y evalúalo fuera de tiempo por segmento.

1. Simula 60 000 créditos en 24 meses, con dos segmentos y una mora que sube en los últimos 6.
2. Entrena un boosting con los primeros 12 y calibra con los 6 siguientes.
3. Compara Platt, isotónica y solo intercepto en los últimos 6: curva, ECE y log-loss.
4. Mira la calibración por segmento. ¿Alguno necesita su propio ajuste?
5. Recalibra el intercepto con los dos primeros meses del periodo final y mide cuánto mejora el resto.

Quedó bien si puedes separar qué parte del error era de forma y qué parte de nivel.

## Preguntas de entrevista técnica

**1. ¿Puede bajar el AUC al calibrar?** Con Platt no, porque es creciente. Con isotónica puede bajar un poco por los empates.

**2. ¿Por qué los modelos muy ajustados exageran?** Porque en entrenamiento separan casi perfecto y aprenden probabilidades cercanas a 0 y 1 que no se repiten en datos nuevos.

**3. La mora subió de 3 a 5 % y el Gini sigue igual. ¿Qué haces?** Recalibro el nivel, reviso por segmento y pregunto si el cambio es temporal antes de tocar la PD de largo plazo.

**4. ¿Cuántos datos necesitas para calibrar?** Depende de los eventos. Con 30, solo el intercepto. Con algunos cientos, Platt. Con miles, isotónica.

## Dónde profundizar en tu cuaderno

- *Hands-On Machine Learning with Scikit-Learn, Keras and TensorFlow - Aurélien Géron*: por su título, para el código.
- *11 - Generalized Additive Models - Simon Wood (2017)*: por su título, para suavizar curvas de calibración.

## Comprueba que lo entendiste

1. Con a = −0,62 y b = 0,58, ¿a qué probabilidad lleva Platt un caso con 2 %? ¿Y uno con 60 %?
2. Recalibra una PD de 12 % cuando la media pasa de 4 % a 2,5 %.
3. Un modelo está calibrado en total, dice 6 % en asalariados (cae 4 %) y 6 % en independientes (cae 10 %). ¿Qué problema tiene y cómo lo arreglas?
