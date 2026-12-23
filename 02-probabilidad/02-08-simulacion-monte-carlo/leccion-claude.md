# Simulación Monte Carlo

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Cuando una cuenta es demasiado difícil, se sortea muchas veces y se promedia. El resultado siempre lleva un error, y ese error se puede calcular y reducir sin gastar más.

## Intuición

Quieres saber el área de un charco con forma rara dentro de un patio de 20 m². Tiras 1 000 piedritas al azar y 300 caen en el agua. El charco mide unos 6 m². Nadie resolvió una integral.

¿Y si tiras otras 1 000? Saldrán 287 o 312. Con 100 000 piedritas la respuesta se mueve menos. Pero hay un detalle incómodo: para que el error baje a la mitad necesitas **cuatro** veces más piedras, no dos.

Ahora imagina que buscas una moneda en ese patio. Tirando piedras al azar casi ninguna le da. Mejor apuntas a la zona donde crees que está y después descuentas que hiciste trampa al apuntar. Eso es el muestreo por importancia, y es la única forma razonable de medir algo que pasa una vez en mil.

## Definición formal

**Estimador:** para E[g(X)], sortea X₁, …, Xₙ y promedia: ĝ = Σg(Xᵢ)/n.

**Error estándar:** s/√n, con s la desviación de los g(Xᵢ). Para una probabilidad: √(p(1 − p)/n).

**Cuántas simulaciones:** n = (1,96·s/e)² para un margen e.

**Cómo sortear:**

- **Transformada inversa:** X = F⁻¹(U), con U uniforme entre 0 y 1.
- **Aceptación-rechazo:** sortea de una distribución fácil y acepta con probabilidad proporcional a la densidad que quieres.

**Reducir la varianza con el mismo presupuesto:**

- **Antitéticas:** por cada Z, usa también −Z.
- **Variable de control:** ĝ − β(C − E[c]), con c algo parecido a g, C su promedio simulado y E[c] el verdadero, que **sí** conoces.
- **Estratificación:** un sorteo en cada franja de la distribución.
- **Importancia:** sortea de otra densidad q y pesa cada caso por f/q.
- **Sucesiones cuasialeatorias (Sobol):** puntos repartidos con regularidad y no al azar.

## Desarrollo paso a paso

**Paso 1. Escribir qué se quiere:** una media, una probabilidad o un cuantil. Cada una pide un número distinto de simulaciones.

**Paso 2. Fijar la semilla** y anotarla con la versión de la librería.

**Paso 3. Piloto de 1 000.** Da s, y con s calculas cuántas necesitas.

**Paso 4. Validar contra un caso con respuesta conocida.** Si tu simulador no acierta donde hay fórmula, no lo creas donde no la hay.

**Paso 5. Buscar una variable de control.** Es la reducción más barata: casi siempre hay una versión simple del problema que se resuelve a mano.

**Paso 6. Si el evento es raro,** muestreo por importancia, moviendo los sorteos hacia la zona mala.

**Paso 7. Reportar estimación ± margen,** número de simulaciones y semilla.

## Ejemplo resuelto con números

**A mano, cuántas necesito.** La probabilidad ronda 13,6 % y quieres un margen de ± 0,1 puntos:

n = (1,96/0,001)² × 0,1363 × 0,8637 ≈ **452 000**

**El error baja despacio:**

| Simulaciones | Estimación |
|---|---|
| 1 000 | 0,117 ± 0,020 |
| 10 000 | 0,139 ± 0,007 |
| 100 000 | 0,137 ± 0,002 |
| 1 000 000 | 0,1363 ± 0,0007 |

Mil veces más trabajo, 30 veces más precisión.

**Transformada inversa a mano.** Una espera exponencial de media 2: X = −2·ln(1 − U). Con U = 0,5 sale 1,39; con U = 0,9, 4,61. Un número entre 0 y 1 se volvió una espera.

**El mismo presupuesto, distinto error.** Una opción cuyo valor exacto es 10,451, con 20 000 simulaciones:

| Método | Error típico | Equivale a multiplicar las simulaciones por |
|---|---|---|
| Simple | 0,105 | 1 |
| Antitéticas | 0,076 | 2 |
| Variable de control | 0,040 | **7** |
| Estratificada | 0,0005 | unas 41 000 |
| Sobol | 0,0006 | unas 28 000 |

Los dos últimos parecen magia. Aquí hay **una sola** fuente de azar y se puede barrer entera. Con 50 factores la ventaja se encoge mucho. La variable de control, en cambio, aguanta bien.

**El evento raro.** 1 000 créditos con PD de 1 % y correlación de 0,15. ¿Probabilidad de más de 120 defaults? Es 0,07 %: una vez cada 1 400 años.

| Método | Presupuesto | Error relativo |
|---|---|---|
| Simple | 20 000 | **26 %** |
| Importancia | 20 000 | **1,5 %** |

En 20 000 economías sorteadas al azar solo unas 14 son así de malas: con 14 casos no se estima nada. El segundo método sortea **a propósito** economías malas, con el factor centrado en −3,3 y no en 0, y le da a cada una su peso real, que es diminuto. Para igualarlo a fuerza bruta harían falta millones.

**El cuantil 99,9 %,** el del capital regulatorio: con 20 000 simulaciones sale entre **103 y 120** defaults según la semilla. Un informe que diga «118» sin margen está reportando ruido.

## En Python

```python
import numpy as np
from scipy.stats import norm, qmc
rng = np.random.default_rng(20)                  # semilla fija: el informe se puede repetir

# 1. Error de una simulación: probabilidad de perder más de 8 cuando la pérdida depende de tres factores
def perdida(z): return 5*z[..., 0] + 3*np.maximum(z[..., 1], 0)**2 + 2*z[..., 2]
print("n, estimación ± 1,96 errores estándar:")
for n in (1_000, 10_000, 100_000, 1_000_000):
    p = np.mean(perdida(rng.normal(size=(n, 3))) > 8)
    print(f"  {n:9,d}  {p:.4f} ± {1.96*np.sqrt(p*(1 - p)/n):.4f}")
print(f"para llegar a ± 0,001 hacen falta {(1.96/.001)**2*p*(1 - p):,.0f} simulaciones")

# 2. Transformada inversa y aceptación-rechazo
u = np.array([.1, .5, .9]); print("exponencial de media 2 con u = 0.1, 0.5 y 0.9:", (-2*np.log(1 - u)).round(2))
x, v = rng.random(100_000), rng.random(100_000); ok = v < 4*x*(1 - x)            # densidad 6x(1 − x), tope 1,5
print(f"aceptación-rechazo para una beta(2, 2): se acepta {ok.mean():.1%}, media {x[ok].mean():.3f}")

# 3. Reducir la varianza: una opción de compra a un año (S = K = 100, volatilidad 20 %, tasa 5 %)
S0, K, r, s, n = 100., 100., .05, .20, 20_000
d1 = (np.log(S0/K) + (r + s*s/2))/s; exacto = S0*norm.cdf(d1) - K*np.exp(-r)*norm.cdf(d1 - s)
hoy = lambda z: S0*np.exp(-s*s/2 + s*z); pago = lambda z: np.maximum(hoy(z) - K*np.exp(-r), 0)
def simple(): return pago(rng.normal(size=n)).mean()
def antiteticas(): h = rng.normal(size=n//2); return (pago(h) + pago(-h)).mean()/2
def control():                                   # se sabe que el precio descontado promedia 100
    z = rng.normal(size=n); a, c = pago(z), hoy(z); return a.mean() - np.cov(a, c)[0, 1]/c.var()*(c.mean() - S0)
def estratos(): return pago(norm.ppf((np.arange(n) + rng.random(n))/n)).mean()   # un punto en cada estrato
def sobol(): return pago(norm.ppf(qmc.Sobol(1, seed=rng).random(2**14)[:, 0].clip(1e-12, 1 - 1e-12))).mean()
R = {f.__name__: np.array([f() for _ in range(300)]) for f in (simple, antiteticas, control, estratos, sobol)}
print(f"valor exacto {exacto:.3f}. Con 20 000 simulaciones, repetido 300 veces:")
for q, e in R.items():
    veces = (R["simple"].std()/e.std())**2
    print(f"  {q:12s} media {e.mean():.3f}, error típico {e.std():.4f}, vale por {veces:,.0f} veces más")

# 4. Pérdida extrema de una cartera: 1 000 créditos iguales, PD 1 %, correlación 0,15 (Vasicek)
PD, RHO, M = .01, .15, 1000; k = norm.ppf(PD)
def defaults(f): return rng.binomial(M, norm.cdf((k - np.sqrt(RHO)*f)/np.sqrt(1 - RHO)))
def cola(n, mu, x=120):                          # sortea economías con media mu y corrige con su peso
    f = rng.normal(mu, 1, n); return np.mean((defaults(f) > x)*np.exp(-mu*f + mu*mu/2))
real = np.mean([cola(400_000, -3.3) for _ in range(10)]); print(f"P(más de 120 defaults) ≈ {real:.2e}")
for q, mu in (("simple", 0), ("importancia", -3.3)):
    v = np.array([cola(20_000, mu) for _ in range(300)])
    print(f"  {q:12s} 20 000 simulaciones: media {v.mean():.2e}, error relativo {v.std()/real:.1%}")
print(f"para un error relativo de 10 % la simple necesita {(1 - real)/real/.1**2:,.0f} simulaciones")
Q = [np.quantile(defaults(rng.normal(size=20_000)), .999) for _ in range(300)]
print("cuantil 99,9 % con 20 000 simulaciones: 9 de cada 10 veces, entre", np.quantile(Q, [.05, .95]).round())
```

## Supuestos, casos límite y cómo diagnosticarlos

- **El modelo es correcto.** Monte Carlo reduce el error de la cuenta, no el del modelo. Un millón de simulaciones con la correlación equivocada da un número equivocado y muy preciso.
- **La varianza existe.** Con colas muy pesadas, el promedio no se estabiliza nunca. Grafica el promedio acumulado: si da saltos, sospecha.
- **Importancia mal elegida.** Si unos pocos pesos dominan, el error reportado miente. Mira (Σw)²/Σw², que cuenta cuántos casos valen de verdad.
- **Varios procesos en paralelo con la misma semilla** repiten los mismos sorteos. Usa `SeedSequence.spawn` para darle una a cada uno.
- **Dependencia.** Sortear factores independientes cuando no lo son subestima la cola.

## Comparación con alternativas

| Método | Conviene |
|---|---|
| Fórmula cerrada | cuando existe |
| Integración numérica | hasta 3 o 4 dimensiones |
| **Monte Carlo** | muchas dimensiones, reglas complicadas |
| Bootstrap (3.7) | incertidumbre de una métrica con datos |
| MCMC (3.8) | cuando no se puede sortear directo |

## En minería y cemento

- **Plan de minado.** Simulaciones condicionales de la ley: muchos yacimientos posibles, todos compatibles con los sondajes, y el plan se evalúa en cada uno (tema 12.6).
- **Flota y chancado.** Tiempos de ciclo y fallas sorteados para saber si el chancador se queda sin mineral (tema 12.7).
- **VAN de un proyecto.** Precio, ley y costo con su rango y su **correlación**: si la sueltas, la distribución sale angosta.

## En banca

- **Capital y concentración.** La cola de una cartera con pocos deudores grandes no tiene fórmula cómoda.
- **ALM.** Sendas de tasas para valorar opciones de prepago y depósitos sin vencimiento. Las mismas sendas para comparar dos estrategias: es la versión financiera de comparar en pares.
- **Qué revisa un validador:** semilla y versión, número de sendas justificado, convergencia mostrada, prueba contra un caso con fórmula y martingala (el valor promedio descontado del bono debe dar su precio de hoy).

## Errores comunes

1. **Aumentar simulaciones** sin calcular el error.
2. **No fijar ni reportar la semilla.**
3. **Confundir error de simulación con error del modelo.**
4. **Estimar un 99,9 %** con unas cuantas observaciones en la cola.
5. **Olvidar los pesos** en el muestreo por importancia.
6. **Elegir la semilla** que da el resultado más bonito.

## Práctica guiada

Estima una pérdida extrema de cartera con Monte Carlo simple y con importancia, al mismo presupuesto.

1. Corre el código y cambia la media del sorteo a −1, −2 y −5. ¿Dónde es menor el error?
2. Agrega el tamaño muestral efectivo de los pesos y mira qué pasa con −5.
3. Haz la cartera desigual: 10 créditos que pesan 100 veces más. ¿Cuánto crece la cola?
4. Escribe la prueba del paso 4: PD de 1 % con correlación 0 debe dar una binomial.
5. Redacta el párrafo de resultados con margen, número de simulaciones y semilla.

Quedó bien si puedes decir cuántas simulaciones necesitas **antes** de correrlas.

## Preguntas de entrevista técnica

**1. ¿Cómo baja el error de Monte Carlo?** Como 1/√n, sin importar el número de dimensiones. Para la mitad del error, cuatro veces más simulaciones.

**2. ¿Qué es una variable de control?** Algo correlacionado con lo que estimo y cuyo promedio conozco. Uso su error para corregir el mío.

**3. ¿Cuándo usas muestreo por importancia?** Con eventos raros. Sorteo donde ocurren y corrijo con la razón de densidades.

**4. ¿Cómo validas un simulador?** Con un caso de respuesta conocida, convergencia, semilla repetible y una segunda implementación.

## Dónde profundizar en tu cuaderno

- *67- Probability Theory in Finance (2013) - Sean Dineen*, en tu cuaderno 02: por su título, para la probabilidad que hay detrás de la valoración.
- Conviene agregar: Glasserman, *Monte Carlo Methods in Financial Engineering*; Owen, *Monte Carlo theory, methods and examples* (disponible en la web del autor).

## Comprueba que lo entendiste

1. Tienes un margen de ± 4 con 5 000 simulaciones. ¿Cuántas necesitas para ± 1?
2. ¿Por qué sortear economías malas a propósito no exagera la pérdida estimada?
3. Un informe dice «VaR 99,9 % = 118, con 20 000 simulaciones». ¿Qué le pides?
