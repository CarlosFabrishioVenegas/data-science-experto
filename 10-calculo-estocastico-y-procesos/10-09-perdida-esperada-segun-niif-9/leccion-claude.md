# Pérdida esperada según NIIF 9

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los puntos normativos van marcados con [verificar].

## La idea en una frase

La NIIF 9 pide reconocer hoy la pérdida que se espera mañana. Un crédito sano provisiona lo que puede perder en 12 meses; uno que empeoró de forma significativa, lo que puede perder en toda su vida.

## Intuición

Una cementera no espera a que el molino se rompa para guardar dinero para el repuesto. Cada mes aparta algo según lo que espera gastar. Si el molino empieza a vibrar, no aparta para un mes: aparta para toda la reparación que se viene.

Con los créditos la norma hace lo mismo en tres escalones. Al desembolsar, apartas la pérdida esperada del próximo año. Si el cliente muestra señales serias de deterioro, apartas la de toda la vida del crédito, aunque todavía pague. Si ya cayó, apartas lo que crees que no vas a recuperar.

El salto entre el primer y el segundo escalón es brusco. Por eso casi toda la discusión en un banco no es sobre la fórmula, sino sobre qué significa «empeoró de forma significativa».

## Definición formal

Para un crédito con vida restante de n periodos:

PE = Σₜ₌₁ⁿ PDₜ · LGDₜ · EADₜ · FDₜ

- PDₜ: PD marginal, la probabilidad de caer justo en t vista desde hoy.
- FDₜ: factor de descuento a la tasa de interés efectiva original.

| Etapa | Cuándo | Qué se provisiona | Intereses sobre |
|---|---|---|---|
| 1 | sin aumento significativo del riesgo | pérdida de 12 meses | valor bruto |
| 2 | aumento significativo desde el inicio | pérdida de por vida | valor bruto |
| 3 | con deterioro (default) | pérdida de por vida | valor neto de provisión |

Dos presunciones que se pueden refutar con evidencia: más de 30 días de atraso indica aumento significativo del riesgo, y más de 90 indica incumplimiento [verificar el texto aplicable].

«Pérdida de 12 meses» no son los flujos que faltarán en 12 meses. Es la pérdida total de los defaults que ocurran en los próximos 12 meses.

## Desarrollo paso a paso

**Paso 1. De PD condicional a marginal.** Sea hₜ la probabilidad de caer en t si llegó vigente:

PDₜ = hₜ · Πₛ<ₜ (1 − hₛ)

La PD acumulada es la suma de las marginales.

**Paso 2. De matrices de transición a PD.** Si P es la matriz anual con el default como estado absorbente, la PD acumulada a k años es la entrada (estado inicial, default) de Pᵏ. La marginal del año k es la diferencia entre Pᵏ y Pᵏ⁻¹.

**Paso 3. Exposición.** En un préstamo con cuotas, EADₜ es el saldo al momento del default, más intereses vencidos. En una línea, se agrega lo que se usará antes de caer.

**Paso 4. Descuento.** Se trae a hoy con la tasa efectiva original, porque la provisión forma parte del costo amortizado.

**Paso 5. Decidir el cambio de etapa.** Se compara el riesgo de hoy con el del origen, no contra un nivel fijo. Suelen combinarse tres criterios:

- cuantitativo: la PD de vida restante subió más de cierto múltiplo o cierta cantidad de puntos;
- cualitativo: reprogramación, alerta sectorial, lista de vigilancia;
- respaldo: 30 días de atraso.

El regreso a etapa 1 exige un periodo de observación, para evitar entradas y salidas cada mes.

**Paso 6. Escenarios.** Se calcula la pérdida completa en cada escenario y luego se promedia con sus pesos. Promediar primero la PD y calcular una sola pérdida da un número distinto cuando PD, LGD y etapa se mueven juntas.

**Paso 7. Ajustes posteriores.** Si algo relevante no está en los modelos (una sequía, un cambio legal), se agrega un ajuste con sustento, monto, responsable y fecha de salida.

## Ejemplo resuelto con números

Crédito de S/ 12 000 a 3 años, cuota anual, tasa efectiva de 15 %, LGD de 45 %.

1. Cuota = 12 000 · 0,15 / (1 − 1,15⁻³) = S/ 5 255,72.
2. Saldo al inicio de cada año: 12 000; 8 544,28; 4 570,19.
3. PD condicionales: 4 %, 5 % y 6 %.

| Año | PD marginal | LGD | EAD | Factor | Pérdida |
|---|---|---|---|---|---|
| 1 | 0,04000 | 0,45 | 12 000,00 | 0,8696 | 187,83 |
| 2 | 0,96 · 0,05 = 0,04800 | 0,45 | 8 544,28 | 0,7561 | 139,55 |
| 3 | 0,96 · 0,95 · 0,06 = 0,05472 | 0,45 | 4 570,19 | 0,6575 | 73,99 |

- **Etapa 1:** S/ 187,83 (1,6 % del saldo).
- **Etapa 2:** 187,83 + 139,55 + 73,99 = **S/ 401,37** (3,3 %).

El mismo cliente, con la misma PD, más que duplica su provisión solo por cambiar de etapa.

**Escenarios.** Multiplicando las PD por 1; 1,8 y 0,7, con pesos de 50 %, 30 % y 20 %:

| Escenario | Pérdida de por vida | Peso |
|---|---|---|
| Base | 401,37 | 0,5 |
| Adverso | 704,24 | 0,3 |
| Favorable | 283,66 | 0,2 |

Ponderada: **S/ 468,69**, 17 % más que la del escenario base.

**Con matriz de transición.** Estados: al día, con atraso, default. La PD acumulada a 1, 2 y 3 años es 3,0 %, 7,5 % y 12,2 % para quien está al día, y 25,0 %, 36,1 % y 42,0 % para quien tiene atraso. El riesgo del segundo se concentra al inicio; el del primero crece.

## En Python

```python
import numpy as np

# Crédito a 3 años con cuota anual constante
monto, tea, n, lgd = 12_000, 0.15, 3, 0.45
cuota = monto * tea / (1 - (1 + tea) ** -n)
saldos = [monto]
for _ in range(n - 1):
    saldos.append(saldos[-1] * (1 + tea) - cuota)
print("cuota:", round(cuota, 2), "| saldo al inicio de cada año:", np.round(saldos, 2))

pd_cond = np.array([0.04, 0.05, 0.06])                 # default en el año, dado que llegó vivo

def perdida(pdc):
    vivo = np.r_[1, np.cumprod(1 - pdc)[:-1]]
    marg = vivo * pdc                                  # PD marginal de cada año
    return marg, marg * lgd * np.array(saldos) / (1 + tea) ** np.arange(1, n + 1)

marg, pe = perdida(pd_cond)
print("PD marginal:", marg.round(5), "| PD de por vida:", marg.sum().round(5))
print("pérdida por año:", pe.round(2))
print(f"etapa 1 (12 meses): {pe[0]:.2f} | etapa 2 (por vida): {pe.sum():.2f}")

# Tres escenarios que multiplican la PD
total = 0
for nombre, f, w in (("base", 1.0, 0.5), ("adverso", 1.8, 0.3), ("favorable", 0.7, 0.2)):
    v = perdida(pd_cond * f)[1].sum(); total += w * v
    print(f"{nombre:9s} {v:.2f}")
print(f"pérdida ponderada en etapa 2: {total:.2f}")

# PD multiperiodo desde una matriz de transición anual
P = np.array([[0.90, 0.07, 0.03],                      # al día, con atraso, default
              [0.35, 0.40, 0.25],
              [0.00, 0.00, 1.00]])
ac = [np.linalg.matrix_power(P, k)[:2, 2] for k in (1, 2, 3)]
print("PD acumulada al día / con atraso:", np.round(ac, 4).tolist())
```

## Supuestos, casos límite y cómo diagnosticarlos

- **El default ocurre al final del año.** Con pagos mensuales conviene trabajar por mes: el saldo baja dentro del año. Mide la diferencia.
- **La matriz es estable y sin memoria.** Quien acaba de curarse recae más que quien siempre pagó. Si importa, agrega un estado «recién curado».
- **La vida es la contractual.** En tarjetas la vida de comportamiento puede superar la contractual [verificar el tratamiento]. El prepago la acorta.
- **El umbral de cambio de etapa discrimina.** Mide qué parte de los defaults pasó por etapa 2 antes de caer. Si la mayoría salta de 1 a 3, el criterio llega tarde. Si muchos entran a 2 y no caen, es ruidoso.
- **Los créditos de riesgo bajo.** La norma permite un tratamiento simplificado para riesgo crediticio bajo. Úsalo solo con sustento.

## Comparación con alternativas

| | NIIF 9 | Provisión regulatoria SBS | Capital IRB |
|---|---|---|---|
| Pregunta | ¿cuánto espero perder? | ¿cuál es el mínimo exigido? | ¿cuánto podría perder en un año extremo? |
| PD | actual y con escenarios | no usa: aplica tasas por categoría | promedio de largo plazo |
| Horizonte | 12 meses o vida | según días de atraso y categoría | 12 meses |
| LGD | actual | según garantía | de desaceleración |

En Perú los bancos aplican el reglamento de clasificación y provisiones de la SBS para sus estados regulatorios, y muchos calculan NIIF 9 para su matriz, inversionistas o gestión interna. Hay una propuesta de reforma de ese reglamento de 2026 [verificar el estado y la versión vigente antes de citarla].

## En minería y cemento

Las cuentas por cobrar comerciales usan una versión simplificada: pérdida de por vida desde el primer día con una matriz de tasas por tramo de atraso. Una cementera con 300 distribuidores puede construirla con tres años de facturas.

## En banca

- **Quién mira qué.** Finanzas mira el movimiento de un mes a otro. Riesgos mira cobertura por etapa. Auditoría mira sustento. Prepara una conciliación que explique cuánto cambió la provisión por volumen, por etapa, por parámetros y por escenarios.
- **Sensibilidad.** Publica cuánto cambia la provisión si el peso adverso sube 10 puntos o si la LGD sube 5.
- **Backtesting.** Compara la pérdida de 12 meses proyectada con la observada por segmento, y la PD por etapa con los defaults reales.
- **Coherencia.** Default, ventanas y segmentos deben coincidir entre PD, LGD y EAD.

## Errores comunes

1. **Descontar con una tasa distinta de la efectiva sin justificarlo.** Con una tasa menor la provisión sube y con una mayor baja, sin que cambie el riesgo.
2. **Sumar PD condicionales como si fueran marginales.** 4 % + 5 % + 6 % = 15 %, pero la acumulada es 14,27 %.
3. **Usar el saldo de hoy en todos los años.** Sobrestima en préstamos con cuotas.
4. **Comparar la PD de hoy con un nivel fijo** en lugar de compararla con la del origen.
5. **Promediar la macro y calcular una vez.** Esconde la no linealidad.
6. **Ajustes manuales eternos.** Si el ajuste lleva tres años, debería ser parte del modelo.

## Práctica guiada

Arma en una hoja la pérdida de por vida de un crédito a 36 meses con tres escenarios.

1. Genera el cronograma mensual de S/ 10 000 a 24 % de tasa efectiva anual.
2. Convierte las PD anuales de 4 %, 5 % y 6 % en riesgos mensuales: h = 1 − (1 − PD)^(1/12).
3. Calcula PD marginal, saldo, factor de descuento y pérdida por mes.
4. Suma 12 meses y vida completa. Compara con el cálculo anual.
5. Repite con PD multiplicadas por 1,8 y 0,7 y pondera.
6. Agrega prepago de 1,5 % mensual y mide cuánto baja la pérdida de por vida.

Quedó bien si la PD acumulada mensual a 12 meses reproduce el 4 % y si puedes explicar cada diferencia con el cálculo anual.

## Preguntas de entrevista técnica

**1. ¿Qué es la pérdida de 12 meses?** La pérdida de toda la vida causada por defaults que ocurran en los próximos 12 meses. No es el dinero que faltará en ese año.

**2. ¿Por qué comparar con el origen y no con un umbral absoluto?** Porque el precio ya cubría el riesgo inicial. Lo que la norma reconoce es el deterioro no previsto en ese precio.

**3. La provisión subió 20 % en el mes. ¿Cómo lo explicas?** Descompongo: cartera nueva, migración entre etapas, cambio de parámetros, cambio de escenarios y ajustes. Muestro el monto de cada uno.

**4. ¿Cómo sabes si tu criterio de etapa 2 es bueno?** Mido qué parte de los defaults estuvo antes en etapa 2, con cuánta anticipación y cuántos de los que entraron no cayeron.

## Dónde profundizar en tu cuaderno

- *163 - Stochastic Processes (2011) - Richard F. Bass*: por su título, para la base de procesos.
- Tu tema 2.7, Cadenas de Markov, sostiene el paso de matrices a PD.
- Conviene agregar el texto de la NIIF 9 (sección de deterioro) y a Bellini, *IFRS 9 and CECL Credit Risk Modelling and Validation*.

## Comprueba que lo entendiste

1. Recalcula las etapas 1 y 2 del ejemplo con LGD de 60 %. ¿Qué cambió y qué no?
2. Con la matriz del código, ¿cuál es la PD marginal del segundo año para quien está al día?
3. Un crédito nació con PD de 6 % y hoy tiene 7 %. Otro nació con 0,5 % y hoy tiene 3 %. ¿Cuál pasarías a etapa 2 y cómo lo sustentas?
