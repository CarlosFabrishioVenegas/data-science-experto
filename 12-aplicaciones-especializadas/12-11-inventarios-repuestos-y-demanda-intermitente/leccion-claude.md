# Inventarios, repuestos y demanda intermitente

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Guardar cuesta y no tener cuesta más, pero no siempre. La política correcta sale de comparar los dos costos artículo por artículo, con una demanda que en repuestos casi siempre es cero.

## Intuición

En tu casa guardas arroz y un fusible. El arroz se gasta todos los días: basta saber cuánto comes y cuánto demora ir a comprar. El fusible lleva tres años en un cajón. ¿Fue mala compra? No. Cuesta dos soles y sin él te quedas sin luz un domingo.

Un almacén de planta tiene miles de «arroces» y miles de «fusibles». Las fórmulas del curso de operaciones se hicieron para el arroz. Con los fusibles fallan, porque la demanda es cero, cero, cero, dos, cero, cero.

Y hay un tercer actor que casi todos olvidan: el proveedor que promete 30 días y a veces trae en 50.

## Definición formal

**Lote económico:** Q = √(2·A·K/h). A es la demanda anual, K el costo de pedir y h el costo de guardar una unidad por año.

**Punto de pedido:** s = demanda media durante el plazo + stock de seguridad.

**Stock de seguridad con plazo variable:** SS = z·√(L·σ_d² + d²·σ_L²). El segundo término es la culpa del proveedor.

**Políticas.** (s, Q): al llegar a s, pide Q. (R, S): cada R días completa hasta S. Para repuestos caros y lentos: tener S y reponer de uno en uno.

**Demanda intermitente.** Croston separa el tamaño del pedido y el tiempo entre pedidos. **SBA** le corrige un sesgo hacia arriba. **TSB** actualiza la probabilidad cada mes y así detecta lo obsoleto.

**Repuesto con Poisson:** si se piden λ unidades durante el plazo, la probabilidad de que S alcancen es P(X ≤ S).

**Cuánto tener:** subir S mientras el quiebre evitado valga más que guardar una unidad más.

## Desarrollo paso a paso

**Paso 1. Limpiar el maestro.** Códigos duplicados, unidades distintas, repuestos de equipos dados de baja. Suele ser la mitad del ahorro.

**Paso 2. Clasificar en dos ejes.** ABC por valor consumido; XYZ por regularidad. Un repuesto crítico es una tercera dimensión: lo decide mantenimiento.

**Paso 3. Medir el plazo real** de cada proveedor, con su variación. Está en las fechas de las órdenes de compra.

**Paso 4. Elegir el modelo por tipo.** Regular: normal y (s, Q). Intermitente: Poisson o conteos. Único y caro: análisis de riesgo caso por caso.

**Paso 5. Poner precio al quiebre.** Horas de parada por margen, probabilidad de conseguirlo prestado, compra urgente.

**Paso 6. Calcular S por artículo** y sumar el capital. Si no alcanza el presupuesto, recorta donde menos riesgo compras por sol.

**Paso 7. Simular** la política con la historia antes de soltarla.

**Paso 8. Revisar cada trimestre,** sobre todo lo que nunca se movió.

## Ejemplo resuelto con números

**A mano: cuerpos moledores.** Consumo de 9 ± 2 t por día; el proveedor tarda 30 ± 8 días; servicio de 95 % (z = 1,645).

- Con plazo fijo: SS = 1,645·√30·2 = **18 t**.
- Con plazo variable: SS = 1,645·√(30·4 + 81·64) = **120 t**.
- Punto de pedido = 270 + 120 = 390 t.

El 98 % de la incertidumbre viene del proveedor y no del consumo. Mejor que comprar más bolas es conseguir un contrato con entregas puntuales.

**Pronosticar 200 repuestos intermitentes:**

| Método | Error absoluto (MAE) | Error contra la tasa futura | Sesgo |
|---|---|---|---|
| **Decir siempre cero** | **0,274** | 0,412 | −0,274 |
| Último mes | 0,384 | 0,607 | −0,049 |
| Promedio de 60 meses | 0,413 | **0,173** | +0,002 |
| Croston | 0,421 | 0,183 | +0,016 |
| SBA | 0,413 | 0,180 | +0,001 |
| TSB | 0,431 | 0,211 | +0,028 |

Lee la primera fila con cuidado. **Con el error absoluto gana quien predice cero**, y con ese pronóstico jamás comprarías nada. La métrica está mal elegida, no el método. En estos datos, sin tendencia, el promedio simple iguala a Croston: lo sofisticado paga cuando la demanda cambia.

**¿Cuántos tener?** Repuesto con dos pedidos al año y cuatro meses de entrega, λ = 0,67:

| S | Probabilidad de que alcance |
|---|---|
| 0 | 51,3 % |
| 1 | 85,6 % |
| 2 | 97,0 % |
| 3 | 99,5 % |

La fórmula normal al 95 % pide 3. Con 2 ya tienes 97 %.

**La política para los 200:**

| Regla | Capital | Faltantes por año | Costo total por año |
|---|---|---|---|
| Dos de cada uno | US$ 1,38 M | 1,46 M | 1,76 M |
| Normal al 95 % para todos | 2,17 M | 0,17 M | 0,65 M |
| **Por costo de cada uno** | **1,59 M** | **0,15 M** | **0,50 M** |

La tercera regla inmoviliza US$ 580 mil menos que la segunda **y** tiene menos faltantes. Lo logra dejando sin stock el 10 % de los artículos, los que cuestan mucho y duelen poco, y cargando los que duelen. Un nivel de servicio igual para todos es cómodo y caro.

## En Python

```python
import numpy as np
from scipy.stats import norm, poisson
rng = np.random.default_rng(14)

# 1. A mano: cuerpos moledores. Demanda diaria 9 ± 2 t; el proveedor tarda 30 ± 8 días
d, sd, L, sL = 9, 2, 30, 8; z = norm.ppf(0.95)
s1, s2 = np.sqrt(L)*sd, np.sqrt(L*sd**2 + d**2*sL**2); Q = np.sqrt(2*d*365*900/(0.22*3600))
print(f"stock de seguridad con plazo fijo {z*s1:.0f} t; con plazo variable {z*s2:.0f} t; punto de pedido "
      f"{d*L + z*s2:.0f} t; lote económico {Q:.0f} t")

# 2. Demanda intermitente: 200 repuestos, 60 meses para aprender y 36 para juzgar
n, H, P = 200, 60, 36
p = rng.beta(1.3, 7, n); tam = 1 + rng.poisson(0.7, n)           # probabilidad mensual de pedido y tamaño medio
D = rng.binomial(1, p[:, None], (n, H + P))*(1 + rng.poisson((tam - 1)[:, None], (n, H + P)))
def croston(x, a=0.1, metodo="croston"):
    """Separa tamaño y frecuencia. SBA corrige el sesgo; TSB actualiza la probabilidad todos los meses."""
    pos = np.flatnonzero(x)
    if len(pos) == 0: return 0.0
    s, k, q, pr = x[pos].mean(), len(x)/len(pos), 1, len(pos)/len(x)
    for v in x:
        if metodo == "tsb": pr += a*((v > 0) - pr); s += a*(v - s) if v > 0 else 0
        elif v > 0: s += a*(v - s); k += a*(q - k); q = 1
        else: q += 1
    return s*pr if metodo == "tsb" else s/k*(1 - a/2 if metodo == "sba" else 1)
prox = D[:, H:]; real = prox.mean(1)
pron = {"cero siempre": np.zeros(n), "último mes": D[:, H - 1]*1.0, "promedio de 60 meses": D[:, :H].mean(1),
        **{m: np.array([croston(x, metodo=m) for x in D[:, :H]]) for m in ("croston", "sba", "tsb")}}
for q, f in pron.items():
    print(f"{q:21s} MAE {np.abs(prox - f[:, None]).mean():.3f} · error contra la tasa futura "
          f"{np.sqrt(np.mean((f - real)**2)):.3f} · sesgo {f.mean() - real.mean():+.3f}")

# 3. ¿Cuántos guardar? Repuesto con dos pedidos al año y cuatro meses de entrega
lam = 2*4/12
print("alcanza con S unidades:", {S: f"{poisson.cdf(S, lam):.1%}" for S in range(5)},
      f"· fórmula normal al 95 %: {np.ceil(lam + z*np.sqrt(lam)):.0f}")

# 4. Política para los 200: precio, plazo y costo de no tenerlo distintos en cada uno
precio = np.exp(rng.normal(7.6, 1.1, n)); plazo = rng.integers(1, 9, n)          # US$ y meses
quiebre = np.exp(rng.normal(8.2, 1.5, n))        # US$ por cada pedido que no se atiende
tasa = np.maximum(D[:, :H].mean(1), 0.5/H); pl = tasa*plazo
falta = lambda S, m: sum(poisson.sf(k, m) for k in range(int(S), int(S) + 40))   # faltante esperado por plazo
def evalua(S):                                   # se juzga con la tasa verdadera, no con la estimada
    m = p*tam*plazo; f = np.array([falta(a, b) for a, b in zip(S, m)])
    cap = (S*precio).sum(); q = (f*12/plazo*quiebre).sum(); return cap, q, 0.22*cap + q
def optimo(i):                                   # recorre S hasta que una unidad más ya no se paga
    c = [0.22*S*precio[i] + falta(S, pl[i])*12/plazo[i]*quiebre[i] for S in range(25)]; return int(np.argmin(c))
def reglas():
    yield "dos de cada uno", np.full(n, 2)
    yield "normal al 95 % para todos", np.ceil(pl + z*np.sqrt(pl)).astype(int)
    yield "por costo de cada uno", np.array([optimo(i) for i in range(n)])
for q, S in reglas():
    a, b, c = evalua(S); print(f"{q:26s} capital {a/1e3:5.0f} mil US$ · faltantes {b/1e3:4.0f} mil al año · "
                               f"costo total {c/1e3:4.0f} mil · sin stock {np.mean(S == 0):.0%}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Demandas independientes.** Una parada mayor pide veinte repuestos a la vez. Trátala como demanda programada, fuera de la estadística.
- **El costo de quiebre es estimado.** Prueba con la mitad y el doble. Si S no cambia, no discutas más la cifra.
- **Historial censurado.** Si no había stock, la demanda registrada es menor que la real.
- **Repuestos reparables.** El que vuelve del taller también es inventario: cuenta el ciclo completo.
- **Nunca se pidió.** Cero pedidos en cinco años no es tasa cero. El código usa medio pedido como piso.

## Comparación con alternativas

| Situación | Herramienta |
|---|---|
| Consumo diario y estable | lote económico y punto de pedido |
| Compra única por temporada | vendedor de periódicos |
| Demanda intermitente | Croston, SBA, TSB, Poisson |
| Pocos datos y muchos artículos | modelo jerárquico (tema 5.6) |
| Fallas que se pueden anticipar | mantenimiento predictivo (12.1) |
| Varios almacenes | modelos de varios escalones |

## En minería y cemento

- **Repuestos estratégicos.** Un motor de molino o un reductor cuestan millones y tardan casi un año. La decisión es de riesgo: compartir con otra planta, contrato de reserva o tenerlo.
- **Consumibles grandes:** bolas, forros, reactivos, explosivos. Ahí manda el plazo.
- **Unir con confiabilidad.** Si la Weibull dice desgaste (tema 12.9), la demanda del repuesto se programa y casi no hace falta stock de seguridad.
- **Seguimiento de compras.** Una tabla de órdenes con fecha prometida y fecha de llegada ya permite calcular σ_L. Es el dato que más mueve el resultado.

## En banca

La caja de una agencia o de un cajero es un inventario: guardar efectivo cuesta el rendimiento perdido y quedarse sin él cuesta clientes. Y los eventos de pérdida operativa son demanda intermitente: meses en cero y de pronto uno grande.

## Errores comunes

1. **Usar la fórmula normal con repuestos que se piden dos veces al año.**
2. **Olvidar la variación del plazo de entrega.**
3. **Elegir el pronóstico por MAE** cuando la demanda es casi toda ceros.
4. **Fijar el mismo nivel de servicio** para una empaquetadura y un motor.
5. **Medir solo el capital inmovilizado** y premiar al almacén que deja sin repuestos a la planta.

## Práctica guiada

Define la política de 200 repuestos de planta y calcula el capital inmovilizado y el riesgo de quiebre.

1. Corre el código y baja la variación del plazo de 8 a 3 días. ¿Cuánto cae el stock de seguridad?
2. Haz que 20 repuestos queden obsoletos a mitad de la historia. ¿Quién lo nota primero, Croston o TSB?
3. Limita el capital a US$ 1,2 millones y decide qué recortar.
4. Multiplica por dos y divide por dos el costo de quiebre. ¿Cuántos S cambian?
5. Arma la tabla para la reunión: diez artículos que suben, diez que bajan y por qué.

Quedó bien si mantenimiento y finanzas pueden discutir sobre la misma tabla.

## Preguntas de entrevista técnica

**1. ¿Por qué Croston y no un promedio móvil?** Porque separa cuánto se pide de cada cuánto. Si nada cambia, un promedio largo hace casi lo mismo.

**2. ¿Qué domina el stock de seguridad?** Depende: calculo L·σ_d² y d²·σ_L² por separado. En compras importadas suele mandar el plazo.

**3. ¿Qué nivel de servicio recomiendas?** Ninguno fijo. Sale del cociente entre el costo de quedarse sin stock y el de guardar.

**4. ¿Qué haces con un repuesto que nunca se movió?** Reviso si el equipo existe, si es crítico y si se consigue rápido. Con eso decido: guardar, compartir o vender.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Silver, Pyke y Thomas, *Inventory and Production Management in Supply Chains*.
- La vida de los componentes está en el tema 12.9 y el pronóstico probabilístico en el 9.9.

## Comprueba que lo entendiste

1. Consumo de 5 ± 1 por día y plazo de 20 ± 5 días. ¿Stock de seguridad al 95 %?
2. ¿Por qué el pronóstico «siempre cero» puede ganar en MAE?
3. Tienes presupuesto para una sola unidad más. ¿En qué artículo la pones?
