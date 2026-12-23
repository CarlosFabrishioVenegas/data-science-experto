# Diferencias en diferencias

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Cuando un cambio se aplicó en unos sitios y en otros no, mira cuánto cambió cada grupo y resta. Lo que cambió en los que no lo recibieron es lo que habría pasado de todos modos.

## Intuición

Tu ciudad puso ciclovías en marzo y en junio hay menos accidentes. ¿Fueron las ciclovías? En junio también empezaron las vacaciones.

Miras una ciudad vecina, parecida y sin ciclovías. Allá los accidentes también bajaron, un poco. Esa bajada es la de las vacaciones. Lo que tu ciudad bajó **de más** es lo que puedes atribuir a las ciclovías.

No importa que tu ciudad tenga siempre más accidentes que la vecina. Importa que, sin el cambio, las dos se hubieran movido igual. Ese es el supuesto, y no se puede probar: solo se puede hacer creíble.

## Definición formal

**El 2×2.** Con un grupo tratado (T), uno de comparación (C), un antes y un después:

DiD = ( Y_T,después − Y_T,antes ) − ( Y_C,después − Y_C,antes )

**Tendencias paralelas:** sin el cambio, los dos grupos habrían variado lo mismo.

**Regresión de dos vías:** Yᵢₜ = αᵢ + λₜ + β·Dᵢₜ + error, donde α es el nivel de cada sitio, λ el de cada mes y D vale 1 si el sitio ya tiene el cambio.

**Estudio de eventos:** el efecto mes a mes, contando desde el cambio. Los meses negativos deberían dar cerca de cero.

**Adopción escalonada:** cada sitio cambia en un mes distinto.

**Efecto por cohorte:** el de los sitios que entraron en el mismo mes, comparados con quienes **aún no** entraron o nunca entraron. Es la idea de los estimadores de Callaway y Sant'Anna y de Sun y Abraham.

## Desarrollo paso a paso

**Paso 1. Dibujar.** Una línea por grupo, meses antes y después. Si antes ya se separaban, detente.

**Paso 2. ¿Por qué unos sí y otros no?** Si la política se puso donde la mora **estaba subiendo**, las tendencias no son paralelas y el método falla.

**Paso 3. Elegir el grupo de comparación.** Parecido, sin contagio y sin otro cambio en las mismas fechas.

**Paso 4. Calcular el 2×2** a mano, para saber qué número esperar.

**Paso 5. Estudio de eventos.** Los meses previos deben rondar cero. Es una señal a favor, no una prueba.

**Paso 6. Adopción escalonada: por cohorte.** La regresión de dos vías usa como control a sitios que ya cambiaron. Si el efecto crece con el tiempo, eso la sesga.

**Paso 7. Errores por sitio.** Los meses de una misma agencia se parecen entre sí. Se agrupan los errores por la unidad que recibió el cambio.

**Paso 8. Intentar tumbarlo.** Fechas falsas, otro grupo de comparación, una variable que no debería moverse.

## Ejemplo resuelto con números

**A mano.** Mora de 30 días, en %:

| | Antes | Después | Cambio |
|---|---|---|---|
| Agencias con la política | 7,1 | 6,9 | −0,2 |
| Agencias sin ella | 6,0 | 6,8 | +0,8 |
| **Diferencia en diferencias** | | | **−1,0** |

Quien compara antes y después ve −0,2 y dice «casi nada». Quien compara hoy ve 6,9 contra 6,8 y dice «no sirve». La mora subió 0,8 en todas partes y la política evitó un punto.

**60 agencias y 24 meses.** Veinte adoptan una nueva gestión de cobranza en el mes 9, veinte en el 16 y veinte nunca. El efecto crece 0,25 puntos por mes hasta 2 puntos. Su promedio verdadero es −1,39.

| Método | Una muestra | Promedio de 400 |
|---|---|---|
| Regresión de dos vías | −1,12 | **−1,10** |
| Cohorte por cohorte | −1,50 | **−1,40** |

La regresión se queda corta 20 % de forma sistemática. ¿Por qué? Entre sus comparaciones está la de las agencias del mes 16 contra las del mes 9, que **ya tenían** la política y seguían mejorando. Esa comparación sola da −0,28. Parece que la política casi no funciona porque el control también está mejorando gracias a ella.

**Estudio de eventos** (puntos, contra el mes previo al cambio):

| Mes | −4 | −3 | −2 | −1 | 0 | +2 | +4 | +7 |
|---|---|---|---|---|---|---|---|---|
| Efecto | −0,07 | −0,20 | −0,08 | 0 | −0,21 | −0,77 | −1,52 | **−2,20** |

Antes del cambio, ruido alrededor de cero. Después, una bajada que se construye mes a mes. Un solo promedio de −1,4 esconde lo más útil: al octavo mes vale 2 puntos.

**Errores estándar.** Por filas, 0,051. Por agencia, 0,092. El real, medido en 400 repeticiones, es 0,070. El de filas promete una precisión que no existe; el de agencias es prudente.

**Cuando el supuesto falla.** Política **sin ningún efecto** en agencias cuya mora ya bajaba 0,06 puntos por mes. El método informa −0,40. Los meses previos lo delatan: 0,24; 0,35; 0,20; 0,14; 0,11. No rondan cero: bajan hacia el cambio.

## En Python

```python
import numpy as np, pandas as pd
rng = np.random.default_rng(31)
# ---------- a mano: dos grupos, dos momentos ----------
a0, a1, b0, b1 = 6.0, 6.8, 7.1, 6.9                               # mora de 30 días: sin política y con política
print(f"antes y después: {b1 - b0:+.1f}; diferencia de hoy: {b1 - a1:+.1f}; diferencias en diferencias: "
      f"({b1} - {b0}) - ({a1} - {a0}) = {(b1 - b0) - (a1 - a0):+.1f} puntos")

# ---------- 60 agencias, 24 meses; la política entra en el mes 9, en el 16 o nunca ----------
A, T = 60, 24; entra = np.repeat([9, 16, 99], 20); t = np.arange(T)
nivel = rng.normal(6.5, .8, A) + np.repeat([.5, .2, 0], 20)         # las que entraron antes partían de más mora
def efecto(k): return np.where(k < 0, 0, -np.minimum(.25*(k + 1), 2.0))   # crece mes a mes hasta -2 puntos
def panel(tend=0.0, actua=True):
    k = t[None, :] - entra[:, None]; ciclo = .9*np.sin(t/4) + .04*t
    r = np.zeros((A, T)); e = rng.normal(0, .35, (A, T))
    for j in range(1, T): r[:, j] = .6*r[:, j-1] + e[:, j]           # el error de una agencia dura varios meses
    return nivel[:, None] + ciclo + tend*(entra[:, None] < 99)*t + efecto(k)*actua + r, k
Y, K = panel(); cierto = efecto(K)[K >= 0].mean()
# ---------- regresión con efectos fijos de agencia y mes (dos vías) ----------
quita = lambda M: M - M.mean(1, keepdims=True) - M.mean(0) + M.mean()     # quita promedios de agencia y de mes
def dos_vias(Y, D):
    d = quita(D*1.0); return (d*Y).sum()/(d**2).sum()
print(f"\nefecto verdadero promedio {cierto:+.2f}; regresión de dos vías {dos_vias(Y, K >= 0):+.2f}")
# ---------- cohorte por cohorte, comparando solo con las que nunca entraron ----------
def att(Y, g, m):                                                  # cohorte g en el mes m, contra su mes previo
    c = entra == 99; q = entra == g; return (Y[q, m] - Y[q, g-1]).mean() - (Y[c, m] - Y[c, g-1]).mean()
def limpio(Y): return np.mean([att(Y, g, m) for g in (9, 16) for m in range(g, T)])
print(f"cohorte por cohorte {limpio(Y):+.2f}")
ev = {k: np.mean([att(Y, g, g + k) for g in (9, 16) if 0 <= g + k < T]) for k in range(-6, 8)}
print("mes desde el cambio:", " ".join(f"{k:+d}:{v:+.2f}" for k, v in ev.items()))
# ---------- de dónde sale el sesgo: usar de control a una agencia que ya cambió ----------
q9, q16 = entra == 9, entra == 16
mala = (Y[q16, 16:].mean() - Y[q16, 9:16].mean()) - (Y[q9, 16:].mean() - Y[q9, 9:16].mean())
print(f"la cohorte 16 comparada con la 9, que ya tenía la política: {mala:+.2f}")

# ---------- error estándar: agencias o filas ----------
sim = np.array([(lambda Y: (dos_vias(Y, K >= 0), limpio(Y)))(panel()[0]) for _ in range(400)])
d = quita((K >= 0)*1.0); u = quita(Y) - d*dos_vias(Y, K >= 0); s2 = (u**2).sum()/(A*T - A - T); V = (d**2).sum()
por_agencia = np.sqrt(((d*u).sum(1)**2).sum())/V
print(f"\nerror estándar de la regresión: por filas {np.sqrt(s2/V):.3f}, por agencia {por_agencia:.3f}, "
      f"real en 400 repeticiones {sim[:, 0].std():.3f}")
print(f"promedio en 400 repeticiones: dos vías {sim[:, 0].mean():+.2f}, por cohorte {sim[:, 1].mean():+.2f}")
# ---------- cuando las tendencias no eran paralelas ----------
Y2, _ = panel(tend=-.06, actua=False)
ev2 = [np.mean([att(Y2, g, g + k) for g in (9, 16)]) for k in range(-6, 0)]
print(f"sin efecto y con tendencia propia: por cohorte da {limpio(Y2):+.2f}; meses previos", np.round(ev2, 2))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Pasar la prueba previa no garantiza nada.** Con pocos meses o mucho ruido, una tendencia distinta pasa sin que la notes. Di cuánta desviación haría falta para anular tu resultado.
- **Anticipación.** Si las agencias supieron de la política dos meses antes y empezaron a moverse, el «antes» ya está contaminado. Usa un mes anterior como base.
- **Contagio.** Un cliente que cambia de agencia lleva el efecto al grupo de comparación.
- **Pocas unidades.** Con tres agencias tratadas, los errores agrupados engañan. Usa permutaciones o control sintético (tema 4.11).
- **Escala.** Tendencias paralelas en puntos no son paralelas en logaritmos. Elige la escala por el negocio y prueba la otra.

## Comparación con alternativas

| Situación | Método |
|---|---|
| Puedo sortear | prueba A/B (4.3) |
| **Cambio por zonas o fechas** | diferencias en diferencias |
| Una sola unidad tratada | control sintético (4.11) |
| El cambio depende de un corte | regresión discontinua (4.7) |
| Una serie sin grupo de comparación | serie interrumpida, con cautela |

## En minería y cemento

Un programa de mantenimiento implantado en cinco plantas en meses distintos es el caso de libro. La tentación es comparar cada planta antes y después. Pero ese año también cambió el combustible en todas. Las plantas que aún no entran muestran cuánto fue el combustible. Y si el programa mejora con la práctica, mira cohorte por cohorte.

## En banca

- **Cambio de política sin prueba.** Se subió el corte de puntaje en una región y nadie sorteó. Con otras regiones de comparación y meses previos se puede estimar el efecto, aunque con más supuestos.
- **Normas nuevas.** Entran para todos el mismo día. Sin grupo de comparación no hay diferencias en diferencias: busca un producto o segmento al que no se aplique.
- **Mora con retraso.** Un cambio de admisión se nota a los seis meses. Un «después» de dos meses mide otra cosa.
- **Empleo.** El anuncio de modelador de riesgo de crédito del BCP pide evaluar el efecto de una intervención. Esta es una de las herramientas que hay detrás de esa frase.

## Errores comunes

1. **Dar por probadas las tendencias paralelas** porque la prueba previa no rechaza.
2. **Usar la regresión de dos vías** con adopción escalonada sin mirar por cohorte.
3. **Errores estándar por fila.**
4. **Controlar por algo que la política cambió,** como el número de llamadas.
5. **Elegir el grupo de comparación** que da el resultado bonito.
6. **Informar solo el promedio** cuando el efecto crece o se apaga.

## Práctica guiada

Mide el efecto de un programa de mantenimiento implantado en plantas en meses distintos.

1. Corre el código. Haz que el efecto sea constante, −1 desde el primer mes. ¿Desaparece el sesgo de la regresión?
2. Quita a las agencias que nunca entraron. ¿Con quién puedes comparar ahora y hasta qué mes?
3. Agrega anticipación: medio efecto dos meses antes. ¿Qué ves en el estudio de eventos?
4. Haz la prueba de fecha falsa: supón que la política entró seis meses antes y usa solo datos previos.
5. Reescribe el ejemplo con cinco plantas y horas de parada, y explica en un párrafo tu grupo de comparación.

Quedó bien si puedes decir qué tendría que ser cierto para que tu resultado fuera falso.

## Preguntas de entrevista técnica

**1. ¿Qué supone diferencias en diferencias?** Que sin el cambio los dos grupos habrían variado lo mismo. No pide que tengan el mismo nivel.

**2. ¿Por qué falla la regresión de dos vías con adopción escalonada?** Porque usa como control a unidades ya tratadas. Si el efecto cambia con el tiempo, esas comparaciones lo restan.

**3. ¿Cómo muestras que el supuesto es creíble?** Gráfico de meses previos, estudio de eventos, razón por la que unos entraron y otros no, y pruebas con fechas o resultados falsos.

**4. ¿Por qué agrupar los errores por agencia?** Porque la política se asigna por agencia y sus meses están correlacionados. Contar filas inventa información.

## Dónde profundizar en tu cuaderno

- *211 - Causal Inference: The Mixtape (2021) Scott Cunningham*: por su título, para este método y sus parientes.
- *208 - Causal Inference (2023) Paul R. Rosenbaum* y *69 - A primer course in Causal Inference*: por sus títulos, para la base de estudios observacionales.
- Tus temas 4.1 (resultados potenciales) y 3.14 (datos de panel) ayudan antes de este.

## Comprueba que lo entendiste

1. Con la política: de 5,0 a 5,6. Sin ella: de 4,2 a 5,3. ¿Cuál es el efecto?
2. Los meses previos dan 0,02; −0,05; 0,04. ¿Qué puedes afirmar y qué no?
3. Un cambio de tasa máxima entra en todo el país el mismo día. ¿Qué grupo de comparación propondrías?
