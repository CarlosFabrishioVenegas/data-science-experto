# Simular el circuito: molienda, ciclones y flotación

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Un simulador de circuito es un balance de masa por tamaños con dos piezas: cómo rompe el molino y cómo separa el ciclón. Sirve para probar un cambio antes de hacerlo, solo cerca de donde se calibró.

## Intuición

Un molinillo de café con colador encima: lo que pasa el colador sale, lo que no pasa vuelve a moler. Si echas más café por minuto, cada grano pasa menos tiempo adentro, sale más grueso y vuelve más. Llega un momento en que casi todo lo que mueles ya lo habías molido.

Esa parte que vuelve se llama **carga circulante**. El café que te sirves puede verse casi igual mientras por dentro el molinillo está al límite.

## Definición formal

Se divide el mineral en clases de tamaño. Para la clase *i* en un tanque mezclado:

**salida = entrada + lo que llega roto de clases más gruesas − lo que se rompe**

pᵢ = fᵢ + τ · Σ bᵢⱼ Sⱼ pⱼ − τ · Sᵢ pᵢ

- **S (selección):** qué tan rápido se rompe cada tamaño, en 1/h.
- **b (fractura):** en qué tamaños cae lo que se rompió.
- **τ:** tiempo adentro = toneladas dentro del molino / flujo.

**Ciclón.** La curva de partición dice qué fracción de cada tamaño vuelve al molino:

E(d) = corto + (1 − corto) · (1 − e^(−0,693 (d/d50)^m))

*corto* es lo que vuelve sin clasificarse, arrastrado por el agua. Descontando eso, *d50* es el tamaño que se reparte mitad y mitad, y *m* dice qué tan nítido es el corte.

**P80:** malla por la que pasa 80 % del producto.

## Desarrollo paso a paso

**Paso 1. Muestrear el circuito** estable, al menos una hora: alimento, descarga, fondo y rebose de ciclones. Sin un buen muestreo, no hay modelo (tema 12.17).

**Paso 2. Reconciliar** los datos para que la masa cierre en cada tamaño (tema 12.21).

**Paso 3. Partir de valores conocidos.** La fractura se toma del laboratorio o de una biblioteca. No se ajusta todo a la vez.

**Paso 4. Calibrar pocos parámetros:** la velocidad de rotura y el corte del ciclón.

**Paso 5. Probar en otro muestreo,** con otro tonelaje. Si solo acierta donde se calibró, todavía no sirve.

**Paso 6. Simular el cambio** y mirar todo: P80, carga circulante, bombas, agua y potencia.

**Paso 7. Llevarlo a flotación:** recuperación por tamaño y tiempo de residencia.

**Paso 8. Confirmar en planta** con una prueba (tema 4.15).

## Ejemplo resuelto con números

**Carga circulante a mano.** Por la malla de 146 µm pasa 74,7 % del rebose, 30,0 % del alimento del ciclón y 13,8 % del fondo.

Retorno = (74,7 − 30,0) / (30,0 − 13,8) = 44,7 / 16,2 = **2,76**. Por cada tonelada que sale, 2,76 vuelven. Con 2 200 t/h son 6 070 t/h.

**Por qué más tonelaje sale más grueso.** Una sola clase con S = 60 por hora y un minuto adentro: S · τ = 1. Con 100 t/h de gruesos quedan 100 / (1 + 1) = 50. Con 10 % más de flujo el tiempo baja a 0,909 min: 110 / 1,909 = 57,6. Los gruesos subieron 15 % con 10 % más de alimento.

**La planta verdadera en tres escenarios:**

| Escenario | P80, µm | Retorno, t/h |
|---|---|---|
| 2 200 t/h | 165 | 6 070 |
| 2 420 t/h | 179 | 7 154 |
| 2 200 t/h, mineral 15 % más duro | 183 | 7 217 |

**Cuánto se equivoca cada calibración.** Error típico al repetir 15 veces el muestreo, con mallas de ±1 punto y retorno de ±5 %:

| Calibración | P80 a 2 200 | Retorno a 2 200 | P80 a 2 420 | Retorno a 2 420 |
|---|---|---|---|---|
| 2 parámetros, 1 muestreo | 1,7 | 235 | 1,7 | **643** |
| 6 parámetros, 1 muestreo | 2,3 | 271 | 2,8 | 444 |
| **6 parámetros, 3 muestreos** | 0,9 | 138 | 1,3 | **174** |

- El P80 sale bien con casi cualquier calibración. La carga que vuelve, no. Y es la que decide si alcanzan las bombas.
- Con un solo muestreo, seis parámetros no mejoran ni el punto donde se calibró: hay más perillas que información.
- Lo que arregla el modelo son **más muestreos a distinto tonelaje**, no más parámetros.

**¿Conviene subir 10 % el tonelaje?**

| Escenario | Recuperación | Cobre, t/h |
|---|---|---|
| 2 200 t/h | 82,5 % | 10,89 |
| 2 420 t/h | 78,8 % | 11,45 |
| 2 200 t/h, más duro | 80,7 % | 10,65 |

Con 10 % más de mineral sale solo **5 % más de cobre**. De los 3,7 puntos que se pierden, 1,4 vienen del grano más grueso y 2,3 de estar menos tiempo en las celdas. Si la mina tiene mineral de sobra, conviene. Si el mineral es lo escaso, se está botando.

## En Python

```python
import numpy as np
from scipy.optimize import least_squares
rng = np.random.default_rng(6)
# ---------- tamices en raíz de 2 desde 13,2 mm; la última clase es lo que pasa la malla más fina ----------
N = 20; x = 13_200/np.sqrt(2)**np.arange(N); abajo = np.append(x[1:], x[-1]/3); g = np.sqrt(x*abajo)      # µm
paso = lambda p: 1 - np.cumsum(p)/p.sum()                                # fracción que pasa cada malla inferior
p80 = lambda p: float(np.exp(np.interp(-.80, -paso(p), np.log(abajo))))
def fractura(phi=.50, gam=.65, bet=4.):                                # de la clase j, cuánto cae en la clase i
    b = np.zeros((N, N))
    for j in range(N - 1):
        r = x[j + 1:]/x[j + 1]; B = phi*r**gam + (1 - phi)*r**bet; b[j + 1:, j] = B - np.append(B[1:], 0)
    return b
b = fractura(); I = np.eye(N); acum = 1 - np.exp(-1.609*(x/7500)**.7)     # alimento con F80 de 7,5 mm
f0 = -np.diff(np.append(acum, 0)); f0[0] += 1 - acum[0]
def circuito(T, k, alfa, d50, m, corto, dureza=1., n50=0.):               # molino de bolas cerrado con ciclones
    S = k/dureza*(g/1000)**alfa/(1 + (g/6000)**2.5); S[-1] = 0; F = 4*T    # 1/h: qué tan rápido se rompe
    for _ in range(60):
        tau = 160/F/2                                                   # 160 t adentro, en dos etapas mezcladas
        M = np.linalg.matrix_power(np.linalg.inv(I + tau*(I - b)*S), 2)
        corte = d50*(F/9000)**n50; vuelve = corto + (1 - corto)*(1 - np.exp(-.693*(g/corte)**m))   # partición
        P = np.linalg.solve(I - M*vuelve, M@(T*f0)); nueva = T + (vuelve*P).sum()
        if abs(nueva - F) < 1e-6*T: break
        F = .5*F + .5*nueva
    return (1 - vuelve)*P, (vuelve*P).sum()/T, P                          # producto, carga circulante, descarga
# ---------- la planta verdadera: el corte del ciclón engrosa cuando pasa más carga ----------
REAL = dict(k=78, alfa=.88, d50=185., m=2.3, corto=.27, n50=.45)
def muestreo(T):                                                          # mallas con ±1 punto, carga con ±5 %
    pr, cc, P = circuito(T, **REAL)
    return T, paso(pr) + rng.normal(0, .01, N), paso(P) + rng.normal(0, .01, N), cc*(1 + rng.normal(0, .05))
FIJO = dict(k=60, alfa=.80, d50=150., m=2.0, corto=.30, n50=.2)           # valores de otra planta parecida
def calibra(libres, datos):
    def error(z):
        q = {**FIJO, **dict(zip(libres, np.exp(z)))}; r = []
        for T, a, c, cc in datos:
            pr, c1, P = circuito(T, **q); r += [(paso(pr) - a)/.01, (paso(P) - c)/.01, [(c1/cc - 1)/.05]]
        return np.concatenate(r)
    z0 = np.log([FIJO[n] for n in libres]); L = np.log(4)
    return {**FIJO, **dict(zip(libres, np.exp(least_squares(error, z0, bounds=(z0 - L, z0 + L)).x)))}
ESC = {"2 200 t/h": (2200, 1.), "2 420 t/h": (2420, 1.), "2 200, 15 % más duro": (2200, 1.15)}
def mide(q):
    R = [(T, circuito(T, dureza=h, **q)) for T, h in ESC.values()]
    return np.array([[p80(r[0]), r[1]*T] for T, r in R])
pr, cc, P = circuito(2200, **REAL); o, f, u = [paso(z)[12] for z in (pr, P, P - pr)]
print(f"pasa {abajo[12]:.0f} µm: rebose {o:.1%}, alimento {f:.1%}, fondo {u:.1%}")
print(f"retorno {(o - f)/(f - u):.2f}")
V = mide(REAL); print("\nplanta verdadera: P80 (µm) y t/h que vuelven del ciclón")
for n, (a, c) in zip(ESC, V): print(f"  {n:22s}{a:5.0f}{c:8.0f}")
TODOS = ["k", "alfa", "d50", "m", "corto", "n50"]
PLAN = {"2 parámetros, 1 muestreo": (["k", "d50"], [2200]), "6 parámetros, 1 muestreo": (TODOS, [2200]),
        "6 parámetros, 3 muestreos": (TODOS, [1900, 2200, 2350])}
print("\nerror típico al repetir la calibración 15 veces: P80 (µm) y retorno (t/h)")
for n, (lib, Ts) in PLAN.items():
    E = np.array([mide(calibra(lib, [muestreo(T) for T in Ts])) - V for _ in range(15)])
    print(f"  {n:26s}" + "".join(f"{a:6.1f} ·{c:5.0f}" for a, c in np.sqrt((E**2).mean(0))))
# ---------- lo que le importa a flotación: recuperación por tamaño ----------
TAM, REC = [5, 20, 60, 106, 150, 212, 300, 600], [.72, .90, .93, .90, .82, .66, .42, .10]
print("\nescenario                recuperación   cobre t/h (ley 0,60 %)")
for n, (T, h) in ESC.items():
    pr = circuito(T, dureza=h, **REAL)[0]; r = np.interp(np.log(g), np.log(TAM), REC)
    r = .96*(1 - (1 - r/.96)**(2200/T)); rec = (pr*r).sum()/pr.sum()      # con más tonelaje hay menos tiempo
    print(f"{n:24s}{rec:10.1%}{T*.006*rec:14.2f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La rotura no depende de lo que hay adentro.** Falla con el molino sobrecargado: la potencia baja cuando sube la carga. Mira la curva de potencia.
- **La fractura es la misma para todo el mineral.** Con mezclas de duro y blando conviene separar dos componentes.
- **Agua constante.** El corte del ciclón depende del porcentaje de sólidos y de la presión. Aquí se resumió en un exponente; en planta se modela.
- **Extrapolar.** Más de 10 a 15 % fuera de los muestreos es adivinar [criterio práctico, verificar en tu caso].
- **Recuperación por tamaño fija.** Cambia con la mineralogía. Mídela por campaña.

## Comparación con alternativas

| Método | Bueno para | Límite |
|---|---|---|
| Ley de Bond (12.4) | potencia y tamaño de equipo | no ve la carga circulante |
| **Balance por tamaños** | cambios de ciclón, bolas y tonelaje | muestreo y calibración |
| Aprendizaje automático | seguir la planta minuto a minuto | no conoce equipos que no existen |
| Modelo híbrido (8.16) | corregir al simulador con datos | dos modelos que mantener |

## En minería y cemento

- **JKSimMet, Molycop Tools y similares** hacen esto mismo con más equipos y con rotura medida en laboratorio. Los piden los anuncios de metalurgista en Perú y Chile. Saber qué calculan por dentro ayuda a no creerles de más.
- **Gemelos digitales.** Un artículo de la [Revista Minería 586](https://revistamineria.com.pe/mineria/586/61/) revisa dos casos peruanos en plantas de minerales.
- **Cemento.** El molino de bolas con separador es el mismo circuito, con aire en lugar de agua. La curva de Tromp es la curva de partición, y lo que vuelve son los gruesos del separador (tema 12.4).

## En banca

No aplica directo. La idea que sí viaja: calibrar seis parámetros con una sola observación da un ajuste perfecto y ninguna confianza. Pasa igual con un modelo de estrés calibrado con una sola crisis.

## Errores comunes

1. **Calibrar todo con un muestreo** y creerle fuera de ese punto.
2. **Mirar solo el P80** y olvidar bombas, agua y potencia.
3. **Muestrear un circuito que no estaba estable.**
4. **Simular sin reconciliar.** El modelo absorbe el error del laboratorio.
5. **Vender el tonelaje sin restar la recuperación.**

## Práctica guiada

Calibra el circuito y decide si conviene subir 10 % el tonelaje.

1. Corre el código. ¿Qué pasa con el retorno a 2 420 t/h si las bombas aguantan 6 800?
2. Baja el d50 a 160 µm. ¿Cuánto mejora el P80 y cuánto sube el retorno?
3. Sube el arrastre de agua (*corto*) de 0,27 a 0,40. ¿Qué efecto tiene?
4. Usa los tres muestreos en 2 200 en lugar de tonelajes distintos. ¿Mejora la predicción a 2 420?
5. Escribe la recomendación para el jefe de planta en cinco líneas, con lo que falta medir.

Quedó bien si puedes decir qué escenario se puede simular y cuál no.

## Preguntas de entrevista técnica

**1. ¿Qué es un balance poblacional?** Un balance de masa por clase de tamaño. Cada clase gana lo que se rompe de las más gruesas y pierde lo que se rompe de ella.

**2. ¿Qué mide el d50 del ciclón?** El tamaño que tiene la misma probabilidad de ir al fondo o al rebose, sin contar lo que arrastra el agua. Si sube, el producto sale más grueso y vuelve menos.

**3. ¿Por qué sube la carga circulante al subir el tonelaje?** Hay menos tiempo adentro, sale más grueso y el ciclón devuelve más. Eso aumenta otra vez el flujo.

**4. ¿Simulador o aprendizaje automático?** Simulador para un cambio que nunca se hizo, como otro diámetro de ciclón. Aprendizaje automático para seguir la operación dentro de lo ya visto. Juntos, si hay quien los mantenga.

## Dónde profundizar en tu cuaderno

- Las fuentes de este cuaderno no tratan simulación metalúrgica, según sus títulos.
- Tus temas 12.4 (molienda), 12.21 (balance), 12.22 (flotación) y 8.16 (modelos híbridos) son la base.
- Conviene agregar a Napier-Munn y otros, *Mineral Comminution Circuits*, y a King, *Modeling and Simulation of Mineral Processing Systems*.

## Comprueba que lo entendiste

1. Por la malla pasan 80 % del rebose, 40 % del alimento y 20 % del fondo. ¿Cuál es la carga circulante?
2. Tu modelo acierta el P80 y falla el retorno en 600 t/h. ¿Para qué decisión sirve y para cuál no?
3. Suben 10 % el tonelaje y la recuperación baja de 88 a 86 %. ¿Cuánto cobre más sale?
