# Calibración regulatoria: promedio largo, margen y pruebas

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los puntos de norma (guías de la EBA y Basilea) llevan la marca [verificar].

## La idea en una frase

Un modelo ordena bien a los clientes y casi siempre se equivoca en el nivel, porque aprendió de los años que tuvo a la mano. Calibrar es llevar ese nivel al promedio de un ciclo completo y decir, aparte, cuánta prudencia le sumaste.

## Intuición

Quieres saber cuánto llueve en Piura. Revisas los últimos tres años: casi nada. Compras una carpa liviana. Al cuarto año llega El Niño.

Tres años secos no mienten, pero no son «el clima de Piura». El clima incluye los años malos, y hay que contarlos con la frecuencia que de verdad tienen.

Si además no te fías del pluviómetro, compras una carpa un poco más fuerte. Eso es el margen. Y conviene escribir en la factura «carpa para 20 litros, más 5 por si acaso», en vez de decir que llueven 25. Quien venga después debe poder separar lo que crees de lo que temes.

## Definición formal

- **Tasa de default de un año:** defaults en 12 meses entre los deudores vigentes al inicio.
- **Promedio de largo plazo:** promedio **de las tasas anuales**, no de todos los casos juntos. Así cada año pesa igual.
- **Ciclo representativo:** la mezcla de años buenos y malos que se espera a largo plazo. Si tu historia tiene pocos años malos, se repondera.
- **Tasa central:** el nivel promedio al que se lleva la cartera.
- **Mejor estimación:** la PD de cada grado después de llevarla a la tasa central, sin prudencia añadida.
- **Margen de conservadurismo:** lo que se suma por datos incompletos, por cambios en la cartera o en la política y por el error de estimar con pocos años. Las guías europeas lo separan en tres categorías, A, B y C, en ese orden [verificar].
- **Piso de entrada:** mínimo de PD que admite la norma. En Basilea III final, 0,05 % para la mayoría de exposiciones [verificar].

**Prueba de Jeffreys.** Con n deudores, d defaults y una PD asignada:

p = P( Beta(d + 0,5; n − d + 0,5) ≤ PD )

Si p es menor que 5 %, la PD se queda corta.

## Desarrollo paso a paso

**Paso 1. Tasas anuales** por grado y total, con la misma definición de default todos los años.

**Paso 2. ¿Qué tan malos fueron mis años?** Compáralos con una serie larga: mora del sistema, PBI, desempleo. Decide el peso de los años malos y escríbelo.

**Paso 3. Tasa central** = peso de malos × promedio de malos + peso de buenos × promedio de buenos.

**Paso 4. Mover el nivel.** Se suma una constante al logit de cada grado hasta que el promedio de la cartera sea la tasa central:

PD calibrada = 1 / (1 + e^−(logit(PD) + a))

El orden no cambia y el Gini tampoco.

**Paso 5. Margen.** Se calcula por fuente y se suma aparte.

**Paso 6. Orden y piso.** Un grado peor no puede tener menos PD que uno mejor, y ninguno baja del piso.

**Paso 7. Probar** con años que no se usaron, grado por grado, y leer el resultado junto con el año que tocó.

**LGD y exposición.** La misma lógica con una diferencia: la LGD de largo plazo se promedia **por defaults**. Además se pide una LGD de desaceleración, la de un periodo malo, porque en las crisis se recupera menos.

## Ejemplo resuelto con números

**Un grado a mano.** PD asignada de 1,5 %, 400 deudores, 11 defaults (2,75 %).

- Esperados: 400 · 1,5 % = 6.
- Jeffreys: P(Beta(11,5; 389,5) ≤ 0,015) = **0,028**. Menor que 5 %: se queda corta.
- Prueba binomial: P(11 o más con p = 1,5 %) = 0,041. Misma conclusión, un poco menos severa.

**Siete grados, ocho años.** Las tasas anuales de la cartera simulada:

| 2017 | 2018 | 2019 | **2020** | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|
| 1,38 % | 1,42 % | 1,74 % | **4,94 %** | 2,66 % | 1,68 % | 1,28 % | 1,30 % |

¿Cuál es el nivel de esta cartera?

| Con qué datos | Tasa central |
|---|---|
| Últimos tres años | 1,42 % |
| Promedio de los ocho | 2,05 % |
| **Un año malo de cada cuatro**, según 25 años de mora | **2,46 %** |
| La verdad, que aquí se conoce porque la simulamos | 2,41 % |

Quien calibra con los últimos tres años se queda con 59 % del riesgo real.

**Mover el nivel.** El modelo se ajustó a 2022-2024. Se suma 0,579 al logit de todos los grados:

| Grado | Del modelo | Mejor estimación | Margen | Final | Verdad |
|---|---|---|---|---|---|
| 1 | 0,07 % | 0,12 % | 0,05 % | 0,17 % | **0,30 %** |
| 2 | 0,27 % | 0,48 % | 0,15 % | 0,63 % | 0,60 % |
| 4 | 1,09 % | 1,93 % | 0,53 % | 2,45 % | 2,00 % |
| 6 | 4,25 % | 7,34 % | 1,56 % | 8,90 % | 7,00 % |
| 7 | 8,93 % | 14,90 % | 2,32 % | 17,22 % | 13,50 % |

El grado 1 sigue corto incluso con margen. Tuvo un default por año entre 1 500 deudores: no hay datos de dónde aprender. Ese problema tiene su propio tema (7.24).

**Probar 2025 y 2026:**

| PD usada | 2025, observado 1,78 % | 2026, observado 4,01 % |
|---|---|---|
| Del modelo (1,42 %) | rechaza 3 grados | rechaza los 7 |
| Mejor estimación (2,46 %) | ninguno | rechaza los 7 |
| Con margen (3,03 %) | ninguno | rechaza 5 |

¿La calibración fracasó en 2026? La trampa está aquí. Se repitió la prueba con la PD **verdadera**, sin ningún error, en 4 000 años simulados: rechaza 25 % de los grados y debería rechazar 5 %. En los años malos rechaza 95 %.

La prueba supone que los clientes caen por separado. En una recesión caen juntos. Un rechazo en 2026 dice que 2026 fue malo, no que la PD de largo plazo esté mal.

**LGD.** Cuatro años con LGD de 38, 40, 52 y 41 %, y 120, 130, 480 y 150 defaults. Promedio por años: 42,8 %. Promedio por defaults: **46,4 %**. El año malo, 52 %, es el candidato para la LGD de desaceleración.

## En Python

```python
import numpy as np
from scipy.stats import norm, beta, binom
from scipy.optimize import brentq
rng = np.random.default_rng(11); G = np.arange(1, 8)
logit = lambda p: np.log(p/(1 - p)); inv = lambda x: 1/(1 + np.exp(-x))
def jeffreys(d, n, pd): return beta.cdf(pd, d + .5, n - d + .5)      # si da menos de 0,05, la PD se queda corta

# ---------- a mano: un grado con PD de 1,5 %, 400 deudores y 11 defaults ----------
print(f"Jeffreys {jeffreys(11, 400, .015):.3f}; binomial {binom.sf(10, 400, .015):.3f}; observado {11/400:.2%}")

# ---------- ocho años para calibrar y dos para probar; Z es la economía de cada año ----------
VERDAD = np.array([.003, .006, .011, .020, .037, .070, .135]); RHO = .07
N = np.array([1500, 2600, 3600, 3400, 2300, 1200, 500]); ANIOS = list(range(2017, 2027))
Z = np.array([.7, .5, .3, -1.6, -.4, .4, .9, .6, .2, -1.1])              # 2020 fue malo; 2026 también
def segun(z): return norm.cdf((norm.ppf(VERDAD) - np.sqrt(RHO)*z[:, None])/np.sqrt(1 - RHO))
D = rng.binomial(N, segun(Z)); DR = D/N; tot = D.sum(1)/N.sum()
print(f"PD verdadera de la cartera: {N@VERDAD/N.sum():.2%}")
print("tasa por año:", " ".join(f"{a}: {t:.2%}" for a, t in zip(ANIOS, tot)))
malo = tot[:8] > .035; peso = .25                                  # 1 año malo de cada 4, según 25 años de mora
central = peso*tot[:8][malo].mean() + (1 - peso)*tot[:8][~malo].mean()
print(f"tasa central: últimos 3 años {tot[5:8].mean():.2%}; promedio de 8 años {tot[:8].mean():.2%}; "
      f"con un ciclo representativo {central:.2%}")

# ---------- calibrar: mover el nivel sin tocar el orden ----------
bruta = DR[5:8].mean(0).clip(5e-4)                                      # el modelo, ajustado a tres años buenos
a = brentq(lambda k: N@inv(logit(bruta) + k)/N.sum() - central, -3, 3); mejor = inv(logit(bruta) + a)
ee = DR[:8].std(0, ddof=1)/np.sqrt(8)                                    # error por tener solo ocho años
margen = ee + .05*mejor                                             # error de estimación + 5 % por datos flojos
final = np.maximum(np.maximum.accumulate(mejor + margen), .0005)         # orden y piso de entrada
print(f"\nse suma {a:.3f} al logit de cada grado")
print("grado deudores  del modelo  mejor estimación  margen   final   verdad")
for g in range(7):
    print(f"{G[g]:4d}{N[g]:9d}{bruta[g]:12.2%}{mejor[g]:16.2%}{margen[g]:10.2%}{final[g]:9.2%}{VERDAD[g]:9.2%}")

# ---------- probar 2025 y 2026 ----------
for q, pdv in [("del modelo", bruta), ("mejor estimación", mejor), ("con margen", final)]:
    for t in (8, 9):
        malos = [int(g) for g in G[jeffreys(D[t], N, pdv) < .05]]
        print(f"{q:17s}{ANIOS[t]}: espera {N@pdv/N.sum():.2%}, observa {tot[t]:.2%}; rechaza {malos}")
# ---------- ¿y si la PD fuera perfecta? Los defaults se mueven juntos ----------
zs = rng.normal(size=4000); re = jeffreys(rng.binomial(N, segun(zs)), N, VERDAD) < .05
print(f"PD perfecta: rechaza {re.mean():.0%} de los grados-año y debería ser 5 %; "
      f"en años con Z menor que -1, {re[zs < -1].mean():.0%}")
# ---------- LGD de largo plazo y de desaceleración ----------
nd, lg = np.array([120, 130, 480, 150]), np.array([.38, .40, .52, .41])  # defaults y LGD de cuatro años
print(f"LGD: por años {lg.mean():.1%}; por defaults {nd@lg/nd.sum():.1%}; año malo {lg.max():.1%}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **El peso de los años malos es un juicio.** Muestra la tasa central con 15, 25 y 35 % y deja que se vea cuánto depende de él.
- **La cartera cambió.** Si hoy prestas a otro tipo de cliente, el promedio de 2017 no te representa. Reconstruye las tasas con la mezcla de hoy.
- **Cambio de definición de default.** Recalcula la historia con la definición nueva o declara un margen por eso.
- **Margen doble.** Si ya usaste el límite superior de un intervalo, no sumes otra vez el error de estimación.
- **Grados con pocos deudores.** La tasa de un grado puede invertirse por azar. Une grados antes de forzar el orden.

## Comparación con alternativas

| Para qué se calibra | Nivel | Prudencia |
|---|---|---|
| Decidir y poner precio | la situación actual o el próximo año | ninguna escondida |
| Provisión NIIF 9 | el momento actual y los escenarios (9.11) | sin sesgo [verificar] |
| **Capital regulatorio** | promedio de largo plazo | margen explícito |
| Límite de riesgo interno | un año malo | la que decida el directorio |

Un mismo puntaje puede alimentar a las cuatro. Lo que cambia es el paso final. Usar la PD de capital para provisionar infla la provisión, y usar la de precio para capital lo deja corto.

## En minería y cemento

La vida de un repuesto se calibra igual. Si solo tienes datos de un año con mineral blando, el promedio engaña. Se busca la mezcla de mineral del plan de largo plazo, se repondera y se anota aparte el margen por incertidumbre. Un planificador que recibe «6 000 horas» sin saber que lleva 20 % de colchón pondrá otro colchón encima.

## En banca

- **Documento de calibración.** Una página debe alcanzar para ver tasa central, peso del ciclo, constante, margen por fuente y piso.
- **Prueba anual.** Reporta Jeffreys por grado **y** la tasa del sistema en el mismo año. Compara también con el promedio de varios años.
- **Validador.** Pide la mejor estimación y el margen por separado. Si solo hay un número final, es un hallazgo.
- **Perú.** Los modelos internos para capital necesitan autorización de la SBS [verificar]. La disciplina de calibrar a largo plazo sirve igual para límites, precio y pruebas de estrés.

## Errores comunes

1. **Meter la prudencia dentro del modelo** y no poder separarla después.
2. **Juntar todos los casos** en vez de promediar años: el año con más clientes manda.
3. **Calibrar con los años recientes** porque «son los más parecidos a hoy».
4. **Leer un rechazo sin mirar el ciclo.**
5. **Recalibrar cada año** la PD de largo plazo: termina siendo una PD del momento, con otro nombre.
6. **Cambiar el orden** de los clientes al calibrar. Si cambió el Gini, hiciste otra cosa.

## Práctica guiada

Calibra siete grados con ocho años de tasas de default, suma el margen y prueba los dos años siguientes.

1. Corre el código y cambia el peso de los años malos a 0,15 y 0,35. Anota la tasa central y la PD del grado 5.
2. Reemplaza el promedio de tasas anuales por el de todos los casos juntos, con el doble de clientes en 2020. ¿Cuánto se mueve?
3. Calcula el margen con el límite superior de un intervalo de 90 % en lugar de un error estándar.
4. Prueba la PD de largo plazo contra el promedio de 2025 y 2026 juntos. ¿Cambia tu conclusión?
5. Escribe el párrafo que explicaría a un comité por qué 2026 rechaza siete grados y no hay que recalibrar.

Quedó bien si tu documento permite quitar el margen y recuperar la mejor estimación.

## Preguntas de entrevista técnica

**1. ¿Por qué promediar tasas anuales y no todos los casos?** Para que cada momento del ciclo pese igual. Si no, los años con más cartera, que suelen ser los buenos, bajan el promedio.

**2. ¿Calibrar cambia el Gini?** No, si la transformación es creciente y se aplica a todos. Solo mueve el nivel.

**3. La prueba de Jeffreys rechaza en un año de recesión. ¿Recalibras?** No por eso solo. La prueba supone independencia y en recesión no se cumple. Comparo con el promedio de varios años y con el ciclo, y reviso si falla también en años normales.

**4. ¿Qué es un margen de conservadurismo bien hecho?** El que dice de dónde sale, cuánto suma cada fuente y qué habría que corregir para quitarlo.

## Dónde profundizar en tu cuaderno

- Los libros de tu cuaderno 10 no tratan calibración regulatoria, según sus títulos.
- Tus temas 7.10 (calibración de probabilidades), 9.11 (ciclo) y 13.10 (validación) completan este.
- Conviene agregar las guías de la EBA sobre estimación de PD y LGD (EBA/GL/2017/16) y a Löffler y Posch, *Credit Risk Modeling Using Excel and VBA*.

## Comprueba que lo entendiste

1. Tienes seis años de tasas y uno malo de 6 %; los demás promedian 2 %. ¿Cuál es la tasa central si el ciclo trae un año malo de cada cinco?
2. Una PD de 2,41 % y una de 1,42 % dan el mismo Gini. ¿En qué se nota la diferencia?
3. Un equipo entrega una PD «ya conservadora». ¿Qué tres datos le pides?
