# Centro integrado: tiempos, OEE y control por intervalos

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Un centro integrado sirve si decide a mitad del turno, cuando todavía se puede recuperar. Para eso necesita dos cosas: saber en qué se va el tiempo y saber si una desviación es real o es ruido.

## Intuición

Manejas de Lima a Trujillo y prometiste llegar a las seis. Si miras el reloj recién en Trujillo, solo puedes explicar por qué llegaste tarde. Si lo miras en cada peaje, puedes saltarte una parada.

Pero si aceleras y frenas cada vez que un tramo sale lento, gastas más y no llegas antes. Hay que mirar seguido y **reaccionar poco**.

## Definición formal

Las horas de calendario se reparten en capas:

- **Disponibles** = calendario − mantenimiento programado − fallas.
- **Operativas** = disponibles − esperas (sin operador, sin camión, voladura).
- **Efectivas** = operativas − demoras cortas.

Con eso:

- **Disponibilidad** = disponibles / calendario. Responde mantenimiento.
- **Uso** = operativas / disponibles. Responde operación.
- **Eficiencia** = efectivas / operativas.
- **OEE** = efectivas × velocidad relativa × calidad / calendario.

**Toneladas** = horas de calendario × t/h nominal × OEE

**Cuello de botella:** el equipo con menor capacidad real, no el de peor OEE.

**Control por intervalos:** revisar cada dos o cuatro horas, pronosticar el cierre y decidir con una regla escrita.

## Desarrollo paso a paso

**Paso 1. Acordar los estados.** Una lista corta y un dueño por estado. Si «espera» y «demora» significan cosas distintas en mina y en planta, los números no se pueden sumar.

**Paso 2. Registrar solo.** El estado sale de señales (corriente, velocidad, posición del camión), no de la memoria al final del turno.

**Paso 3. Calcular tiempos y OEE** por equipo, en las mismas toneladas.

**Paso 4. Hallar el cuello de botella** y armar su cascada: de lo nominal a lo real, pérdida por pérdida.

**Paso 5. Fijar el ritmo del control.** Cada dos horas: cuánto va, cómo cerraría, quién actúa.

**Paso 6. Pronosticar con turnos parecidos.** Busca los turnos históricos que a esta hora iban igual y mira cómo cerraron. Da un intervalo y una probabilidad de cumplir.

**Paso 7. Actuar con una regla.** Por ejemplo: si la probabilidad de cumplir baja de 20 %, el jefe de turno reasigna equipos.

**Paso 8. Guardar la decisión** y su resultado. Sin ese registro, el centro no aprende.

## Ejemplo resuelto con números

**A mano.** Un cargador en un turno de 12 h: 1 h de mantenimiento, 1 h de falla, 2 h esperando camión, 1 h de demoras cortas y 7 h efectivas a 900 t/h. Su nominal es 1 000.

- Disponibilidad: 10 / 12 = 83,3 %.
- Uso: 8 / 10 = 80 %.
- Eficiencia: 7 / 8 = 87,5 %.
- Velocidad: 900 / 1 000 = 90 %.
- OEE: 0,833 · 0,80 · 0,875 · 0,90 = **52,5 %**.
- Toneladas: 12 · 1 000 · 52,5 % = 6 300, igual que 7 · 900.

**Un mes de cuatro equipos en serie:**

| Equipo | Disponibilidad | Uso | Eficiencia | OEE | t/h promedio |
|---|---|---|---|---|---|
| Pala | 84,2 % | 75,8 % | 85,8 % | 53,1 % | 3 029 |
| Chancadora | 89,9 % | 68,8 % | 91,0 % | 54,6 % | 2 728 |
| **Molino SAG** | 90,9 % | 98,8 % | 98,4 % | **84,4 %** | **2 531** |
| Filtro | 83,2 % | 72,5 % | 87,9 % | 51,5 % | 2 676 |

El molino tiene el mejor OEE y es el cuello de botella. Cinco puntos más de OEE en la pala, la chancadora o el filtro suman **cero** toneladas al mes. En el molino suman 105 000, y ahí se detienen porque el límite pasa a ser el filtro.

**La cascada del molino,** en miles de toneladas: 2 160 nominales − 99 de mantenimiento − 98 de fallas − 24 de esperas − 32 de demoras − 86 por ir más lento = **1 822**. La velocidad, que nadie registra como parada, pesa casi tanto como las fallas.

**Tres formas de llevar el turno,** con 20 000 turnos simulados de 12 h y un plan de 42 000 t:

| Política | t por turno | Cumple el plan | Cambios por turno | Cambios sin causa |
|---|---|---|---|---|
| Revisar al final | 39 295 | 49 % | 0 | |
| Actuar en cada hora mala | 39 896 | 18 % | 1,79 | 78 % |
| **Pronóstico cada 2 h** | **41 672** | 50 % | 0,44 | 4 % |

- Reaccionar a cada hora mala casi no gana: 78 % de los cambios no tenía causa y mover equipos cuesta.
- El pronóstico gana 2 377 t por turno con la cuarta parte de los cambios.
- El cumplimiento apenas sube, de 49 % a 50 %. Un turno con un problema serio igual no llega al plan, aunque recupere miles de toneladas. **Mide toneladas recuperadas y no solo «cumplió».**

**Un turno en la hora cuatro.** Va 3 408, 3 065, 2 432 y 1 807: acumula 10 712 de 14 000.

- Regla de tres: 10 712 · 3 = 32 135. Se equivoca, porque promedia dos horas buenas con dos malas.
- Turnos parecidos: 29 941, entre 28 545 y 31 319. Cumplir el plan: 0 %.
- Nadie actuó y cerró en 29 259.
- Si se corrige en la hora cuatro, el ritmo pasa de 66 % a 93 % de lo normal: 27 % · 3 620 · 8 h = **7 819 t** recuperadas.

## En Python

```python
import numpy as np
from scipy.spatial import cKDTree
rng = np.random.default_rng(12)
# ---------- 1. un mes de estados de cuatro equipos en serie (t/h, en toneladas de mineral) ----------
EQ = {"pala": (5700, .09, .06, .20, .10, .97), "chancadora": (5000, .06, .05, .27, .06, .97),
      "molino SAG": (3000, .035, .045, .015, .02, .955), "filtro": (5200, .07, .08, .25, .07, .97)}
H = 720; print("equipo       disponib.   uso   efic.  velocidad    OEE    t/h promedio")
for e, (nom, prog, falla, espera, demora, vel) in EQ.items():
    c = rng.choice(5, 2*H, p=[prog, falla, espera, demora, 1 - prog - falla - espera - demora])  # media hora
    h = np.bincount(c, minlength=5)/2; disp = H - h[0] - h[1]; oper = disp - h[2]; efec = oper - h[3]
    oee = efec*vel/H; EQ[e] = (nom, h, vel, oee, nom*oee)
    print(f"{e:12s}{disp/H:8.1%}{oper/disp:8.1%}{efec/oper:8.1%}{vel:9.1%}{oee:9.1%}{nom*oee:12.0f}")
cuello = min(EQ, key=lambda e: EQ[e][4]); nom, h, vel, oee, real = EQ[cuello]
print(f"\ncuello de botella: {cuello}. Cascada del mes, en miles de toneladas")
print(f"  a velocidad nominal las 720 h {nom*H/1e3:8.0f}")
for n, x in zip(["mantenimiento programado", "fallas", "esperas", "demoras cortas"], h):
    print(f"  {n:28s}{-x*nom/1e3:9.0f}")
print(f"  velocidad por debajo         {-h[4]*nom*(1 - vel)/1e3:9.0f}")
print(f"  real                         {real*H/1e3:9.0f}")
tope = lambda E: min(v[4] for v in E.values())
for e in EQ:
    E = dict(EQ); n, hh, v, o, r = E[e]; E[e] = (n, hh, v, o, n*(o + .05))
    print(f"  5 puntos más de OEE en {e:11s}{(tope(E) - tope(EQ))*H/1e3:5.0f} mil t más al mes")
# ---------- 2. control por intervalos: turnos de 12 h, plan de 42 000 t a la chancadora ----------
PLAN, T, BIEN = 42_000, 12, 3620                                              # t/h de una hora normal
def turnos(n, politica, r, hist=None):
    t0 = np.where(r.random(n) < .45, r.integers(0, 10, n), 99)                # hora en que empieza un problema
    ruido = r.normal(0, 330, (n, T)); q = np.zeros((n, T)); cura = np.zeros(n, bool); mueve = np.full(n, -9)
    act, falsas = np.zeros(n), np.zeros(n)
    for k in range(T):
        malo = k >= t0                                          # con problema rinde 66 %; atendido, 93 %
        ritmo = np.where(malo, np.where(cura, .93, .66), 1.)*np.where(k - mueve <= 2, .88, 1.)
        q[:, k] = BIEN*ritmo + ruido[:, k]
        if k == T - 1 or politica == "fin de turno" or (politica[0] == "p" and k % 2 == 0): continue
        if politica == "cada hora mala": avisa = q[:, k] < PLAN/T
        else: avisa = parecidos(q, k, hist)[0] < .20                          # menos de 20 % de cumplir el plan
        hace = avisa & ~(cura & malo) & (k - mueve >= 4); act += hace; falsas += hace & ~malo
        mueve = np.where(hace & ~malo, k + 1, mueve); cura |= hace & malo     # mover sin causa cuesta 12 %
    return q, act, falsas, t0
def parecidos(q, k, hist):                                      # los 200 turnos históricos más parecidos
    f = lambda z: np.c_[z[:, :k + 1].sum(1)/(k + 1), z[:, k - 1:k + 1].mean(1)]
    cierre = hist.sum(1)[cKDTree(f(hist)).query(f(q), 200)[1]]
    return (cierre >= PLAN).mean(1), cierre
hist = turnos(6000, "fin de turno", rng)[0]
print("\npolítica              t por turno   cumple el plan   cambios por turno   sin causa")
for p in ["fin de turno", "cada hora mala", "pronóstico cada 2 h"]:
    q, a, f, _ = turnos(20_000, p, np.random.default_rng(5), hist); tt = q.sum(1)
    print(f"{p:20s}{tt.mean():10,.0f}{(tt >= PLAN).mean():14.0%}{a.mean():18.2f}"
          f"{f.sum()/max(a.sum(), 1):16.0%}")
# ---------- 3. un turno leído en la hora cuatro ----------
q, _, _, t0 = turnos(300, "fin de turno", np.random.default_rng(8)); i = np.flatnonzero(t0 == 2)[1:2]
p, c = parecidos(q[i], 3, hist); S = q[i, :4].sum(); a, m, b = np.quantile(c[0], [.1, .5, .9])
print("\nturno: " + " ".join(f"{x:,.0f}" for x in q[i[0], :4]) + f", acumulado {S:,.0f} de {PLAN/3:,.0f}")
print(f"regla de tres {3*S:,.0f}; turnos parecidos {m:,.0f}, entre {a:,.0f} y {b:,.0f}")
print(f"cumplir el plan: {p[0]:.0%}")
print(f"cerró en {q[i].sum():,.0f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Los estados se registran bien.** Prueba: suma las horas de todos los estados. Si no dan 24 por día, falta un estado o hay solapes.
- **El cuello de botella no se mueve.** Se mueve con el mineral. Recalcula por semana y por tipo de mineral.
- **Hay pila intermedia.** Con una pila grande, una hora perdida en la pala no llega al molino. Con una chica, sí. Simúlalo (tema 12.10).
- **Actuar arregla algo.** Aquí la acción devuelve el ritmo a 93 %. Mídelo con tus turnos antes de prometerlo.
- **La historia ya incluye intervenciones.** Si antes se corregía a mano, los turnos parecidos traen esa corrección y el pronóstico sale optimista.

## Comparación con alternativas

| Método | Responde | Límite |
|---|---|---|
| Informe del día siguiente | qué pasó | ya no se recupera |
| OEE por equipo | dónde se pierde tiempo | no dice si importa |
| Carta de control (12.3) | si es ruido | no pronostica el cierre |
| **Pronóstico por intervalos** | si se cumple y si conviene actuar | necesita historia y una regla |
| Simulación de eventos (12.10) | qué pasaría con otro plan | tarda en construirse |

## En minería y cemento

- **Mina.** El centro junta despacho, planta y mantenimiento. [Chinalco Perú dice que dirige desde Lima toda la cadena de Toromocho](https://www.desdeadentro.pe/2026/05/mineria-digital-el-salto-hacia-la-operacion-integrada-y-autonoma/), y [Quellaveco opera con un centro integrado](https://digital.energiminas.com/edicion/128).
- **Cemento.** El horno suele ser el cuello de botella. La chancadora de caliza trabaja un turno y su OEE parece malo por diseño: subirlo no produce más clínker.
- **Subterránea.** Sin red en todas las labores, los estados llegan tarde. El pronóstico debe decir qué datos faltan.
- **Qué piden los anuncios.** Análisis en tiempo real de despacho, PI y SAP, detectar desviaciones, seguir la adherencia al plan y operar plantas a distancia.

Marcos útiles: la clasificación de tiempos de Global Mining Guidelines Group para equipos móviles y la ISO 22400-2 para indicadores de planta. Usa los nombres de tu empresa, pero escribe la equivalencia.

## En banca

Es un centro de cobranza. Mirar la meta del mes el día 30 no sirve. Cada semana se pronostica el cierre con meses parecidos y se mueve gente a la cartera que limita el resultado, no a la que tiene el peor indicador.

## Errores comunes

1. **Perseguir el peor OEE** aunque no sea el cuello de botella.
2. **Reaccionar a cada hora mala.** Se cambian equipos por ruido.
3. **Proyectar con regla de tres** cuando el turno ya cambió.
4. **Medir solo si cumplió el plan,** y no lo recuperado.
5. **Olvidar la velocidad.** No aparece como parada y se lleva toneladas.
6. **Montar pantallas sin reglas.** Todos ven el problema y nadie sabe a quién le toca.

## Práctica guiada

Arma la cascada de cuatro equipos y decide a mitad del turno.

1. Corre el código. Cambia la nominal del filtro a 4 800. ¿Quién limita ahora?
2. Agrega una pila de 20 000 t entre la chancadora y el molino. ¿Cuántas horas de falla de pala aguanta?
3. Cambia el umbral de 20 % a 50 %. ¿Qué pasa con los cambios sin causa?
4. Baja el efecto de actuar de 93 % a 75 %. ¿Desde qué hora ya no conviene?
5. Escribe la regla del turno en cuatro líneas: qué se mira, cada cuánto, quién decide y qué se registra.

Quedó bien si puedes decir cuántas toneladas vale el centro y con qué supuesto.

## Preguntas de entrevista técnica

**1. ¿En qué se diferencian disponibilidad y uso?** La disponibilidad descuenta mantenimiento y fallas. El uso descuenta las esperas de un equipo que sí podía trabajar. Tienen dueños distintos.

**2. ¿Subirías el OEE de todos los equipos?** No. Primero el del cuello de botella. En los demás solo si la pila intermedia se vacía o si el límite está por pasar a ellos.

**3. ¿Cómo sabes si una hora mala exige actuar?** Comparo con turnos que iban igual a esa hora. Si casi ninguno cumplió, actúo. Una sola hora baja suele ser ruido.

**4. ¿Cómo demuestras que el centro sirve?** Toneladas recuperadas por decisión, contra turnos parecidos sin decisión, y mejor aún con turnos elegidos al azar (tema 4.15).

## Dónde profundizar en tu cuaderno

- Las fuentes de este cuaderno no tratan modelos de tiempo ni centros integrados, según sus títulos.
- Tus temas 12.3 (cartas de control), 12.7 (despacho), 12.10 (simulación) y 11.11 (medidas en DAX) son la base.
- Conviene agregar la guía de clasificación de tiempos de Global Mining Guidelines Group y a Hopp y Spearman, *Factory Physics*.

## Comprueba que lo entendiste

1. Un molino estuvo 24 h: 2 de mantenimiento, 1 de falla, 1 de espera, 20 efectivas al 95 % de velocidad. ¿Cuál es su OEE?
2. La faja tiene OEE de 45 % y el molino de 88 %. ¿Dónde pones el dinero y qué dato te falta?
3. Van seis horas y los turnos parecidos cerraron entre 40 500 y 43 800 con plan de 42 000. ¿Actúas?
