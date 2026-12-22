# Telemetría de flota: combustible, neumáticos y autonomía

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. El estudio citado lleva su fuente.

## La idea en una frase

Un camión minero gasta según lo que pesa, lo que sube y lo que espera. Solo después de descontar eso tiene sentido hablar del operador, de la vía o del motor.

## Intuición

Dos repartidores en bicicleta. Uno reparte en la playa y el otro en un cerro. Al final del día el del cerro tomó el doble de agua. ¿Es peor ciclista? Nadie lo diría. En un tajo, sin embargo, se publican listas de operadores por litros por hora, y al que le tocó el fondo del tajo le va mal todas las semanas.

La física resuelve la mitad del problema: subir una masa cuesta una energía que se calcula. Lo que sobra o falta contra ese cálculo es lo interesante. Ahí están los hábitos, los neumáticos bajos de presión, la vía mala y los inyectores gastados.

La otra mitad es que la telemetría miente un poco. Un GPS que tiembla tres metros, sumado segundo a segundo, inventa kilómetros.

## Definición formal

**Trabajo de un tramo:** W = m·g·(r + i)·d, con m en toneladas, r la resistencia a la rodadura (2 % a 4 % en buena vía), i la pendiente y d en km. Sale en MJ.

**Litros:** W / (η·36) + consumo en espera. η ≈ 0,40 es la eficiencia hasta la rueda; 36 MJ/L es la energía del diésel.

**Combustible específico:** litros por tonelada-kilómetro, o por tonelada-metro vertical en rampa. Compara mejor que litros por hora.

**TKPH** (toneladas-kilómetro por hora) = carga media por neumático × velocidad media del turno. Cada neumático tiene un límite; pasarlo lo sobrecalienta.

**Vida con censura.** Los neumáticos que siguen rodando no han fallado, pero sus horas informan. Weibull o Kaplan-Meier las incluyen (temas 12.9 y 3.9).

## Desarrollo paso a paso

**Paso 1. Limpiar la trayectoria.** Quita puntos imposibles (velocidad mayor que la del camión), suaviza y toma un punto cada 10 a 15 segundos. Mejor aún: pega los puntos a la vía conocida.

**Paso 2. Segmentar el ciclo.** Carguío, viaje cargado, descarga, viaje vacío, esperas. Con velocidad, pesómetro y geocercas.

**Paso 3. Asignar pendiente** desde el modelo topográfico y no desde la altura del GPS, que es ruidosa.

**Paso 4. Calcular el consumo esperado** con la fórmula, por tramo.

**Paso 5. Analizar el cociente real/esperado.** Un modelo mixto separa operador, camión y vía (tema 3.14). Los operadores con pocos viajes se acercan a la media, como debe ser.

**Paso 6. Neumáticos.** Junta horas, posición, TKPH, presión, motivo de retiro y si sigue en servicio. Ajusta la curva con censura.

**Paso 7. Usar los resultados para mejorar** la vía, el despacho y el entrenamiento. Si se usan para castigar, los datos empezarán a empeorar.

## Ejemplo resuelto con números

**A mano.** Camión de 210 t con 295 t de carga, rampa de 3,2 km al 10 % y rodadura de 2,5 %:

W = 505 · 9,81 · (0,025 + 0,10) · 3,2 = 1 982 MJ → 1 982/(0,40 · 36) = **138 litros** solo para subir.

**GPS.** Un recorrido real de 4 041 m:

| Tratamiento | Distancia |
|---|---|
| Crudo, un punto por segundo | 5 353 m (+32 %) |
| Suavizado y cada 15 s | 3 956 m (−2 %) |

Con la distancia cruda, el consumo por kilómetro parecería 24 % mejor de lo que es.

**Doce operadores,** cada uno con su mezcla de rutas. Parecido (correlación) entre el indicador y el hábito verdadero:

| Indicador | Correlación |
|---|---|
| Litros por hora | 0,78 |
| Descontando ruta y carga | 1,00 |

Con 500 viajes por operador, el cociente recupera casi exactamente el hábito. El operador 9 sale sexto entre los que más gastan por hora, y en realidad es el noveno. Las diferencias verdaderas son de más o menos 3 %; las aparentes, mucho mayores.

**Una ruta nueva y más larga:**

| Modelo | Litros por viaje |
|---|---|
| Real | 247 |
| Física | 249 |
| Boosting | **188** |

El modelo de árboles nunca vio esa rampa y se queda en la más larga que conoce. Si el presupuesto del próximo año depende de él, faltará 24 % de combustible.

**Neumáticos.** De 180, se han retirado 58:

| Estimación | Vida media |
|---|---|
| Promedio de los retirados | 4 266 h |
| Weibull con censura | 5 627 h |
| Verdadera | 5 553 h |

Promediar solo los retirados mira a los que murieron jóvenes. Comprarías 30 % más neumáticos de los necesarios.

## En Python

```python
from math import gamma
import numpy as np
from scipy.optimize import minimize
from sklearn.ensemble import HistGradientBoostingRegressor
rng = np.random.default_rng(6)

# 1. El GPS con ruido alarga el camino
s = np.linspace(0, 4000, 721)                                    # 4 km a 20 km/h, un punto por segundo
xy = np.c_[s, 60 * np.sin(s / 300)] + rng.normal(0, 3, (721, 2))   # error de 3 m
largo = lambda p: np.hypot(*np.diff(p, axis=0).T).sum()
k = 15; suave = np.c_[[np.convolve(xy[:, j], np.ones(k) / k, "valid") for j in (0, 1)]].T
real = largo(np.c_[s, 60 * np.sin(s / 300)])
print(f"distancia real {real:.0f} m | GPS crudo {largo(xy):.0f} m | "
      f"suavizado y cada 15 s {largo(suave[::k]):.0f} m")

# 2. Combustible por viaje: rutas, carga y 12 operadores
n = 6000; op = rng.integers(0, 12, n)
turno = rng.dirichlet(np.ones(3) * .8, 12)                       # a cada operador le tocan rutas distintas
ruta = np.array([rng.choice(3, p=turno[o]) for o in op])
plano, rampa = np.array([1.2, 2.5, 3.5])[ruta], np.array([.8, 1.8, 3.2])[ruta]         # km
pend = np.array([.08, .10, .10])[ruta]
carga = rng.normal(295, 14, n); vacio = 210.0; espera = rng.gamma(4, 1.2, n)          # t y minutos
habito = np.random.default_rng(1).normal(0, .035, 12)            # lo que cada operador gasta de más o de menos
MJ = lambda m, km, i, rr=.025: m * 9.81 * (rr + i) * km          # t · m/s2 · km = MJ
trabajo = MJ(vacio + carga, plano, 0) + MJ(vacio + carga, rampa, pend) + MJ(vacio, plano, 0)
L = (trabajo / (.40 * 36) + 1.1 * espera) * (1 + habito[op]) * np.exp(rng.normal(0, .04, n))     # litros
hora = (2 * plano / 30 + rampa / 13 + rampa / 30) + espera / 60
crudo = np.array([L[op == o].sum() / hora[op == o].sum() for o in range(12)])          # litros por hora
fis = trabajo / (.40 * 36) + 1.1 * espera
ajus = np.array([np.log(L[op == o] / fis[op == o]).mean() for o in range(12)])
r = lambda a: np.corrcoef(a, habito)[0, 1]
print(f"parecido con el hábito verdadero: litros por hora {r(crudo):.2f} | "
      f"descontando ruta y carga {r(ajus):.2f}")
rk = lambda a: np.argsort(np.argsort(-a)) + 1                     # puesto 1: el que más gasta
o = int(np.argmax(rk(habito) - rk(crudo)))
print(f"operador {o}: puesto {rk(crudo)[o]} de 12 entre los que más gastan por hora, "
      f"y en realidad {rk(habito)[o]} de 12 ({habito[o]:+.1%})")

# 3. Una ruta nueva y más larga: física contra datos
X = np.c_[plano, rampa, pend, carga, espera]
m = HistGradientBoostingRegressor(random_state=0).fit(X, L)
q = 500; cn = rng.normal(295, 14, q); en = rng.gamma(4, 1.2, q)
fn = (MJ(vacio + cn, 4.0, 0) + MJ(vacio + cn, 4.5, .10) + MJ(vacio, 4.0, 0)) / (.40 * 36) + 1.1 * en
Xn = np.c_[np.full(q, 4.0), np.full(q, 4.5), np.full(q, .10), cn, en]
print(f"ruta nueva: real {fn.mean():.0f} L por viaje | física {fn.mean() * np.exp(ajus.mean()):.0f} | "
      f"boosting {m.predict(Xn).mean():.0f}")

# 4. Vida de neumáticos: los que siguen rodando también cuentan
vida = 6200 * rng.weibull(3.2, 180); corte = rng.uniform(1500, 7500, 180)
T, falla = np.minimum(vida, corte), vida <= corte                 # horas y si ya se retiró
def nll(p):                                                       # menos log-verosimilitud con censura
    return -(falla * (np.log(p[1] / p[0]) + (p[1] - 1) * np.log(T / p[0])) - (T / p[0]) ** p[1]).sum()
eta, beta = minimize(nll, [5000, 2], method="Nelder-Mead").x
print(f"retirados {falla.sum()} de 180 | media de los retirados {T[falla].mean():.0f} h | "
      f"Weibull con censura {eta * gamma(1 + 1 / beta):.0f} h (β = {beta:.1f}) | "
      f"verdadera {6200 * gamma(1 + 1 / 3.2):.0f} h")
tk = np.mean([(vacio + 295) / 6, vacio / 6]) * 2 * 6.7 / hora[ruta == 2].mean()
print(f"TKPH en la ruta larga: {tk:.0f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La carga del pesómetro es correcta.** Suele tener sesgo por suspensión. Contrasta contra la balanza o contra el tonelaje de planta.
- **Rodadura constante.** Con lluvia o vía mala pasa de 2 % a 6 %. Es la razón más barata de ahorro: mantener la vía.
- **La espera se mide bien.** Un camión en cola consume. Si no la separas, se la cargas al operador.
- **Los operadores rotan entre camiones.** Si cada uno usa siempre el mismo, no puedes separar persona de máquina.
- **Motivos de retiro distintos.** Un corte por roca y un desgaste normal no son la misma falla. Son riesgos en competencia (tema 3.10).

## Comparación con alternativas

| Método | A favor | En contra |
|---|---|---|
| Litros por hora | inmediato | mide la ruta |
| Litros por tonelada-km | mejor comparación | ignora la pendiente |
| Fórmula física | extrapola, explica | necesita rodadura y pendiente |
| Boosting con telemetría | capta detalles | falla con rutas nuevas |
| Híbrido más modelo mixto | separa causas | pide datos ordenados |

## En minería y cemento

- **Es un área con poco estudio.** Una revisión de 57 trabajos en minería superficial encontró que el carguío y el acarreo siguen menos explorados que otras etapas ([Applied Sciences, 2026](https://doi.org/10.3390/app16073246)). Hay espacio para un buen proyecto.
- **Transporte autónomo.** Lo que cambia para un analista: velocidades parejas, menos variación entre viajes, datos completos y otra clase de paradas (obstáculos detectados). La comparación con camiones tripulados debe descontar ruta, turno y edad del equipo.
- **Cantera y despacho de cemento.** La misma fórmula sirve para camiones de carretera; ahí pesa más el aire que la pendiente y se agrega un término con el cuadrado de la velocidad.
- **Paja y residuos.** El costo de un combustible alterno liviano está en el transporte: se llena el volumen antes que el peso.

## En banca

Comparar operadores por litros por hora es comparar analistas por morosidad sin mirar qué cartera les asignaron. Y promediar solo los neumáticos retirados es calcular la vida de los créditos mirando solo los que ya cancelaron.

## Errores comunes

1. **Comparar operadores por litros por hora sin mirar la ruta.**
2. **Sumar la distancia del GPS crudo.**
3. **Promediar la vida solo de los neumáticos retirados.**
4. **Usar la altura del GPS para la pendiente.**
5. **Presupuestar con un modelo que no vio la rampa del próximo año.**
6. **Publicar rankings con diferencias de 1 %** y pocos viajes.

## Práctica guiada

Modela el combustible por viaje con física y con boosting, y compara operadores descontando ruta y carga.

1. Corre el código con 40 viajes por operador en vez de 500. ¿Qué tan confiable queda el orden?
2. Ajusta un modelo mixto con operador y camión, y compara con el promedio simple.
3. Sube la rodadura a 5 % en la ruta 3. ¿Cuánto cuesta esa vía al mes?
4. Construye el híbrido: física más boosting del cociente, y pruébalo en la ruta nueva.
5. Prepara una página para el jefe de mina: tres causas del consumo, en litros, y qué hacer con cada una.

Quedó bien si la primera causa de tu lista no es una persona.

## Preguntas de entrevista técnica

**1. ¿Cómo compararías a dos operadores?** Con el cociente entre consumo real y esperado por viaje, controlando camión, y con el intervalo de cada uno.

**2. ¿Por qué el GPS sobrestima la distancia?** Porque cada error de posición agrega un pequeño zigzag, y sumar miles de zigzags siempre alarga.

**3. ¿Qué es el TKPH y para qué sirve?** Carga media por neumático por velocidad media. Dice si el neumático trabajará sobre su límite térmico.

**4. Te piden la vida media de los neumáticos y la mitad sigue rodando. ¿Qué haces?** Uso un estimador con censura. El promedio de los retirados está sesgado hacia abajo.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: *SME Mining Engineering Handbook* y Hustrulid, Kuchta y Martin, *Open Pit Mine Planning and Design*.
- El despacho está en el tema 12.7 y los modelos mixtos en el 3.14.

## Comprueba que lo entendiste

1. ¿Cuántos litros gasta el mismo camión en bajar vacío 3,2 km con el motor en 40 L/h a 30 km/h?
2. ¿Por qué suavizar demasiado también es un error?
3. Una mina quiere pasar a camiones autónomos. ¿Qué cinco variables pedirías para comparar antes y después?
