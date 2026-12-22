# Selección de variables

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Elegir variables es decidir qué información vale su costo. Se busca un grupo pequeño que prediga bien, que salga parecido cada vez que repites el ejercicio y que alguien pueda defender.

## Intuición

Un médico no pide todos los exámenes. Pide los que cambian el diagnóstico, no repite dos que miden lo mismo y desconfía de uno que hoy sale alto y mañana bajo.

Con 300 variables candidatas, siempre habrá alguna que se parezca al resultado por casualidad. Si eliges las mejores mirando todos los datos, eliges también la casualidad. Y cada variable que entra se paga: hay que calcularla, vigilarla, explicarla y rezar para que el sistema que la produce no cambie.

La pregunta útil no es «¿esta variable es buena?». Es «¿qué pierdo si la quito?».

## Definición formal

Tres familias:

- **Filtros:** puntúan cada variable por separado (IV, información mutua, correlación, prueba F). Rápidos y ciegos a las combinaciones.
- **Envolventes:** prueban subconjuntos con el modelo (hacia adelante, hacia atrás, eliminación recursiva). Costosos.
- **Integrados:** la selección ocurre al ajustar (Lasso, árboles).

Medidas de apoyo:

- **VIFⱼ** = 1/(1 − Rⱼ²): cuánto se infla la varianza del coeficiente por redundancia.
- **Importancia por permutación:** cuánto cae la métrica al desordenar una columna en datos no vistos.
- **Frecuencia de selección:** en qué proporción de submuestras entra la variable.

Lasso resuelve min pérdida(β) + λ·Σ|βⱼ|. El vértice de la restricción L1 lleva coeficientes exactamente a cero.

## Desarrollo paso a paso

**Paso 1. Descartar por reglas, no por números.** Fuera las que no existen al decidir, las prohibidas o sensibles sin sustento, las que casi no varían y las que nadie sabe calcular igual en producción.

**Paso 2. Filtro univariado.** IV o información mutua contra el objetivo, con sus tramos hechos en entrenamiento. Sirve para bajar de 300 a 60.

**Paso 3. Agrupar gemelas.** Agrupa por correlación (por ejemplo, |ρ| > 0,7) y deja una por grupo: la más estable, la más barata, la más fácil de explicar.

**Paso 4. Selección con el modelo.** Lasso o eliminación hacia atrás sobre las que quedan, dentro de la validación cruzada.

**Paso 5. Medir estabilidad.** Repite en 50 submuestras. Una variable que entra 95 % de las veces es sólida. Una que entra 40 % depende de la muestra.

**Paso 6. Preguntar qué se pierde.** Quita una por una y mide la caída fuera de muestra. Dibuja la métrica contra el número de variables. La curva se aplana pronto: quédate cerca del codo.

**Paso 7. Revisar con criterio.** Signo, sentido, estabilidad en el tiempo (PSI y WoE por trimestre), costo y riesgo de trato desigual.

**Paso 8. Documentar.** Qué entró, qué salió y por qué. Es la tabla que más consulta un validador.

## Ejemplo resuelto con números

4 000 casos y 30 variables. x0 y x1 miden lo mismo con un poco de error. x2 y x3 tienen efecto medio. x4 tiene un efecto débil. Las otras 25 son ruido.

**Frecuencia de selección con Lasso en 50 submuestras:**

| Variable | Frecuencia | Lectura |
|---|---|---|
| x0 | 98 % | gemela, casi siempre elegida |
| x1 | 62 % | gemela, a veces sí y a veces no |
| x2 | 100 % | sólida |
| x3 | 98 % | sólida |
| x4 | 0 % | efecto real que Lasso no ve |
| ruido | 0 % | bien descartado |

1. El 62 % de x1 no significa que sea «media importante». Significa que compite con x0.
2. x4 influye de verdad y quedó fuera. Con esa penalización y ese tamaño de muestra, su señal no alcanza. No aparecer no prueba que no importe.

**VIF:** x0 y x1 tienen 8,3. Las demás, 1,0.

**Importancia por permutación (caída del AUC):**

|  | x0 | x1 | x2 | x3 |
|---|---|---|---|---|
| Con las dos gemelas | 0,076 | 0,017 | 0,058 | 0,063 |
| Con una sola | 0,143 | fuera | 0,058 | 0,062 |

Con ambas en el modelo, x0 parece apenas mayor que x3. Al dejar una sola, se ve que es más del doble. La redundancia reparte la importancia y engaña al que lee la tabla.

## En Python

```python
import numpy as np
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(21)
n, p = 4000, 30
X = rng.normal(size=(n, p))
f = rng.normal(size=n)                                         # x0 y x1 miden lo mismo con algo de error
X[:, 0], X[:, 1] = f + 0.25 * X[:, 0], f + 0.25 * X[:, 1]
eta = -2.2 + 0.7 * f + 0.5 * X[:, 2] - 0.4 * X[:, 3] + 0.15 * X[:, 4]
y = rng.random(n) < 1 / (1 + np.exp(-eta))
tr, te = np.arange(n) < 2800, np.arange(n) >= 2800

# Estabilidad: ¿cuántas veces entra cada variable en 50 submuestras con Lasso?
veces = np.zeros(p)
for _ in range(50):
    i = rng.choice(np.where(tr)[0], 1400, replace=False)
    Z = StandardScaler().fit_transform(X[i])
    m = LogisticRegression(solver="liblinear", l1_ratio=1, C=0.02).fit(Z, y[i])
    veces += np.abs(m.coef_[0]) > 1e-6
print("frecuencia x0..x5:", (veces[:6] / 50).round(2),
      "| máximo entre las de ruido:", (veces[5:].max() / 50).round(2))

# VIF de las primeras variables
Z = StandardScaler().fit_transform(X[tr])
print("VIF x0..x4:", np.diag(np.linalg.inv(np.corrcoef(Z.T)))[:5].round(1))

# Permutación: con dos gemelas, la importancia se reparte y engaña
def perm(cols):
    m = LogisticRegression(C=1e3).fit(X[tr][:, cols], y[tr])
    r = permutation_importance(m, X[te][:, cols], y[te], scoring="roc_auc", n_repeats=20, random_state=0)
    return {f"x{c}": round(float(v), 3) for c, v in zip(cols, r.importances_mean)}
print("con las dos gemelas:", perm([0, 1, 2, 3, 4]))
print("con una sola      :", perm([0, 2, 3, 4]))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La selección está dentro de la validación.** Si se hizo afuera, el desempeño reportado es optimista. Con ruido puro se puede «lograr» un AUC de 0,83 (lo ves en el tema 6.9).
- **Las variables están en la misma escala** antes de Lasso. Si no, la penalización elige por unidades.
- **Los intervalos después de seleccionar no valen.** Un valor p de 0,01 tras probar 300 variables no es 0,01. Usa otra muestra o métodos de inferencia posterior a la selección.
- **Hay interacciones.** Una variable inútil sola puede ser útil con otra. Los filtros no la ven; los árboles sí.
- **La muestra es chica.** Con 80 malos, cualquier selección es inestable. Reduce candidatas con criterio experto primero.

## Comparación con alternativas

| Método | A favor | En contra |
|---|---|---|
| IV o información mutua | rápido, legible | no ve redundancia ni combinaciones |
| Hacia atrás con valor p | conocido | inestable, valores p engañosos |
| Lasso | selecciona al ajustar | elige una gemela casi al azar |
| Elastic Net | mantiene grupos | menos variables en cero |
| Importancia de árboles por impureza | gratis | favorece variables con muchos valores |
| Permutación | mide en datos no vistos | la redundancia la esconde |
| Selección por estabilidad | distingue lo sólido | más cómputo |

## En minería y cemento

- Con 400 etiquetas de sensores, muchas son copias o cálculos de otras. Agrupa por equipo y por correlación antes de modelar.
- Prefiere variables que el operador puede mover. Un modelo que explica la calidad con una consecuencia de la calidad no ayuda a operar.

## En banca

- **Una scorecard usa de 8 a 15 variables** por costumbre: más complica la explicación y agrega poco.
- **Diversidad.** Busca que cubran dimensiones distintas: historial, uso, capacidad, estabilidad, relación con el banco. Cinco variables de atraso son una sola.
- **Costo de buró.** Si una variable cuesta dinero por consulta, su aporte debe pagarla.
- **Sensibles y proxies.** Distrito o centro de estudios pueden subir el Gini y delatar un grupo. Requieren análisis aparte.
- **Validación.** Revisará que la selección no usó la muestra fuera de tiempo y que los descartes tengan motivo.

## Errores comunes

1. **Elegir variables con todos los datos y validar después.**
2. **Interpretar como causales las que Lasso conserva.** Predicen, nada más.
3. **Descartar por correlación sin mirar cuál es mejor.** Quita la peor de las dos, no la que el programa encontró segunda.
4. **Leer la importancia con gemelas dentro del modelo.**
5. **Agregar variables hasta que el Gini deje de subir en entrenamiento.** Siempre sube.
6. **Olvidar la producción.** Una variable que llega con cinco días de retraso no existe para una decisión en línea.

## Práctica guiada

Selecciona variables en 50 remuestras y grafica cuántas veces aparece cada una.

1. Simula 5 000 clientes con 40 variables: 6 útiles, 3 pares de gemelas, 5 con efecto débil y el resto ruido.
2. Aplica IV, Lasso y eliminación hacia atrás dentro de un Pipeline.
3. Repite en 50 submuestras y dibuja la frecuencia por método.
4. Traza el AUC de validación contra el número de variables.
5. Elige un grupo final y escribe una línea por variable: qué mide, por qué entra.

Quedó bien si identificas las gemelas, si las débiles aparecen al aumentar la muestra y si tu grupo final pierde menos de 0,005 de AUC frente a usar todas.

## Preguntas de entrevista técnica

**1. ¿Por qué Lasso es inestable con variables correlacionadas?** Porque casi cualquier reparto del peso entre gemelas da la misma pérdida, y la penalización prefiere poner todo en una. Un cambio pequeño en los datos cambia cuál.

**2. ¿Cómo eliges entre dos variables con correlación de 0,9?** Por estabilidad en el tiempo, disponibilidad, costo y claridad. El Gini casi no decidirá.

**3. ¿La importancia por impureza sirve?** Como primera mirada. Favorece variables con muchos valores y se calcula en entrenamiento. Confirmo con permutación en datos no vistos.

**4. Una variable no es significativa. ¿Sale?** No siempre. Puede ser necesaria para controlar, por norma o por efecto débil real. Miro el intervalo y lo que pierdo al quitarla.

## Dónde profundizar en tu cuaderno

- *Applied Regression Analysis for Business*: por su título, para criterios de selección en regresión.
- *Data Science for Business*: por su título, para información y poder predictivo.

## Comprueba que lo entendiste

1. ¿Por qué x4 no aparece aunque tenga efecto? Nombra dos cambios que la harían aparecer.
2. Tienes VIF de 25 en una variable que el negocio exige mantener. ¿Qué opciones das?
3. Diseña la tabla de una página que llevarías a validación para justificar 12 variables de 280.
