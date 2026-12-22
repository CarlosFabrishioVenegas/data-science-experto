# Réplica independiente y modelo retador

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Las normas llevan enlace y conviene leer el texto vigente antes de citarlas.

## La idea en una frase

Replicar es llegar al mismo número usando solo el documento. Lo valioso no es coincidir: es cada diferencia que aparece en el camino, porque ahí está lo que nadie escribió.

## Intuición

Tu abuela te da la receta del ají de gallina en un papel. La sigues y no sale igual. Preguntas y resulta que ella remoja el pan en leche y no en agua, «pero eso es obvio». El papel estaba incompleto. Si ella hubiera cocinado delante de ti, nunca lo habrías notado: habrías visto un buen plato y punto.

Correr el código del desarrollador es mirar a la abuela cocinar. Sale igual, claro. Replicar es cocinar tú con el papel.

El retador es la otra mitad. El plato ya sale igual. Ahora, ¿era la mejor receta? Preparas una más simple y otra más elaborada y comparas. Si la simple sabe igual, sobraban ingredientes. Si la elaborada gana en una mesa específica, algo de esa mesa no se entendió.

## Definición formal

**Tres niveles de réplica:**

1. **Del cálculo:** mismos datos y parámetros del documento, ¿sale el mismo puntaje?
2. **Del ajuste:** mismos datos, ¿salen los mismos coeficientes?
3. **De los datos:** desde la fuente, ¿sale la misma muestra?

**Tolerancia:** la diferencia que aceptas, fijada **antes** de comparar. En puntajes enteros con WoE de dos decimales, ±1 punto es redondeo. En coeficientes, 1 % a 2 %.

**Retador:** otro modelo para la misma tarea, elegido para poner a prueba un supuesto. Más simple: ¿hacía falta tanto? Más flexible: ¿qué se está perdiendo? De otra familia: ¿depende del método?

**Qué pide la norma peruana.** El [Reglamento de Gestión de Riesgos de Modelo](https://busquedas.elperuano.pe/dispositivo/NL/2141173-1) (Resolución SBS N.° 00053-2023) exige **réplica completa** en las categorías de riesgo más altas (art. 20.2.1) y comparar con un modelo de referencia. Para modelos de proveedores en esas categorías también la pide; si la propiedad intelectual lo impide, hay que evidenciar la limitación y usar alternativas como la comparación (art. 25.3) [verificar el texto vigente].

**Y en Estados Unidos.** La guía [SR 26-2](https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm) de abril de 2026 reemplazó a la conocida SR 11-7. No detalla la réplica: habla de solidez conceptual, análisis de resultados y monitoreo.

## Desarrollo paso a paso

**Paso 1. Leer el documento y nada más.** Anota cada decisión que tendrías que inventar para programarlo. Esa lista ya es un hallazgo.

**Paso 2. Fijar la tolerancia** por escrito.

**Paso 3. Programar desde cero,** en otro archivo y, si se puede, en otro lenguaje.

**Paso 4. Comparar caso por caso.** No el promedio: el porcentaje de iguales, dentro de tolerancia y la diferencia máxima.

**Paso 5. Clasificar las diferencias.** ¿Son todas del mismo tipo de cliente? Ese patrón señala la regla que falta.

**Paso 6. Preguntar y anotar la respuesta.** La respuesta entra al documento del modelo, no solo a tu correo.

**Paso 7. Retadores** en una muestra posterior, con intervalo para la diferencia y por segmento.

**Paso 8. Casos límite.** Ceros, faltantes, valores absurdos. ¿El modelo rechaza o responde tranquilo?

**Paso 9. Concluir:** qué se replicó, qué no, con qué tolerancia, qué se encontró y qué debe pasar.

## Ejemplo resuelto con números

**A mano, un puntaje.** El documento dice: 600 puntos con odds de 20 a 1 y 20 puntos duplican los odds.

- Factor = 20/ln 2 = 28,85. Base = 600 − 28,85·ln 20 = 513,6.
- Si el modelo da un logit de malo de −3,5: puntaje = 513,6 + 28,85·3,5 = **614,6**, que redondea a 615.

**Replicar una scorecard de cinco variables** con 14 000 solicitudes:

| Intento | Iguales | Dentro de ±1 | Diferencia máxima |
|---|---|---|---|
| 1. El valor igual al corte va al tramo de abajo | 18,6 % | 21,7 % | 39 puntos |
| 2. Va al tramo de arriba | 76,7 % | 90,8 % | 21 |
| 3. Mora sin dato = 1 | 84,1 % | **100 %** | 1 |

Cada fila cuenta algo:

- **Fila 1.** El documento da los cortes «1, 2» y no dice de qué lado cae el 1. Media página de WoE y falta una palabra.
- **Fila 2.** Quedan 9 % de casos fuera. **El 100 % de ellos son clientes sin dato de mora.** El patrón delata la regla.
- **Fila 3.** Se preguntó. El equipo asignaba una mora a quien no tenía dato, «por prudencia». Era razonable y no estaba escrito.

El 16 % que difiere en un punto es redondeo del WoE. Los coeficientes reestimados quedan a menos de 1 % de los publicados.

Si hubieras corrido el código original, las tres filas serían 100 % y no habrías encontrado nada.

**Los retadores** en 9 000 solicitudes posteriores:

| Modelo | Gini en desarrollo | Gini posterior | Contra el oficial | Con poco historial |
|---|---|---|---|---|
| **Scorecard oficial** | 0,446 | **0,422** | | 0,409 |
| Boosting | 0,532 | 0,421 | 0,000 ± 0,016 | **0,481** |
| Tres variables | 0,396 | 0,363 | −0,059 ± 0,017 | 0,354 |

- El boosting ganaba por 9 puntos en desarrollo y **empata** después. Quien mire solo la primera columna recomendará cambiar de modelo.
- Las tres variables no alcanzan: las otras dos aportan.
- En clientes con poco historial, el boosting gana 7 puntos. Ahí hay una interacción que la scorecard no ve. Es un hallazgo para el desarrollador, no una razón para reemplazar todo.

**Casos límite.** Un cliente normal saca 631. El mismo con un ingreso de nueve mil millones saca 638, sin ninguna alerta. Y uno sin ningún dato recibe 593, un puntaje perfectamente presentable. El modelo nunca dice «no sé».

## En Python

```python
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
rng = np.random.default_rng(7); SIN = -1.0       # SIN = dato faltante

# ---------- Lado del desarrollador: el validador NO ve este bloque ----------
def solicitudes(n, deriva=0.0):
    flaco = rng.random(n) < 0.18                 # cliente con poco historial
    mora = rng.poisson(np.where(flaco, 0.1, 0.5)); uso = np.clip(rng.beta(2, 3, n) + deriva*0.12, 0, 1)
    cons, ant, ing = rng.poisson(1.4 + 0.6*deriva, n), rng.gamma(2.2, 30, n), np.exp(rng.normal(7.9, 0.6, n))
    z = (-3.6 + 0.75*np.minimum(mora, 3) + 2.1*uso + 0.22*np.minimum(cons, 5) - 0.010*np.minimum(ant, 120)
         - 0.55*(np.log(ing) - 7.9) + 0.9*flaco*(uso > 0.6))
    y = (rng.random(n) < 1/(1 + np.exp(-z))).astype(int); X = np.c_[mora, uso, cons, ant, ing].astype(float)
    X[rng.random(n) < 0.07, 4] = SIN; X[flaco & (rng.random(n) < 0.5), 0] = SIN; return X, y, flaco
CORTES = [[1, 2], [0.25, 0.5, 0.75], [1, 2, 4], [24, 60, 120], [1500, 2500, 4000]]
def tramos(X, ingreso, mora=1, lado="right"):    # la regla «mora sin dato = 1» no quedó en el documento
    X = X.copy(); X[X[:, 4] == SIN, 4] = ingreso; X[X[:, 0] == SIN, 0] = mora
    return np.stack([np.searchsorted(c, X[:, j], side=lado) for j, c in enumerate(CORTES)], 1)
Xd, yd, _ = solicitudes(14_000); MED = np.median(Xd[Xd[:, 4] != SIN, 4]); Bd = tramos(Xd, MED)
def woe_tramo(j, k):
    b = Bd[:, j] == k; buenos, malos = b[yd == 0].mean(), b[yd == 1].mean(); return np.log(buenos/malos)
WOE = [np.array([woe_tramo(j, k) for k in range(len(c) + 1)]) for j, c in enumerate(CORTES)]
woe = lambda B, W: np.stack([W[j][B[:, j]] for j in range(5)], 1)
lr = LogisticRegression(C=1e6).fit(woe(Bd, WOE), yd); K = 20/np.log(2); BASE = 600 - K*np.log(20)
oficial = np.round(BASE - K*lr.decision_function(woe(Bd, WOE)))
# ---------- El documento: lo único que recibe el validador ----------
# «600 puntos con odds de 20 a 1; 20 puntos duplican los odds; ingreso faltante: mediana», cortes, WoE y pesos
W2, COEF, INT = [w.round(2) for w in WOE], lr.coef_[0].round(3), round(lr.intercept_[0], 3)

# ---------- Réplica del validador ----------
def replica(X, med, **k): return np.round(BASE - K*(woe(tramos(X, med, **k), W2) @ COEF + INT))
def compara(nom, s):
    d = np.abs(s - oficial)
    print(f"  {nom:36s} iguales {np.mean(d == 0):5.1%}, a ±1 {np.mean(d <= 1):6.1%}, máxima {d.max():.0f}")
med = np.median(Xd[Xd[:, 4] != SIN, 4]); print("réplica del puntaje:")
compara("1. el corte cae en el tramo de abajo", replica(Xd, med, mora=0, lado="left"))
compara("2. el corte cae en el de arriba", replica(Xd, med, mora=0))
dif = np.abs(replica(Xd, med, mora=0) - oficial) > 1
print(f"     de los que difieren, sin dato de mora: {np.mean(Xd[dif, 0] == SIN):.0%}")
compara("3. mora sin dato = 1 (se preguntó)", replica(Xd, med))
r = LogisticRegression(C=1e6).fit(woe(Bd, W2), yd)
print(f"coeficientes reestimados: difieren del documento hasta {np.abs(r.coef_[0]/COEF - 1).max():.1%}")

# ---------- Retadores, en una muestra posterior ----------
Xo, yo, fo = solicitudes(9_000, 1.0); gini = lambda y, s: 2*roc_auc_score(y, s) - 1; T = [0, 1, 4]
tres = LogisticRegression(C=1e6).fit(woe(Bd, WOE)[:, T], yd)
gb = HistGradientBoostingClassifier(max_depth=3, learning_rate=0.06, max_iter=180, random_state=0).fit(Xd, yd)
MOD = {"scorecard oficial": lambda X: -replica(X, med), "boosting": lambda X: gb.predict_proba(X)[:, 1],
       "tres variables": lambda X: tres.decision_function(woe(tramos(X, med), WOE)[:, T])}
idx = [rng.integers(0, len(yo), len(yo)) for _ in range(300)]; so = MOD["scorecard oficial"](Xo)
for q, f in MOD.items():
    b = f(Xo); d = [gini(yo[i], b[i]) - gini(yo[i], so[i]) for i in idx]
    print(f"{q:18s} Gini desarrollo {gini(yd, f(Xd)):.3f}, posterior {gini(yo, b):.3f} ({np.mean(d):+.3f} ± "
          f"{1.96*np.std(d):.3f}); con poco historial {gini(yo[fo], b[fo]):.3f}")
raro = np.array([[0, .1, 0, 60, 3000], [0, .1, 0, 60, 9e9], [0, .1, 0, 60, 0], [SIN, 0, 0, 0, SIN],
                 [9, 1, 20, 0, 900]])
print("normal, ingreso absurdo, ingreso 0, sin ningún dato, pésimo:", replica(raro, med).astype(int))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Tienes la misma muestra.** Si reconstruyes los datos y sale otra cantidad de filas, resuélvelo antes: filtros, duplicados, fecha de corte.
- **El modelo es determinista.** Un boosting depende de la semilla y de la versión de la librería. Pide ambas o acepta una tolerancia en resultados y no en parámetros.
- **Caja negra de proveedor.** Replica por fuera: alimenta casos diseñados, mide sensibilidad y compara con un retador.
- **El retador tuvo menos cuidado.** Un boosting mal ajustado «demuestra» que la scorecard es buena. Dale el mismo esfuerzo.
- **Réplica perfecta de un modelo malo.** Coincidir no lo hace adecuado. Son preguntas distintas.

## Comparación con alternativas

| Actividad | Qué prueba | Qué no prueba |
|---|---|---|
| Correr su código | que corre | nada más |
| Revisar el código | errores visibles | lo que no está escrito |
| **Réplica desde el documento** | documento y cálculo | que sea el mejor modelo |
| Retador | lo que se deja de ganar | que el oficial esté bien calculado |
| Backtesting (9.6) | acierto con el tiempo | por qué falla |
| Estrés | qué pasa en extremos | el día normal |

## En minería y cemento

- **Sensor virtual comprado.** El proveedor no entrega la fórmula. Se valida con muestras de laboratorio en paralelo y un retador: repetir el último ensayo (tema 12.2).
- **Estimación de recursos.** Otro geólogo estima con los mismos sondajes y sus propios parámetros. Es una réplica con todas las de la ley, y las diferencias de dominio son las más reveladoras.
- **Balance metalúrgico.** Rehacerlo desde las balanzas y no desde el reporte.

## En banca

- **Primera validación:** réplica completa y retadores. **Validación periódica:** réplica del cálculo sobre una muestra reciente, seguimiento de los hallazgos anteriores y revisión del uso, de la categoría de riesgo y de los forzajes (art. 20.3 del reglamento).
- **Modelos de balance (ALM).** Replica por partes: la curva, el calendario de flujos, el modelo de depósitos sin vencimiento. Cada parte con su tolerancia. Un ΔEVE que coincide en total puede esconder dos errores que se cancelan.
- **Automatizar.** La réplica del cálculo es ideal para un cuaderno que corre solo cada mes y avisa si algo pasa de ±1.

## Errores comunes

1. **Volver a correr el código del desarrollador y llamarlo réplica.**
2. **Fijar la tolerancia después** de ver las diferencias.
3. **Comparar promedios.** Dos errores opuestos dan promedio cero.
4. **Resolver la duda por teléfono** y no dejarla escrita.
5. **Elegir el retador más de moda** en lugar del que ataca el supuesto dudoso.
6. **Escribir «se replicó satisfactoriamente»** sin decir qué, cuánto y cómo.

## Práctica guiada

Replica una scorecard solo con su documento y enfréntala a un retador de boosting y a uno de tres variables.

1. Corre el código. Cambia la regla escondida (mora sin dato = 2) y trata de descubrirla solo con el patrón de diferencias.
2. Redondea los WoE a un decimal. ¿Qué tolerancia haría falta?
3. Agrega al documento un error: un coeficiente mal copiado. ¿En qué paso lo notas?
4. Busca otro segmento donde el retador gane y prueba si la diferencia es real con su intervalo.
5. Escribe el hallazgo del segmento con poco historial: evidencia, impacto, recomendación y plazo.

Quedó bien si el desarrollador puede actuar con tu hallazgo sin llamarte.

## Preguntas de entrevista técnica

**1. ¿Qué diferencia hay entre reproducir y replicar?** Reproducir es correr lo mismo y obtener lo mismo. Replicar es rehacerlo con independencia desde la documentación.

**2. ¿Qué tolerancia usarías?** La justifico por el redondeo y por el uso. Si un punto cambia la decisión de alguien, reviso cuántos casos cruzan el corte.

**3. El retador gana 2 puntos de Gini. ¿Recomiendas cambiar?** Primero, el intervalo y una muestra posterior. Después, costo, explicabilidad y dónde gana. Suele salir más barato mejorar un segmento.

**4. El proveedor no comparte la fórmula. ¿Qué haces?** Dejo constancia de la limitación, pido lo que el reglamento exige conocer (diseño, población, datos, supuestos, límites), pruebo con casos diseñados y comparo con un retador propio.

## Dónde profundizar en tu cuaderno

- *282 - Introducing MLOps (2020) - Mark Treveil et al.*, en tu cuaderno 13: por su título, para gobierno y reproducibilidad.
- Conviene agregar: el Reglamento de Gestión de Riesgos de Modelo de la SBS, la guía SR 26-2 con su anexo y Siddiqi, *Intelligent Credit Scoring*.

## Comprueba que lo entendiste

1. Con la misma escala, ¿qué puntaje corresponde a un logit de malo de −2,0?
2. Tu réplica coincide en 97 % y todos los que fallan tienen más de 70 años. ¿Qué sospechas?
3. Nombra un retador para un modelo de prepago de hipotecas y el supuesto que ataca.
