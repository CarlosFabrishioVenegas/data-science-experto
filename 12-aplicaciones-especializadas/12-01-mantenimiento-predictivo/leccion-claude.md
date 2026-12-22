# Mantenimiento predictivo

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

Un aviso de falla vale lo que vale la acción que permite tomar a tiempo. Por eso se diseña al revés: primero cuánto cuesta equivocarse y cuánto demora actuar, después el modelo.

## Intuición

Tu auto te avisa de tres maneras. La luz de aceite se prende cuando ya casi no hay tiempo. El ruido de los frenos te da semanas. Y una llanta que revienta no avisa nada. Ninguna inteligencia artificial cambia eso: solo se puede predecir lo que **deja huella antes de fallar**.

En planta pasa igual. Un rodamiento que se desgasta vibra un poco más cada día durante semanas. Una tarjeta electrónica se quema de golpe. La primera pregunta no es qué algoritmo usar, sino cuántas de mis fallas avisan y con cuánta anticipación.

La segunda pregunta es qué harás con el aviso. Si el repuesto tarda dos meses, avisar con siete días sirve para comprar pasajes, no para evitar la parada.

## Definición formal

**Cuatro estrategias.** Correctiva: repara al fallar. Preventiva: cambia por horas. Por condición: actúa cuando un indicador pasa un límite. Predictiva: estima cuándo pasará.

**Curva P-F.** P es el momento en que el daño se puede detectar y F la falla. El intervalo P-F es todo el tiempo que tienes.

**Etiqueta para clasificar.** En el día d, y = 1 si la falla ocurre entre d + 1 y d + 7. Hay dos zonas especiales:

- **ventana de acción:** los últimos días antes de la falla, donde ya no alcanzas a hacer nada;
- **zona de exclusión:** la falla, la reparación y el arranque. Esos días no se usan ni para entrenar ni para evaluar.

**Costo de una política** = inspecciones·C_i + cambios planificados·C_p + fallas no evitadas·C_f.

**Vida remanente (RUL):** horas que faltan para la falla. Es más ambiciosa que clasificar y necesita muchas historias completas.

## Desarrollo paso a paso

**Paso 1. Listar modos de falla.** Para cada uno: ¿avisa?, ¿con qué señal?, ¿cuánto antes?, ¿qué cuesta? Suele bastar con los cinco más caros.

**Paso 2. Elegir señales.** Vibración para rodamientos y desbalance; temperatura para fricción y lubricación; corriente para carga; análisis de aceite para desgaste interno.

**Paso 3. Construir indicadores.** Nivel de hoy, media de 7 días, comparación con la propia historia del equipo, pendiente. En frecuencia: energía en las bandas del rodamiento (tema 9.14).

**Paso 4. Etiquetar con cuidado.** Las órdenes de trabajo dicen cuándo se cerró el papel, no cuándo empezó la falla. Cruza con la parada real del equipo.

**Paso 5. Partir por equipo y por tiempo.** La misma bomba en entrenamiento y prueba da un resultado inflado.

**Paso 6. Evaluar por evento.** Una falla avisada diez días seguidos es **un** acierto, no diez. Una semana de falsas alarmas es una molestia, no siete.

**Paso 7. Fijar el umbral en soles** con un grupo de validación y reportar el costo en otro grupo.

**Paso 8. Cerrar el círculo.** Cada aviso genera una orden de trabajo y cada orden vuelve con lo que se encontró. Sin eso el modelo no mejora nunca.

## Ejemplo resuelto con números

**A mano.** Una inspección cuesta S/ 3 000, el cambio planificado S/ 25 000 y la falla en marcha S/ 180 000. Conviene inspeccionar si

p · (180 000 − 25 000) > 3 000 → p > 0,019.

Basta 2 % de probabilidad. Es la regla para **una sola** decisión.

**Con 150 bombas simuladas** durante 500 días, donde una de cada cinco fallas ocurre de golpe:

| Política (30 bombas de prueba) | Fallas evitadas | Falsas alarmas | Costo |
|---|---|---|---|
| Correctiva | 0 de 53 | 0 | S/ 9,54 M |
| Límite fijo de 4,5 mm/s | 32 | 8 | S/ 4,73 M |
| Modelo con umbral 0,5 | 40 | 6 | S/ 3,49 M |
| **Modelo con umbral 0,3** | **41** | 9 | **S/ 3,39 M** |

Tres lecturas:

- **El techo.** De las 53 fallas, solo 41 daban aviso. El modelo las evitó todas. Las otras 12 no se arreglan con más datos, sino con repuestos a la mano o rediseño.
- **El límite fijo ya captura buena parte.** Pasar de nada a una regla simple ahorra S/ 4,8 millones; pasar de la regla al modelo, S/ 1,3 millones más. Empieza por la regla.
- **El umbral.** La fórmula decía 0,019 y el mejor resultó 0,3. No es contradicción: el daño dura semanas y hay muchas oportunidades de avisar, así que esperar un poco evita falsas alarmas. Entre 0,05 y 0,5 el costo casi no cambia.

**La trampa del tema.** Si marcas como positivos también los días de falla y reparación, el AUC sube de 0,90 a **0,93**. No es mejor: ese modelo saca 0,90 en los siete días que importan. Lo que subió la nota fueron cuatro días en que la bomba ya estaba parada.

## En Python

```python
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score
rng = np.random.default_rng(4)
N, D, REP = 150, 500, 4                          # bombas, días y días de reparación
CI, CP, CF = 3_000, 25_000, 180_000              # soles: inspección, cambio planificado, falla en marcha

def bomba():
    vib, tem = np.zeros(D), np.zeros(D)
    para, eventos = np.zeros(D, bool), []        # días detenida y lista de (inicio del daño, falla)
    bv, bt, d = rng.normal(2.2, 0.35), rng.normal(62, 3), 0
    while d < D:
        inicio = d + int(220*rng.weibull(2.0)) + 5
        dura = int(rng.uniform(10, 40)) if rng.random() < 0.8 else 1     # 1 de cada 5 falla de golpe
        for k in range(d, min(D, inicio + dura)):
            av = max(0, (k - inicio)/dura)       # avance del daño, de 0 a 1
            vib[k] = bv*(1 + 1.5*av**2) + rng.normal(0, 0.22)
            tem[k] = bt + 9*av**3 + rng.normal(0, 1.5)
        f = inicio + dura
        if f < D:
            eventos.append((inicio, f)); para[f:f + REP] = True
            vib[f:f + REP], tem[f:f + REP] = 0.1, 28.0                   # detenida: lecturas de equipo frío
        d = f + REP
    return vib, tem, para, eventos

def media(x, n):                                 # promedio de los últimos n días, sin mirar el futuro
    s = np.cumsum(np.r_[0, x]); i = np.arange(1, D + 1); j = np.maximum(0, i - n)
    return (s[i] - s[j])/(i - j)

flota = [bomba() for _ in range(N)]; X, y, sucia, ok = [], [], [], []
for vib, tem, para, ev in flota:
    m7, m30 = media(vib, 7), media(vib, 30)
    antes = np.r_[np.full(14, m7[0]), m7[:-14]]   # la misma media, dos semanas atrás
    X.append(np.c_[vib, m7, m7/m30, m7 - antes, media(tem, 7), tem - media(tem, 30)])
    e, s = np.zeros(D), np.zeros(D)
    for _, f in ev: e[max(0, f - 7):f] = 1; s[max(0, f - 7):f + REP] = 1
    y.append(e); sucia.append(s); ok.append(~para)
X, y, sucia, ok = map(np.array, (X, y, sucia, ok))
A, V, P = np.arange(90), np.arange(90, 120), np.arange(120, 150)         # bombas distintas en cada parte
junta = lambda Z, S, q: Z[S][q[S]]
gb = lambda: HistGradientBoostingClassifier(max_depth=3, max_iter=120, learning_rate=0.06, random_state=0)
m = gb().fit(junta(X, A, ok), junta(y, A, ok)); todo = np.ones_like(ok)
malo = gb().fit(junta(X, A, todo), junta(sucia, A, todo))
auc = lambda mod, Y, q: roc_auc_score(junta(Y, P, q), mod.predict_proba(junta(X, P, q))[:, 1])
print(f"AUC contando los días de falla {auc(malo, sucia, todo):.3f}; ese modelo en los 7 días previos "
      f"{auc(malo, y, ok):.3f}; modelo limpio {auc(m, y, ok):.3f}")

def costo(alarma, S):                            # evalúa por evento, no por fila
    c, evitadas, falsas, total = 0, 0, 0, 0
    for b in S:
        _, _, para, ev = flota[b]; libre = 0; hecho = set()
        for d in np.flatnonzero(alarma(b) & ~para):
            if d < libre: continue
            libre = d + 7; c += CI               # tras inspeccionar se espera una semana
            g = [k for k, (i, f) in enumerate(ev) if i <= d <= f - 2]    # hay daño y 2 días para actuar
            if g: hecho.add(g[0])
            else: falsas += 1
        total += len(ev); evitadas += len(hecho); c += CP*len(hecho) + CF*(len(ev) - len(hecho))
    return c, evitadas, total, falsas
modelo = lambda u: (lambda b: m.predict_proba(X[b])[:, 1] > u)
us = [0.01, 0.02, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7]; cv = [costo(modelo(u), V)[0] for u in us]
u = us[int(np.argmin(cv))]
print("costo en validación (millones):", dict(zip(us, [round(x/1e6, 2) for x in cv])))
print("fallas de prueba que dieron aviso:", sum(f - i > 2 for b in P for i, f in flota[b][3]))
REGLAS = [("correctivo", lambda b: np.zeros(D, bool)), ("límite fijo 4,5 mm/s", lambda b: X[b][:, 0] > 4.5),
          ("modelo, umbral 0.5", modelo(0.5)), (f"modelo, umbral {u}", modelo(u))]
for n, al in REGLAS:
    c, ev, t, fa = costo(al, P)
    print(f"{n:22s} evita {ev}/{t} · falsas {fa:3d} · costo S/ {c/1e6:.2f} M")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Las fallas pasadas se parecen a las futuras.** Un cambio de proveedor de rodamientos lo rompe. Vigila la tasa de aciertos por trimestre.
- **Pocas fallas.** Con menos de 20 eventos no entrenes un clasificador. Usa límites por condición, confiabilidad (tema 12.9) o detección de anomalías (tema 9.10).
- **El mantenimiento preventivo borra la evidencia.** Si siempre cambias a las 2 000 horas, casi no verás fallas. Son vidas censuradas, no equipos sanos.
- **Condición de operación.** Una bomba a más carga vibra más sin estar dañada. Normaliza por carga o agrega la carga como variable.
- **Efecto del propio modelo.** Cuando el sistema funciona, evita fallas y se queda sin ejemplos nuevos. Guarda lo que encontró cada inspección.

## Comparación con alternativas

| Enfoque | Necesita | Úsalo cuando |
|---|---|---|
| Correctivo | repuesto a mano | la falla es barata |
| Preventivo por horas | β > 1 | la edad manda |
| Límite por condición | señal y norma | hay pocas fallas |
| Clasificador a 7 días | decenas de fallas | la falla avisa |
| Vida remanente | historias completas | planificas paradas largas |
| Anomalías sin etiquetas | operación normal | la falla es desconocida |

## En minería y cemento

- **Quellaveco.** Anglo American empezó por cuatro bombas de molienda y reporta avisos con semanas de anticipación ([Anglo American Perú](https://peru.angloamerican.com/es-es/nuestras-historias/mina-digital/como-la-intelengencia-artificial-esta-revolucionando-la-minera-en-quellaveco), dato de la empresa). Lo que vale copiar es el alcance: cuatro equipos críticos, no toda la planta.
- **Titan Cement y Vigier.** Titan lo tiene en sus 12 plantas; Vigier habla de cientos de miles de euros en paradas evitadas ([Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), cifras de proveedores, sin verificación externa).
- **Equipos donde suele rendir más:** ventiladores, reductores del molino, fajas, bombas de pulpa y rodillos del horno.
- **Límites de vibración.** El 4,5 mm/s del ejemplo depende del tamaño y del montaje del equipo. La norma de referencia es la ISO 20816 [verificar tu clase de máquina].

## En banca

Es el mismo problema que la alerta temprana de morosidad. Una ventana de aviso, un costo por llamar a quien iba a pagar y otro por no llamar a tiempo. Y la misma trampa: usar datos de clientes que ya cayeron en mora para «predecir» la mora.

## Errores comunes

1. **Incluir en el entrenamiento datos posteriores al inicio de la falla o de la reparación.**
2. **Contar aciertos por fila** y no por evento.
3. **Partir al azar** días del mismo equipo.
4. **Prometer que se evitarán todas las fallas** sin estimar cuántas avisan.
5. **Avisar sin tiempo para actuar.** Mide la anticipación, no solo el acierto.
6. **Olvidar a la gente.** Si el técnico no confía en la alarma o recibe veinte por día, la apaga.

## Práctica guiada

Diseña un modelo de aviso a 7 días para rodamientos y fija el umbral por costos.

1. Corre el código y cambia el costo de la falla a S/ 60 000. ¿Sigue ganando el modelo al límite fijo?
2. Exige 7 días para actuar en vez de 2. ¿Cuántas fallas siguen siendo evitables?
3. Agrega una variable de carga que suba la vibración sin daño y mira las falsas alarmas.
4. Entrena con solo 10 bombas. ¿Cuándo es mejor quedarse con el límite fijo?
5. Escribe la ficha de aviso que recibiría el planificador: equipo, evidencia, plazo y acción.

Quedó bien si tu ficha se entiende sin saber qué es un modelo.

## Preguntas de entrevista técnica

**1. ¿Cómo defines la etiqueta?** Positivo si la falla ocurre dentro del horizonte, sin contar los días en que ya no se puede actuar, ni la falla, ni la reparación.

**2. ¿Por qué no usar exactitud?** Porque con 2 % de días previos a una falla, decir siempre «no» acierta el 98 %. Se mide costo, fallas evitadas y falsas alarmas por equipo y mes.

**3. Tienes solo cinco fallas registradas. ¿Qué haces?** Límites por condición y confiabilidad, junto con un plan para registrar bien. Un clasificador con cinco casos es memoria.

**4. ¿Cómo demuestras el ahorro?** Comparo contra equipos parecidos sin el sistema o contra un arranque escalonado, y descuento las inspecciones extra.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Mobley, *An Introduction to Predictive Maintenance*, y Randall, *Vibration-based Condition Monitoring*.
- El tema 12.9 ve la confiabilidad y el 9.14 el análisis en frecuencia de las vibraciones.

## Comprueba que lo entendiste

1. Con inspección de S/ 8 000, cambio de S/ 40 000 y falla de S/ 90 000, ¿desde qué probabilidad conviene inspeccionar?
2. ¿Por qué un equipo con mucho mantenimiento preventivo es difícil de modelar?
3. Un proveedor te ofrece «95 % de precisión». ¿Qué tres preguntas le haces?
