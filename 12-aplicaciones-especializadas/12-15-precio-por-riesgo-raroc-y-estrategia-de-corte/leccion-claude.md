# Precio por riesgo, RAROC y estrategia de corte

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Lo legal va marcado con [verificar].

## La idea en una frase

Prestar es vender un producto cuyo costo principal se conoce después. El precio debe cubrir el dinero, la operación, la pérdida esperada y el capital que se inmoviliza; el RAROC dice si lo que queda compensa ese capital.

## Intuición

Una planta vende dos cementos al mismo precio. Uno se fabrica casi sin rechazos; el otro tiene 8 % de sacos devueltos. Si solo miras las ventas, el segundo parece mejor porque se vende más. Si le cargas las devoluciones, pierde.

En créditos el «saco devuelto» es el malo, y llega meses después. Un segmento con tasa de 40 % puede ganar menos que uno con 18 %. Y hay una segunda capa: aunque ambos dejaran el mismo resultado, el más riesgoso exige guardar más capital por si llega un año terrible. Ese capital tiene dueños que esperan un rendimiento.

El RAROC pone todo en una sola cuenta: ¿cuánto rinde cada sol de capital que este crédito obliga a guardar?

## Definición formal

Para un crédito de monto E a un año:

- Ingreso = E · tasa
- Costo de fondeo = E · cf
- Costo operativo = E · co
- Pérdida esperada = E · PD · LGD
- Capital económico = E · c

Resultado neto = E · (tasa − cf − co − PD · LGD) · (1 − impuesto)

**RAROC** = resultado neto / capital económico

**Valor económico agregado** = resultado neto − k · capital, donde k es el rendimiento exigido. Se crea valor si RAROC > k.

Es una versión simple: supone que el capital se financia aparte y que los intereses se cobran completos. Las versiones de cada banco agregan el rendimiento del capital invertido y descuentan los intereses no cobrados de los malos.

## Desarrollo paso a paso

**Paso 1. Despejar la tasa mínima.** Iguala el RAROC a la meta k:

(tasa − cf − co − PD·LGD) · (1 − imp) / c = k

tasa* = cf + co + PD · LGD + k · c / (1 − imp)

El precio es una suma de cuatro bloques: dinero, operación, riesgo esperado y retorno del capital.

**Paso 2. Agregar la demanda.** El cliente puede decir que no. Si acepta con probabilidad π(t), que baja con la tasa, el valor esperado por oferta es:

V(t) = π(t) · E · (t − cf − co − PD(t) · LGD)

La mejor tasa no es la más alta: es la que equilibra margen y aceptación.

**Paso 3. Reconocer la selección adversa.** Al subir la tasa se van primero los buenos, que tienen otras ofertas. Quedan los que no consiguen en otro lado. Por eso la PD de quienes aceptan también sube con t, y la tasa óptima es menor de lo que parece.

**Paso 4. Elegir el corte por valor.** Con margen M por bueno y pérdida P por malo, cada tramo de PD p aporta:

v(p) = (1 − p) · M − p · P

Se aprueba mientras v(p) > 0, es decir, p < M/(M + P). El valor total crece hasta ese punto y después cae.

**Paso 5. Ver las tres curvas juntas.** Aprobación, mora y valor contra el corte. El corte que minimiza la mora no maximiza el valor. El que maximiza el valor puede superar el apetito de riesgo o el capital disponible. La decisión se toma viendo las tres.

**Paso 6. Asignar límites.** El mismo razonamiento aplica al monto: subir la línea aumenta margen y EAD. Se sube mientras el margen adicional supere la pérdida y el capital adicionales.

**Paso 7. Respetar los topes.** En Perú, el BCRP fija una tasa máxima para créditos de consumo y a pequeñas y microempresas, que se actualiza cada semestre [verificar el tope vigente]. Si la tasa que necesitas lo supera, la respuesta no es cobrar comisiones escondidas: es no ofrecer ese crédito, bajar el costo o reducir el riesgo.

## Ejemplo resuelto con números

**Un crédito de S/ 10 000 a 22 %.** Fondeo 6 %, operación 9 %, PD 6 %, LGD 60 %, capital 9 %, impuesto 29,5 %, meta 18 %.

| Concepto | S/ |
|---|---|
| Intereses | 2 200 |
| Fondeo | −600 |
| Operación | −900 |
| Pérdida esperada (6 % · 60 %) | −360 |
| Resultado antes de impuesto | 340 |
| Impuesto | −100,30 |
| **Resultado neto** | **239,70** |
| Capital económico | 900 |

- RAROC = 239,70 / 900 = **26,6 %**.
- Valor agregado = 239,70 − 0,18 · 900 = **S/ 77,70**.
- Tasa mínima: 6 % + 9 % + 3,6 % + 0,18 · 9 % / 0,705 = 18,6 % + 2,3 % = **20,9 %**.

**Con demanda.** Si la aceptación sigue una curva logística, la mejor tasa sale 27,5 % y cada oferta vale S/ 346,5. Con selección adversa baja a 26,5 % y S/ 271,9. Ignorarla lleva a cobrar de más y a sobrestimar la ganancia en 27 %.

**El corte.** 10 000 solicitudes, M = S/ 900 y P = S/ 4 800:

| Aprobar hasta PD | Aprobación | Mora | Valor |
|---|---|---|---|
| 1 % | 9 % | 1,0 % | S/ 758 700 |
| 4 % | 45 % | 2,7 % | S/ 3 348 900 |
| 7 % | 68 % | 4,2 % | S/ 4 501 200 |
| 11 % | 85 % | 5,5 % | **S/ 4 965 300** |
| 16 % | 94 % | 6,5 % | S/ 4 954 500 |
| 24 % | 100 % | 7,6 % | S/ 4 673 700 |

El límite teórico es 900/5 700 = 15,8 %. El tramo de 16 % queda apenas afuera y resta S/ 10 800. Alrededor del óptimo la curva es plana: pasar de 85 % a 68 % de aprobación baja la mora cerca de 1,4 puntos y cuesta S/ 464 000. Esa es la conversación que hay que llevar al comité.

## En Python

```python
import numpy as np

# Un crédito de S/ 10 000 a un año
monto, fondeo, opex, pd, lgd = 10_000, 0.06, 0.09, 0.06, 0.60
cap, imp, meta = 0.09, 0.295, 0.18                     # capital, impuesto y RAROC exigido

def raroc(tasa):
    neto = (monto * (tasa - fondeo - opex - pd * lgd)) * (1 - imp)
    return neto, neto / (monto * cap)

neto, r = raroc(0.22)
print(f"a 22 %: resultado neto {neto:.2f}, RAROC {r:.1%}, valor agregado {neto - meta * monto * cap:.2f}")
t_min = fondeo + opex + pd * lgd + meta * cap / (1 - imp)
print(f"tasa que cumple la meta: {t_min:.2%} (comprobación: RAROC {raroc(t_min)[1]:.1%})")

# Precio con demanda: subir la tasa espanta primero a los buenos
tasas = np.arange(0.16, 0.42, 0.005)
def esperado(t, seleccion):
    acepta = 1 / (1 + np.exp(-(4.5 - 18 * t)))
    pd_t = pd * (1 + seleccion * np.maximum(t - 0.22, 0) / 0.10)   # selección adversa
    return acepta * monto * (t - fondeo - opex - pd_t * lgd)
for s in (0.0, 1.0):
    v = esperado(tasas, s)
    print(f"selección {s}: mejor tasa {tasas[v.argmax()]:.1%}, valor esperado por oferta {v.max():.1f}")

# Corte por valor: tramos de PD, solicitudes y margen por crédito bueno
pdt = np.array([.01, .02, .04, .07, .11, .16, .24])
n = np.array([900, 1500, 2100, 2300, 1700, 900, 600])
margen, perdida = 900, 4800
v = n * ((1 - pdt) * margen - pdt * perdida)
ac, mora = np.cumsum(v), np.cumsum(n * pdt) / np.cumsum(n)
for i in range(len(pdt)):
    print(f"hasta PD {pdt[i]:.0%}: aprueba {n[:i+1].sum()/n.sum():.0%}, "
          f"mora {mora[i]:.2%}, valor {ac[i]:,.0f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Un año.** En plazos largos, el margen llega repartido, el saldo baja y el cliente puede prepagar. Trabaja con valor presente por periodo.
- **Costo operativo proporcional al monto.** Evaluar y cobrar un crédito de S/ 500 cuesta casi lo mismo que uno de S/ 10 000. Separa costo fijo y variable: en montos chicos el fijo manda.
- **PD calibrada.** Un error de 2 puntos en la PD con LGD de 60 % mueve 1,2 puntos de tasa, más de la mitad del bloque de capital del ejemplo.
- **Elasticidad conocida.** Solo se aprende con variación de precios. Prueba tasas distintas en grupos al azar, dentro de lo permitido.
- **El capital es el correcto.** El regulatorio y el económico difieren. Usa el que limita de verdad al banco y dilo.

## Comparación con alternativas

| Criterio | A favor | En contra |
|---|---|---|
| Mora máxima | simple de vigilar | ignora margen y volumen |
| Margen por crédito | fácil | no ve pérdida ni capital |
| RAROC | compara productos y tamaños | favorece créditos chicos muy rentables |
| Valor agregado (EVA) | mide soles creados | favorece volumen |
| Valor de vida del cliente | incluye ventas futuras | depende de muchos supuestos |

RAROC y valor agregado pueden ordenar distinto. Un crédito con RAROC de 60 % y S/ 10 de valor no es mejor negocio que uno con 25 % y S/ 80.

## En minería y cemento

El mismo esquema sirve para dar crédito a distribuidores: el margen del cemento vendido, el costo de financiar la factura, la probabilidad de impago y un límite por cliente. Vender más a plazo a un distribuidor débil puede destruir el margen de diez buenos.

## En banca

- **Precio por segmento.** Se arma una grilla: banda de riesgo por plazo por monto. Cada celda tiene su tasa mínima y su tasa objetivo.
- **Trato justo.** Dos clientes con el mismo riesgo y costo deberían recibir condiciones parecidas. Revisa la tasa por grupo, no solo la aprobación.
- **Coherencia.** La PD y la LGD del precio deben conciliarse con las de provisiones y capital.
- **Seguimiento.** Compara el RAROC prometido con el realizado por cosecha. Casi siempre la diferencia está en la mora o en los gastos.

## Errores comunes

1. **Subir la tasa a todos y quedarse con los clientes de mayor riesgo.**
2. **Elegir el corte que minimiza la mora.** El mínimo se logra no prestando.
3. **Olvidar el capital.** Dos segmentos con el mismo margen neto pueden tener RAROC muy distinto.
4. **Promediar el RAROC de los créditos** en lugar de dividir el resultado total entre el capital total.
5. **Usar la PD de los que llegan** para el precio de los que aceptan.
6. **Contar comisiones que el cliente no paga** o que la norma no permite.

## Práctica guiada

Encuentra el corte que maximiza el valor esperado y contrástalo con el corte por mora máxima.

1. Toma la cartera por tramos del código y agrega costo fijo de S/ 120 por crédito aprobado.
2. Recalcula valor, aprobación y mora por corte.
3. Impón una mora máxima de 4 % y mide cuánto valor se deja.
4. Cambia la LGD de 60 % a 50 % y a 70 %. ¿Cuánto se mueve el corte?
5. Escribe una recomendación de cinco líneas con un corte, su costo y su riesgo principal.

Quedó bien si puedes decir cuántos soles cuesta cada punto menos de mora cerca del corte elegido.

## Preguntas de entrevista técnica

**1. ¿Qué componentes tiene la tasa de un crédito?** Fondeo, operación, pérdida esperada y retorno del capital antes de impuestos. Los tres primeros son costos; el cuarto es lo que exige el accionista.

**2. Un segmento tiene RAROC de 12 % y la meta es 18 %. ¿Lo cierras?** Primero descompongo: si el problema es costo, lo automatizo; si es precio, pruebo elasticidad; si es riesgo, muevo el corte. Reviso también si aporta a cubrir costos fijos o trae clientes valiosos. Si nada alcanza, sí.

**3. ¿Por qué no poner la tasa que maximiza V(t) sin selección adversa?** Porque la PD de quienes aceptan sube con la tasa. El óptimo real está más abajo y el ingreso prometido no llega.

**4. ¿Cómo estimas la elasticidad?** Con experimentos de precio en grupos al azar. Con datos históricos la tasa se asignó según el riesgo, y la relación observada mezcla ambas cosas.

## Dónde profundizar en tu cuaderno

- Tus temas 7.13 (scorecard), 10.9 (pérdida esperada) y 10.10 (capital) son los insumos de este.
- Las fuentes de este cuaderno no tratan precio de créditos, según sus títulos. Conviene agregar a Thomas, *Consumer Credit Models: Pricing, Profit and Portfolios*, y a Phillips, *Pricing Credit Products*.

## Comprueba que lo entendiste

1. Calcula la tasa mínima con PD de 9 %, LGD de 65 % y capital de 11 %, con los demás datos del ejemplo.
2. Con esa tasa mínima, ¿qué harías si el tope legal fuera menor? Nombra dos salidas legítimas.
3. Con la tabla del corte, ¿cuánto valor cuesta pasar de una mora de 5,5 % a una de 2,7 %? ¿En qué situación lo aceptarías?
