# Simulación geoestadística y clasificación de recursos

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

El kriging da el mejor valor para **cada** bloque y el peor mapa para **contar** bloques. Para saber cuántas toneladas hay sobre un corte, y con cuánto riesgo, se simulan muchas versiones del yacimiento que respeten los datos.

## Intuición

Pides a cien personas que dibujen de memoria la costa del Perú y promedias los dibujos. La línea promedio pasa cerca de todas y no tiene ni una bahía. Sirve para saber dónde está la costa. No sirve para contar bahías.

El kriging es la línea promedio. Las bahías son los bloques ricos y pobres, justo los que deciden cuánto mineral hay sobre un corte.

Cada simulación es un dibujo posible, con sus bahías. Ninguna es la verdadera. Juntas dicen entre cuánto y cuánto.

## Definición formal

- **Variograma:** cuánto se parecen dos puntos según su distancia. Tiene pepita (diferencia a distancia cero), meseta y alcance.
- **Escala normal:** la ley se transforma para que su histograma sea normal. Se simula ahí y se regresa.
- **Kriging:** media condicionada a los datos. Su varianza es **menor** que la real: suaviza.
- **Simulación condicional:** kriging + un error al azar que tiene la correlación correcta y vale cero en los sondajes.

En una red de *n* bloques:

simulación = z_k + R · ε, donde R · Rᵀ = C − C_dᵀ · C_dd⁻¹ · C_d

ε son números normales independientes. Se llama simulación por descomposición. Con millones de bloques se usa la **secuencial**: visita los nodos al azar y simula cada uno dado lo ya simulado cerca.

**Clasificación.** JORC, NI 43-101 y CRIRSCO definen medidos, indicados e inferidos por **confianza**, según el juicio de una persona competente. No fijan un número. Una regla práctica usada en la industria: ±15 % con 90 % de confianza en un trimestre para medidos, y en un año para indicados.

## Desarrollo paso a paso

**Paso 1. Datos limpios:** compósitos del mismo largo, control de calidad y dominios geológicos separados (temas 12.17 y 12.6).

**Paso 2. Transformar a normal** y modelar el variograma en esa escala.

**Paso 3. Simular** 50 a 100 versiones.

**Paso 4. Comprobar tres cosas:** pasan por los datos, repiten el histograma y repiten el variograma. Si fallan, no se usan.

**Paso 5. Cambiar de soporte:** promediar al tamaño del bloque que se mina de verdad.

**Paso 6. Aplicar el corte a cada versión** y después resumir. Nunca al revés.

**Paso 7. Leer el riesgo** por periodo del plan: P10, mediana y P90 de toneladas y metal.

**Paso 8. Decidir la malla:** cuánto baja el error si se perfora más, y cuánto cuesta.

## Ejemplo resuelto con números

**Un banco de 400 × 400 m con 40 sondajes** y corte de 0,50 %:

| | Toneladas sobre el corte | Ley | Metal |
|---|---|---|---|
| Verdad | 26,1 % | 0,78 | 0,202 |
| **Mapa de kriging** | 23,1 % | 0,72 | **0,167** |
| Simulaciones, mediana | 27,1 % | 0,85 | 0,230 |
| Simulaciones, P10 | 23,1 % | 0,77 | 0,184 |
| Simulaciones, P90 | 31,0 % | 0,92 | 0,278 |

- Contar sobre el mapa de kriging pierde **17 % del metal**.
- Las simulaciones encierran la verdad entre P10 y P90. La mediana queda alta porque los 40 sondajes salieron algo ricos: 0,43 % contra 0,39 % real. Simular mide el riesgo; no corrige una muestra sesgada.
- El sentido del error depende del corte. Con el corte **sobre** la media, el kriging pierde toneladas. Con el corte **bajo** la media, las inventa (tema 12.36).

**Se ve en el variograma,** a 10, 40 y 100 m:

| | 10 m | 40 m | 100 m |
|---|---|---|---|
| Verdad | 0,147 | 0,296 | 0,496 |
| Mapa de kriging | **0,006** | 0,061 | 0,182 |
| Una simulación | 0,139 | 0,280 | 0,466 |

En el mapa de kriging, dos bloques vecinos son casi iguales. En el yacimiento, no.

**Un bloque a mano.** Kriging de 0,43 %, bajo el corte: el mapa lo pinta de desmonte. En logaritmo, −1,04 ± 0,63. El corte es ln(0,50) = −0,693.

z = (−0,693 + 1,04) / 0,63 = 0,55 → probabilidad de superar el corte = **30 %**. En las 100 simulaciones, 27 %.

Tres de cada diez bloques como ese son mineral. Con esa probabilidad se decide mejor que con el color del mapa.

**¿Qué malla hace falta?** Error de la ley con 90 % de confianza:

| Malla | Un trimestre | Un año |
|---|---|---|
| 30 m | 10 % | 5 % |
| 50 m | 18 % | 9 % |
| 70 m | 23 % | 12 % |
| 100 m | 37 % | 18 % |
| 130 m | 39 % | 20 % |

Con la regla de ±15 %, **medidos** pide algo menos de 50 m e **indicados**, cerca de 80 m. Pasar de 50 a 30 m casi triplica los sondajes: 2,8 veces más por área. Se justifica en los primeros años del plan, no en los últimos.

## En Python

```python
import numpy as np
from scipy.spatial.distance import cdist
from scipy.stats import norm
rng = np.random.default_rng(37); M = 40; n = M*M                        # banco de 400 x 400 m en celdas de 10 m
XY = np.stack(np.meshgrid(np.arange(M), np.arange(M)), -1).reshape(-1, 2)*10.
PEP, ALC, MU, SD = .15, 120., np.log(.42), .75                       # pepita, alcance en m, logaritmo de la ley
def cov(a, b):                                                          # modelo esférico con pepita, varianza 1
    d = cdist(a, b); h = np.minimum(d/ALC, 1.); return (1 - PEP)*(1 - 1.5*h + .5*h**3) + PEP*(d < 1e-9)
C = cov(XY, XY); L = np.linalg.cholesky(C + 1e-8*np.eye(n)); verdad = np.exp(MU + SD*L@rng.normal(size=n))
CORTE = .50; zona = 10*(XY[:, 0]//67).astype(int) + (XY[:, 1]//67).astype(int)     # un sondaje por zona y 4 más
idx = np.array([rng.choice(np.flatnonzero(zona == 10*i + j)) for i in range(6) for j in range(6)])
idx = np.r_[idx, rng.choice(np.setdiff1d(np.arange(n), idx), 4, replace=False)]; y = np.log(verdad[idx])
m, s = y.mean(), y.std(ddof=1); z = (y - m)/s                            # a escala normal
W = np.linalg.solve(C[np.ix_(idx, idx)], C[idx]); zk = z@W; S = C - C[idx].T@W  # kriging y lo no sabido
vk = np.clip(np.diag(S), 0, None); krig = np.exp(m + s*zk + .5*s*s*vk)
E = np.linalg.cholesky(S + 1e-6*np.eye(n))@rng.normal(size=(n, 100)); sim = np.exp(m + s*(zk[:, None] + E))
def res(g): a = g > CORTE; return a.mean(), g[a].mean() if a.any() else 0., (g*a).mean()
def fila(nombre, r): print(f"{nombre:26s}{r[0]:11.1%}{r[1]:9.2f}{r[2]:10.3f}")
print(f"40 sondajes: ley media {verdad[idx].mean():.2f} %; verdad {verdad.mean():.2f} %")
print("\nsobre un corte de 0,50 %     toneladas      ley     metal"); fila("verdad", res(verdad))
fila("mapa de kriging", res(krig)); A = np.array([res(g) for g in sim.T])
for q, k in ((50, "mediana"), (10, "P10"), (90, "P90")): fila("100 simulaciones, " + k, np.percentile(A, q, 0))
def vario(g, k): l = np.log(g.reshape(M, M)); return .5*np.mean((l[:, k:] - l[:, :-k])**2)
print("\nvariograma del logaritmo a  10 m   40 m  100 m")
for k, g in (("verdad", verdad), ("mapa de kriging", krig), ("una simulación", sim[:, 0])):
    print(f"  {k:24s}" + "".join(f"{vario(g, h):7.3f}" for h in (1, 4, 10)))
b = np.flatnonzero((krig < CORTE) & (krig > .43))[7]; mz, sz = m + s*zk[b], s*np.sqrt(vk[b])
print(f"\nbloque con kriging {krig[b]:.2f} %: logaritmo {mz:.2f} ± {sz:.2f}; probabilidad de superar el corte "
      f"{norm.sf(np.log(CORTE), mz, sz):.0%}; en las simulaciones {(sim[b] > CORTE).mean():.0%}")
# ---------- ¿qué tan cerrada la malla? volumen de un trimestre: 200 x 200 m al centro ----------
U = np.exp(MU + SD*L@rng.normal(size=(n, 400))); q = np.flatnonzero((np.abs(XY - 195) <= 100).all(1))
print("\nmalla   error de la ley con 90 % de confianza: trimestre    año")
for e in (30, 50, 70, 100, 130):
    d = np.flatnonzero((XY % e == 0).all(1)); w = np.linalg.solve(C[np.ix_(d, d)], C[np.ix_(d, q)].mean(1))
    w = w + (1 - w.sum())/d.size; x = np.quantile(np.abs((w@U[d])/U[q].mean(0) - 1), .9)
    print(f"{e:4d} m{x:46.0%}{x/2:10.0%}")                             # cuatro trimestres independientes: mitad
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Variograma conocido.** Aquí se usó el verdadero. Con 40 datos, el tuyo tiene error. Repite con dos o tres variogramas razonables.
- **Todo el banco es un dominio.** Si hay una falla o un cambio de roca, simular encima la borra. Primero la geología.
- **Escala lognormal.** Es cómoda y exagera las leyes altas. Con datos reales, transforma por el histograma y trata los valores extremos.
- **Trimestres independientes.** El error del año se tomó como la mitad. Si están pegados, comparten sondajes y el error baja menos.
- **Elegir «la mejor» simulación.** No existe. Se usan todas.

## Comparación con alternativas

| Método | Para qué | Límite |
|---|---|---|
| **Kriging** | valor de un bloque, ley media | suaviza, no sirve para contar |
| Kriging de indicadores | probabilidad de superar un corte | un variograma por corte |
| Condicionamiento uniforme | recursos recuperables a gran escala | no dice dónde están |
| **Simulación** | riesgo de toneladas, metal y plan | 100 modelos que manejar |
| Bosque aleatorio con coordenadas | relaciones con geología | no reproduce la continuidad ni da riesgo espacial |

## En minería y cemento

- **Plan de mina.** Planear con varios escenarios geológicos dio 6 % más de valor presente que planear con uno solo en una mina de hierro de la India. Es un resultado de cálculo sobre un caso ([2022](https://www.researchgate.net/publication/362593695_The_Application_of_Stochastic_Mine_Production_Scheduling_in_the_Presence_of_Geological_Uncertainty)). Lo ves en el tema 12.18.
- **Variabilidad.** En la encuesta de EY para 2027, la complejidad de operar es el primer riesgo del sector ([EY](https://www.ey.com/en_sg/insights/mining-metals/risks-opportunities)).
- **Qué piden los anuncios.** Geoestadística, variogramas, clasificación e incertidumbre, con NI 43-101, JORC y S-K 1300, y automatización con Python. El de Lima pide doce años de experiencia: es una carrera de geólogo, y el científico de datos entra por la automatización y el riesgo.
- **Cemento.** En la cantera se simulan carbonato, magnesio y álcalis para saber qué tan seguido la mezcla saldrá de rango.

## En banca

Es la diferencia entre la pérdida esperada y la distribución de pérdidas. El promedio de la cartera no dice cuánto se puede perder en un año malo (temas 10.10 y 10.23). Aplicar el corte al promedio, en vez de promediar después del corte, da el mismo error.

## Errores comunes

1. **Contar toneladas sobre el mapa de kriging.**
2. **Promediar las simulaciones y después cortar.** El promedio es otra vez el kriging.
3. **No revisar histograma y variograma** de lo simulado.
4. **Simular sin dominios.**
5. **Confundir más simulaciones con más certeza.** Mil versiones con 40 sondajes siguen siendo 40 sondajes.
6. **Clasificar solo por distancia al sondaje** sin mirar continuidad ni calidad del dato.

## Práctica guiada

Simula 100 veces un banco, compáralo con kriging y elige la malla.

1. Corre el código. Baja el corte a 0,25 %. ¿El kriging ahora sobra o falta?
2. Promedia las simulaciones en bloques de 20 × 20 m antes de cortar. ¿Qué pasa con la ley?
3. Sube la pepita de 0,15 a 0,50. ¿Qué malla necesitas ahora para medidos?
4. Usa un alcance de 60 m en lugar de 120 al simular. ¿Se nota en el variograma?
5. Escribe tres líneas para el gerente: toneladas y metal del trimestre con P10 y P90, y qué sondajes pedirías.

Quedó bien si puedes explicar por qué el mapa más bonito es el que peor cuenta.

## Preguntas de entrevista técnica

**1. ¿Por qué el kriging suaviza?** Porque da la media condicionada. La varianza que no conoce la deja fuera, y sin ella desaparecen los extremos.

**2. ¿Qué respeta una simulación condicional?** Los valores en los sondajes, el histograma y el variograma. Fuera de eso, es una versión posible.

**3. ¿Cómo usas 100 modelos para decidir?** Calculo el resultado de cada decisión en los 100 y comparo distribuciones: valor medio y caso malo. No elijo un modelo.

**4. ¿Qué separa medidos de indicados?** La confianza, no una distancia fija. La persona competente la sustenta con continuidad geológica, calidad de datos y error por periodo.

## Dónde profundizar en tu cuaderno

- Las fuentes del ámbito 12 no tratan geoestadística, según sus títulos.
- Tus temas 5.8 (procesos gaussianos, que son la misma matemática), 12.6 (modelo de bloques), 12.17 (variograma) y 2.8 (Monte Carlo) son la base.
- Conviene agregar a Goovaerts, *Geostatistics for Natural Resources Evaluation*, y a Rossi y Deutsch, *Mineral Resource Estimation*.

## Comprueba que lo entendiste

1. Un bloque tiene logaritmo de ley −0,60 ± 0,50 y el corte es 0,40 %. ¿Qué probabilidad tiene de ser mineral?
2. ¿Por qué cortar cada simulación y después promediar no da lo mismo que promediar y después cortar?
3. Tu año tiene ±9 % de error. ¿Qué pasa con el trimestre y qué decisión depende de eso?
