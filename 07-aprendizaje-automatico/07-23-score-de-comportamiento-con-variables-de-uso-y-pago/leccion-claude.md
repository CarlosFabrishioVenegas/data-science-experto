# Score de comportamiento con variables de uso y pago

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

El score de admisión mira lo que el cliente decía ser; el de comportamiento, lo que hace cada mes con tu dinero. A los pocos meses, lo segundo pesa más.

## Intuición

Contratas a un operador nuevo. El primer día solo tienes su currículum y dos referencias. A los seis meses ya nadie abre el currículum: sabes si llega tarde, si cuida el equipo y si últimamente anda distraído.

Ese «últimamente» es la clave. Un operador puntual durante años que lleva tres semanas llegando tarde te dice algo que ningún promedio anual muestra.

Con un cliente pasa lo mismo. Importa cuánto usa de su línea, y también si la está usando cada vez más. Importa si pagó tarde, y también hace cuánto.

Hay una trampa, y es nueva respecto al score de admisión. Ese operador aparece en tu base doce veces, una por mes. No son doce operadores.

## Definición formal

- **Cliente vigente:** ya tiene el producto y no está en default en la fecha de observación.
- **Fecha de observación (t):** el cierre de mes en que se calculan las variables. Hay una por mes.
- **Ventana de desempeño:** los 12 meses siguientes. El objetivo vale 1 si cae en ese periodo.
- **Base panel:** una fila por cliente y mes de observación.

Tres familias de variables, con uso de línea como ejemplo:

| Familia | Pregunta | Fórmula |
|---|---|---|
| **Nivel** | ¿cuánto? | promedio de los últimos 3 meses |
| **Tendencia** | ¿hacia dónde va? | promedio de 3 meses menos el de los 3 anteriores |
| **Recencia** | ¿hace cuánto? | meses desde el último pago tardío |

**Solapamiento.** La ventana de enero (febrero a enero) y la de febrero comparten 11 meses. Si el cliente cae en junio, aparece como malo en todas las observaciones previas del año. Es un solo evento contado muchas veces.

## Desarrollo paso a paso

**Paso 1. Población.** Clientes vigentes con al menos un estado de cuenta. Los que ya tienen más de 30 días de atraso suelen ir a otro modelo: su comportamiento obedece a otras reglas.

**Paso 2. Fechas de observación.** Varios meses, para no aprender solo de una campaña navideña.

**Paso 3. Variables con lo que se sabía en t.** El estado de cuenta de marzo se conoce en abril. Si lo usas con fecha de marzo, hay fuga (tema 6.9).

**Paso 4. Historia incompleta.** Un cliente de dos meses no tiene tendencia. Usa los meses que haya, marca la antigüedad y deja que el score de admisión complete.

**Paso 5. Partir por cliente y por fecha.** Un cliente entero en entrenamiento o en prueba, y una prueba adicional con los últimos meses.

**Paso 6. Modelo.** Logística con WoE o un boosting contenido. Coeficientes con errores agrupados por cliente.

**Paso 7. Segmentar si hace falta.** Con pago mínimo frente a pago total, el mismo uso de línea significa cosas distintas.

**Paso 8. Definir el uso.** Aumentar o bajar una línea, renovar, preaprobar, priorizar cobranza o alimentar la provisión. Cada uso pide su corte y su calibración.

## Ejemplo resuelto con números

**Un cliente a mano.** Uso de su línea en seis meses: 40, 45, 60, 72, 80 y 91 %.

- Nivel: (72 + 80 + 91)/3 = 81 %.
- Tres meses antes: (40 + 45 + 60)/3 = 48 %.
- Tendencia: **+33 puntos**.

Otro cliente que lleva un año en 81 % tiene el mismo nivel y tendencia cero. El primero está cambiando de vida; el segundo vive así.

**6 000 tarjetas durante 36 meses.** La base panel tiene 73 732 filas de 5 954 clientes. El default a 12 meses es 6,1 %. Gini en clientes que el modelo no vio:

| Antigüedad | Admisión | Comportamiento | Los dos |
|---|---|---|---|
| 1 a 2 meses | 0,321 | 0,355 | 0,388 |
| 3 a 5 meses | 0,361 | 0,440 | 0,475 |
| 6 a 11 meses | 0,313 | **0,452** | 0,480 |
| 12 a 23 meses | 0,308 | 0,448 | 0,482 |

- Con uno o dos meses, el comportamiento apenas supera a la solicitud.
- Desde el sexto mes saca 14 puntos de ventaja.
- Usar los dos siempre gana algo. La solicitud trae información que el uso todavía no revela, como el ingreso o la ocupación.

**La trampa de partir filas.** Un boosting con árboles grandes, evaluado de dos formas:

| Partición | Gini en prueba |
|---|---|
| Filas al azar | **0,586** |
| Clientes completos | **0,379** |

Con filas al azar, marzo de Juan está en entrenamiento y abril de Juan en prueba. El modelo reconoce a Juan. Con esa cuenta habrías elegido el boosting, que en realidad pierde contra la logística (0,464).

**Cuánta información hay.** El intervalo del Gini es ±0,025 si crees que cada fila cuenta y **±0,065** si remuestreas clientes. Dos modelos separados por 4 puntos no se distinguen con esta muestra de prueba, aunque tenga casi 25 mil filas.

## En Python

```python
import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score
rng = np.random.default_rng(4); n, T = 6000, 36; inv = lambda x: 1/(1 + np.exp(-x))
gini = lambda y, s: 2*roc_auc_score(y, s) - 1

# ---------- 36 meses de tarjetas: riesgo de fondo (a) y situación del mes (s) ----------
a = rng.normal(size=n); abre = rng.integers(0, 21, n); s = np.zeros((n, T)); s[:, 0] = rng.normal(size=n)
for t in range(1, T): s[:, t] = .94*s[:, t-1] + .34*rng.normal(size=n)
uso = inv(-.6 + 1.0*s + .3*a[:, None] + .5*rng.normal(size=(n, T)))      # saldo / línea
pago = inv(.8 - .9*s + .6*rng.normal(size=(n, T)))                       # pago / saldo del estado de cuenta
tarde = rng.random((n, T)) < inv(-3.3 + 1.0*s + .5*a[:, None])           # ¿pagó tarde?
cae = rng.random((n, T)) < inv(-6.0 + .8*a[:, None] + 1.1*s)
mes_cae = np.where(cae & (np.arange(T) > abre[:, None]), np.arange(T), T + 99).min(1)
admision = .8*a + .6*rng.normal(size=n)                                  # lo que se supo el día de la solicitud

# ---------- base panel: una fila por cliente y mes de observación ----------
def fila(t):                                                  # solo usa meses hasta t; el default viene después
    ok = (abre < t) & (mes_cae > t); i = np.where(ok)[0]; m = np.arange(T)
    def V(X, k, d=0):                                                    # media de k meses que terminan en t-d
        M = (m <= t-d) & (m > t-d-k) & (m > abre[i, None]); c = M.sum(1)
        return np.where(c > 0, (X[i]*M).sum(1)/np.maximum(c, 1), np.nan)
    ult = np.where(tarde[i] & (m <= t) & (m > abre[i, None]), m, -99).max(1)
    return pd.DataFrame({"id": i, "t": t, "edad": t - abre[i], "y": (mes_cae[i] <= t + 12).astype(int),
        "admision": admision[i], "uso_hoy": uso[i, t], "uso_3m": V(uso, 3), "pago_3m": V(pago, 3),
        "tardes_6m": 6*V(tarde.astype(float), 6), "meses_sin_tarde": np.minimum(t - ult, 12),
        "tendencia_uso": np.nan_to_num(V(uso, 3) - V(uso, 3, 3))})
B = pd.concat([fila(t) for t in range(3, 24)], ignore_index=True)
USO = ["uso_hoy", "uso_3m", "pago_3m", "tardes_6m", "meses_sin_tarde", "tendencia_uso"]
print(f"{len(B):,} filas de {B.id.nunique():,} clientes; default a 12 meses {B.y.mean():.1%}")

# ---------- admisión contra comportamiento, según la antigüedad ----------
prueba = B.id % 3 == 0; E, O = B[~prueba], B[prueba].copy()             # un cliente está entero en un solo lado
def ajusta(c): return make_pipeline(StandardScaler(), LogisticRegression()).fit(E[c], E.y)
for q, c in {"adm": ["admision"], "com": USO, "ambos": USO + ["admision"]}.items():
    O[q] = ajusta(c).predict_proba(O[c])[:, 1]
print("antigüedad   filas  admisión  comportamiento  los dos")
for lo, hi in [(1, 2), (3, 5), (6, 11), (12, 23)]:
    g = O[O.edad.between(lo, hi)]; k = [gini(g.y, g[q]) for q in ("adm", "com", "ambos")]
    print(f"{lo:2d} a {hi:2d} m {len(g):7,d}{k[0]:9.3f}{k[1]:14.3f}{k[2]:11.3f}")

# ---------- la misma persona en los dos lados ----------
azar = rng.random(len(B)) < 1/3; C = USO + ["admision"]
for q, p in [("filas al azar", azar), ("clientes completos", prueba.values)]:
    g = HistGradientBoostingClassifier(max_iter=400, max_leaf_nodes=63, random_state=0).fit(B[C][~p], B.y[~p])
    print(f"boosting, partición por {q:19s} Gini en prueba {gini(B.y[p], g.predict_proba(B[C][p])[:, 1]):.3f}")

# ---------- ¿cuánta información hay de verdad? ----------
ids = O.id.unique(); G = {i: g for i, g in O.groupby("id")[["y", "ambos"]]}; R = []
for _ in range(150): g = pd.concat([G[i] for i in rng.choice(ids, len(ids))]); R.append(gini(g.y, g.ambos))
r = [gini(*O.iloc[rng.integers(0, len(O), len(O))][["y", "ambos"]].values.T) for _ in range(150)]
print(f"Gini {gini(O.y, O.ambos):.3f}: ±{1.96*np.std(r):.3f} por filas; ±{1.96*np.std(R):.3f} por clientes")
# ---------- a mano: seis meses de uso de la línea ----------
u = np.array([.40, .45, .60, .72, .80, .91]); hoy, antes = u[3:].mean(), u[:3].mean()
print(f"nivel {hoy:.0%}, tres meses antes {antes:.0%}, tendencia {100*(hoy - antes):+.0f} puntos")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **El modelo influye en lo que mide.** Si bajas la línea a los de mal score, su uso sube solo, porque el divisor baja. Usa también el saldo y guarda la fecha del cambio de línea.
- **Clientes inactivos.** Uso cero no es buen comportamiento: es falta de información. Van en su propio grupo.
- **Campañas y feriados.** Julio y diciembre mueven el uso de todos. Compara contra el promedio del mes o incluye el mes de observación.
- **Gini por antigüedad.** Un solo número esconde que en clientes nuevos el modelo casi no sabe nada. Repórtalo por tramo.
- **Cambio de política.** Si en 2025 empezaste a bloquear tarjetas a los 15 días, el default posterior ya no es comparable con el de 2023.

## Comparación con alternativas

| Modelo | Con qué datos | Cuándo se calcula | Para qué |
|---|---|---|---|
| Admisión (7.13) | solicitud y buró | una vez | aprobar y poner precio |
| **Comportamiento** | uso, pago, atraso y buró | cada mes | líneas, renovación, preaprobados |
| Cobranza (12.14) | gestión y promesas | con atraso | priorizar contactos |
| Alerta temprana (12.35) | señales recientes | cada semana o día | actuar antes del atraso |
| Supervivencia (3.10) | fecha exacta de la caída | al provisionar | curva de por vida |

## En minería y cemento

Es la diferencia entre comprar un motor por su ficha técnica y mantenerlo por sus sensores. Las mismas tres familias sirven: nivel de vibración, tendencia de las últimas semanas y horas desde la última falla. Y la misma trampa: diez mil lecturas de tres motores son tres motores. Si partes las lecturas al azar, el modelo aprende la voz de cada motor.

## En banca

- **Preaprobados.** Se eligen clientes con buen comportamiento y capacidad de pago (tema 12.32). El puntaje solo no alcanza: dice que paga bien lo que debe hoy, no que pueda deber el doble.
- **Provisión.** La PD de comportamiento alimenta la comparación con el origen en la etapa 2 (tema 10.18). Un modelo que salta cada mes mueve la provisión sin motivo.
- **Validación.** Pide el Gini por antigüedad, la partición por cliente y el intervalo por cliente. Si el informe habla de «73 mil observaciones» sin decir cuántos clientes son, ya tienes tu primera pregunta.

## Errores comunes

1. **Tratar los 12 meses de un cliente como 12 casos independientes.**
2. **Partir filas al azar** y presentar ese Gini.
3. **Usar datos que en la fecha de observación aún no existían.**
4. **Quedarse con promedios** y no mirar tendencia ni recencia.
5. **Poner en la misma bolsa** a los que nunca usan la tarjeta y a los que pagan todo cada mes.
6. **Reemplazar el score de admisión el primer mes.** Todavía no hay comportamiento que medir.

## Práctica guiada

Arma un score de comportamiento con 24 meses simulados y compara su Gini con el del score de admisión según la antigüedad del cliente.

1. Corre el código. Quita la tendencia y la recencia. ¿Cuánto baja el Gini en cada tramo de antigüedad?
2. Usa una sola fila por cliente, elegida al azar. Compara el Gini y el ancho del intervalo.
3. Limita el boosting a 100 árboles de 8 hojas. ¿Se cierra la brecha entre las dos particiones?
4. Evalúa solo en los últimos tres meses de observación. ¿Se mantiene el resultado?
5. Simula que el banco baja 30 % la línea a los de peor score en el mes 12 y mira qué le pasa a la variable de uso.

Quedó bien si puedes decir desde qué mes el score de comportamiento reemplaza al de admisión, con números.

## Preguntas de entrevista técnica

**1. ¿En qué se diferencia de un score de admisión?** Se calcula cada mes sobre clientes vigentes, usa su propio comportamiento y tiene varias filas por cliente. Eso cambia la partición, los errores estándar y los usos.

**2. ¿Por qué no partir filas al azar?** Porque el mismo cliente queda en los dos lados. El modelo lo reconoce y el Gini sale inflado.

**3. ¿Cómo tratas a un cliente con dos meses?** Uso las variables que se pueden calcular, marco la antigüedad y dejo que el score de admisión pese más. Con más meses, el peso pasa solo al comportamiento.

**4. ¿Qué variable te parece más útil?** Las que cambian: tendencia del uso y meses desde el último pago tardío. El nivel dice cómo es; el cambio dice qué le está pasando.

## Dónde profundizar en tu cuaderno

- *Building Machine Learning Powered Applications* y *Hands-On Machine Learning with Scikit-Learn, Keras and TensorFlow*: por sus títulos, para el armado de variables y la validación.
- Tus temas 7.13 (scorecard), 6.9 (fuga y particiones) y 3.7 (remuestreo por cliente) son la base.
- Conviene agregar a Thomas, Crook y Edelman, *Credit Scoring and Its Applications*, y a Siddiqi, *Intelligent Credit Scoring*.

## Comprueba que lo entendiste

1. Calcula nivel y tendencia para usos de 90, 85, 80, 60, 50 y 40 %. ¿Qué te dice comparado con el cliente del ejemplo?
2. Un informe reporta un Gini de 0,58 con partición por filas. ¿Qué pides antes de creerlo?
3. ¿Por qué bajar la línea de un cliente puede empeorar su puntaje del mes siguiente aunque no haya hecho nada?
