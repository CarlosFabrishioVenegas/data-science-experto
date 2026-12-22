# Inferencia de rechazados y sesgo de selección

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Un modelo de admisión se entrena con los aprobados, pero se usa con todos los que llegan. Si la aprobación dependió de algo que el modelo no ve, ningún truco estadístico recupera del todo lo que pasó con los rechazados.

## Intuición

Quieres saber qué tan duro es el mineral de una mina, pero solo mides el que pasó por la zaranda. El más duro quedó afuera, así que tu promedio sale blando. Repetir la medición mil veces no ayuda: el problema no es la cantidad, es el filtro.

En créditos el filtro es la política de aprobación. Hay dos situaciones muy distintas:

- **El filtro usó lo mismo que tu modelo.** Se rechazó a los de ingreso bajo, y tu modelo también ve el ingreso. Entonces, a igual ingreso, aprobados y rechazados se parecen, y el modelo aprende bien la relación.
- **El filtro usó algo más.** El analista escuchó dudas en la llamada o vio un documento raro. A igual ingreso, los rechazados eran peores, y tus datos no lo dicen en ninguna columna.

En el primer caso casi no hace falta inferencia. En el segundo, la inferencia no alcanza. Esa tensión es todo el tema.

## Definición formal

Sea A = 1 si se aprueba e Y = 1 si el crédito es malo. Y solo se observa cuando A = 1. Se quiere P(Y = 1 | x) para toda la población que llega.

- **Selección por observables (MAR):** P(Y | x, A = 1) = P(Y | x). Dado x, aprobar no dice nada más sobre Y.
- **Selección por no observables (MNAR):** existe u, desconocido para el modelo, que influye en A y en Y. Entonces P(Y | x, A = 1) ≠ P(Y | x).

En un grafo: x → A, x → Y y, en el segundo caso, u → A y u → Y. Mirar solo aprobados es condicionar en A, que recibe flechas de x y de u. Eso crea una relación falsa entre ambos: sesgo por colisionador.

Los datos no permiten saber en cuál de los dos casos estás. Es un supuesto que se argumenta con el proceso de aprobación.

## Desarrollo paso a paso

**Paso 1. Medir el tamaño del problema.** ¿Qué parte se rechaza? ¿Cuántos rechazos vienen de reglas fijas y cuántos de criterio humano? Con 10 % de rechazo por reglas automáticas, el efecto es pequeño. Con 50 % y mucho criterio del analista, es grande.

**Paso 2. Reponderar.** Se modela P(A = 1 | x) y se da a cada aprobado un peso 1/P(A = 1 | x). Los aprobados que se parecen a los rechazados pesan más. Corrige la mezcla de clientes, no lo que x no ve. Falla si hay zonas donde nadie se aprueba: ahí no hay a quién dar peso.

**Paso 3. Asignación proporcional (parceling).** Se puntúa a los rechazados con el modelo de aprobados, se agrupan por banda de puntaje y en cada banda se les asigna una tasa de malos igual a la de los aprobados multiplicada por un factor k (por ejemplo, 1,5). Se agregan a la base y se reentrena. **El factor k es una suposición, no un resultado.**

**Paso 4. Aumento difuso (fuzzy).** Cada rechazado entra dos veces: como malo con peso p y como bueno con peso 1 − p. Es parceling sin azar. Con k = 1 no agrega información: el modelo reaprende lo que él mismo dijo.

**Paso 5. Heckman y probit bivariado.** Se modelan juntas la aprobación y la mora, y se estima la correlación entre sus errores. Es el único enfoque clásico que intenta corregir lo no observado. Pide normalidad conjunta y, en la práctica, una variable que afecte la aprobación y no la mora. Sin ella, el resultado depende de la forma supuesta.

**Paso 6. Conseguir información real.** Es lo que de verdad resuelve:

- **Buró:** cómo se comportó el rechazado con el crédito que le dio otra entidad.
- **Aprobación aleatoria controlada:** aprobar al azar un porcentaje pequeño de casos bajo el corte, con montos bajos y presupuesto de pérdida. Son pocos casos, pero valen más que miles de imputados.

**Paso 7. Evaluar.** No se puede medir en los rechazados, así que se hace por comparación: qué decisiones cambian entre el modelo con y sin inferencia, qué dice el buró de esos casos y qué pasa en la zona aprobada al azar.

## Ejemplo resuelto con números

**Parceling a mano.** 10 000 solicitudes, 6 000 aprobadas y 4 000 rechazadas, con k = 1,5:

| Banda | Aprobados | Malos | Tasa | Rechazados | Tasa asignada | Malos asignados |
|---|---|---|---|---|---|---|
| Alta | 3 000 | 60 | 2 % | 500 | 3 % | 15 |
| Media | 2 000 | 100 | 5 % | 1 500 | 7,5 % | 112,5 |
| Baja | 1 000 | 140 | 14 % | 2 000 | 21 % | 420 |

- Tasa entre aprobados: 300 / 6 000 = 5 %.
- Tasa de todos los que llegan: (300 + 547,5) / 10 000 = 8,5 %.
- Con k = 1 sería (300 + 365) / 10 000 = 6,65 %. La diferencia entre 6,65 % y 8,5 % la pusiste tú.

**Simulación con la verdad conocida.** 60 000 solicitudes, dos variables visibles y una que solo ve el analista:

| | Rechazo solo por variables visibles | Rechazo también por criterio del analista |
|---|---|---|
| Mora real de los rechazados | 15,2 % | 17,6 % |
| Modelo solo con aprobados | 15,5 % | 9,5 % |
| Reponderado | 15,1 % | 9,4 % |
| Parceling con k = 1,5 | 21,0 % | 12,5 % |

Lectura:

1. Cuando el rechazo depende solo de lo visible, el modelo sin inferencia acierta (15,5 % contra 15,2 %). El parceling lo empeora.
2. Cuando depende de algo oculto, todos subestiman. Reponderar no cambia nada. El parceling se acerca un poco, por casualidad del factor.
3. No hay una técnica ganadora. Lo que decide es el proceso de aprobación.

## En Python

```python
import numpy as np
from sklearn.linear_model import LogisticRegression

rng = np.random.default_rng(11)
n = 60_000
x = rng.normal(size=(n, 2))                          # lo que ve el modelo
u = rng.normal(size=n)                               # lo que ve el analista y no el modelo
sig = lambda z: 1 / (1 + np.exp(-z))
malo = rng.random(n) < sig(-2.6 + 0.8 * x[:, 0] + 0.5 * x[:, 1] + 0.7 * u)

def prueba(peso_u):
    # se rechaza por x y, si peso_u > 0, también por u
    aprob = rng.random(n) < sig(0.6 - 1.6 * x[:, 0] - peso_u * u)
    rech = ~aprob
    solo = LogisticRegression(C=1e6).fit(x[aprob], malo[aprob])
    pa = LogisticRegression(C=1e6).fit(x, aprob).predict_proba(x)[:, 1]
    ipw = LogisticRegression(C=1e6).fit(x[aprob], malo[aprob], sample_weight=1 / pa[aprob].clip(0.02))
    # parceling: a los rechazados se les asigna la PD del modelo por un factor
    pd_r = (1.5 * solo.predict_proba(x[rech])[:, 1]).clip(0, 0.99)
    X = np.vstack([x[aprob], x[rech], x[rech]])
    y = np.r_[malo[aprob], np.ones(rech.sum()), np.zeros(rech.sum())]
    w = np.r_[np.ones(aprob.sum()), pd_r, 1 - pd_r]
    parc = LogisticRegression(C=1e6).fit(X, y, sample_weight=w)
    real = malo[rech].mean()
    print(f"peso_u={peso_u}: aprobados {aprob.mean():.0%}, "
          f"malos aprob. {malo[aprob].mean():.3f}, malos rech. (real) {real:.3f}")
    for nom, m in (("solo aprobados", solo), ("reponderado", ipw), ("parceling 1,5", parc)):
        print(f"   {nom:15s} PD media de rechazados {m.predict_proba(x[rech])[:, 1].mean():.3f}")

prueba(0.0)     # selección por observables
prueba(1.5)     # selección por algo que el modelo no ve
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Traslape.** Mira la probabilidad de aprobación estimada. Si hay zonas con valores cercanos a 0, el modelo extrapola ahí y ningún peso lo arregla.
- **¿MAR o MNAR?** No hay prueba estadística que lo decida. Hay indicios: compara la mora de casos aprobados por excepción del analista con la de casos parecidos aprobados por regla. Si difiere mucho, el analista sabe algo que tus variables no.
- **Estabilidad del factor k.** Repite con k de 1 a 3 y reporta cómo cambian la aprobación y la mora esperada. Si la decisión cambia de signo, dilo.
- **Rechazados que igual consiguieron crédito.** Los datos de buró también están seleccionados: solo ves a quien otro banco aprobó.

## Comparación con alternativas

| Método | Qué supone | Cuándo usarlo |
|---|---|---|
| Solo aprobados | selección por observables | rechazo bajo o automático con las mismas variables |
| Reponderación | selección por observables y traslape | mezcla distinta entre aprobados y población |
| Parceling o difuso | el factor k | para dimensionar la población completa, con sensibilidad |
| Heckman o bivariado | forma conjunta y una variable de exclusión | hay una buena variable de exclusión |
| Datos de buró | que el otro crédito se parezca | hay cobertura suficiente |
| Aprobación aleatoria | casi nada | siempre que el presupuesto lo permita |

## En minería y cemento

El mismo sesgo aparece cuando solo se ensayan las muestras sospechosas, cuando solo se registran las fallas que pararon la planta o cuando se modela la vida de un componente con los que no se cambiaron por prevención.

## En banca

- **Uso típico.** Rediseño de una scorecard de admisión, cuando se quiere mover el corte hacia abajo. Ahí los rechazados de ayer son los aprobados de mañana.
- **Qué presentar al comité.** El modelo con y sin inferencia, el supuesto en una frase, la sensibilidad a k y un plan de prueba controlada.
- **Qué pedirá validación.** La justificación del método, la evidencia de que mejora algo medible y la trazabilidad de los casos imputados: nunca deben contarse como observados.
- **Cuidado con el ciclo.** Si el modelo nuevo se entrena siempre con lo que aprobó el anterior, el sesgo se hereda y se refuerza.

## Errores comunes

1. **Asignar a los rechazados el default que predice el mismo modelo y creer que se ganó información.** Es un eco.
2. **Tratar a todos los rechazados como malos.** Enseña al modelo a imitar la política anterior.
3. **Reportar el Gini calculado con casos imputados.** Mide qué tan bien reproduces tu propia suposición.
4. **Presentar k = 1,5 como si fuera un dato.**
5. **Mezclar rechazos por fraude o documentación con rechazos por riesgo.** Son otra población.

## Práctica guiada

Simula un banco con política de corte, oculta a los rechazados y compara métodos.

1. Genera 50 000 solicitudes con tres variables visibles y una oculta. Define la mora real.
2. Aplica dos políticas: solo variables visibles y visibles más oculta.
3. Oculta la mora de los rechazados y ajusta cuatro modelos: solo aprobados, reponderado, parceling con k de 1, 1,5 y 2.
4. Compara la mora predicha de los rechazados con la real.
5. Aprueba al azar 2 % de los rechazados y repite. ¿Cuánto mejora la estimación con esos pocos casos?

Quedó bien si puedes decir en qué escenario cada método ayuda y si la aprobación aleatoria se acerca más a la verdad que cualquier k.

## Preguntas de entrevista técnica

**1. ¿Siempre hay que hacer inferencia de rechazados?** No. Si el rechazo depende de lo que el modelo ya ve y la tasa es baja, agregar casos imputados solo mete ruido y supuestos.

**2. ¿Qué diferencia hay entre reponderar y hacer parceling?** Reponderar no inventa resultados: cambia el peso de los observados y corrige diferencias en x. Parceling inventa resultados con una regla y por eso depende de k.

**3. ¿Cómo convencerías al banco de aprobar casos al azar?** Con el presupuesto: 300 casos de S/ 1 000 con 25 % de malos y LGD de 60 % cuestan cerca de S/ 45 000, y permiten decidir sobre un corte que mueve millones.

**4. ¿Cómo se ve este problema en un grafo causal?** Condicionar en la aprobación abre un camino entre las variables visibles y las ocultas, porque ambas la causan. Es un sesgo por colisionador.

## Dónde profundizar en tu cuaderno

- *208 - Causal Inference (2023) - Paul R. Rosenbaum* y *211 - Causal Inference: The Mixtape (2021) - Scott Cunningham*: por sus títulos, para selección, ponderación y grafos.
- *69 - A primer course in Causal Inference*: por su título, para las definiciones.
- Conviene agregar a Siddiqi, *Intelligent Credit Scoring* (2.ª ed.), para la práctica bancaria.

## Comprueba que lo entendiste

1. En la simulación, ¿por qué reponderar no ayuda en la segunda columna? Explícalo con la variable oculta.
2. Repite la tabla de parceling con k = 2. ¿Cuál es la tasa de toda la población y qué le dirías al comité sobre ese número?
3. Tu banco aprueba 92 % con reglas automáticas. ¿Usarías inferencia de rechazados? Defiende la respuesta en tres frases.
