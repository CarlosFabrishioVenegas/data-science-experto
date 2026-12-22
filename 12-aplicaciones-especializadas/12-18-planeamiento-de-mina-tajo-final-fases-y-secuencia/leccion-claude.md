# Planeamiento de mina: tajo final, fases y secuencia

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

Planear una mina es decidir qué bloques sacar y en qué orden para que el dinero llegue pronto, sabiendo que la ley de cada bloque es una estimación. El tajo final dice hasta dónde. La secuencia dice cuándo, y suele valer más.

## Intuición

Hay un tesoro enterrado bajo arena. Para llegar a él sin que las paredes se derrumben, tienes que excavar un cono. Cada metro más hondo te obliga a ensanchar arriba. Llega un punto en que la arena que mueves cuesta más que lo que sacas del fondo. Ese es el tajo final.

Ahora imagina varios tesoros. Puedes abrir todo parejo, capa por capa, o ir directo al más rico y luego ampliar. El total de arena es el mismo. Pero cobrar el año uno no es igual que cobrar el año ocho.

Y falta lo peor: el mapa del tesoro es una estimación hecha con unos pocos sondajes. Un plan bueno en el mapa puede ser malo en la roca.

## Definición formal

**Valor de un bloque.** Con T toneladas, ley g, recuperación r y precio neto p:

v = máx(T·g·r·p − T·c_planta, 0) − T·c_mina

El máximo indica que el bloque va a planta solo si paga su proceso. Si no, es desmonte.

**Ley de corte en planta:** g* = c_planta / (r·p).

**Precedencia.** Para sacar un bloque hay que sacar antes los que tiene encima dentro del cono del talud.

**Tajo final:** elegir x (0 o 1 por bloque) que maximice Σ v·x, con x_abajo ≤ x_arriba. Es un problema de cierre máximo, equivalente a un corte mínimo en una red.

**Secuencia:** maximizar Σ v·x_t/(1 + i)^t con capacidad de mina y planta por periodo.

**Fases** (*pushbacks*): tajos anidados que se obtienen subiendo el precio de a pocos; guían por dónde empezar.

## Desarrollo paso a paso

**Paso 1. Modelo de bloques.** Ley, densidad, dureza y tipo de roca por bloque (tema 12.6).

**Paso 2. Valorar.** Aplica la fórmula. La mayoría de los bloques vale negativo: solo se sacan para llegar a otros.

**Paso 3. Escribir las precedencias.** Con talud de 45° y bloques cúbicos, en una sección, cada bloque pide los tres de arriba. En tres dimensiones son cinco o nueve.

**Paso 4. Resolver el tajo.** La matriz de precedencias es totalmente unimodular: el programa lineal da ceros y unos sin pedirlos. Los algoritmos de Lerchs-Grossmann y pseudoflujo resuelven lo mismo para millones de bloques.

**Paso 5. Secuenciar.** Con capacidad por periodo el problema se vuelve entero y difícil. Se resuelve por fases, con heurísticas o con solucionadores enteros sobre bloques agrupados.

**Paso 6. Meter la incertidumbre.** La simulación condicional genera muchos mapas de ley igual de probables. Se evalúa cada plan en todos y se busca el que da buen valor con poco riesgo.

**Paso 7. Bajar al corto plazo.** El plan anual se vuelve mensual y semanal, con la ley de los taladros de voladura.

## Ejemplo resuelto con números

Sección de 12 bancos por 25 columnas: 300 bloques de 12 000 t. Planta a US$ 9,50/t, mina a US$ 2,20/t.

**Ley de corte.** 9,5 / (0,87 · 9 000 · 0,93) = 0,00130, es decir **0,13 % de cobre**.

**Un bloque a mano**, con 0,40 %: metal 48 t; recuperado 41,8 t; ingreso 41,8 · 9 000 · 0,93 ≈ US$ 349 500. Menos planta (114 000) y mina (26 400): **US$ 209 000**.

**Dos tajos, evaluados en 20 escenarios de ley:**

| Diseñado con | Bloques | Prometía | Obtiene en promedio | De cada 10, ocho caen entre |
|---|---|---|---|---|
| Ley promedio | 188 | 15,5 | 16,6 | 5,1 y 33,8 |
| 20 escenarios | 200 | 16,6 | 16,6 | 4,9 y 34,1 |

(en millones de US$)

1. Con la ley promedio el plan promete menos de lo que da. Al promediar se borran las zonas ricas, y como el bloque pobre se puede botar, la variación tiene valor.
2. Los dos tajos rinden casi lo mismo en promedio. La forma del tajo es robusta.
3. Lo que importa está en la última columna. **El resultado va de 5 a 34 millones según qué mapa sea el verdadero.** Presentar «16,6» a secas es esconder eso.

**La secuencia.** Mismo tajo, cuatro periodos de 50 bloques y tasa de 12 %:

| Orden | Valor presente |
|---|---|
| Banco por banco | 12,6 |
| Óptimo | **14,8** |

El orden agrega 17 % sin mover un bloque más.

## En Python

```python
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.optimize import linprog, milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix
rng = np.random.default_rng(6)
F, K = 12, 25                                            # 12 bancos por 25 columnas: 300 bloques
T, PL, MI, PT = 12000, 9.5, 2.2, 9000                    # t por bloque, planta y mina US$/t, US$/t de cobre

def ley(s):                                              # ley de cobre con zonas ricas y pobres
    g = gaussian_filter(np.random.default_rng(s).normal(size=(F + 8, K + 8)), 1.6)[4:-4, 4:-4]
    zz, xx = np.mgrid[0:F, 0:K]
    return .55 * np.exp(-((xx - 12) / 5.5) ** 2 - ((zz - 6) / 4.5) ** 2) * np.exp(1.3 * g / g.std() * .45)
def valor(g):                                            # el bloque va a planta solo si paga su proceso
    planta = T * (g / 100 * .87 * PT * .93 - PL)
    return np.maximum(planta, 0) - T * MI
corte = PL / (.87 * PT * .93) * 100
print(f"ley de corte en planta: {corte:.3f} % Cu")

# Precedencia de 45 grados: para sacar un bloque hay que sacar los tres de arriba
arc = [(f * K + c, (f - 1) * K + c + d) for f in range(1, F) for c in range(K)
       for d in (-1, 0, 1) if 0 <= c + d < K]
m = len(arc); fila = np.repeat(np.arange(m), 2); col = np.array(arc).ravel()
P = coo_matrix((np.tile([1, -1], m), (fila, col)), shape=(m, F * K)).tocsr()   # x abajo <= x arriba
def tajo(v):
    r = linprog(-v.ravel(), A_ub=P, b_ub=np.zeros(m), bounds=(0, 1), method="highs")
    return r.x.round().astype(bool)

E = [ley(s) for s in range(20)]                          # 20 escenarios igual de probables
VE = np.array([valor(g).ravel() for g in E]) / 1e6
v_medio = valor(np.mean(E, 0)).ravel() / 1e6             # valor de la ley promedio
a, b = tajo(v_medio), tajo(VE.mean(0))
for n, x in (("ley promedio", a), ("20 escenarios", b)):
    r = VE @ x
    print(f"tajo con {n:13s}: {x.sum()} bloques | promete {(v_medio if n[0] == 'l' else VE.mean(0)) @ x:.1f} "
          f"| obtiene {r.mean():.1f} (de {np.quantile(r, .1):.1f} a {np.quantile(r, .9):.1f}) millones de US$")

# Secuencia en 4 periodos con capacidad de mina: de arriba hacia abajo contra valor presente
idx = np.flatnonzero(b); nb, H = len(idx), 4; cap = int(np.ceil(nb / H)); v = VE.mean(0)[idx]
pos = {j: i for i, j in enumerate(idx)}; des = 1.12 ** -np.arange(H)
orden = np.argsort(idx // K, kind="stable")
vp = sum(v[orden[h * cap:(h + 1) * cap]].sum() * des[h] for h in range(H))
print(f"banco por banco: valor presente {vp:.1f}")
filas, lo, hi = [], [], []
for i in range(nb):                                      # cada bloque una vez
    r = np.zeros(nb * H); r[i * H:(i + 1) * H] = 1; filas.append(r); lo.append(1); hi.append(1)
for h in range(H):                                       # capacidad de mina
    r = np.zeros(nb * H); r[h::H] = 1; filas.append(r); lo.append(0); hi.append(cap)
for i, j in arc:                                         # el de arriba sale antes o en el mismo periodo
    if i in pos and j in pos:
        for h in range(H - 1):
            r = np.zeros(nb * H); r[pos[i] * H:pos[i] * H + h + 1] = 1; r[pos[j] * H:pos[j] * H + h + 1] = -1
            filas.append(r); lo.append(-np.inf); hi.append(0)
s = milp(-np.outer(v, des).ravel(), constraints=LinearConstraint(np.array(filas), lo, hi),
         integrality=np.ones(nb * H), bounds=Bounds(0, 1), options={"time_limit": 60, "mip_rel_gap": .002})
print(f"secuencia óptima: valor presente {-s.fun:.1f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La ley se conocerá al minar.** El modelo supone que, llegado el momento, se sabe si un bloque es mineral. Con control de ley imperfecto hay dilución y pérdida: descuéntalas.
- **Costos y precio constantes.** El costo de mina sube con la profundidad. Agrega un costo por banco.
- **Talud único.** El ángulo cambia por sector geotécnico (tema 12.28). Cambia las precedencias por zona.
- **Los escenarios son razonables.** Si la simulación no respeta la continuidad del yacimiento, el riesgo calculado no significa nada.
- **Ancho de minado.** El óptimo matemático puede pedir bloques sueltos donde no entra una pala. Exige anchos mínimos.

## Comparación con alternativas

| Método | Conviene cuando |
|---|---|
| Lerchs-Grossmann o pseudoflujo | tajo final, millones de bloques |
| Tajos anidados | elegir fases rápido |
| Programación entera | secuencia con mezclas y capacidades |
| Heurísticas y ventanas de tiempo | casos grandes, buena solución en horas |
| Estocástico de dos etapas | mucha incertidumbre de ley |
| Hoja de cálculo por bancos | mina pequeña, primera idea |

## En minería y cemento

- **Planear con escenarios.** En una mina de hierro de la India, el plan estocástico dio 6 % más de valor presente que el de un solo mapa ([estudio de 2022](https://www.researchgate.net/publication/362593695_The_Application_of_Stochastic_Mine_Production_Scheduling_in_the_Presence_of_Geological_Uncertainty)). Es un resultado de cálculo y no de producción.
- **Problemas para practicar.** MineLib reúne modelos de bloques públicos. Un trabajo mejoró los resultados conocidos en 10 de ellos ([Jélvez y otros, 2018](https://www.springerprofessional.de/en/open-pit-mine-production-scheduling-improvements-to-minelib-libr/16498446)). Sirve para saber si tu solución es buena.
- **Cantera de cemento.** El valor no está en un metal: está en mezclar frentes para que el LSF salga estable. La secuencia se optimiza con restricciones de química (tema 12.24).

## En banca

Es una cartera con precedencias: para llegar al cliente rentable hay que gastar antes en captarlo. Y el error de diseñar con el promedio es idéntico al de calcular la pérdida esperada con el escenario central: cuando la función no es lineal, el promedio de los resultados no es el resultado del promedio.

## Errores comunes

1. **Optimizar con la ley promedio y presentar un solo valor presente.**
2. **Usar la ley de corte para decidir el tajo.** El tajo lo decide el valor con sus precedencias; el corte decide el destino.
3. **Cobrar el costo de mina dos veces** en los bloques que van a planta.
4. **Olvidar la dilución.**
5. **Maximizar toneladas** en lugar de valor.
6. **Congelar el plan** cuando el control de ley ya mostró otra cosa.

## Práctica guiada

Resuelve el tajo final y una secuencia de cuatro periodos en una sección de 300 bloques, con 20 escenarios de ley.

1. Corre el código. Cambia el talud a dos bloques hacia arriba por uno al costado y mira cuánto valor se pierde.
2. Sube el costo de mina 3 % por banco.
3. Agrega capacidad de planta: máximo 30 bloques de mineral por periodo.
4. Dibuja el tajo y pinta cada bloque con el periodo en que sale.
5. Entrega el valor presente con su rango y la probabilidad de no recuperar una inversión de US$ 10 millones.

Quedó bien si puedes explicar qué escenario es el malo y qué harías el primer año para saber si estás en él.

## Preguntas de entrevista técnica

**1. ¿Diferencia entre ley de corte y tajo final?** La de corte decide si un bloque ya extraído va a planta. El tajo decide qué bloques se extraen, contando lo que hay encima.

**2. ¿Por qué el programa lineal del tajo da enteros?** Porque la matriz de precedencias es totalmente unimodular: los vértices de la región factible son enteros.

**3. ¿Por qué la incertidumbre puede aumentar el valor esperado?** Porque se puede decidir después de saber: lo rico se procesa y lo pobre se bota. Es una opción.

**4. ¿Qué presentarías a un directorio?** Un rango de valor presente, los dos o tres supuestos que más lo mueven y las decisiones que se pueden postergar.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Hustrulid, Kuchta y Martin, *Open Pit Mine Planning and Design*.
- La base matemática está en programación lineal y entera (tema 1.15) y en simulación (tema 2.8).

## Comprueba que lo entendiste

1. Calcula el valor de un bloque con 0,20 % de cobre. ¿Va a planta? ¿Ayuda a pagar el tajo?
2. ¿Por qué el tajo diseñado con escenarios es más grande que el de la ley promedio?
3. Si la tasa de descuento fuera cero, ¿cuánto valdría elegir bien la secuencia?
