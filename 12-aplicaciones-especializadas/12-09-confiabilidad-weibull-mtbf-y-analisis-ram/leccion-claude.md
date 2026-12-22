# Confiabilidad: Weibull, MTBF y análisis RAM

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Antes de programar un cambio preventivo hay que saber si el equipo **envejece**. Si no envejece, cambiarlo antes es botar plata.

## Intuición

Dos cosas se rompen en tu casa: las suelas de tus zapatos y los vasos. Las suelas se gastan, y mientras más uso tienen, más cerca están del final. Un vaso no se gasta: se rompe el día que alguien lo golpea, tenga un mes o diez años. Cambiar los zapatos a tiempo tiene sentido. Cambiar los vasos cada seis meses, no.

En planta hay suelas y hay vasos. Las fajas, los forros y los rodamientos se desgastan. Muchas tarjetas electrónicas fallan al azar. Y hay una tercera clase: equipos que fallan **más** recién instalados, por mal montaje. Ahí el cambio preventivo empeora las cosas.

La Weibull separa los tres casos con un solo número, β.

## Definición formal

**Confiabilidad** R(t): probabilidad de llegar vivo a la edad t. **Tasa de falla** h(t): riesgo de fallar en la hora siguiente, si llegó hasta t.

**Weibull:** R(t) = exp(−(t/η)^β) y h(t) = (β/η)·(t/η)^(β−1).

- β < 1: fallas tempranas, el riesgo baja con la edad;
- β = 1: fallas al azar, el riesgo es constante (exponencial);
- β > 1: desgaste, el riesgo sube.

η es la edad a la que ha fallado el 63,2 %. **MTBF** = η·Γ(1 + 1/β).

**Censura.** Un equipo que sigue en servicio aporta que vivió **al menos** t. En la verosimilitud entra con R(t) y no con la densidad.

**Disponibilidad** A = MTBF/(MTBF + MTTR). En serie se multiplican: ∏A. En paralelo: 1 − ∏(1 − A). En 2 de 3 iguales: 3A² − 2A³.

**Reemplazo por edad T.** Costo por hora: C(T) = [C_p·R(T) + C_f·(1 − R(T))] / ∫₀ᵀ R(t) dt.

## Desarrollo paso a paso

**Paso 1. Armar las vidas.** Para cada componente: fecha de instalación, fecha de retiro, motivo y si sigue en servicio. Un modo de falla a la vez.

**Paso 2. Ajustar la Weibull con censura** por máxima verosimilitud. Mira el intervalo de β, no solo su valor.

**Paso 3. Decidir la estrategia.** β claramente mayor que 1 y falla cara: reemplazo por edad. β cercano a 1: inspección o dejar fallar con repuesto a la mano. β menor que 1: revisar montaje y calidad.

**Paso 4. Hallar T óptimo** minimizando C(T). Si la curva es plana alrededor del mínimo, elige el T que calza con las paradas programadas.

**Paso 5. Subir al sistema.** Dibuja el diagrama de bloques: qué está en serie y qué tiene respaldo. Calcula la disponibilidad y ve quién la tira abajo.

**Paso 6. Simular (RAM: confiabilidad, disponibilidad y mantenibilidad).** Agrega pilas intermedias, cuadrillas limitadas y paradas. La simulación da el rango del año, no solo el promedio.

**Paso 7. Priorizar** por horas recuperadas por sol invertido.

## Ejemplo resuelto con números

**A mano.** Con β = 2,6 y η = 5 200 h, la probabilidad de llegar a 2 400 h es exp(−(2 400/5 200)^2,6) = exp(−0,134) = **87 %**.

**Dos componentes, 60 vidas cada uno.** El cambio programado cuesta S/ 45 000 y la falla en marcha S/ 260 000:

| | Faja | Tarjeta |
|---|---|---|
| Promedio de las que fallaron | 3 799 h | 4 183 h |
| **MTBF con censura** | **4 577 h** | **8 429 h** |
| MTBF verdadero | 4 619 h | 9 470 h |
| β e intervalo de 95 % | 2,59 [2,05 a 3,29] | 0,96 [0,73 a 1,27] |
| Decisión | cambiar a las 2 372 h | no cambiar por edad |

**La faja envejece sin duda.** Cambiarla cerca de las 2 400 h baja el costo de S/ 56,8 a S/ 31,5 por hora de operación: **45 % menos**. El intervalo del óptimo va de 2 100 a 2 600 h, así que puedes acomodarlo a la parada mensual.

**La tarjeta no.** Su β incluye al 1. Con estos datos no hay motivo para cambiarla por horas: lo que conviene es tener una en almacén.

Mira también el error de promediar solo las que fallaron: en la tarjeta da menos de la mitad de la vida real.

**La línea completa:**

| Equipo | Disponibilidad | Si reparas en la mitad de tiempo |
|---|---|---|
| Chancadora | 96,1 % | +159 h al año |
| Molino | 96,8 % | +130 |
| Faja | 97,9 % | +85 |
| Bombas, 2 de 3 | 99,6 % | +25 |
| **Línea** | **90,6 %** | |

Cuatro equipos buenos dan una línea regular, porque las disponibilidades se multiplican.

**Y una pila cambia todo.** Con 8 horas de mineral guardadas entre el chancado y el molino, la utilización sube de 90,3 % a **93,2 %**. Con 24 horas, a 95,4 %. Son 250 a 450 horas al año sin tocar ningún equipo. La fórmula de bloques en serie no ve ese efecto; la simulación sí.

## En Python

```python
import numpy as np
from math import gamma
from scipy.integrate import quad
from scipy.optimize import minimize, minimize_scalar
rng = np.random.default_rng(9)

def ajusta(t, falla):
    """Weibull por máxima verosimilitud; falla = 1 si falló, 0 si sigue en servicio (censura)."""
    def nll(p):
        b, e = np.exp(p); return -(falla*(np.log(b/e) + (b - 1)*np.log(t/e)) - (t/e)**b).sum()
    return np.exp(minimize(nll, [0.2, np.log(t.mean())], method="Nelder-Mead").x)

def reemplazo(b, e, cp, cf):
    """Costo por hora si se cambia a la edad T o al fallar, lo que llegue primero."""
    R = lambda t: np.exp(-(t/e)**b)
    c = lambda T: (cp*R(T) + cf*(1 - R(T)))/quad(R, 0, T, limit=200)[0]
    r = minimize_scalar(c, bounds=(0.05*e, 4*e), method="bounded"); sin = cf/(e*gamma(1 + 1/b))
    return r.x, r.fun, sin

def muestra(b, e, n, tope):                      # vidas reales; se miran a una edad distinta en cada caso
    v, c = e*rng.weibull(b, n), rng.uniform(0.3, 1.0, n)*tope
    return np.minimum(v, c), (v <= c).astype(float)
CP, CF = 45_000, 260_000                         # soles: cambio en parada programada y falla en marcha
for nom, b, e, n, tope in [("faja", 2.6, 5200, 60, 9000), ("tarjeta", 0.9, 9000, 60, 16000)]:
    t, f = muestra(b, e, n, tope); bh, eh = ajusta(t, f); T, c, sin = reemplazo(bh, eh, CP, CF)
    bo = np.array([ajusta(t[i], f[i]) for i in rng.integers(0, n, (200, n))])
    print(f"{nom}: {int(f.sum())} fallas de {n}; promedio de las falladas {t[f == 1].mean():.0f} h, "
          f"MTBF con censura {eh*gamma(1 + 1/bh):.0f} h (real {e*gamma(1 + 1/b):.0f})")
    lo, hi = np.quantile(bo[:, 0], [.025, .975])
    print(f"  beta {bh:.2f} [{lo:.2f} a {hi:.2f}], eta {eh:.0f} h")
    if bh > 1:
        Ts = [reemplazo(*q, CP, CF)[0] for q in bo[:60]]
        print(f"  cambiar a las {T:.0f} h [{np.quantile(Ts, .05):.0f} a {np.quantile(Ts, .95):.0f}]: "
              f"S/ {c:.1f} por hora contra {sin:.1f} dejando fallar ({c/sin - 1:+.0%})")
    else: print("  la tasa de falla no crece con la edad: el cambio preventivo no ayuda")

# Línea: chancadora, faja, dos de tres bombas y molino. MTBF y MTTR en horas
EQ = {"chancadora": (220, 9), "faja": (650, 14), "bombas 2 de 3": (900, 36), "molino": (480, 16)}
def disp(eq):
    a = {k: m/(m + r) for k, (m, r) in eq.items()}; b = a["bombas 2 de 3"]
    a["bombas 2 de 3"] = 3*b**2 - 2*b**3; return a, np.prod(list(a.values()))
a, A = disp(EQ); print({k: round(float(v), 4) for k, v in a.items()}, f"línea {A:.4f}")
for k in EQ:
    m, r = EQ[k]; g = disp({**EQ, k: (m, r/2)})[1] - A
    print(f"  reparar {k} en la mitad de tiempo: {g*8760:+.0f} h al año")

def simula(pila, reps=300, H=8760):
    """Análisis RAM hora a hora; pila = horas de molienda guardadas entre el chancado y el molino."""
    eq = [EQ["chancadora"], EQ["faja"]] + [EQ["bombas 2 de 3"]]*3 + [EQ["molino"]]
    pf = 1 - np.exp(-1/np.array([m for m, _ in eq])); pr = 1 - np.exp(-1/np.array([r for _, r in eq]))
    s = np.ones((reps, 6), bool); q = np.full(reps, pila/2.0); hecho = np.zeros(reps)
    for _ in range(H):
        z = rng.random((reps, 6)); s = np.where(s, z >= pf, z < pr)
        llega = 1.25*(s[:, 0] & s[:, 1]); puede = s[:, 5] & (s[:, 2:5].sum(1) >= 2)
        mu = np.where(puede, np.minimum(1.0, q + llega), 0.0); q = np.minimum(pila, q + llega - mu); hecho += mu
    return hecho/H
for pila in (0, 8, 24):
    h = simula(pila); p10, p90 = np.quantile(h, [.1, .9])
    print(f"pila de {pila:2d} h: utilización {h.mean():.3f} (P10 {p10:.3f}, P90 {p90:.3f})")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Un solo modo de falla.** Si mezclas desgaste con golpes, β sale cerca de 1 y esconde los dos. En el gráfico de Weibull los puntos forman una curva y no una recta.
- **Como nuevo después de reparar.** Si la reparación deja el equipo como estaba, usa un proceso de reparación (Crow-AMSAA) y no una Weibull de vidas.
- **Censura sin relación con la salud.** Si retiras equipos porque se veían mal, ya no es censura inocente y β sale mal.
- **Pocos datos.** Con 8 fallas y un β estimado de 1,6, el intervalo va aproximadamente de 0,9 a 2,8. Decide con el intervalo.
- **Horas o ciclos.** Una faja se gasta por toneladas; un contactor por arranques. Elige la unidad que causa el daño.

## Comparación con alternativas

| Herramienta | Para qué | Límite |
|---|---|---|
| MTBF simple | comparar rápido | supone riesgo constante |
| Weibull con censura | decidir el preventivo | un modo a la vez |
| Kaplan-Meier (tema 3.9) | mirar sin suponer forma | no extrapola |
| Regresión de riesgos | incluir carga o mineral | pide más datos |
| Diagrama de bloques | sistemas simples | sin pilas ni cuadrillas |
| Simulación RAM | planta completa | hay que validar el modelo |

## En minería y cemento

- **Forros de molino y chancadora:** β suele ser alto porque es desgaste puro. Úsalo para fijar la parada, con la medición de espesor como verificación.
- **Refractario de horno:** aquí la vida por zonas manda la campaña. Una zona corta obliga a parar todo.
- **Compra de equipos.** El análisis RAM se hace antes de comprar: dice si conviene una tercera bomba o una pila más grande.
- **FMEA y criticidad.** Una tabla de modos de falla con severidad, frecuencia y detección ordena por dónde empezar. No multipliques los tres números a ciegas: una falla con riesgo de muerte va primero aunque su producto sea bajo.

## En banca

La Weibull con censura es la misma idea que la curva de incumplimiento por antigüedad del crédito: los que siguen pagando están censurados. Y el análisis RAM es continuidad operativa: un canal digital con seis sistemas en serie de 99,5 % queda en 97 %.

## Errores comunes

1. **Programar reemplazos preventivos cuando β es menor o igual que 1.**
2. **Promediar solo las vidas de los que fallaron.**
3. **Reportar β sin intervalo.**
4. **Sumar disponibilidades** o usar la del peor equipo como la de la línea.
5. **Mezclar MTBF por calendario con MTBF por horas de operación.**
6. **Copiar el T óptimo de otra planta** con otros costos y otro mineral.

## Práctica guiada

Analiza las fallas de una faja, decide si conviene reemplazo preventivo y calcula el intervalo.

1. Corre el código y dibuja C(T) entre 500 y 6 000 h. ¿Qué tan plana es cerca del mínimo?
2. Baja el costo de la falla a S/ 80 000. ¿Sigue conviniendo el cambio?
3. Repite el ajuste con solo 10 fajas. ¿Qué dirías con ese intervalo de β?
4. Cambia las bombas a «3 de 3». ¿Cuántas horas al año vale la bomba de reserva?
5. Busca qué pila en horas iguala a reparar la chancadora en la mitad de tiempo.

Quedó bien si tu recomendación incluye el intervalo y el calendario de paradas.

## Preguntas de entrevista técnica

**1. ¿Qué significa β = 1?** Riesgo constante: un equipo usado es tan bueno como uno nuevo, y cambiarlo antes no ayuda.

**2. ¿Qué haces con los equipos que siguen funcionando?** Los incluyo como censurados. Si los dejo fuera, la vida sale corta.

**3. ¿Por qué una línea de equipos de 97 % queda en 90 %?** Porque en serie todos deben estar vivos a la vez y las probabilidades se multiplican.

**4. ¿Cuándo simulas en vez de usar la fórmula?** Cuando hay pilas, cuadrillas compartidas, fallas dependientes o cuando me piden el rango del año.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Meeker, Escobar y Pascual, *Statistical Methods for Reliability Data*, y Rausand, Barros y Høyland, *System Reliability Theory*.
- La supervivencia con censura está en el tema 3.9 y la simulación de eventos en el 12.10.

## Comprueba que lo entendiste

1. Calcula la disponibilidad de dos bombas en paralelo de 95 % cada una, en serie con un molino de 96 %.
2. β = 0,6 en unos sellos recién cambiados. ¿Qué investigarías?
3. ¿Por qué el T óptimo baja cuando sube el costo de la falla?
