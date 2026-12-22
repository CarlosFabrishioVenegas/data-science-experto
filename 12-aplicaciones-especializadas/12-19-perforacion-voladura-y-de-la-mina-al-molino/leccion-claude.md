# Perforación, voladura y de la mina al molino

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

La voladura es la primera etapa de la molienda y la más barata para romper roca. Gastar más en explosivo puede bajar el costo total, si alguien mira la cuenta completa y no la de su área.

## Intuición

Para hacer café puedes golpear los granos con un martillo antes de molerlos. El martillo es barato y rápido. El molino es caro y lento. Si nadie golpea, el molino hace todo el trabajo.

En la mina, el martillo es el explosivo. El problema es de quién es la plata. El jefe de voladura tiene presupuesto de explosivo y lo premian por gastar menos. El jefe de planta recibe rocas grandes y paga energía y tiempo. Cada uno optimiza su parte y la empresa pierde.

La idea de la mina al molino es una sola: seguir a la roca por toda la cadena y poner el esfuerzo donde cuesta menos.

## Definición formal

**Malla.** Burden B (distancia a la cara libre) por espaciamiento S. Taco: parte del taladro sin explosivo, que retiene los gases.

**Factor de carga:** K = Q / (B·S·H), en kg de explosivo por m³ de roca.

**Kuz-Ram.** Tamaño medio y curva de fragmentación:

x₅₀ = A·K^(−0,8)·Q^(1/6)·(115/RWS)^(19/30), en cm

P(x) = 1 − exp[−0,693·(x/x₅₀)^n]

A es el factor de roca (de 6 a 14), RWS la fuerza del explosivo frente al ANFO (100) y n la uniformidad.

**Finos.** Fragmentos menores de 25 mm, aproximadamente. Kuz-Ram los subestima, porque no cuenta la roca triturada alrededor del taladro. Son los que más ayudan al molino SAG.

**Vibración.** Velocidad pico: v = k·(R/√W)^(−b), con R la distancia y W la carga por retardo. R/√W es la distancia escalada.

**Datos de perforación (MWD).** Velocidad de penetración, torque, empuje y aire, cada pocos centímetros. Indican dureza por taladro.

## Desarrollo paso a paso

**Paso 1. Fragmentación.** Con la malla calcula K, x₅₀, n y la curva. De ella salen P80 (para la pala y la chancadora) y los finos (para el SAG).

**Paso 2. Costos aguas abajo.** Roca gruesa: baldes a medio llenar, más tiempo de ciclo, atoros en la chancadora. Pocos finos: más energía y menos tonelaje en el SAG.

**Paso 3. Sumar.** Costo total = perforación y explosivo + carguío + molienda, donde molienda incluye el costo fijo repartido entre las toneladas. Si el molino es el cuello de botella, esa parte manda.

**Paso 4. Validar la fragmentación.** Fotos o cámaras en pala y faja miden tamaños. No ven los finos que quedan debajo: se corrigen con tamizado de algunas voladuras.

**Paso 5. Fijar la vibración.** Con registros propios se ajusta ln(v) contra ln(R/√W). Como hay dispersión, se diseña con una recta más alta que deje solo 5 % de casos por encima.

**Paso 6. Ajustar por roca.** La dureza que da la perforadora permite cargar más donde la roca es dura y menos donde es blanda, taladro por taladro.

**Paso 7. Probar en operación.** Alterna mallas entre voladuras comparables y sigue el material hasta el molino (tema 4.15).

## Ejemplo resuelto con números

Banco de 15 m, taladro de 311 mm, 874 kg de explosivo por taladro.

| Malla (m) | kg/m³ | P80 | Finos | Molino | Voladura | Carguío | Molienda | **Total** |
|---|---|---|---|---|---|---|---|---|
| 10,0 × 11,5 | 0,51 | 107 cm | 8 % | 4 471 t/h | 0,36 | 0,64 | 4,43 | **5,43** |
| 8,5 × 9,8 | 0,70 | 81 | 11 % | 4 597 | 0,49 | 0,56 | 4,31 | **5,36** |
| 7,2 × 8,3 | 0,97 | 61 | 15 % | 4 793 | 0,68 | 0,50 | 4,13 | **5,31** |
| 6,2 × 7,1 | 1,32 | 47 | 20 % | 5 070 | 0,93 | 0,45 | 3,91 | **5,29** |
| 5,4 × 6,2 | 1,74 | 38 | 27 % | 5 446 | 1,22 | 0,42 | 3,64 | **5,28** |

(costos en US$ por tonelada)

1. Mirando solo voladura, gana la primera malla: US$ 0,36.
2. Mirando todo, pagar 0,32 más en voladura ahorra 0,44 aguas abajo. Son 12 centavos por tonelada: en 100 000 t/día, US$ 4,4 millones al año.
3. Desde 1,3 kg/m³ la curva es plana. Seguir cerrando la malla no gana y agrega vibración y daño al talud.
4. El tonelaje sube 13 % entre la primera y la cuarta. Si el molino es el cuello de botella y el metal extra se vende, el beneficio es mucho mayor que el de la tabla.

**Vibración.** Con 40 registros: v = 645·(R/√W)^(−1,41), con dispersión de 0,36 en logaritmo. Para no pasar 25 mm/s a 400 m:

- con la recta media: 1 607 kg por retardo, y la mitad de las voladuras se pasaría;
- con 95 % de seguridad: **673 kg**.

## En Python

```python
import numpy as np
from scipy import stats
rng = np.random.default_rng(3)
rho, H, D = 2.6, 15.0, 0.311                      # t/m3, altura de banco en m, diámetro en m
taco, sub, dens = 7.0, 2.0, 1150.0                # m, m, kg/m3 de explosivo
largo = H + sub - taco; Q = np.pi / 4 * D**2 * dens * largo      # kg de explosivo por taladro

def kuzram(B, S, A=9.0, rws=100, W=0.3):
    """Tamaño medio (cm) y uniformidad de Kuz-Ram; devuelve la función que da el % que pasa."""
    K = Q / (B * S * H)                                           # factor de carga, kg/m3
    xm = A * K**-0.8 * Q**(1 / 6) * (115 / rws)**(19 / 30)
    n = (2.2 - 14 * B / (D * 1000)) * np.sqrt((1 + S / B) / 2) * (1 - W / B) * (largo / H)
    pasa = lambda x: 1 - np.exp(-0.693 * (x / xm)**n)
    return K, xm, n, pasa
def tamano(pasa, p=.8):
    x = np.geomspace(.1, 500, 20000); return x[np.searchsorted(pasa(x), p)]      # cm

print("explosivo por taladro", round(Q), "kg")
for B, S in ((10.0, 11.5), (8.5, 9.8), (7.2, 8.3), (6.2, 7.1), (5.4, 6.2)):
    K, xm, n, pasa = kuzram(B, S); t = B * S * H * rho
    perfora, explosivo = 45 * (H + sub) / t, 0.95 * Q / t          # US$/t
    p80 = tamano(pasa); carguio = .30 + .0032 * p80               # la pala rinde menos con roca gruesa
    # Kuz-Ram se queda corto en finos: se suma la roca triturada alrededor del taladro (12 radios)
    finos = pasa(2.5) + np.pi * (12 * D / 2)**2 * largo / (B * S * H)
    kwh = 14.5 * (1 - 0.9 * finos); tph = 60000 / kwh             # SAG de 60 MW: lo fino casi no gasta
    molienda = 0.09 * kwh + 3.2 * 4500 / tph                      # energía más costo fijo por tonelada
    c = [perfora + explosivo, carguio, molienda]
    print(f"malla {B:.1f} x {S:.1f}: {K:.2f} kg/m3, P80 {p80:.0f} cm, finos {finos:.0%}, {tph:.0f} t/h | "
          f"US$/t: voladura {c[0]:.2f}, carguío {c[1]:.2f}, molienda {c[2]:.2f}, total {sum(c):.2f}")

# Vibración: velocidad pico = k (R / raíz de W)^-b, ajustada con 40 registros
R = rng.uniform(120, 900, 40); W = rng.choice([300, 600, 900, 1200], 40); sd = R / np.sqrt(W)
v = 1140 * sd**-1.6 * np.exp(rng.normal(0, .35, 40))              # mm/s
r = stats.linregress(np.log(sd), np.log(v))
s = np.sqrt(((np.log(v) - r.intercept - r.slope * np.log(sd))**2).sum() / 38)
print(f"ley ajustada: v = {np.exp(r.intercept):.0f} · DE^{r.slope:.2f}, dispersión {s:.2f}")
lim, dist = 25.0, 400.0                                           # mm/s permitidos a 400 m
for nombre, margen in (("con la recta media", 0), ("con 95 % de seguridad", stats.t.ppf(.95, 38) * s)):
    de = np.exp((np.log(lim) - r.intercept - margen) / r.slope)
    print(f"carga máxima por retardo {nombre}: {(dist / de)**2:,.0f} kg")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Roca homogénea.** Las fracturas naturales mandan sobre el explosivo. En roca muy fracturada, más carga da poco.
- **Retardos precisos y taladros en su sitio.** Una desviación de 1 m en el fondo cambia el burden real. Mide la desviación.
- **Zona triturada de 12 radios.** Es un supuesto del ejemplo. Calíbralo con tamizado.
- **El molino aprovecha los finos.** Si el límite es la chancadora de guijarros o las bolas, el tonelaje no subirá.
- **Dilución.** Más energía mueve más la pila y mezcla mineral con desmonte. Mide el movimiento.

## Comparación con alternativas

| Enfoque | A favor | En contra |
|---|---|---|
| Kuz-Ram | simple, pocos datos | subestima finos |
| Modelos con zona triturada | mejoran los finos | más parámetros |
| Imágenes en pala o faja | miden lo que salió | no ven lo de abajo |
| Aprendizaje con historia de voladuras | aprende tu roca | pocas voladuras, muchas variables |
| Simulación numérica | detalle físico | lenta, difícil de calibrar |

## En minería y cemento

- **Porgera (Papúa Nueva Guinea).** Rediseñar la voladura para dar más finos subió 15 % el tonelaje del SAG ([artículo](https://www.academia.edu/21743957/Maximising_SAG_mill_throughput_at_Porgera_gold_mine_by_optimising_blast_fragmentation)).
- **Varios proyectos.** Una revisión reporta aumentos de 5 % a 30 % según la dureza ([Esen, 2013](https://www.esenmining.com/wp-content/uploads/2025/03/2.Esen-2013.pdf)). El autor es consultor en el tema.
- **Chile.** Un modelo con datos de una mina de cobre estimó 4,4 % más de producción por mejor fragmentación ([Materials, 2023](https://doi.org/10.3390/ma16083220)). Es una simulación y no una medición.
- **Cantera de caliza.** Con vecinos cerca, la vibración limita antes que el costo. El ajuste con 95 % de seguridad es lo que se lleva a la comunidad.

## En banca

Es el error de optimizar por área. Admisión afloja la política para cumplir su meta de colocación y cobranza paga la cuenta. La solución también es la misma: un solo número para toda la cadena y una transferencia de costos que lo refleje.

## Errores comunes

1. **Minimizar el costo de voladura** y pagar la diferencia en energía de molienda.
2. **Medir solo P80.** El molino siente los finos.
3. **Diseñar la vibración con la recta media.**
4. **Atribuir a la voladura** un tonelaje que subió por mineral blando.
5. **Entrenar un modelo con 100 voladuras y 30 variables.** Memoriza.
6. **Cambiar malla, explosivo y retardo a la vez.**

## Práctica guiada

Compara tres mallas por fragmentación, vibración y costo total hasta el molino.

1. Corre el código. Sube el factor de roca A a 13 y mira si cambia la malla óptima.
2. Quita el costo fijo de planta. ¿Sigue conviniendo gastar más en voladura?
3. Pon un límite de vibración a 300 m que obligue a dos retardos por taladro. ¿Cuánto cuesta?
4. Agrega 2 % de dilución por cada 0,3 kg/m³ sobre 0,7 y ley de 0,5 %. Recalcula el total.
5. Escribe la recomendación en media página para el jefe de mina y el de planta.

Quedó bien si dices qué dato medirías primero para convencer a los dos.

## Preguntas de entrevista técnica

**1. ¿Qué es mina a molino?** Decidir la voladura por el costo total hasta el producto, contando su efecto en carguío, chancado y molienda.

**2. ¿Por qué importan los finos en un SAG?** Porque pasan casi sin gastar energía. Más finos es menos kWh por tonelada y más tonelaje con la misma potencia.

**3. Tienes 40 registros de vibración. ¿Cómo fijas la carga máxima?** Ajusto en logaritmos y uso el límite superior de predicción, no la recta media.

**4. ¿Cómo demostrarías que la nueva malla funciona?** Alternando mallas en voladuras de la misma roca, con seguimiento de material hasta el molino y ajuste por dureza.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Hustrulid, *Blasting Principles for Open Pit Mining*, y el *SME Mining Engineering Handbook*.
- La energía por tonelada y la ley de Bond están en el tema 12.4.

## Comprueba que lo entendiste

1. Calcula K para una malla de 7 × 8 m y 874 kg por taladro en banco de 15 m.
2. ¿Por qué la curva de costo total se aplana? Señala qué término sube y cuál baja.
3. Con la ley ajustada, ¿qué velocidad esperas a 600 m con 900 kg por retardo?
