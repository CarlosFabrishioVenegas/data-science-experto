# Modelos de LGD y EAD

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Lo regulatorio va marcado con [verificar].

## La idea en una frase

La PD dice si un crédito caerá; la LGD, qué parte se pierde cuando cae; la EAD, sobre cuánto. La LGD es un promedio de historias muy distintas, y por eso el promedio solo casi nunca describe a nadie.

## Intuición

Un camión minero se avería. A veces se repara en el taller y vuelve al día siguiente: la pérdida es mínima. Otras veces hay que venderlo por partes. Casi nunca ocurre algo intermedio. Si dices «en promedio se pierde 38 % del camión», describes un camión que no existe.

Con los créditos caídos pasa lo mismo. Muchos se curan: el cliente se pone al día y se pierde casi nada. Los demás entran a cobranza y se recupera una parte. El histograma tiene dos montañas, una cerca de 0 y otra más arriba, con un valle en medio.

La EAD tiene su propia trampa. Una tarjeta con S/ 2 000 usados y línea de S/ 5 000 no cae con 2 000. Antes de caer, la gente usa lo que le queda disponible.

## Definición formal

**LGD económica** de un crédito que cayó en t₀:

LGD = 1 − [ Σ Recuperoₜ/(1 + r)^t − Σ Costoₜ/(1 + r)^t ] / EAD

- Recuperoₜ: pagos, ejecución de garantías, venta de cartera.
- Costoₜ: cobranza, legales, mantenimiento del bien.
- r: tasa de descuento. t se mide desde el default.

**Factor de conversión de crédito (CCF)** de una línea con límite L y usado U antes del default:

CCF = (EAD − U) / (L − U)  ⇒  EAD = U + CCF · (L − U)

**Pérdida esperada** = PD · LGD · EAD, en el mismo horizonte y con definiciones de default iguales en las tres piezas.

## Desarrollo paso a paso

**Paso 1. Armar la base de defaults.** Una fila por episodio de default, con fecha, EAD, garantía, producto y todos los flujos posteriores. Si un cliente se cura y vuelve a caer pronto, decide si es un episodio o dos. La regla cambia la PD y la LGD en sentidos opuestos.

**Paso 2. Descontar.** S/ 1 000 en tres años valen menos que hoy. Para NIIF 9 se usa la tasa de interés efectiva del crédito o una aproximación. Para capital, la tasa refleja el riesgo de los flujos [verificar los criterios vigentes].

**Paso 3. Tratar los casos abiertos.** Muchos defaults recientes siguen en recuperación. Si los excluyes, te quedas con los que cerraron rápido, que suelen ser los que se curaron, y la LGD sale baja. Si los incluyes sin completar, sale alta. Lo correcto es completar el flujo que falta con curvas de recuperación por antigüedad (como una cosecha).

**Paso 4. Mirar la distribución.** Dos modas, valores en 0, a veces por encima de 1 (los costos superan lo recuperado) o debajo de 0 (se cobró más de lo debido). Un modelo lineal predice el valle, justo donde no hay casos.

**Paso 5. Modelar en etapas.** Separa las historias:

1. P(cura): logística.
2. LGD si se cura: cercana a cero.
3. LGD si no se cura: regresión beta o fraccional, o promedio por segmento.

E[LGD] = P(cura) · LGD_cura + (1 − P(cura)) · LGD_no cura

**Paso 6. Desaceleración.** En una crisis caen más créditos y se recupera menos. La LGD para capital debe reflejar esas condiciones (downturn). Se obtiene de los años malos observados o con un ajuste documentado.

**Paso 7. EAD.** Con pares de fechas (usado 12 meses antes, usado al caer) calcula el CCF de cada caso. Aparecen valores raros: negativos si el cliente pagó antes de caer, enormes si casi no tenía línea libre. Acota, segmenta por uso y reporta cuántos casos acotaste.

**Paso 8. Validar.** Por segmento: LGD predicha contra observada, orden entre segmentos y estabilidad en el tiempo. El R² será bajo, y no es un defecto: dentro de cada segmento la varianza es enorme.

## Ejemplo resuelto con números

**LGD de un crédito.** EAD de S/ 10 000, descuento de 12 % anual:

| Mes | Recupero | Costo | Neto | Factor | Valor presente |
|---|---|---|---|---|---|
| 6 | 2 000 | 300 | 1 700 | 1,12^0,5 = 1,0583 | 1 606,35 |
| 12 | 3 000 | 200 | 2 800 | 1,1200 | 2 500,00 |
| 24 | 1 500 | 0 | 1 500 | 1,2544 | 1 195,79 |

Suma: 5 302,14. LGD = 1 − 0,5302 = **47,0 %**.

Sin descontar ni restar costos saldría 1 − 6 500/10 000 = 35 %. La diferencia de 12 puntos es dinero real.

**Dos etapas.** En la cartera simulada, la LGD media es 37,7 %, 30 % de los casos está por debajo de 0,1 y 53 % por encima de 0,4:

| Segmento | P(cura) | LGD si cura | LGD si no cura | LGD esperada |
|---|---|---|---|---|
| Con garantía | 0,49 | 5,1 % | 44,7 % | 25,2 % |
| Sin garantía | 0,25 | 5,1 % | 60,0 % | 46,3 % |

Usar el promedio único (37,7 %) cobraría de más a los que tienen garantía y de menos a los que no. El error cuadrático baja de 0,0766 a 0,0642.

**EAD.** Línea de 5 000, usado de 2 000 un año antes y 3 800 al caer: CCF = 1 800 / 3 000 = 0,60. Para un cliente con 1 500 usados de 6 000: EAD = 1 500 + 0,60 · 4 500 = **S/ 4 200**. Si hubieras usado solo lo dispuesto, la exposición estaría subestimada casi tres veces.

## En Python

```python
import numpy as np

# 1) LGD de un crédito con sus flujos (mes, recupero, costo)
ead, tea = 10_000, 0.12
flujos = [(6, 2000, 300), (12, 3000, 200), (24, 1500, 0)]
vp = sum((r - c) / (1 + tea) ** (m / 12) for m, r, c in flujos)
print(f"Valor presente neto: {vp:,.2f} | LGD: {1 - vp / ead:.4f}")
print(f"Sin descontar ni restar costos: {1 - sum(r for _, r, _ in flujos) / ead:.4f}")

# 2) Cartera simulada con dos modas: los que se curan y los que no
rng = np.random.default_rng(5)
n = 20_000
gar = rng.random(n) < 0.4                              # tiene garantía
cura = rng.random(n) < np.where(gar, 0.50, 0.25)
lgd = np.where(cura, rng.beta(1, 18, n), rng.beta(6, 4, n) - 0.15 * gar).clip(0, 1)
tr, te = np.arange(n) < 14_000, np.arange(n) >= 14_000
print(f"LGD media: {lgd.mean():.3f} | entre 0 y 0,1: {(lgd < .1).mean():.0%} | "
      f"mayor a 0,4: {(lgd > .4).mean():.0%}")

# Dos etapas: P(cura) y LGD según el desenlace, por segmento
pred = np.zeros(te.sum())
for g in (True, False):
    s, d = tr & (gar == g), gar[te] == g
    pc = cura[s].mean()
    si, no = lgd[s & cura].mean(), lgd[s & ~cura].mean()
    pred[d] = e = pc * si + (1 - pc) * no
    print(f"garantía={g}: P(cura) {pc:.2f}, LGD si cura {si:.3f}, si no {no:.3f}, esperada {e:.3f}")
mse = lambda p: ((lgd[te] - p) ** 2).mean()
print(f"ECM promedio único {mse(lgd[tr].mean()):.4f} | dos etapas {mse(pred):.4f}")

# 3) Factor de conversión de una línea revolvente
linea, usado_antes, usado_default = 5000, 2000, 3800
ccf = (usado_default - usado_antes) / (linea - usado_antes)
print(f"CCF: {ccf:.2f} | EAD de un cliente con 1 500 usados de 6 000: {1500 + ccf * (6000 - 1500):,.0f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La recuperación futura se parece a la pasada.** Un cambio de estudio de cobranza, de ley o de política de castigo rompe la serie. Grafica curvas de recuperación por año de default.
- **PD y LGD son independientes.** No lo son: suben juntas en crisis. Al multiplicar promedios subestimas la pérdida en los años malos.
- **La garantía vale lo que dice el registro.** Compara el valor de tasación con el precio de venta y el tiempo de ejecución.
- **El CCF no depende del uso.** Suele depender mucho: con 95 % usado, el denominador es tan pequeño que el factor se vuelve inestable. Modela directamente la EAD como proporción de la línea en ese grupo.
- **Hay suficientes defaults.** En carteras con pocos casos, agrupa o usa referencias externas con un margen de prudencia.

## Comparación con alternativas

| Modelo de LGD | A favor | En contra |
|---|---|---|
| Promedio por segmento | simple, estable, difícil de superar | pocos matices |
| Regresión lineal | conocida | predice fuera de 0 a 1 y en el valle |
| Beta o fraccional | respeta el rango | la beta no admite 0 y 1 exactos |
| Dos etapas | refleja las dos historias | dos modelos que mantener |
| Árboles o boosting | capturan interacciones | poca ganancia con pocos datos |
| Supervivencia de los flujos | usa casos abiertos | más compleja |

## En minería y cemento

El razonamiento de dos etapas sirve para el costo de una falla: probabilidad de que se resuelva en sitio y costo en cada caso. El promedio esconde que casi todo el gasto viene de unas pocas fallas graves.

## En banca

- **Provisiones NIIF 9:** LGD actual y con información prospectiva. **Capital:** LGD de desaceleración. Son dos números distintos para el mismo crédito, y está bien que lo sean [verificar].
- **Definición común.** Si la PD usa 90 días y la LGD arranca en 120, la pérdida esperada queda coja.
- **Curas.** Una cura generosa baja la LGD y sube la PD por recaídas. Mira ambas a la vez.
- **Venta de cartera.** El precio de venta fija la recuperación de esos casos; sepáralos para no contaminar la curva de gestión propia.
- **Validación** pedirá el tratamiento de los casos abiertos, el sustento de la tasa de descuento, el conteo de valores acotados y el backtesting por segmento.

## Errores comunes

1. **Dejar fuera los casos aún en recuperación.** Suelen ser los peores.
2. **Olvidar los costos.** La cobranza legal puede llevarse una parte grande de lo recuperado.
3. **Promediar por número de casos y aplicarlo a saldos.** Si los créditos grandes recuperan distinto, pondera o segmenta por monto.
4. **Juzgar el modelo por su R².** Mira la calibración por segmento.
5. **Usar un CCF de 100 % por prudencia sin decirlo.** Infla provisiones y esconde el comportamiento real.
6. **Mezclar episodios repetidos** del mismo cliente como si fueran independientes.

## Práctica guiada

Modela la LGD en dos etapas y compárala con el promedio histórico por garantía.

1. Usa la simulación del código y agrega dos variables: monto y días de atraso previos.
2. Ajusta una logística para la cura y una regresión fraccional para el resto (logística sobre la LGD con pesos, o statsmodels con familia binomial).
3. Compara con el promedio por garantía en una muestra aparte: error cuadrático y calibración en cinco grupos.
4. Marca como abiertos 25 % de los casos más recientes, exclúyelos y mide cuánto baja la LGD media.
5. Escribe en tres líneas qué método usarías y qué supuesto te preocupa más.

Quedó bien si puedes mostrar con números el sesgo del paso 4 y si tu modelo no predice valores en el valle para grupos completos.

## Preguntas de entrevista técnica

**1. ¿Por qué la LGD es difícil de modelar?** Por la distribución en dos modas, los pocos casos, los flujos que tardan años y los casos abiertos. El ruido dentro de cada segmento es mayor que las diferencias entre segmentos.

**2. ¿Qué tasa de descuento usas?** Depende del uso. Para NIIF 9, la efectiva del crédito. Para capital, una que refleje el riesgo de los flujos. Muestro la sensibilidad a ambas.

**3. ¿Qué haces con un CCF de −0,8 o de 5?** Reviso el dato, explico el mecanismo (pagó antes de caer, línea casi agotada o ampliada), acoto con una regla escrita y reporto cuántos casos toca.

**4. ¿Por qué no basta PD promedio por LGD promedio?** Porque se mueven juntas. En una crisis suben ambas y el producto de los promedios queda por debajo del promedio del producto.

## Dónde profundizar en tu cuaderno

- *11 - Generalized Additive Models - Simon Wood (2017)*: por su título, para respuestas con familias distintas de la normal.
- *Data Science* y *Building Machine Learning Powered Applications*: por sus títulos, para el proceso general.
- Conviene agregar a Baesens, Roesch y Scheule, *Credit Risk Analytics*, y a Bellini, *IFRS 9 and CECL Credit Risk Modelling and Validation*.

## Comprueba que lo entendiste

1. Calcula la LGD de un crédito de S/ 5 000 que recupera 1 000 en el mes 12 y 2 000 en el 24, con costos de 150 en cada fecha y descuento de 10 %.
2. Con P(cura) = 0,40, LGD de 4 % si cura y 65 % si no, ¿cuánto baja la LGD esperada si la cura sube a 0,50?
3. Un colega excluye los defaults de los últimos 18 meses «porque no han terminado». ¿En qué dirección se sesga la LGD y qué le propones?
