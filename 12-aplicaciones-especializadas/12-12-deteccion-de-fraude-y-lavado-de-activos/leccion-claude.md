# Detección de fraude y lavado de activos

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Lo legal lleva la marca [verificar].

## La idea en una frase

En fraude no gana el modelo que ordena mejor a todos, sino el que pone los casos que importan entre los cien que el equipo alcanza a revisar hoy.

## Intuición

Un salvavidas cuida una playa con diez mil personas. No tiene que clasificar a los diez mil por su forma de nadar. Tiene que mirar al lugar correcto en el minuto correcto, y solo puede correr hacia uno.

Tres cosas hacen difícil este trabajo. Casi todos nadan bien, así que «nadie se ahoga» acierta 99,8 % de las veces y no sirve. El que se ahoga hoy se confirma semanas después, cuando llega el reclamo. Y aquí el agua aprende: el defraudador cambia de forma cuando lo descubres.

El **lavado de activos** es otro problema con el mismo uniforme. No hay víctima que reclame y nadie te dirá nunca si acertaste. Se busca lo que no encaja con la actividad del cliente.

## Definición formal

- **Fraude de tercero:** alguien usa la tarjeta o la identidad de otro. **De primera persona:** el cliente pide el crédito sin intención de pagar. En crédito, la señal clásica es que no paga ni la primera cuota.
- **Variables de velocidad:** cuántas compras y cuánto dinero en la última hora o el último día, contra lo habitual de esa tarjeta.
- **Acierto de la lista:** parte de lo revisado que era fraude. **Captura:** parte del fraude que quedó en la lista.
- **Capacidad:** revisiones posibles por día. Manda más que cualquier umbral estadístico.
- **Soles en riesgo** = probabilidad × monto.

**Lavado: tres momentos.** Colocar el dinero en el sistema, estratificarlo con muchos movimientos e integrarlo como si fuera legítimo. Señales: depósitos partidos justo por debajo del monto que se reporta, cuentas de paso, empresas sin actividad acorde.

## Desarrollo paso a paso

**Paso 1. Definir la decisión.** ¿Bloquear la compra en milisegundos, llamar al cliente o abrir un caso? Cada una soporta distinta cantidad de falsas alarmas.

**Paso 2. Etiquetas y su retraso.** Un fraude de hoy se confirma en semanas. Si entrenas con los últimos veinte días, muchos fraudes figuran como compras normales.

**Paso 3. Variables sin fuga.** Todo se calcula con lo anterior a la compra. El gasto habitual no puede incluir la compra que estás evaluando ni las que vinieron después.

**Paso 4. Combinar.** Reglas para lo conocido y lo legal. Modelo supervisado para patrones con historia. Anomalías y grafos para lo nuevo (temas 7.18 y 8.15).

**Paso 5. Ordenar por valor.** Probabilidad por monto, no solo probabilidad.

**Paso 6. Cortar por capacidad** y medir con acierto, captura y soles, día por día.

**Paso 7. Cerrar el círculo.** El resultado de cada revisión vuelve como etiqueta. Una muestra al azar de lo **no** alertado dice qué se te está escapando.

## Ejemplo resuelto con números

**A mano: por qué la exactitud no sirve.** De 100 000 compras, 230 son fraude. Un modelo que siempre dice «normal» acierta 99,77 % y no evita nada.

**811 456 compras de 30 000 tarjetas,** con 0,23 % de fraude. En 15 días de prueba hay 501 fraudes por S/ 104 640. El equipo revisa 100 por día:

| Cómo se ordena la lista | AUC | Acierto | Fraudes que ve | Soles que ve |
|---|---|---|---|---|
| Las compras más altas | 0,639 | 3,3 % | 10 % | 35 % |
| Reglas de un experto | **0,904** | 5,7 % | 17 % | 43 % |
| Modelo, por probabilidad | **0,904** | 23,1 % | **69 %** | 80 % |
| Modelo, por soles en riesgo | 0,872 | 22,6 % | 68 % | **84 %** |

- Las reglas y el modelo tienen **el mismo AUC** y el modelo ve cuatro veces los fraudes que ven las reglas. El AUC promedia sobre las 200 000 compras de la prueba. A ti te importan las primeras cien de cada día.
- Ordenar por soles baja el AUC y sube el dinero protegido. Si tu informe solo trae AUC, elegirías el orden equivocado.
- Aun con el mejor orden, 77 de cada 100 llamadas son a clientes honestos. Cómo se hace esa llamada también es parte del diseño.

**¿Cuántas revisiones convienen?** Se evita 80 % de lo detectado y cada revisión cuesta S/ 6:

| Revisiones por día | Soles evitados al día | Por cada revisión adicional |
|---|---|---|
| 25 | 3 760 | 150 |
| 50 | 4 342 | 23 |
| 100 | 4 680 | **6,8** |
| 200 | 4 848 | 1,7 |
| 400 | 5 001 | 0,8 |

La revisión número cien se paga apenas. De ahí en adelante, cada una cuesta más de lo que evita. Contratar otro turno no se justifica con dinero; quizá sí con servicio al cliente.

**¿En qué compra se da cuenta?** La primera de un robo: 20 %. La segunda: **71 %**. De la tercera en adelante: 86 %. La primera casi no deja rastro, porque las variables de velocidad aún están en cero. Lo que se gana es cortar pronto, no adivinar.

## En Python

```python
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score
rng = np.random.default_rng(41); CARDS, DIAS, CUPO = 30_000, 60, 100      # tarjetas, días y revisiones por día
# ---------- compras normales y episodios de fraude: una tarjeta robada, varias compras seguidas ----------
gasto = np.exp(rng.normal(4.0, .6, CARDS)); c = np.repeat(np.arange(CARDS), rng.poisson(.45*DIAS, CARDS))
t = rng.random(len(c))*DIAS; m = gasto[c]*np.exp(rng.normal(0, .7, len(c))); raro = rng.random(len(c)) < .06
rob = rng.choice(CARDS, 420, replace=False); k = rng.integers(2, 8, 420); fc = np.repeat(rob, k); f = len(fc)
ft = np.repeat(rng.random(420)*(DIAS - .3), k) + rng.random(f)*.12        # todas en menos de tres horas
fm = gasto[fc]*np.exp(rng.normal(np.where(rng.random(f) < .35, -1, 1.4), .6))    # prueba con poco y luego gasta
y = np.r_[np.zeros(len(c), int), np.ones(f, int)]; raro = np.r_[raro, rng.random(f) < .70]
c, t, m = np.r_[c, fc], np.r_[t, ft], np.r_[m, fm]; o = np.lexsort((t, c))
c, t, m, y, raro = (v[o] for v in (c, t, m, y, raro)); print(f"{len(y):,} compras, {y.mean():.2%} fraude")

# ---------- variables de velocidad: solo con lo anterior a cada compra ----------
i = np.arange(len(c)); pri = np.searchsorted(c, c); suma = np.r_[0, np.cumsum(m)]; clave = c*1000. + t
def antes(horas):                                                        # cuántas y cuánto en las últimas horas
    j = np.maximum(np.searchsorted(clave, clave - horas/24), pri); return i - j, suma[i] - suma[j]
media = (suma[i] - suma[pri] + 60)/(i - pri + 1)                        # gasto habitual, sin contar esta compra
n1, s1 = antes(1); n24, _ = antes(24)
X = np.c_[np.log(m), np.log(m/media), n1, np.log1p(s1/media), n24, raro, t % 1 < .25]
# ---------- entrenar solo con etiquetas que ya se conocían: el reclamo tarda 20 días ----------
dia = t.astype(int); ent, pru = dia < 25, dia >= 45; DP = range(45, DIAS)
def entrena(X):
    g = HistGradientBoostingClassifier(max_iter=200, max_depth=4, learning_rate=.06, random_state=0)
    p = np.zeros(len(y)); p[pru] = g.fit(X[ent], y[ent]).predict_proba(X[pru])[:, 1]; return p
def lista(s, q):                                                          # las q primeras de cada día
    return np.concatenate([(j := np.where(dia == d)[0])[np.argsort(-s[j])[:q]] for d in DP])
p = entrena(X); regla = 3.0*(m/media > 4) + 2.0*(n1 >= 2) + raro + 1e-3*np.minimum(m/media, 50)
tot, soles = y[pru].sum(), (m*y)[pru].sum(); print(f"15 días de prueba: {tot} fraudes por S/ {soles:,.0f}")
print("orden de revisión               AUC  acierto  fraudes que ve  soles que ve")
for q, s in {"las compras más altas": m, "reglas de un experto": regla, "modelo, por probabilidad": p,
             "modelo, por soles en riesgo": p*m}.items():
    L = lista(s, CUPO); a = roc_auc_score(y[pru], s[pru])
    print(f"{q:28s}{a:7.3f}{y[L].mean():8.1%}{y[L].sum()/tot:12.0%}{(m*y)[L].sum()/soles:14.0%}")
# ---------- ¿cuántas revisiones por día convienen? Se evita 80 % de lo que se detecta ----------
print("\nrevisiones por día   soles evitados al día   por cada revisión adicional"); v0 = q0 = 0
for q in (25, 50, 100, 200, 400):
    v = .8*(m*y)[lista(p*m, q)].sum()/15; print(f"{q:12d}{v:22,.0f}{(v - v0)/(q - q0):24.1f}"); v0, q0 = v, q
# ---------- ¿en qué compra del episodio se da cuenta? ----------
orden = np.cumsum(y) - np.r_[0, np.cumsum(y)][pri]; ve = np.zeros(len(y), bool); ve[lista(p*m, CUPO)] = True
print("\nfraudes que ve según su lugar en el episodio:", {q: f"{ve[g & pru & (y == 1)].mean():.0%}" for q, g in
      [("primera compra", orden == 1), ("segunda", orden == 2), ("tercera o más", orden > 2)]})
```

## Supuestos, casos límite y cómo diagnosticarlos

- **El fraude simulado es ordenado.** El real cambia cada mes. Mide el desempeño por semana y espera que caiga.
- **Revisar cambia los datos.** Si bloqueas la primera compra, nunca ves las otras. El episodio parece chico porque lo cortaste.
- **Etiquetas incompletas.** Hay fraudes que el cliente nunca reclama. La muestra al azar de lo no alertado ayuda a estimarlos.
- **El mismo cliente alertado cada semana.** Viaja, compra raro y es honesto. Guarda la respuesta y baja su prioridad.
- **Tarjetas nuevas.** Sin historia, todo parece inusual. Dales un trato aparte.

## Comparación con alternativas

| Método | Fuerte en | Débil en |
|---|---|---|
| Reglas | explicar, reaccionar hoy | mantener cientos de ellas |
| **Modelo supervisado** | patrones repetidos | lo que nunca vio |
| Anomalías | lo nuevo | muchas falsas alarmas |
| Grafos | bandas y cuentas de paso | costo y datos |
| Revisión humana | casos ambiguos | volumen |

## En minería y cemento

Los equivalentes son combustible que no llega al tanque, facturas partidas para no pasar por comité y pesos de balanza repetidos con el mismo chofer. Mismo diseño: variables contra lo habitual, orden por soles y una lista que auditoría pueda terminar. Y la misma humildad: la lista señala, no acusa.

## En banca

- **Riesgo de crédito o fraude.** Quien no paga ni la primera cuota no es un cliente que tuvo mala suerte. Sepáralo de la base con la que entrenas la PD: su patrón es otro y ensucia los coeficientes.
- **Solicitudes.** Teléfonos, direcciones o cuentas de abono compartidos por veinte solicitudes distintas. Un grafo simple ve lo que ninguna solicitud muestra sola.
- **Lavado.** Las alertas se investigan y, si procede, se reportan a la Unidad de Inteligencia Financiera [verificar plazos y montos vigentes]. **Al cliente no se le avisa.** Se documenta por qué se cerró cada alerta.
- **Validación.** Pide acierto y captura por capacidad, desempeño por semana, retraso de etiquetas y la muestra al azar.

## Errores comunes

1. **Evaluar con AUC** y olvidar cuántas alertas se pueden revisar.
2. **Entrenar con los últimos días** cuando los reclamos aún no llegan.
3. **Calcular lo habitual con todo el historial,** incluida la compra que se evalúa.
4. **Equilibrar la muestra a 50/50** y leer la salida como probabilidad.
5. **Una regla nueva por cada caso famoso,** sin quitar ninguna.
6. **Medir solo lo alertado.** Así la captura siempre parece perfecta.

## Práctica guiada

Diseña un sistema de alertas de tarjetas con 100 revisiones diarias y estima el monto evitado.

1. Corre el código. Cambia la capacidad a 50 y 300 y vuelve a llenar la tabla.
2. Entrena incluyendo los días 25 a 44, con los fraudes de los últimos 20 marcados como normales. ¿Cuánto baja la captura?
3. Quita las variables de velocidad. ¿Qué fila del episodio sufre más?
4. Agrega una regla que mande a revisión todo lo que pase de 10 veces lo habitual y mide qué desplaza de la lista.
5. Escribe el guion de la llamada al cliente. Tiene que servir para los 77 honestos.

Quedó bien si tu informe empieza con soles evitados y capacidad, y el AUC aparece en un anexo.

## Preguntas de entrevista técnica

**1. ¿Qué métrica usas en fraude?** Acierto y captura a la capacidad del equipo, y soles evitados. El AUC solo como apoyo.

**2. ¿Cómo manejas el retraso de las etiquetas?** Entreno solo con periodos ya maduros y evalúo en fechas posteriores, dejando el hueco que habría en producción.

**3. ¿Por qué no basta un modelo supervisado?** Porque solo conoce el fraude pasado. Lo combino con reglas, anomalías y una muestra al azar para descubrir patrones nuevos.

**4. ¿En qué se diferencia detectar lavado de detectar fraude?** En lavado casi no hay etiquetas ni víctima que avise. Se busca conducta que no encaja con el perfil, se investiga y se reporta con reserva.

## Dónde profundizar en tu cuaderno

- Las fuentes de este cuaderno no tratan fraude ni lavado, según sus títulos.
- Tus temas 7.18 (anomalías), 6.8 (desbalance), 8.15 (grafos) y 6.9 (fuga) son la base.
- Conviene agregar a Baesens, Van Vlasselaer y Verbeke, *Fraud Analytics*.

## Comprueba que lo entendiste

1. Un modelo con AUC de 0,95 acierta 2 % en las 100 primeras de cada día. ¿Lo usarías? ¿Qué mirarías?
2. Hoy es 23 de diciembre y los reclamos tardan 20 días. ¿Hasta qué fecha entrenas?
3. Una compra tiene probabilidad de 60 % y S/ 40; otra, de 8 % y S/ 3 000. ¿Cuál revisas primero?
