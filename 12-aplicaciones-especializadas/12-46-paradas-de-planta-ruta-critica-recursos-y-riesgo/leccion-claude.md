# Paradas de planta: ruta crítica, recursos y riesgo

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

La duración de la ruta crítica no es lo que va a durar la parada: es casi lo **mínimo** que puede durar. El plazo que se promete sale de sumar la incertidumbre, la gente disponible y lo que se encuentra al abrir el equipo.

## Intuición

Invitas a cenar a cuatro amigos que vienen de barrios distintos. Cada uno dice «llego en media hora, más o menos». ¿Cuándo empieza la cena? No en media hora: cuando llegue **el último**. Con cuatro personas, casi siempre alguien se atrasa.

Y si además hay una sola cocina, da igual que todos lleguen a tiempo.

## Definición formal

- **Red de trabajos:** qué va después de qué.
- **Ruta crítica:** la cadena más larga de trabajos dependientes. Su suma es la duración mínima.
- **Holgura:** cuánto puede atrasarse un trabajo sin mover el final.
- **Sesgo de las rutas que se juntan:** el final es el **máximo** de varias rutas inciertas. El promedio de un máximo es mayor que el máximo de los promedios.
- **Cadena con recursos:** lo que manda cuando los trabajos esperan cuadrilla o grúa y no solo a otro trabajo.
- **P80:** plazo que se cumple 80 % de las veces.
- **Hallazgo:** trabajo que aparece al abrir y no estaba en la lista.

## Desarrollo paso a paso

**Paso 1. Congelar el alcance** semanas antes. Cada trabajo que entra tarde trae repuestos que no llegaron.

**Paso 2. Armar la red:** trabajos, duración, dependencias, cuadrilla y grúa.

**Paso 3. Calcular ruta crítica y holgura.** Marcar también las rutas casi críticas.

**Paso 4. Poner rangos.** Duración con cola a la derecha, tomada de paradas anteriores. Agregar los hallazgos con su probabilidad.

**Paso 5. Programar con la gente que hay.** Aquí suele cambiar todo.

**Paso 6. Simular el término** y prometer un percentil, no la suma.

**Paso 7. Decidir el alcance.** Qué sale de esta parada y cuánto plazo compra. O cuánto vale una cuadrilla más.

**Paso 8. Seguir por turno.** Volver a pronosticar el cierre con lo avanzado, y mover gente a la cadena que manda.

**Paso 9. Guardar lo real:** duración y hallazgos. Es el dato de la próxima parada.

## Ejemplo resuelto con números

**La ruta crítica a mano.** Parada anual de un horno, 25 trabajos:

enfriar 36 + abrir y andamio 12 + inspeccionar 8 + demoler ladrillo 30 + instalar ladrillo 72 + cerrar 10 + precalentar 48 + arrancar 16 = **232 h**, 9,7 días.

La rama de ciclones: enfriar 36 + limpiar 30 + refractario 44 + termocuplas 24 + cerrar 10 + 48 + 16 = 208 h. Holgura: 232 − 208 = **24 h**. Un solo turno malo y pasa a mandar.

**Con 3 000 paradas simuladas:**

| | Plan | Mitad de las veces | 80 % de las veces | Cumple 232 h |
|---|---|---|---|---|
| Sin límite de gente | 232 h | 251 h | 273 h | 16 % |
| **Con las cuadrillas que hay** | **300 h** | 324 h | **346 h** | **0 %** |
| Con una cuadrilla más de refractario | 254 h | 282 h | 304 h | 1 % |

- Aun con gente de sobra, la ruta crítica se cumple 16 % de las veces.
- Hay una sola cuadrilla de refractario y la piden tres trabajos: ladrillo del horno, ciclones y quemador. El refractario de ciclones tenía 24 h de holgura en el papel y termina siendo parte de la cadena que manda.
- Prometer 232 h es anunciar un atraso de casi cinco días.

**Qué dos trabajos sacar.** Se probaron los 28 pares posibles entre ocho trabajos que pueden esperar:

| Se sacan | Trabajo que se quita | Plazo de 80 % que se gana |
|---|---|---|
| **Tubos de inmersión y refractario de ciclones** | 80 h | **56 h** |
| Refractario de ciclones y rodete del ventilador | 82 h | 52 h |
| Refractario de ciclones y mangas del filtro | 88 h | 46 h |
| Sello de salida y mangas del filtro | 64 h | **−1 h** |

Sacar 64 horas de trabajo puede no ganar nada. Lo que cuenta no es cuánto trabajo se quita, sino si libera a la cuadrilla que limita.

**En dinero.** Un horno de 150 t/h con 35 US$ de margen por tonelada pierde 5 250 US$ por hora. Los 56 h valen 294 000. La cuadrilla adicional gana 42 h de plazo: 220 500. Si cuesta menos que eso, conviene, y no obliga a dejar trabajos para el otro año.

## En Python

```python
import numpy as np
from itertools import combinations
rng = np.random.default_rng(46)
# ---------- parada anual de un horno: horas | va después de | cuadrillas ----------
# m mecánica, r refractario, e eléctrica, g grúa
TXT = """enfriar el horno 36||;abrir y armar andamio 12|0|m;inspeccionar ladrillo 8|1|;demoler ladrillo 30|2|r
instalar ladrillo 72|3|r;reparar casco 40|2|mg;sello de entrada 24|1|m;sello de salida 20|1|m
alinear rodillos 16|5|m;placas del enfriador 48|0|m;martillos del enfriador 20|9|m;limpiar ciclones 30|0|m
tubos de inmersión 36|11|mg;refractario de ciclones 44|11|r;cambiar quemador 18|1|m
refractario del quemador 16|14|r;mangas del filtro 44|0|m;rodete del ventilador 30|0|mg
balancear ventilador 8|17|m;motor principal 28|0|e;termocuplas y analizador 24|12,13|e
pruebas en vacío 10|6,7,8,10,18,19|e;cerrar y retirar andamio 10|4,15,16,20|m;precalentar 48|21,22|
arrancar y estabilizar 16|23|"""
F = [t.split("|") for t in TXT.replace("\n", ";").split(";")]; N = len(F)
NOM = [a.rsplit(" ", 1)[0] for a, _, _ in F]; H = np.array([float(a.rsplit(" ", 1)[1]) for a, _, _ in F])
PRE = [[int(x) for x in b.split(",") if x] for _, b, _ in F]; CUA = [c for _, _, c in F]
HAY = dict(m=3, r=1, e=1, g=1); DOS = {**HAY, "r": 2}            # cuadrillas disponibles
def red(d):                                                      # fin y holgura, sin límite de gente
    fin = np.zeros(N)
    for i in range(N): fin[i] = d[i] + max([fin[j] for j in PRE[i]], default=0)
    tarde = np.full(N, fin[-1])
    for i in range(N - 1, -1, -1):
        for j in PRE[i]: tarde[j] = min(tarde[j], tarde[i] - d[i])
    return fin, tarde - fin
fin, hol = red(H); CPM = fin[-1]
print(f"ruta crítica {CPM:.0f} h ({CPM/24:.1f} días):", " → ".join(NOM[i] for i in range(N) if hol[i] < 1e-9))
print("casi críticas:", "; ".join(f"{NOM[i]} ({hol[i]:.0f} h)" for i in np.argsort(hol) if 0 < hol[i] <= 30))
PRIO = np.argsort(fin - H + hol)                                  # primero lo que menos puede esperar
def con_gente(d, fuera=(), hay=HAY):                             # programa con cuadrillas limitadas
    d = d.copy(); d[list(fuera)] = 0; f = np.full(N, np.inf); libre = dict(hay)
    t, corre, falta = 0., [], list(PRIO)
    while falta or corre:
        for i in list(falta):
            if all(f[j] <= t for j in PRE[i]) and (d[i] == 0 or all(libre[c] > 0 for c in CUA[i])):
                f[i] = t + d[i]; corre.append(i); falta.remove(i)
                for c in CUA[i] if d[i] else "": libre[c] -= 1
        t = min(f[i] for i in corre)
        for i in [i for i in corre if f[i] <= t]:
            corre.remove(i)
            for c in CUA[i] if d[i] else "": libre[c] += 1
    return f[-1]
n = 3000; S = H*np.exp(rng.normal(.04, .18, (n, N)))              # duraciones con cola a la derecha
S[:, 5] += (rng.random(n) < .30)*36; S[:, 4] *= 1 + .35*(rng.random(n) < .30)  # hallazgos al abrir
libre_ = np.array([red(d)[0][-1] for d in S]); gente = np.array([con_gente(d) for d in S])
mas = np.array([con_gente(d, hay=DOS) for d in S[:1000]])
print("\n                                plan   mitad de las veces   80 % de las veces   cumple 232 h")
for k, x, p in (("sin límite de gente", libre_, CPM), ("con cuadrillas limitadas", gente, con_gente(H)),
                ("con una más de refractario", mas, con_gente(H, hay=DOS))):
    print(f"{k:28s}{p:8.0f} h{np.median(x):14.0f} h{np.quantile(x, .8):18.0f} h{(x <= CPM).mean():14.0%}")
# ---------- ¿qué dos trabajos sacar de esta parada? ----------
base = np.quantile(gente[:300], .8); R = []
for a, b in combinations([6, 7, 8, 12, 13, 14, 16, 17], 2):   # los que pueden esperar; algunos arrastran a otro
    fu = {a, b} | ({15} if 14 in (a, b) else set()) | ({18} if 17 in (a, b) else set())
    q = np.quantile([con_gente(d, fu) for d in S[:300]], .8)
    R.append((base - q, H[list(fu)].sum(), f"{NOM[a]} y {NOM[b]}"))
R.sort(reverse=True); print(f"\nhoras que gana el plazo de 80 % (hoy {base:.0f}) al sacar dos trabajos")
for g, h, k in (R[0], R[1], max(R, key=lambda z: z[1]), R[-1]):
    print(f"  {k:50s}{g:5.0f} h ganadas con {h:.0f} h de trabajo")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Atrasos independientes.** Una grúa averiada o una lluvia atrasan todo a la vez. Agrega un factor común y el P80 crece.
- **Dependencias completas.** Si la lista no dice que el andamio estorba a la grúa, el modelo cree que se puede. Revísala con los supervisores en el sitio.
- **Regla de prioridad.** Aquí se atiende primero lo que menos puede esperar. No es la mejor programación posible; un optimizador puede ganar unas horas (tema 1.15).
- **Quitar trabajo puede no ayudar, o empeorar.** Con recursos limitados, cambiar el orden mueve todo. Por eso aparece un −1.
- **Lo que se saca no desaparece.** Los tubos de inmersión que esperan un año pueden fallar antes (tema 12.44).

## Comparación con alternativas

| Método | Responde | Límite |
|---|---|---|
| Suma de duraciones con un margen de 10 % | algo rápido | no sabe dónde está el riesgo |
| Ruta crítica | qué manda si sobra gente | ignora cuadrillas e incertidumbre |
| PERT de tres puntos | media de la ruta | olvida las otras rutas |
| Cadena crítica | recursos y reserva al final | exige disciplina en el sitio |
| **Simulación con recursos** | plazo con probabilidad y qué sacar | pide datos de paradas anteriores |

## En minería y cemento

- **Cemento.** La parada mayor del horno define el año. El refractario casi siempre está en la cadena que manda.
- **Concentradora.** Cambio de revestimientos de molino: el recurso escaso es la máquina que los coloca y su operador.
- **Qué entra.** La lista se arma con vida útil restante, inspecciones y causa raíz (temas 12.44 y 12.45), no con lo que quedó pendiente del año pasado.
- **Qué piden los anuncios.** Planificar paradas de planta y mantenimientos mayores, llevar su presupuesto y coordinar repuestos en SAP.

## En banca

Es la migración de un sistema en un fin de semana largo. La ruta crítica en el papel cabe el domingo. Con un solo especialista de base de datos, no. Se decide antes qué queda para después y en qué hora se da marcha atrás.

## Errores comunes

1. **Prometer la ruta crítica.**
2. **Planificar sin contar cuadrillas y grúa.**
3. **Agregar trabajos a última hora** «ya que estamos parados».
4. **Sacar el trabajo más largo** en lugar del que libera al recurso escaso.
5. **Repartir la reserva** entre todos los trabajos. Se gasta. Va junta y al final.
6. **No registrar los hallazgos.** El año siguiente sorprenden otra vez.

## Práctica guiada

Planifica una parada de 25 trabajos y decide el plazo y el alcance.

1. Corre el código. Sube a dos la grúa en lugar del refractario. ¿Cambia el P80?
2. Quita los hallazgos. ¿Cuántas horas del P80 eran sorpresa?
3. Agrega una lluvia que atrasa 20 % todos los trabajos a la vez, una de cada cuatro paradas.
4. Simula el turno 10: fija lo ya terminado y vuelve a pronosticar.
5. Escribe la propuesta al gerente: plazo que prometes, con qué probabilidad, qué sale y qué cuesta.

Quedó bien si puedes defender por qué dos trabajos salen y cuáles vigilarás de cerca.

## Preguntas de entrevista técnica

**1. ¿Por qué casi nunca se cumple la ruta crítica?** Porque el final es el máximo de varias rutas inciertas, las duraciones se alargan más de lo que se acortan y los recursos no alcanzan.

**2. ¿Qué es la holgura y cuándo engaña?** Es cuánto puede atrasarse un trabajo sin mover el final. Engaña cuando varios trabajos con holgura necesitan la misma cuadrilla.

**3. ¿Qué plazo prometes?** Un P80, con sus supuestos a la vista, y muestro cuánto cuesta pasar a P90.

**4. A media parada vas 12 horas atrasado. ¿Qué haces?** Vuelvo a simular con lo avanzado, ubico la cadena que manda ahora y muevo gente ahí. Acelerar otra cosa no sirve.

## Dónde profundizar en tu cuaderno

- Las fuentes de este cuaderno no tratan programación de paradas, según sus títulos.
- Tus temas 2.8 (Monte Carlo), 1.15 (programación entera), 12.9 (confiabilidad) y 12.44 (vida útil) son la base.
- Conviene agregar a Lenahan, *Turnaround, Shutdown and Outage Management*, y a Pinedo, *Scheduling*.

## Comprueba que lo entendiste

1. Tres rutas de 100, 98 y 97 horas, cada una con ±10. ¿El final esperado es 100? ¿Por qué?
2. Un trabajo de 40 h tiene 30 h de holgura y usa la única grúa. ¿Qué revisas antes de dejarlo para el final?
3. La hora perdida cuesta 6 000 US$. ¿Cuánto pagarías por algo que baja el P80 en 15 horas?
