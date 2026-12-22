# Gradient Boosting: XGBoost, LightGBM y CatBoost

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

El boosting construye muchos árboles pequeños en fila, y cada uno corrige el error que dejaron los anteriores. Es descenso de gradiente, pero en lugar de mover coeficientes va sumando árboles.

## Intuición

Pintas una pared con brocha gorda y quedan manchas claras. Pasas de nuevo solo por las manchas, con poca pintura. Repites. Ninguna pasada pinta la pared; la suma de todas sí.

Cada árbol es una pasada. Mira dónde el modelo actual se equivoca y aprende a corregir un poco ahí. «Un poco» es la tasa de aprendizaje: con pasadas gruesas acabas rápido y dejas chorreones; con pasadas finas necesitas más, pero queda mejor.

Un bosque aleatorio, en cambio, pinta cien paredes por separado y promedia las fotos. El bosque reduce la varianza. El boosting reduce el sesgo, y por eso puede pasarse: si sigues pintando, empiezas a copiar la textura del ladrillo.

## Definición formal

Modelo: F_M(x) = F₀ + η · Σₘ hₘ(x), con hₘ árboles y η la tasa de aprendizaje.

En cada vuelta se usan dos derivadas de la pérdida en la predicción actual:

- gᵢ = ∂ℓ/∂F (gradiente) y hᵢ = ∂²ℓ/∂F² (hessiano).
- Pérdida logística: gᵢ = pᵢ − yᵢ, hᵢ = pᵢ(1 − pᵢ).

Para un árbol con hojas j, sea Gⱼ = Σ gᵢ y Hⱼ = Σ hᵢ en la hoja. Con regularización λ y costo γ por hoja:

- Valor de la hoja: wⱼ = −Gⱼ / (Hⱼ + λ)
- Ganancia de un corte: ½ [ G_I²/(H_I + λ) + G_D²/(H_D + λ) − G²/(H + λ) ] − γ

## Desarrollo paso a paso

**Paso 1. Aproximar la pérdida.** Al sumar un árbol h, por Taylor de segundo orden:

Σ ℓ(yᵢ, F + h(xᵢ)) ≈ Σ [ ℓᵢ + gᵢ·h(xᵢ) + ½ hᵢ·h(xᵢ)² ]

**Paso 2. Resolver cada hoja.** Dentro de una hoja h vale w. Se minimiza Gw + ½(H + λ)w². Derivando: w = −G/(H + λ). El mínimo vale −½ G²/(H + λ).

**Paso 3. Elegir cortes.** Un corte conviene si la suma de los mínimos de sus dos hijos es mejor que el del padre. Esa diferencia es la ganancia.

**Paso 4. Encoger.** Se suma η·h en vez de h. Con η pequeño cada árbol pesa menos y hacen falta más, pero generaliza mejor.

**Paso 5. Parar a tiempo.** Se mira la pérdida en validación y se detiene cuando deja de bajar en, por ejemplo, 50 vueltas.

**Paso 6. Ajustar en orden.**

1. Fija η en 0,05 a 0,1 y usa parada temprana para el número de árboles.
2. Controla el tamaño: hojas (15 a 63) o profundidad (3 a 6) y mínimo de casos por hoja.
3. Submuestreo de filas y columnas: 0,6 a 0,9.
4. Regularización λ.
5. Al final, baja η a la mitad y deja que suban los árboles.

**Qué cambia entre librerías:**

| | XGBoost | LightGBM | CatBoost |
|---|---|---|---|
| Crecimiento | por niveles (o por hojas) | por hoja de mayor ganancia | árboles simétricos |
| Fortaleza | regularización, madurez | velocidad con muchas filas | variables categóricas |
| Cuidado | más ajustes | hojas demasiado profundas con pocos datos | entrenamiento más lento |
| Faltantes | aprende hacia qué lado van | igual | los trata como valor extremo |

## Ejemplo resuelto con números

Seis clientes, una variable x de 1 a 6 y mora y = (0, 0, 1, 0, 1, 1). Inicio: F = 0, p = 0,5. η = 0,5, λ = 0. Aquí se usa el residuo y − p, que es −g.

**Árbol 1.** Residuos: −0,5; −0,5; +0,5; −0,5; +0,5; +0,5. Cada h vale 0,25.

- Corte en x < 5: izquierda, suma −1 y H = 1 → hoja −1. Derecha, suma +1 y H = 0,5 → hoja +2.
- F nuevo: 0,5 · (−1) = −0,5 a la izquierda y 0,5 · 2 = +1 a la derecha.
- p: 0,378 y 0,731. Log-loss baja de 0,693 a **0,504**.

**Árbol 2.** Con las nuevas p, el error más grande es el cliente 3 (y = 1, p = 0,378).

- Mejor corte: x < 3. Hojas −1,607 y +0,907.
- p: 0,214; 0,214; 0,488; 0,488; 0,811; 0,811. Log-loss **0,381**.

El segundo árbol no repitió el primero: fue adonde quedaba error.

**Cuánto es demasiado.** 40 000 casos simulados:

| Configuración | AUC entrenamiento | Validación | Prueba |
|---|---|---|---|
| 60 árboles, profundidad 3 | 0,745 | 0,728 | 0,737 |
| 800 árboles, profundidad 6 | 0,997 | 0,678 | 0,671 |
| 60 árboles, monótono en dos variables | 0,741 | 0,728 | 0,736 |

1. El modelo grande casi memoriza el entrenamiento y pierde más de 6 puntos de AUC en la prueba.
2. Imponer que el riesgo suba con las dos primeras variables costó 0,001. Es barato y evita explicaciones absurdas.

## En Python

```python
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score

# Dos iteraciones a mano: seis clientes, una variable, pérdida logística
x = np.array([1, 2, 3, 4, 5, 6.]); y = np.array([0, 0, 1, 0, 1, 1.])
F, lr = np.zeros(6), 0.5                                   # logit inicial 0: p = 0,5
for it in (1, 2):
    p = 1 / (1 + np.exp(-F)); g, h = y - p, p * (1 - p)
    puntaje = lambda s: g[s].sum()**2 / h[s].sum()
    mejor = max((puntaje(x < c) + puntaje(x >= c), c) for c in x[1:])
    c = mejor[1]; izq, der = g[x < c].sum() / h[x < c].sum(), g[x >= c].sum() / h[x >= c].sum()
    F += lr * np.where(x < c, izq, der)
    p = 1 / (1 + np.exp(-F))
    print(f"árbol {it}: corte x < {c:.0f}, hojas {izq:.3f} y {der:.3f} | p = {p.round(3)} | "
          f"log-loss {-np.mean(y*np.log(p)+(1-y)*np.log(1-p)):.4f}")

# Profundidad, iteraciones y parada temprana; y el costo de imponer monotonía
rng = np.random.default_rng(2)
n = 40_000
X = rng.normal(size=(n, 5))
eta = -2.4 + 0.8*X[:, 0] + 0.5*np.maximum(X[:, 1], 0) - 0.4*X[:, 2]*(X[:, 0] > 0)
Y = rng.random(n) < 1 / (1 + np.exp(-eta))
tr, va, te = np.split(np.arange(n), [20_000, 30_000])
def ajustar(**k):
    m = HistGradientBoostingClassifier(random_state=0, early_stopping=False, **k).fit(X[tr], Y[tr])
    return m, [roc_auc_score(Y[i], m.predict_proba(X[i])[:, 1]) for i in (tr, va, te)]
for k in ({"max_iter": 60, "learning_rate": .1, "max_depth": 3},
          {"max_iter": 800, "learning_rate": .1, "max_depth": 6},
          {"max_iter": 60, "learning_rate": .1, "max_depth": 3, "monotonic_cst": [1, 1, 0, 0, 0]}):
    m, r = ajustar(**k)
    print({a: b for a, b in k.items() if a != "learning_rate"},
          "AUC entrenamiento/validación/prueba", np.round(r, 4))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **No extrapola.** Fuera del rango visto, la predicción se queda plana. Con tendencia, modela cambios y no niveles.
- **Curvas de aprendizaje.** Grafica pérdida de entrenamiento y validación por árbol. Si se separan pronto, baja la complejidad.
- **Validación correcta.** La parada temprana elige con esos datos: hace falta otra muestra para medir.
- **Pocos eventos.** Con menos de unos cientos, una logística bien hecha suele empatar o ganar.
- **Probabilidades.** Tras muchas iteraciones exagera. Calibra.
- **Semillas.** Repite con cinco semillas. Si el AUC cambia más que la mejora que celebras, no hay mejora.

## Comparación con alternativas

| Modelo | Conviene frente al boosting |
|---|---|
| Logística con WoE | pocos datos, explicación directa, estabilidad |
| Random Forest | buen resultado sin ajustar, menos riesgo de sobreajuste |
| GAM o EBM | casi la misma precisión con curvas legibles |
| Red neuronal | imágenes, texto, señales; en tablas pocas veces gana |
| Árbol único | reglas que caben en una hoja |

## En minería y cemento

- **Calidad y consumo.** Captura umbrales e interacciones entre variables de proceso. Úsalo con ventanas y validación por campaña.
- **No optimices a ciegas sobre el modelo.** Un optimizador buscará zonas donde el modelo se equivoca a tu favor. Restringe al rango operado.
- **Monotonía.** Impón lo que la física ya sabe: más tonelaje a igual potencia, molienda más gruesa.

## En banca

- **Modelo retador.** Compáralo con la scorecard fuera de tiempo, en Gini, calibración y estabilidad. Traduce la ganancia a soles.
- **Restricciones monótonas.** Más atraso no puede bajar el riesgo. Ayuda a explicar y a pasar validación.
- **Explicación individual.** Los motivos de rechazo salen de SHAP. Pruébalos con casos reales antes de usarlos con clientes.
- **Gobierno.** Guarda versión de la librería, semilla, datos y parámetros. Un cambio de versión puede cambiar el modelo.
- **Categorías nuevas y faltantes.** Define qué pasa. El modelo siempre devolverá un número, aunque la entrada no tenga sentido.

## Errores comunes

1. **Ajustar decenas de hiperparámetros sin fijar antes la validación.**
2. **Subir el número de árboles a mano** en lugar de usar parada temprana.
3. **Comparar con una logística descuidada.** Haz bien las dos.
4. **Usar la importancia por ganancia como explicación.** Favorece variables con muchos valores.
5. **Olvidar calibrar** y usar la salida como PD.
6. **Confiar en el AUC de entrenamiento.** Siempre es bonito.

## Práctica guiada

Entrena un modelo de PD con monotonía y compáralo con la scorecard en AUC, calibración y estabilidad.

1. Usa la cartera simulada del tema 7.13 o crea una de 30 000 casos con dos interacciones.
2. Aparta una muestra fuera de tiempo.
3. Ajusta con el orden del paso 6 y anota cuánto aporta cada etapa.
4. Repite con restricciones monótonas en las variables que deben tenerlas.
5. Arma una tabla: Gini, ECE, PSI del puntaje, tiempo de entrenamiento y minutos para explicarle un rechazo a alguien.

Quedó bien si tu recomendación final cabe en tres líneas y podría ser «quedarse con la scorecard».

## Preguntas de entrevista técnica

**1. ¿Qué diferencia hay entre bagging y boosting?** Bagging entrena árboles profundos en paralelo y promedia: baja la varianza. Boosting entrena árboles chicos en fila sobre los errores: baja el sesgo.

**2. ¿Para qué sirve el hessiano?** Da el tamaño del paso en cada hoja. Donde la pérdida es más curva, el paso es menor. Es un paso de Newton.

**3. ¿Por qué LightGBM es rápido?** Agrupa los valores en histogramas, crece por la hoja con más ganancia y descarta filas con gradiente pequeño.

**4. Tu modelo empeora tras seis meses. ¿Lo reentrenas?** Primero busco la causa: cambio de población, de relación o de datos. Si es de nivel, recalibro. Si es de relación, reentreno y valido.

## Dónde profundizar en tu cuaderno

- *Hands-On Machine Learning with Scikit-Learn, Keras and TensorFlow - Aurélien Géron*: por su título, para el código.
- En tu cuaderno 06 tienes *XGBoost with Python - Jason Brownlee*, que por su título trata el tema de forma directa.

## Comprueba que lo entendiste

1. En el ejemplo, calcula el valor de la hoja derecha del árbol 1 con λ = 1. ¿Qué efecto tiene?
2. Deduce w = −G/(H + λ) y la ganancia de un corte.
3. ¿Qué harías si la validación mejora durante 3 000 árboles sin detenerse?
