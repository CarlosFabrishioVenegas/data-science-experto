# Bootstrap y remuestreo

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Si no puedes repetir el estudio mil veces, repite el muestreo sobre tus propios datos. Lo que varía tu resultado al hacerlo se parece a lo que variaría en la realidad, siempre que remuestrees **lo que de verdad era independiente**.

## Intuición

Pruebas una olla de sopa con cinco cucharadas y dices «está salada: 7 de 10». ¿Qué tan seguro estás? Lo ideal sería sacar otras cinco cucharadas, y otras cinco, y ver cuánto cambia tu nota. Pero la olla ya se fue.

El truco es tratar tus cinco cucharadas como si fueran la olla. Sacas de ellas cinco, **devolviendo cada una** antes de la siguiente. A veces sale dos veces la misma y ninguna vez otra. Anotas la nota. Repites mil veces. La variación entre esas mil notas te dice cuánto confiar.

Hay una trampa. Si tres de tus cucharadas salieron juntas del mismo rincón, no son tres opiniones: son una repetida. Hay que remuestrear rincones y no cucharadas.

## Definición formal

**Principio de sustitución:** la distribución desconocida se reemplaza por la de los datos. Sea θ el valor real, t el que calculaste y r el de una remuestra. El error de t respecto de θ se imita con el de r respecto de t.

**Procedimiento:** B remuestras de tamaño n con reemplazo → r₁, …, r_B.

- **Error estándar:** la desviación de los r.
- **Intervalo percentil:** los cuantiles 2,5 % y 97,5 %.
- **Básico:** 2t menos esos cuantiles.
- **BCa:** corrige los percentiles por sesgo (z₀) y por asimetría (aceleración a). Es la opción por defecto para proporciones, razones y el Gini.

**Jackknife:** quitar una observación por vez. Sirve para calcular a.

**Permutación:** no mide variación, prueba una hipótesis. Si las etiquetas fueran intercambiables, ¿saldría una diferencia así? Sortea etiquetas y cuenta.

**Variantes:** por grupos (cliente completo), por bloques (series), paramétrico (simular del modelo ajustado).

## Desarrollo paso a paso

**Paso 1. Nombrar la unidad independiente.** Cliente, agencia, día, turno. Escríbela antes de programar.

**Paso 2. Escribir la métrica como función** de los datos.

**Paso 3. Remuestrear esa unidad completa,** con todas sus filas.

**Paso 4. Calcular la métrica.** 1 000 réplicas para un error estándar, 2 000 a 10 000 para un intervalo.

**Paso 5. Usar BCa** si la métrica está cerca de un borde o es asimétrica.

**Paso 6. Para comparar dos modelos,** remuestrea la **diferencia** en los mismos clientes. Nunca compares dos intervalos por separado.

**Paso 7. Mirar el histograma** de las réplicas. Si tiene escalones o picos raros, desconfía.

## Ejemplo resuelto con números

**A mano.** Montos 2, 3, 5, 9, 21; mediana 5. Una remuestra posible: 3, 3, 9, 21, 2 → mediana 3. Hay 5⁵ = 3 125 remuestras. El intervalo percentil va de **2 a 21**: con cinco datos no se sabe casi nada, y el método lo dice.

**Dos modelos de crédito** en los mismos 3 000 clientes, con 225 malos:

| | Valor | Intervalo BCa de 95 % |
|---|---|---|
| Gini de A | 0,481 | 0,412 a 0,547 |
| Gini de B | 0,526 | 0,452 a 0,589 |
| **B menos A** | **0,045** | **0,007 a 0,080** |

Los dos primeros intervalos se pisan por completo. Mucha gente concluiría «no hay diferencia». La tercera fila dice que sí la hay.

¿Por qué? Porque los dos modelos se equivocan con **los mismos** clientes. Cuando a la muestra le tocan malos difíciles, bajan juntos. Esa variación común se cancela al restar. La prueba de permutación coincide: p = 0,018.

**La unidad equivocada.** 400 clientes con 1 a 9 créditos cada uno. Se calculan muchos intervalos de «95 %» para la mora y se mira cuántos contienen el valor verdadero:

| Se remuestrean | El 95 % contiene la verdad |
|---|---|
| créditos | **81 %** |
| clientes | 93 % |

El primero está demasiado seguro. Uno de cada cinco intervalos falla.

**Una serie mensual** de 240 meses con mucha memoria. Error estándar de la media: el real es 0,32. Por filas da 0,10, **tres veces menos**. Por bloques de un año, 0,25: mucho mejor, todavía algo corto.

**Donde falla.** El máximo de 500 datos. El 63 % de las remuestras repite exactamente el mismo valor. Remuestrear no puede inventar un dato más alto que el que ya viste. Para extremos existe otra teoría (tema 2.11).

## En Python

```python
import numpy as np
from scipy.stats import norm, rankdata
rng = np.random.default_rng(12)

def gini(y, s):
    r = rankdata(s); n1 = y.sum(); n0 = len(y) - n1
    return 2*(r[y == 1].sum() - n1*(n1 + 1)/2)/(n0*n1) - 1
# 1. A mano: mediana de cinco montos. Hay 5 a la 5 = 3 125 remuestras posibles
m = np.array([2, 3, 5, 9, 21]); R = np.median(m[rng.integers(0, 5, (20_000, 5))], axis=1)
q = np.quantile(R, [.025, .975])
print(f"mediana {np.median(m):.0f}, percentiles [{q[0]:.0f} a {q[1]:.0f}], error estándar {R.std():.1f}")

# 2. Dos modelos de crédito medidos en los mismos 3 000 clientes
def bca(est, dat, B=2000, a=.05):
    """Percentil y BCa: corrige el sesgo (z0) y la asimetría (aceleración, con jackknife por bloques)."""
    n = len(dat[0]); t = est(*dat)
    b = np.array([est(*(d[i] for d in dat)) for i in rng.integers(0, n, (B, n))])
    z0 = norm.ppf(np.mean(b < t)); G = np.array_split(rng.permutation(n), 100)
    j = np.array([est(*(np.delete(d, g) for d in dat)) for g in G]); u = j.mean() - j
    ac = (u**3).sum()/(6*(u**2).sum()**1.5); z = z0 + norm.ppf([a/2, 1 - a/2])
    return t, np.quantile(b, [a/2, 1 - a/2]), np.quantile(b, norm.cdf(z0 + z/(1 - ac*z)))
n = 3000; x1, x2, x3 = rng.normal(size=(3, n)); base = 0.9*x1 + 0.6*x2
y = (rng.random(n) < 1/(1 + np.exp(3.0 - base - 0.5*x3))).astype(int)
A, B = base + rng.normal(0, .25, n), base + 0.5*x3 + rng.normal(0, .25, n)
dif = lambda y, a, b: gini(y, b) - gini(y, a)
print(f"{y.sum()} malos")
for q, f, d in [("Gini de A", gini, (y, A)), ("Gini de B", gini, (y, B)), ("B menos A", dif, (y, A, B))]:
    t, p, c = bca(f, d)
    print(f"  {q}: {t:.3f} · percentil [{p[0]:.3f} a {p[1]:.3f}] · BCa [{c[0]:.3f} a {c[1]:.3f}]")

# 3. Permutación: si los modelos fueran intercambiables, ¿saldría una diferencia así?
ra, rb = rankdata(A), rankdata(B); obs = dif(y, ra, rb); P = []
for _ in range(2000):                            # en cada cliente se sortea cuál puntaje es de quién
    c = rng.random(n) < .5; P.append(dif(y, np.where(c, ra, rb), np.where(c, rb, ra)))
print(f"permutación: p = {np.mean(np.abs(P) >= abs(obs)):.3f}")

# 4. La unidad: 400 clientes con 1 a 9 créditos. ¿Cuántas veces el intervalo de 95 % contiene la mora real?
def cobertura(por_cliente, k=400, reps=500):
    ok, real = 0, norm.sf(1.3)
    for _ in range(reps):
        m = rng.integers(1, 10, k); c = np.repeat(np.arange(k), m)
        z = np.sqrt(.5)*(rng.normal(size=k)[c] + rng.normal(size=len(c))); mora = (z > 1.3).astype(float)
        if por_cliente:
            s = np.bincount(c, mora, k); i = rng.integers(0, k, (400, k)); b = s[i].sum(1)/m[i].sum(1)
        else: b = mora[rng.integers(0, len(c), (400, len(c)))].mean(1)
        lo, hi = np.quantile(b, [.025, .975]); ok += lo <= real <= hi
    return ok/reps
print(f"el 95 % contiene la verdad: por créditos {cobertura(False):.0%}, por clientes {cobertura(True):.0%}")

# 5. Series: bloques. Y un caso donde el bootstrap falla
def ar(n, f=.8):
    e = rng.normal(size=n); x = np.zeros(n)
    for k in range(1, n): x[k] = f*x[k - 1] + e[k]
    return x
def ee(x, L):                                    # error estándar de la media con bloques de largo L
    i = rng.integers(0, len(x) - L + 1, (1000, len(x)//L))[:, :, None] + np.arange(L)
    return x[i].mean((1, 2)).std()
S = [ar(240) for _ in range(300)]; real = np.std([ar(240).mean() for _ in range(4000)])
f1, f12 = (np.mean([ee(x, L) for x in S]) for L in (1, 12))
print(f"error estándar de la media de 240 meses: real {real:.2f}, por filas {f1:.2f}, por bloques {f12:.2f}")
u = rng.random(500); M = u[rng.integers(0, 500, (5000, 500))].max(1)
print(f"máximo de 500 datos: {np.mean(M == u.max()):.0%} de las remuestras repiten el mismo valor")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La muestra representa a la población.** El bootstrap mide variación por azar, no sesgo. Una muestra mala da un intervalo preciso alrededor de un valor equivocado.
- **Muy pocos datos o pocos eventos.** Con 12 defaults, algunas remuestras tendrán 5. Di el número de eventos junto al intervalo.
- **Pocos grupos.** Con 8 agencias, remuestrear agencias da intervalos cortos. Usa métodos para pocos grupos o t.
- **Bloques.** Muy cortos pierden la memoria; muy largos dejan pocas combinaciones. Prueba dos o tres largos.
- **Incluir el ajuste.** Si quieres la incertidumbre de todo el proceso, dentro de cada réplica debes volver a ajustar el modelo.

## Comparación con alternativas

| Método | Cuándo |
|---|---|
| Fórmula | media, proporción, muestra grande |
| DeLong | AUC, rápido, casos independientes |
| **Bootstrap** | cualquier métrica |
| **Por grupos o bloques** | datos agrupados o en el tiempo |
| Permutación | probar «no hay diferencia» |
| Conforme (7.20) | intervalo para una predicción |
| Bayesiano | incluir información previa |

## En minería y cemento

- **Recuperación mensual.** Los turnos consecutivos se parecen. Bloques de una semana.
- **Ley media de un sector.** Las muestras vecinas no son independientes: usa kriging y su varianza, o bloques espaciales (tema 12.6).
- **Comparar dos aditivos** con las mismas muestras de clínker: diferencia pareada.

## En banca

- **Validación.** Todo Gini, KS o error de backtesting del informe debería ir con intervalo. Es una función y diez líneas.
- **¿Bajó el Gini este año?** Las dos muestras son distintas, así que remuestrea cada una por separado y resta.
- **Muestras con el mismo cliente varias veces** (cada mes una foto): la unidad es el cliente. Es el error más común en los informes de seguimiento.
- **Modelos de balance.** Para la tasa de permanencia de depósitos, bloques de meses: la serie tiene memoria larga.

## Errores comunes

1. **Remuestrear filas cuando la unidad independiente es el cliente.**
2. **Comparar intervalos** en lugar de la diferencia.
3. **Confundir permutación con bootstrap.** Una prueba, el otro mide.
4. **Usar 100 réplicas** para un percentil de 2,5 %.
5. **Creer que corrige una muestra sesgada.**
6. **Aplicarlo al máximo** o a una cola lejana.

## Práctica guiada

Estima el intervalo de la diferencia de AUC entre dos modelos evaluados en la misma muestra.

1. Corre el código y baja la muestra a 1 000 clientes. ¿Sigue la diferencia lejos de cero?
2. Compara el intervalo pareado con el que saldría de restar dos remuestreos independientes.
3. Cambia el parecido entre créditos de un cliente de 0,5 a 0,1. ¿Cuánto mejora la cobertura por filas?
4. Prueba bloques de 6, 12 y 24 meses en la serie.
5. Escribe una función `intervalo(metrica, datos, unidad)` y agrégala a tu paquete del tema 13.2.

Quedó bien si tu función obliga a decir cuál es la unidad.

## Preguntas de entrevista técnica

**1. ¿Qué supone el bootstrap?** Que la muestra representa a la población y que remuestreas unidades independientes.

**2. ¿Percentil o BCa?** BCa cuando hay sesgo o asimetría. Con muestras grandes y métricas centradas dan casi lo mismo.

**3. Los intervalos de dos modelos se superponen. ¿Son iguales?** No se puede concluir eso. Hay que mirar la diferencia pareada.

**4. ¿Cuándo falla?** Con máximos, muy pocos datos, dependencia ignorada o muestras sesgadas.

## Dónde profundizar en tu cuaderno

- *184 - Ecological Models and Data in R (2007) - Ben Bolker* y *37 - Theory of Statistics (1995) - Mark J. Schervish*, en tu cuaderno 03: por sus títulos, para estimación práctica y teoría.
- Conviene agregar: Efron y Tibshirani, *An Introduction to the Bootstrap*.

## Comprueba que lo entendiste

1. ¿Cuántas remuestras distintas (con orden) hay de 4 datos?
2. Tienes 50 agencias con 200 créditos cada una. ¿Qué remuestreas?
3. ¿Por qué la diferencia pareada tiene menos ruido que cada Gini?
