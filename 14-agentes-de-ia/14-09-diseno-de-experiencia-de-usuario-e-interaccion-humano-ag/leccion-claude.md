# Diseño de experiencia de usuario e interacción humano-agente

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo, que simula a las personas.

## La idea en una frase

Poner a una persona a aprobar no hace seguro a un agente. Lo hace una pantalla que muestre lo que importa, pocas preguntas y un botón para deshacer.

## Intuición

Los avisos de cookies. Los primeros días los leías. Hoy pulsas «aceptar» antes de que termine de cargar. No te volviste irresponsable: te preguntaron demasiadas veces por cosas sin importancia.

Con un agente pasa igual. Si pide permiso para todo, en una semana la persona aprueba sin mirar, y el día del error grave también. Si no pide nunca, el error pasa solo.

Y está la pantalla. Un agente que muestra tres páginas de razonamiento da mucha confianza. Tanta, que nadie nota que cambió la cuenta de destino, porque estaba en el párrafo once.

## Definición formal

**Sesgo de automatización:** aceptar lo que dice la máquina aunque haya señales en contra. El opuesto, **aversión al algoritmo:** rechazarla después de verla fallar una vez.

**Cómo se mide.** Se siembran errores conocidos entre propuestas buenas:

- **Detección:** malas rechazadas/malas.
- **Rechazo injusto:** buenas rechazadas/buenas.
- **d' = z(detección) − z(rechazo injusto):** cuánto distingue. Cero es adivinar.
- **c = −[z(detección) + z(rechazo injusto)]/2:** tendencia. Positivo: aprueba de más. Negativo: rechaza de más.

z es el valor de la normal para esa proporción.

**Cuándo preguntar:** cuando riesgo × daño supera lo que cuesta la interrupción, contando que cada pregunta gasta atención.

**Principios de pantalla:** decir qué hará **antes**, mostrar el cambio y no el texto completo, dar la evidencia a un toque, poder corregir y poder deshacer.

## Desarrollo paso a paso

**Paso 1. Listar las decisiones** que toma el agente y quién responde por cada una.

**Paso 2. Clasificar por riesgo y reversibilidad.** ¿Se puede deshacer? ¿En cuánto tiempo?

**Paso 3. Hacer reversible lo que se pueda:** borradores, papelera, envío con cinco minutos de espera.

**Paso 4. Preguntar solo en lo que queda.** Pocas veces y con lo esencial.

**Paso 5. Diseñar la tarjeta de aprobación:** qué va a pasar, qué cambia, por qué, con qué evidencia y qué duda tiene.

**Paso 6. Manejar la espera.** Mostrar el paso actual y resultados parciales. Si pasa de un minuto, avisar al terminar.

**Paso 7. Sembrar errores** cada mes y medir detección.

**Paso 8. Ajustar** la pantalla con esos datos, no con opiniones.

## Ejemplo resuelto con números

**d' a mano.** Una persona revisa 60 propuestas, 12 con error sembrado. Detecta 6 y rechaza 2 de las 48 buenas. Con la corrección usual (sumar 0,5 y 1):

- Detección: 6,5/13 = 0,50 → z = 0.
- Rechazo injusto: 2,5/49 = 0,051 → z = −1,64.
- **d' = 1,64**, c = **+0,82**.

Distingue bastante bien, y aun así deja pasar la mitad: su tendencia es aprobar.

**Tres pantallas** para la misma decisión, con 20 personas:

| Pantalla | Detecta errores | Rechaza lo bueno | d' | c | Segundos |
|---|---|---|---|---|---|
| A. Todo el razonamiento | 43 % | 5 % | 1,5 | 0,9 | 95 |
| **B. Decisión, evidencia y cambio** | **76 %** | 9 % | **2,2** | 0,3 | **40** |
| C. Solo la decisión | 27 % | 4 % | 1,0 | 1,2 | 12 |

A toma más del doble de tiempo que B y detecta casi la mitad. Mostrar todo se siente transparente y esconde lo importante. Estas cifras son supuestas: lo que se lleva uno es el método para medir las suyas.

**¿Cuándo preguntar?** 200 acciones al día, de riesgo muy desigual:

| Política | Preguntas al día | Atención que queda | Costo diario |
|---|---|---|---|
| Nunca | 0 | | S/ 703 |
| **Siempre** | 200 | **3 %** | **S/ 839** |
| Al azar, 10 % | 20 | 68 % | S/ 671 |
| Riesgo × daño mayor que S/ 4 | 33 | 55 % | S/ 422 |
| **Mayor que S/ 8** | **18** | 71 % | **S/ 381** |
| Mayor que S/ 32 | 3 | 90 % | S/ 469 |

Preguntar **siempre es peor que no preguntar nunca**: gastas el tiempo de la persona y ya no mira. Con las mismas veinte preguntas, elegir bien cuáles baja el costo de 671 a 381.

Y lo mejor de todo: si se puede **deshacer** 90 % del daño, bastan 8 preguntas y el costo cae a **S/ 46**. Un botón de deshacer rinde más que cualquier aviso.

## En Python

```python
import numpy as np
from scipy.stats import norm
rng = np.random.default_rng(9)

# 1. ¿Las personas confían de más? Se siembran errores conocidos entre propuestas buenas y se mira qué aprueban
def mide(aprobo, buena):
    """Detección, rechazo injusto, capacidad de distinguir (d') y tendencia a aprobar (c)."""
    a = (np.sum(~aprobo & ~buena) + .5)/(np.sum(~buena) + 1)
    b = (np.sum(~aprobo & buena) + .5)/(np.sum(buena) + 1); z = norm.ppf([a, b])
    return a, b, z[0] - z[1], -z.mean()
buena = np.arange(60) >= 12; aprobo = np.r_[[False]*6, [True]*6, [False]*2, [True]*46]
print("detecta 6 de 12 y rechaza 2 de 48 buenas: d' = {:.2f}, c = {:.2f}".format(*mide(aprobo, buena)[2:]))
# por pantalla: detección, rechazo injusto y segundos por caso (supuestos: mide los tuyos)
PANTALLAS = {"A. todo el razonamiento": (.42, .06, 95), "B. decisión, evidencia y cambio": (.78, .08, 40),
             "C. solo la decisión": (.25, .04, 12)}
for q, (det, inj, seg) in PANTALLAS.items():
    R = []                                       # 20 personas, 60 propuestas cada una, 12 con error sembrado
    for _ in range(20):
        u, suya = rng.random(60), np.clip(rng.normal(det, .08), 0, 1)
        R.append(mide(np.where(buena, u >= inj, u >= suya), buena))
    R = np.array(R); lo, hi = np.quantile(R[rng.integers(0, 20, (4000, 20)), 0].mean(1), [.025, .975])
    print(f"{q:32s} detecta {R[:, 0].mean():.0%} [{lo:.0%} a {hi:.0%}], rechaza {R[:, 1].mean():.0%} bueno,",
          f"d' {R[:, 2].mean():.1f}, c {R[:, 3].mean():.1f}, {seg} s")

# 2. ¿Cuándo pedir confirmación? 200 acciones al día con distinto riesgo. A más preguntas, menos atención
p = rng.beta(1, 24, (400, 200)); daño = np.exp(rng.normal(3.2, 1.6, (400, 200)))         # daño en soles
def costo(pide, evita=0.):                       # evita: parte del daño que se recupera al deshacer
    k = pide.sum(1, keepdims=True); atento = .95*np.exp(-k/60)
    escapa = np.where(pide, 1 - atento, 1); total = .8*k[:, 0] + (p*daño*(1 - evita)*escapa).sum(1)
    texto = f"{k.mean():3.0f} preguntas al día, atención {atento.mean():3.0%}, costo S/ {total.mean():.0f}"
    return texto, total.mean()
print("nunca:         ", costo(p < 0)[0]); print("siempre:       ", costo(p >= 0)[0])
print("al azar, 10 %: ", costo(rng.random(p.shape) < .10)[0])
for u in (1, 4, 8, 16, 32): print(f"riesgo × daño mayor que S/ {u:2d}:", costo(p*daño > u)[0])
x = min((4, 8, 16, 32, 64), key=lambda u: costo(p*daño > u, .9)[1])
print("si se puede deshacer 90 % del daño:", costo(p*daño > x, .9)[0], f"(umbral S/ {x})")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La atención cae con las preguntas.** Aquí la forma es supuesta. Mide la tuya: tiempo de revisión y detección según la hora del día.
- **Errores sembrados demasiado obvios** inflan la detección. Usa errores reales de meses pasados.
- **Avisar que hay siembra.** Las personas deben saber que existe el control, sin saber cuáles son. Sin eso se rompe la confianza.
- **Aprobaciones en dos segundos.** Señal directa de que nadie lee.
- **Rechazos que suben después de un error sonado.** Es aversión: muestra la tasa de acierto real por tipo de caso.

## Comparación con alternativas

| Nivel de autonomía | Para |
|---|---|
| Sugiere y la persona ejecuta | al empezar, alto riesgo |
| **Propone y espera aprobación** | riesgo medio o irreversible |
| Actúa y avisa, con deshacer | bajo riesgo, reversible |
| Actúa solo, con auditoría por muestra | rutina muy probada |

El nivel se fija **por tipo de acción**, no por agente. Y se gana con datos.

## En minería y cemento

- **Recomendación de consigna.** Mostrar: valor actual → propuesto, efecto esperado, rango seguro y las tres señales que lo sustentan. Botones: aplicar, ajustar, rechazar con motivo.
- **El motivo de rechazo** es el mejor dato de mejora que tendrás.
- **Sala de control.** Ya hay cientos de alarmas. Un agente que agrega más empeora todo.

## En banca

- **Revisión de créditos.** Tarjeta con decisión, razones, documento con la cifra marcada y lo que falta. Se mide forzaje: cuántas veces la persona cambia la decisión y si acierta.
- **Validación.** El sesgo de automatización se prueba: pide el resultado de casos sembrados, no una política escrita.
- **Adopción.** Empieza con el equipo que tiene el problema, muestra tiempo ahorrado y errores hallados, y nombra a un dueño del proceso.

## Errores comunes

1. **Mostrar todo el razonamiento y ocultar la decisión** que importa.
2. **Pedir confirmación para todo.**
3. **Textos de aprobación genéricos:** «¿Desea continuar?». ¿Continuar con qué?
4. **No ofrecer deshacer.**
5. **Decir «alta confianza»** sin haberla calibrado.
6. **Medir satisfacción** y no detección de errores.

## Práctica guiada

Prototipa la pantalla de un agente que propone y espera aprobación, y pruébala con tres usuarios.

1. Dibuja la tarjeta: decisión, cambio, evidencia, duda, botones.
2. Prepara 15 propuestas, 4 con error real. Que tres personas las revisen.
3. Calcula detección, rechazo injusto, d' y c con el código.
4. Cambia una sola cosa de la tarjeta y repite con otras 15.
5. Clasifica diez acciones de tu agente en los cuatro niveles de autonomía.

Quedó bien si tus usuarios encontraron el error sin que les dijeras dónde mirar.

## Preguntas de entrevista técnica

**1. ¿Qué es el sesgo de automatización y cómo lo mides?** Aprobar por confianza en la máquina. Se siembran errores y se mide detección y tendencia.

**2. ¿Cuándo pides confirmación?** Cuando la acción es irreversible o su riesgo por daño lo justifica. Lo demás se ejecuta con deshacer.

**3. ¿Cómo muestras incertidumbre?** Con la duda concreta («el monto del contrato y el de la solicitud no coinciden») y no con un porcentaje sin calibrar.

**4. ¿Qué haces con la latencia?** Mostrar progreso real, entregar parciales y permitir que la persona siga con otra cosa.

## Dónde profundizar en tu cuaderno

- *agent, robotsandus* y *Building applications with AI Agents.pdf*, en tu cuaderno 14: por sus títulos, para la relación entre personas y agentes.

## Comprueba que lo entendiste

1. Alguien detecta 9 de 10 errores y rechaza la mitad de lo bueno. ¿Su c es positivo o negativo?
2. ¿Por qué «siempre» costó más que «nunca»?
3. Nombra una acción de tu trabajo que podrías volver reversible.
