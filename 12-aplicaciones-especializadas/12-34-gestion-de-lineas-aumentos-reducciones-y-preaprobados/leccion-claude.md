# Gestión de líneas: aumentos, reducciones y preaprobados

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Una línea de crédito es dinero que prometiste y todavía no prestaste. El cliente decide cuándo usarla, y suele usarla más justo antes de dejar de pagar.

## Intuición

Le das a un vecino la llave de tu almacén «por si necesita algo». La mayoría nunca entra. Algunos toman una herramienta y la devuelven. Unos pocos entran la noche antes de mudarse.

Si solo miras el almacén hoy, está lleno y parece que no arriesgas nada. Lo que arriesgas es lo que **podrían** llevarse.

Dar una llave más grande a todos cuesta caro. Dársela al que entra todas las noches parece buen negocio, porque es quien más la usa. También es quien más probablemente se esté mudando.

## Definición formal

- **Uso (utilización):** saldo / línea.
- **Factor de conversión (CCF):** parte de la línea libre que el cliente usa antes de caer. Exposición al caer = saldo + CCF × línea libre.
- **Aumento, reducción, bloqueo:** subir la línea, bajarla o impedir compras nuevas.
- **Preaprobado:** oferta lista para quien ya cumple, sin que la pida.
- **Efecto del aumento:** diferencia entre lo que pasa con el aumento y lo que habría pasado **sin él**, en los mismos clientes.

**Valor de un aumento** = Δ ingreso − Δ pérdida − Δ costo − costo del capital sobre la línea libre

Los Δ se miden contra un grupo sin aumento, elegido al azar.

## Desarrollo paso a paso

**Paso 1. Línea inicial.** El menor entre lo que permite el riesgo (puntaje) y lo que permite el bolsillo (tema 12.32). Muchos bancos empiezan bajo y suben con el comportamiento.

**Paso 2. Segmentar** por riesgo y por cómo usa la tarjeta: paga todo, financia, paga el mínimo.

**Paso 3. Sortear.** En cada segmento, una parte recibe el aumento y otra no.

**Paso 4. Esperar 12 meses.** El saldo sube en semanas. El default tarda. A los tres meses, todo aumento parece un éxito.

**Paso 5. Medir por segmento:** deuda que suma, default que suma, resultado e intervalo.

**Paso 6. Repartir.** Es un problema de optimización: máximo resultado con topes de línea total, pérdida y capital.

**Paso 7. Reducir y bloquear.** Primero líneas que nadie usa hace un año: liberan capital sin molestar. Bajar la línea a quien está usando 90 % puede empujarlo a caer. Se avisa y se mide.

**Paso 8. Provisión y capital.** La línea libre también cuenta: pérdida esperada sobre lo no usado (tema 10.18) y activos ponderados (tema 10.21).

## Ejemplo resuelto con números

**Un aumento a mano.** Segmento que financia con uso medio. Deuda de 2 200 y línea libre de 1 500. Se suben 2 000 y usa 38 %: 760 más.

- Gana 760 · 23,5 % − 6 de costo = **173**.
- Exposición al caer sin aumento: 2 200 + 45 % · 1 500 = 2 875. Con aumento: 2 960 + 45 % · 2 740 = 4 193.
- Pérdida esperada: antes 75 % · 2,5 % · 2 875 = 54. Después 75 % · 2,9 % · 4 193 = 91. Suma **37**.
- Queda **135** por cliente al año.

El default subió solo 0,4 puntos y la pérdida, 69 %. Casi todo viene de la exposición, no de la PD. Quien vigila solo la mora no se entera.

**El sorteo,** con 50 000 tarjetas y aumentos de S/ 2 000 (resultado y pérdida en soles por cliente):

| Segmento | Deuda que suma | Default, puntos | Resultado | Pérdida |
|---|---|---|---|---|
| Paga todo, uso bajo | 162 | −0,1 | −8 ± 3 | 5 |
| Paga todo, uso medio | 326 | 0,0 | −12 ± 7 | 11 |
| **Financia, uso medio** | 799 | 0,6 | **140 ± 18** | 42 |
| Financia, uso alto | 1 251 | 3,4 | 51 ± 52 | 237 |
| Paga el mínimo, al tope | 1 682 | 6,7 | **−134 ± 109** | 523 |

- Al que paga todo le sobra línea. El aumento no le sirve ni al banco ni a él.
- Quien está al tope es quien más usa el aumento y el que más pierde.
- «Financia, uso alto» da 51 ± 52. El promedio es positivo y no se puede distinguir de cero. Decide el intervalo, no el promedio.

**El archivo histórico engaña.** Antes, el banco elegía a quién subirle la línea:

| | Con aumento | Sin aumento |
|---|---|---|
| Histórico | cae 2,7 % | cae 4,1 % |
| Sorteo | cae **4,4 %** | cae 3,0 % |

Con el histórico, subir la línea parece **bajar** la mora. Es selección: se le subía a los buenos. El sorteo muestra lo contrario.

**Repartir 10 millones** (hasta 5 000 aumentos):

| Reparto | Financia medio | Financia alto | Al tope | Resultado | Pérdida |
|---|---|---|---|---|---|
| A quien más usa | 2 356 | 1 633 | 1 011 | 276 480 | 1 015 685 |
| **Óptimo sin tope** | 2 409 | 1 633 | 0 | **419 255** | 488 879 |
| Óptimo con tope de pérdida de 200 000 | 2 409 | 415 | 0 | 357 471 | 200 000 |

- Dar línea a quien más la usa gana un tercio menos y pierde el doble.
- El óptimo **no gasta todo el presupuesto**: usa 8,1 de los 10 millones. Repartir hasta agotar es una meta comercial, no una decisión de riesgo.
- Cada sol adicional de tope vale S/ 0,21 de resultado. Con ese número, el comité puede discutir si lo mueve.

## En Python

```python
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(21); inv = lambda x: 1/(1 + np.exp(-x)); n, SUBE, LGD, CCF = 50_000, 2000., .75, .45
# ---------- cinco segmentos de tarjetas: cuánto usan de un aumento y cuánto riesgo les suma ----------
SEG = ["paga todo, uso bajo", "paga todo, uso medio", "financia, uso medio", "financia, uso alto",
       "paga el mínimo, al tope"]
USO = np.array([.04, .15, .38, .62, .88]); PD0 = np.array([.006, .010, .025, .055, .120])  # default sin aumento
EXTRA = np.array([.000, .001, .004, .018, .060]); FIN = np.array([0, 0, 1, 1, 1])           # 1 = paga intereses
DEUDA = np.array([300, 900, 2200, 4200, 5200]); g = rng.choice(5, n, p=[.28, .22, .24, .16, .10])
saldo = DEUDA[g]*np.exp(rng.normal(0, .4, n) - .08)
def anio(d):                                                     # 12 meses con aumento (d = 1) o sin él (d = 0)
    deuda = saldo + d*SUBE*np.clip(USO[g] + rng.normal(0, .15, n), 0, 1)
    cae = rng.random(n) < PD0[g] + d*EXTRA[g]
    pierde = cae*LGD*(deuda + CCF*(1500 + d*SUBE*(1 - USO[g])))   # antes de caer usa 45 % de lo que tenía libre
    return deuda, cae, deuda*(.22*FIN[g] + .015) - 6*d - pierde, pierde
azar = rng.random(n) < .5; D, C, M, L = anio(azar.astype(int)); V = np.zeros((5, 4))           # el sorteo
print("segmento                  deuda que suma   default, puntos   resultado por cliente   pérdida")
for k in range(5):
    a, b = azar & (g == k), ~azar & (g == k); V[k] = [x[a].mean() - x[b].mean() for x in (D, C, M, L)]
    ee = 1.96*np.sqrt(M[a].var()/a.sum() + M[b].var()/b.sum())
    print(f"{SEG[k]:26s}{V[k, 0]:12.0f}{100*V[k, 1]:16.1f}{V[k, 2]:15.0f} ± {ee:3.0f}{V[k, 3]:15.0f}")
# ---------- lo que dice el archivo histórico, donde el banco eligió a quién subirle ----------
elige = rng.random(n) < inv(-2 + 3.2*(1 - PD0[g]/.12) - 1.2*(g == 0)); H = anio(elige.astype(int))[1]
print(f"\nhistórico: con aumento cae {H[elige].mean():.1%}, sin aumento {H[~elige].mean():.1%}")
print(f"sorteo:    con aumento cae {C[azar].mean():.1%}, sin aumento {C[~azar].mean():.1%}")

# ---------- repartir 10 millones de línea: hasta 5 000 aumentos de S/ 2 000 ----------
hay = np.bincount(g)/5; TOT = 5000                                       # clientes disponibles en cada segmento
def optimo(tope):                                                         # máximo resultado con tope de pérdida
    r = linprog(-V[:, 2], A_ub=[np.ones(5), V[:, 3]], b_ub=[TOT, tope], bounds=[(0, h) for h in hay])
    return r.x, -r.ineqlin.marginals[1]
def al_que_mas_usa():
    x, q = np.zeros(5), TOT
    for k in np.argsort(-USO): x[k] = min(q, hay[k]); q -= x[k]
    return x, np.nan
print("reparto                       aumentos por segmento          resultado S/   pérdida S/")
for q, (x, mu) in {"a quien más usa": al_que_mas_usa(), "óptimo sin tope": optimo(1e9),
                   "óptimo, tope de 200 000": optimo(2e5)}.items():
    print(f"{q:26s}{str(x.round().astype(int)):34s}{V[:, 2]@x:12,.0f}{V[:, 3]@x:13,.0f}")
print(f"un sol más de tope vale S/ {optimo(2e5)[1]:.2f}")
# ---------- a mano: financia, uso medio ----------
ead0, ead1 = 2200 + CCF*1500, 2960 + CCF*(1500 + 1240)
gana = 760*.235 - 6; pierde = LGD*(.029*ead1 - .025*ead0)
print(f"a mano: gana {gana:.0f}, pierde {pierde:.0f} más, queda {gana - pierde:.0f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Doce meses pueden ser pocos.** El default del aumento sigue madurando en el segundo año. Guarda los grupos y vuelve a medir.
- **El sorteo se contamina.** Si call center ofrece el aumento a alguien del grupo sin aumento, se pierde la comparación. Bloquéalo en el sistema.
- **El CCF depende del riesgo.** Los que caen usan más línea justo antes. Estímalo con quienes cayeron (tema 7.14), no con el uso promedio.
- **Competencia.** Si no le subes tú, le sube otro banco, y tu cliente queda igual de endeudado con menos saldo contigo.
- **Aumento sin pedirlo.** Revisa qué exige la norma de protección al consumidor sobre consentimiento y aviso [verificar].

## Comparación con alternativas

| Método | Qué responde | Límite |
|---|---|---|
| Regla por puntaje y uso | rápido de aplicar | no mide el efecto |
| Modelo sobre datos históricos | quién usa más | confunde selección con efecto |
| **Sorteo por segmento** | cuánto cambia el resultado | 12 meses y algo de costo |
| Modelo de efecto individual (4.8) | a quién conviene | necesita el sorteo antes |
| Optimización | cómo repartir | tan buena como sus efectos |

## En minería y cemento

Es la línea de crédito de un distribuidor de cemento. Subirla a quien siempre está al tope aumenta la venta del mes y la pérdida del año. Conviene más dársela a quien vende todo lo que recibe y paga a tiempo, y probarlo en unas cuantas zonas antes de cambiar la política.

## En banca

- **Riesgo y negocio en la misma tabla.** Negocio trae el ingreso; riesgo, la pérdida. Si cada uno presenta la suya, la discusión no termina.
- **Señales para bloquear.** Primer retiro de efectivo tras años sin hacerlo, uso que pasa de 30 % a 95 % en dos meses, pago mínimo por primera vez.
- **Validación.** Pregunta cómo se midió el efecto. Si la respuesta es «comparamos a los que recibieron aumento con los que no», ya tienes el hallazgo.
- **Anuncios de empleo.** Los de tarjetas y préstamos al consumo piden manejo de clientes vigentes: aumentos, reducciones y control de autorizaciones.

## Errores comunes

1. **Subir la línea a quien más la usa.**
2. **Medir a los tres meses,** cuando solo se ve el saldo.
3. **Comparar con el histórico** en lugar de un grupo al azar.
4. **Olvidar la línea libre** en la provisión y en el capital.
5. **Mirar solo la PD** y no la exposición al caer.
6. **Gastar todo el presupuesto** porque existe.

## Práctica guiada

Reparte 10 millones de línea entre cinco segmentos con una prueba al azar simulada y un tope de pérdida.

1. Corre el código. Sube el CCF de 0,45 a 0,70. ¿Qué segmento deja de convenir?
2. Agrega el costo del capital: 12 % anual sobre 10 % de la línea libre convertida al 40 %. ¿Cambia el óptimo?
3. Reduce la muestra a 5 000 tarjetas. ¿Qué segmentos siguen siendo distinguibles de cero?
4. Simula una reducción de línea a los que están al tope y piensa qué default le sumarías.
5. Escribe la recomendación para el comité: a quién sí, a quién no y qué falta saber.

Quedó bien si puedes explicar por qué sobra presupuesto y no parece un error.

## Preguntas de entrevista técnica

**1. ¿Qué cambia al subir una línea?** El saldo, la exposición al caer, a veces la PD, el capital y el ingreso. La exposición suele ser lo que más mueve la pérdida.

**2. ¿Por qué el histórico dice que los aumentos bajan la mora?** Porque se los dieron a los mejores. Es sesgo de selección. Hace falta un sorteo o un método causal.

**3. ¿Cómo decides cuánto dar a cada segmento?** Con el efecto medido por segmento y una optimización con topes de pérdida y capital. Dejo fuera los que no se distinguen de cero.

**4. ¿A quién le bajarías la línea?** Primero, a quien no la usa: libera capital sin molestar. A quien está al tope, con cuidado y midiendo, porque la reducción puede provocar el default que quiero evitar.

## Dónde profundizar en tu cuaderno

- Las fuentes de este cuaderno no tratan gestión de líneas, según sus títulos.
- Tus temas 7.14 (EAD y CCF), 7.23 (comportamiento), 4.3 (pruebas A/B) y 1.15 (programación lineal) son la base.
- Conviene agregar a Thomas, *Consumer Credit Models: Pricing, Profit and Portfolios*, y a Baesens, Roesch y Scheule, *Credit Risk Analytics*.

## Comprueba que lo entendiste

1. Un cliente debe 3 000, tiene 4 000 libres y CCF de 50 %. ¿Cuál es su exposición al caer? ¿Y si le subes 2 000 y no los usa?
2. Un segmento muestra resultado de 30 ± 45. ¿Qué recomiendas?
3. Tu gerente dice: «los que recibieron aumento pagan mejor». ¿Qué le muestras?
