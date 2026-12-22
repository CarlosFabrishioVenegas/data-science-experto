# Optimización de despacho y flota

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

Despachar es decidir, cada vez que un camión queda libre, a qué pala conviene mandarlo. El plan dice qué se necesita en el turno; la regla lo persigue sin formar colas; y ninguno sirve si no se corrige cuando algo se rompe.

## Intuición

En un supermercado con tres cajas, todos van a la cola más corta. Cada uno hace lo mejor para sí y el conjunto funciona bastante bien. Ahora imagina que la tienda necesita que la mitad de los clientes pase por la caja 1, porque es la única que registra cierto producto. La cola más corta ya no alcanza: hace falta alguien que oriente.

En un tajo, la caja 1 es la pala con mineral de buena ley, que además queda lejos. Si cada camión va a la pala con menos espera, el mineral cercano y pobre se lleva los camiones y la planta recibe una mezcla que no quería.

Y un día la caja 1 se malogra. Un orientador terco, que sigue mandando gente ahí porque «así dice el plan», hace más daño que no tener orientador.

## Definición formal

**Ciclo** = carga + ida cargado + descarga + vuelta vacío. Sin contar esperas.

**Factor de acoplamiento (match factor)** MF = camiones · tiempo de carga/tiempo de ciclo. Con MF = 1 la pala y los camiones están justos. Menor que 1, la pala espera; mayor, esperan los camiones.

**Dos etapas:**

1. **Plan de flujos** (programación lineal): viajes por turno desde cada pala, con límites de camiones, palas, chancadora, ley y desmonte.
2. **Regla en tiempo real:** a qué pala va este camión ahora.

**Regla guiada por el plan:** elegir la pala que minimiza

adelanto respecto del plan (minutos) + espera prevista (minutos).

El adelanto es negativo cuando la pala va atrasada. Conviene ponerle un **tope** a ese atraso.

## Desarrollo paso a paso

**Paso 1. Medir tiempos reales** por tramo y por pala, con su variación. Los promedios del manual no sirven.

**Paso 2. Calcular el factor de acoplamiento** por pala y para la flota. Es la foto rápida.

**Paso 3. Formular el plan.** Función objetivo: toneladas valoradas. Restricciones: horas de camión, horas de pala, tolva, ley mínima y máxima, desmonte.

**Paso 4. Leer los precios sombra.** Dicen qué recurso frena: camiones, pala o chancadora.

**Paso 5. Elegir la regla** y probarla en simulación con variación, fallas y cambios de turno. Muchas réplicas, no una.

**Paso 6. Recalcular el plan** cuando cambia algo grande: una pala que para, un botadero que cierra, la chancadora llena.

**Paso 7. Dimensionar la flota** con el costo por tonelada y no con la utilización.

**Paso 8. Medir en la mina:** toneladas, ley entregada, cola en palas y en tolva, y cuántas veces el operador ignoró la asignación.

## Ejemplo resuelto con números

**A mano.** Pala 1: carga 3,8 min, ida 13, descarga 1,5, vuelta 9. Ciclo = 27,3 min.

- Con 4 camiones: MF = 4·3,8/27,3 = 0,56. La pala pasa casi la mitad del tiempo esperando.
- Con 7: 0,97, casi justo. Con 9: 1,25, siempre hay cola.

**El plan** para 15 camiones, con ley entre 0,60 % y 0,68 %: 139 viajes desde cada pala, es decir 5,3, 3,7 y 4,5 camiones en promedio.

**Cuatro reglas en simulación** (60 turnos de 12 horas):

| Regla | Total | Ley a planta | Total si una pala para 2 h |
|---|---|---|---|
| Asignación fija 6-4-5 | 91,8 mil t | 0,60 % | 86,8 |
| Menor espera | 91,9 | **0,56 %** | 89,2 |
| Plan rígido | 90,9 | 0,60 % | **78,5** |
| Plan con tope de 5 min | 91,3 | 0,60 % | **87,0** |

Lo que enseña la tabla:

- **En un día tranquilo, las reglas casi empatan.** Una asignación fija bien calculada rinde lo mismo que un algoritmo. Desconfía de quien prometa 20 % sin colas que eliminar.
- **La menor espera gana toneladas y pierde la ley.** Entrega 0,56 % cuando la planta pidió 0,60 % como mínimo.
- **El plan rígido es el peor cuando algo falla.** Sigue mandando camiones a la pala detenida para «cumplir» y pierde 12 mil toneladas. Ponerle tope al atraso recupera 8 500 con una línea de código.

**¿Cuántos camiones?** A S/ 900 por hora cada camión y S/ 2 500 cada pala:

| Camiones | Mil t por turno | En cola | Palas ocupadas | S/ por t |
|---|---|---|---|---|
| 9 | 57,1 | 3 % | 44 % | 3,28 |
| 15 | 91,0 | 7 % | 71 % | 2,77 |
| 18 | 105,9 | 10 % | 82 % | 2,69 |
| **21** | 118,2 | 14 % | 91 % | **2,68** |
| 25 | 125,6 | 23 % | 98 % | 2,87 |

El mínimo está en 21, con 14 % del tiempo en cola. **Algo de cola es lo económico.** Entre 18 y 21 el costo es casi igual, así que decide si necesitas las toneladas. Con 25, las palas lucen perfectas y cada tonelada cuesta 7 % más.

## En Python

```python
import heapq
import numpy as np
from scipy.optimize import linprog
# Tres palas: mineral de 0,75 %, mineral de 0,45 % y desmonte. Tiempos en minutos, carga de 220 t
CARGA, IDA, VUELTA = np.array([3.8, 3.8, 3.2]), np.array([13.0, 8.0, 11.0]), np.array([9.0, 6.0, 8.0])
DESC, T, TURNO, LEY = np.array([1.5, 1.5, 1.2]), 220, 720, np.array([0.75, 0.45])
CH = 1.9                                         # minutos por descarga en la única tolva de la chancadora
ciclo = CARGA + IDA + DESC + VUELTA

# 1. Factor de acoplamiento: camiones × tiempo de carga / tiempo de ciclo
print("pala 1:", " · ".join(f"{n} camiones MF = {n*CARGA[0]/ciclo[0]:.2f}" for n in (4, 7, 9)))

# 2. Plan óptimo del turno: viajes por pala
def plan(N, lo=0.60, hi=0.68, desmonte=0.5):
    A = [ciclo, [CH, CH, 0], [lo - .75, lo - .45, 0], [.75 - hi, .45 - hi, 0], [desmonte, desmonte, -1]]
    b = [N*TURNO*0.90, TURNO*0.95, 0, 0, 0]      # horas de camión, tolva, ley mínima y máxima, desmonte
    r = linprog([-1, -1, -0.3], A_ub=A, b_ub=b, bounds=[(0, TURNO*0.92/k) for k in CARGA])
    return r.x, -r.ineqlin.marginals
x, sombra = plan(15); print("plan con 15 camiones, viajes:", x.round(0), "· camiones", (x*ciclo/TURNO).round(1))

# 3. Simulación por eventos: cada regla decide a qué pala va el camión que acaba de descargar
def simula(regla, N, semilla, para=0):           # para: minutos que se detiene una pala a mitad de turno
    rng = np.random.default_rng(semilla); r = lambda m, cv=0.15: m*np.exp(rng.normal(-cv**2/2, cv))
    libre, tolva, viajes = np.zeros(3), 0.0, np.zeros(3)         # hora en que se libera cada pala y la tolva
    colap = colat = carga = 0.0; camino = np.zeros(3)
    ev = [(rng.uniform(0, 15), i, "asigna", -1) for i in range(N)]
    if para: ev.append((240, -1, "falla", int(rng.integers(3))))
    heapq.heapify(ev)
    while ev:
        t, i, q, s = heapq.heappop(ev)
        if t > TURNO: break
        if q == "falla": libre[s] = max(libre[s], t) + para; continue
        if q == "asigna":
            s = regla(t, i, libre, camino, viajes); camino[s] += 1; nuevo = (t + r(VUELTA[s]), i, "pala", s)
        elif q == "pala":                        # llega, espera su turno y carga
            ini = max(t, libre[s]); d = r(CARGA[s]); colap += ini - t; carga += d
            libre[s] = ini + d; camino[s] -= 1; nuevo = (libre[s] + r(IDA[s]), i, "descarga", s)
        else:                                    # descarga; los dos minerales comparten la tolva
            ini = max(t, tolva) if s < 2 else t; colat += ini - t
            fin = ini + r(CH if s < 2 else DESC[s], 0.1); tolva = fin if s < 2 else tolva
            viajes[s] += fin <= TURNO; nuevo = (fin, i, "asigna", -1)
        heapq.heappush(ev, nuevo)
    m = viajes[:2]; return [*viajes, m @ LEY/m.sum(), colap/N/TURNO, colat/N/TURNO, carga/3/TURNO]
demora = lambda t, libre, camino: np.maximum(libre - t - VUELTA, 0) + camino*CARGA       # espera prevista
fija = lambda t, i, libre, camino, v: 0 if i % 15 < 6 else (1 if i % 15 < 10 else 2)
espera = lambda t, i, libre, camino, v: int(np.argmin(VUELTA + demora(t, libre, camino)))
def guiada(x, tope=np.inf):                      # adelanto contra el plan, en minutos, más la espera prevista
    ade = lambda t, cam, v: np.maximum((v + cam + 1)/x*TURNO - t, -tope)    # tope al atraso que se persigue
    return lambda t, i, libre, cam, v: int(np.argmin(ade(t, cam, v) + demora(t, libre, cam)))
prom = lambda f, N, para=0: np.array([simula(f, N, s, para) for s in range(60)]).mean(0)
for para in (0, 120):
    print(f"15 camiones; pala detenida {para} min")
    for q, f in [("fija 6-4-5", fija), ("menor espera", espera), ("plan rígido", guiada(x)),
                 ("plan con tope", guiada(x, 5))]:
        a = prom(f, 15, para); print(f"  {q:18s} total {a[:3].sum()*T/1e3:.1f} mil t · mineral "
                                     f"{a[:2].sum()*T/1e3:.1f} a {a[3]:.2f} % · en cola {a[4] + a[5]:.0%}")
# 4. ¿Cuántos camiones? Costo por hora: 900 cada camión, 2 500 cada pala
for N in (9, 12, 15, 18, 21, 25):
    a = prom(guiada(plan(N)[0], 5), N); t = a[:3].sum()*T
    print(f"{N} camiones: {t/1e3:5.1f} mil t · en cola {a[4] + a[5]:.0%} · palas {a[6]:.0%} · "
          f"S/ {(900*N + 7500)*12/t:.2f} por t")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Los tiempos no dependen del tráfico.** En rampas angostas los camiones se agrupan detrás del más lento. Si la simulación da menos cola que la mina, es eso.
- **La posición es confiable.** Un GPS caído manda decisiones malas (tema 12.31).
- **Todos los camiones son iguales.** Con flota mixta, el camión lento debe ir a la ruta corta.
- **El operador obedece.** Mide la adherencia. Con 70 % de cumplimiento no estás evaluando la regla.
- **La ley de la pala es la del modelo.** Tiene error (tema 12.6). Trabaja con margen.

## Comparación con alternativas

| Enfoque | A favor | En contra |
|---|---|---|
| Asignación fija | simple, robusta | no reacciona |
| Menor espera | rápida | ignora la mezcla |
| Plan más regla | respeta la ley | hay que replanificar |
| Programación entera cada minuto | mira varios camiones | cómputo y datos |
| Aprendizaje por refuerzo | aprende casos raros | depende del simulador |

## En minería y cemento

- **Aprendizaje por refuerzo.** Un estudio reporta entre 18 % y 29 % más material por hora que el mismo sistema sin aprendizaje, en simulación con datos de una mina chilena ([Applied Sciences, 2026](https://www.mdpi.com/2076-3417/16/5/2343)). Otro, hasta 8,2 % más producción y 4,2 % menos emisiones ([Transportmetrica A, 2025](https://research.buaa.edu.cn/en/publications/hierarchical-multiagent-reinforcement-learning-for-sustainable-tr/)), también en simulación.
- **Cómo leerlos.** Pregunta contra qué regla compararon, cuánta cola había y qué pasa cuando para una pala. En tu tabla de arriba, cambiar de rival cambia la conclusión.
- **Poco explorado.** Una revisión de 57 estudios señala al carguío y al acarreo entre las etapas menos trabajadas ([Applied Sciences, 2026](https://doi.org/10.3390/app16073246)).
- **Despacho de cemento.** El reparto a clientes es ruteo de vehículos con ventanas de horario; la cola en la planta se ve en el tema 12.10.

## En banca

Es la asignación de casos a gestores de cobranza: mandar cada caso al que está libre maximiza actividad y no recuperación. Y el plan rígido es la meta mensual que obliga a seguir llamando a una cartera agotada.

## Errores comunes

1. **Maximizar la utilización de camiones y crear colas en las palas.**
2. **Perseguir el plan del inicio del turno** después de una falla.
3. **Comparar reglas con una sola simulación.**
4. **Olvidar la chancadora.** A veces el cuello está en la tolva y ninguna regla de palas ayuda.
5. **Celebrar toneladas sin mirar la ley entregada.**

## Práctica guiada

Compara asignación fija, por menor espera y óptima en una mina con 3 palas y 15 camiones.

1. Corre el código y cambia el tope de 5 a 30 y a 0. ¿Qué pasa con la ley y con las toneladas?
2. Recalcula el plan en el minuto 240 sin la pala detenida y compáralo con el tope.
3. Agrega un segundo tipo de camión, 20 % más lento, y una regla que lo mande a la ruta corta.
4. Haz que la chancadora pare 40 minutos. ¿Qué regla forma menos cola?
5. Prepara el gráfico de costo por tonelada contra número de camiones, con su intervalo.

Quedó bien si puedes defender cuántos camiones sobran.

## Preguntas de entrevista técnica

**1. ¿Qué te dice un factor de acoplamiento de 0,7?** Que faltan camiones: la pala queda ociosa cerca de 30 % del tiempo, sin contar la variación.

**2. ¿Por qué no basta mandar al camión donde menos espera?** Porque es una decisión local. No ve la mezcla, ni la tolva, ni el desmonte que falta.

**3. ¿Cómo probarías una regla nueva sin parar la mina?** Primero en simulación con datos reales, luego recomendando en paralelo sin ejecutar y al final por turnos al azar.

**4. Una pala falla. ¿Qué hace tu sistema?** La saca del plan, recalcula los flujos con lo que queda y avisa a planta del cambio de ley.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Hustrulid, Kuchta y Martin, *Open Pit Mine Planning and Design*.
- La programación lineal está en el tema 1.15, la simulación en el 12.10 y el aprendizaje por refuerzo en el ámbito 7.

## Comprueba que lo entendiste

1. Con carga de 4 min y ciclo de 32 min, ¿cuántos camiones dan un MF de 1?
2. ¿Por qué la regla de menor espera prefiere la pala cercana?
3. Te muestran 15 % más toneladas con un algoritmo nuevo. ¿Qué dos números más pides?
