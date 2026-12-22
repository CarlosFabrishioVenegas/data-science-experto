# Optimización de molienda y consumo energético

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

Un molino gasta casi lo mismo moliendo mucho o poco. Por eso el ahorro no está en apagar cosas, sino en pasar más toneladas con la misma potencia, sin perder finura y sin engañarse con un clínker más blando.

## Intuición

Imagina una licuadora prendida todo el día. Consume lo mismo si le echas un puñado de maní o tres. Lo que cambia es cuánto maní molido sacas por hora.

Un molino de bolas es esa licuadora, con dos complicaciones. La primera: lo que ya está fino sigue recibiendo golpes, y eso es energía perdida. Para sacarlo a tiempo existe el **separador**, que devuelve lo grueso y deja ir lo fino. La segunda: el separador se equivoca. Devuelve algo de fino y deja pasar algo de grueso.

Optimizar la molienda es, sobre todo, lograr que el molino vea la carga correcta y que el separador se equivoque menos.

## Definición formal

**Bond:** W = 10·Wi·(1/√P80 − 1/√F80), en kWh/t. F80 y P80 son las mallas (µm) por donde pasa el 80 % de la entrada y de la salida. Wi es la dureza del material.

**Energía específica** = (potencia del molino + auxiliares)/toneladas por hora.

**Carga circulante** = toneladas que devuelve el separador/toneladas frescas.

**Curva de Tromp** T(d): fracción del tamaño d que regresa al molino. Tres números la resumen:

- d₅₀, el tamaño que tiene 50 % de regresar;
- la pendiente, que mide la nitidez del corte;
- el **desvío** (bypass), el piso de la curva: finos que regresan aunque no deberían.

**El problema:** minimizar kWh/t eligiendo alimentación y velocidad del separador, sujeto a residuo ≤ límite, Blaine ≥ límite y capacidad del elevador.

## Desarrollo paso a paso

**Paso 1. Medir el circuito.** Un muestreo con el molino estable: alimentación, salida del molino, retorno y producto, todos con su granulometría.

**Paso 2. Cerrar el balance** (tema 12.21). Sin eso la carga circulante sale de la imaginación.

**Paso 3. Dibujar la curva de Tromp.** Un desvío mayor que 15 % a 20 % señala sobrecarga o fallas del separador: primero se arregla el equipo.

**Paso 4. Comparar con Bond.** El cociente entre lo real y lo teórico dice cuánto hay por ganar.

**Paso 5. Construir un modelo.** Puede ser de balance de poblaciones, como el del código, o de regresión con datos de planta. Entradas: alimentación, separador, dureza, humedad, aditivo.

**Paso 6. Optimizar con restricciones.** La solución casi siempre queda pegada a un límite. Saber cuál es la mitad del valor del ejercicio.

**Paso 7. Probar en planta** con el punto nuevo asignado al azar por turnos y midiendo la dureza.

**Paso 8. Sostenerlo** con control automático (tema 12.27). Si depende de que alguien se acuerde, dura un mes.

## Ejemplo resuelto con números

**A mano.** Clínker con Wi = 14,5, de 10 mm a 45 µm:

W = 10·14,5·(1/√45 − 1/√10 000) = 145·(0,149 − 0,010) = **20,2 kWh/t**.

Con un clínker 5 % más blando son 19,2. Un kWh/t de diferencia sin que nadie haga nada: recuérdalo.

**El circuito simulado.** Molino de 4 200 kW más auxiliares:

| | Actual | Propuesto |
|---|---|---|
| Alimentación | 150 t/h | 164 t/h |
| Velocidad del separador | 100 % | 110 % |
| Residuo en 45 µm | 7,9 % | 8,1 % (máximo 8,6) |
| Blaine | 3 502 | 3 348 (mínimo 3 330) |
| Carga circulante | 104 % | 143 % |
| **Energía** | **33,0 kWh/t** | **30,6 kWh/t** (−7 %) |

El límite que frena es el **Blaine**. Hoy la planta muele más fino de lo necesario, y eso cuesta. Si calidad acepta 3 300, hay más por ganar.

**La curva de Tromp del ejemplo:** regresa 99 % de lo de 156 µm, 50 % de 39 µm y todavía 16 % de lo de 9 µm. Ese 16 % es producto terminado que vuelve a molerse.

**¿Cuánto se ahorra de verdad?** El modelo promete 7 %. Supón que en planta el punto nuevo rinde 3 % y que, por casualidad, el clínker llegó 4,5 % más blando durante la prueba:

| Forma de medir (8 semanas) | Ahorro estimado |
|---|---|
| Antes contra después | **7,2 %** ± 0,9 |
| Antes contra después, corrigiendo dureza | 2,1 % ± 1,5 |
| Turnos al azar | 2,6 % ± 1,1 |
| **Turnos al azar, corrigiendo dureza** | **2,8 %** ± 0,7 |
| Verdadero | 3,0 % |

La primera fila es la más peligrosa del curso: **coincide con lo que prometía el modelo** y está equivocada en más del doble. Todos aplaudirían.

## En Python

```python
import numpy as np
rng = np.random.default_rng(2)

# 1. Bond a mano: energía para llevar clínker de 10 mm a 45 micras
bond = lambda wi, f80, p80: 10*wi*(1/np.sqrt(p80) - 1/np.sqrt(f80))
print(f"Bond: {bond(14.5, 10_000, 45):.1f} kWh/t; con clínker 5 % más blando {bond(13.8, 10_000, 45):.1f}")

# 2. Circuito cerrado de molino de bolas con separador, por clases de tamaño
x = 10_000*2**(-np.arange(0, 25)/2); n = len(x)                  # micras, de grueso a fino
B = np.zeros((n, n))                                             # a qué tamaños van los pedazos de cada clase
for j in range(n - 1):
    r = x[j + 1:]/x[j + 1]; pasa = 0.45*r**0.75 + 0.55*r**3.5    # acumulado que pasa cada tamaño
    B[j + 1:, j] = pasa - np.r_[pasa[1:], 0]
fresca = np.diff(np.r_[0, 1 - np.exp(-(x[::-1]/6000)**1.1)])[::-1]; fresca /= fresca.sum()
HOLD, KW = 95.0, 4200.0                                          # t dentro del molino y potencia en kW
def separa(v):                                                   # curva de Tromp: fracción que vuelve al molino
    d50 = 44*(v/100)**-1.1; return 0.15 + 0.85/(1 + (d50/x)**3.2)
def circuito(Q, v, dureza=1.0):
    """Q: alimentación t/h; v: velocidad del separador %. Devuelve residuo 45, Blaine y carga circulante."""
    S = 0.52/dureza*np.minimum((x/1000)**0.62, 1.7); S[-1] = 0; T = separa(v); rec = np.zeros(n)
    for _ in range(400):
        f = fresca*Q + rec; F = f.sum(); tau = HOLD/F*60/3       # minutos en cada tercio del molino
        for _ in range(3): f = np.linalg.solve(np.eye(n) + tau*(np.eye(n) - B)*S, f)
        nuevo = f*T
        if abs(nuevo.sum() - rec.sum()) < 1e-6*Q: break
        rec = 0.5*rec + 0.5*nuevo
    p = f*(1 - T); p = p/p.sum()
    return 100*p[x > 45].sum(), 1.45e4*(p/x**0.68).sum(), rec.sum()/Q, f
kwht = lambda Q, v: (KW + 550 + 200*(v/100)**3)/Q                # el separador gasta con su velocidad al cubo
Q0, V0 = 150, 100; r, b, cc, sal = circuito(Q0, V0)
print(f"actual {Q0} t/h y {V0}: residuo {r:.1f}, Blaine {b:.0f}, circulante {cc:.0%}, {kwht(Q0, V0):.1f} kWh/t")
print("Tromp, regresa:", {int(a): round(float(c), 2) for a, c in zip(x[12:21:2], separa(V0)[12:21:2])})

# 3. Optimizar: menos kWh/t sin perder calidad ni pasar la capacidad del elevador
mejor = None
for Q in range(140, 201, 3):
    for v in range(85, 131, 5):
        r, b, cc, _ = circuito(Q, v)
        if r <= 8.6 and b >= 3330 and Q*(1 + cc) <= 420 and (mejor is None or kwht(Q, v) < mejor[0]):
            mejor = (kwht(Q, v), Q, v, r, b, cc)
print("óptimo {:.1f} kWh/t, {} t/h, {} %: residuo {:.1f}, Blaine {:.0f}, circulante {:.0%}".format(*mejor))

# 4. La prueba en planta: 8 semanas de turnos de 12 horas; el clínker llega más blando en la segunda mitad
n = 112; blando = np.where(np.arange(n) < n//2, 1.02, 0.975)*np.exp(rng.normal(0, 0.012, n)); REAL = -0.03
gasto = lambda usa: 33*blando**0.95*(1 + REAL*usa)*np.exp(rng.normal(0, 0.018, n))
def efecto(y, usa, con_dureza):
    X = np.c_[np.ones(n), usa, np.log(blando) if con_dureza else np.zeros(n)][:, :3 if con_dureza else 2]
    b, *_ = np.linalg.lstsq(X, np.log(y), rcond=None); e = np.log(y) - X @ b
    se = np.sqrt(e @ e/(n - X.shape[1])*np.linalg.inv(X.T @ X)[1, 1]); return b[1], 1.96*se
antes_despues = (np.arange(n) >= n//2).astype(float); azar = np.zeros(n)
for k in range(0, n, 2): azar[k + rng.integers(2)] = 1           # cada día, un turno al azar usa el punto nuevo
y1, y2 = gasto(antes_despues), gasto(azar)
for q, (e, m) in [("antes y después", efecto(y1, antes_despues, False)),
                  ("antes y después + dureza", efecto(y1, antes_despues, True)),
                  ("turnos al azar", efecto(y2, azar, False)),
                  ("turnos al azar + dureza", efecto(y2, azar, True))]:
    print(f"{q:25s} {e:+.1%} ± {m:.1%}   (verdadero {REAL:+.0%})")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Mezcla perfecta en tres tramos.** Es una aproximación del molino. Para dos cámaras con diafragma, ajusta cada una.
- **Potencia constante.** Cambia con el nivel de bolas y el llenado. Si sobrealimentas, el molino se tapa: baja el sonido, cae la potencia y sube el residuo a la vez.
- **Bond supone un circuito estándar.** Sirve para comparar, no para predecir con precisión un molino vertical o una prensa.
- **Misma calidad significa misma resistencia.** Dos cementos con igual Blaine y distinta distribución de tamaños no rinden igual a 28 días.
- **El modelo vale donde hay datos.** Si nunca pasaste de 158 t/h, 164 es una extrapolación: sube por escalones.

## Comparación con alternativas

| Palanca | Ahorro típico de energía | Costo |
|---|---|---|
| Ajustar carga y separador | bajo a medio | casi nulo |
| Aditivo de molienda | bajo a medio | por tonelada |
| Control predictivo | bajo a medio | medio |
| Separador nuevo | medio | alto |
| Prensa o molino vertical | alto | muy alto |

El orden de la tabla es también el orden sensato para intentarlo.

## En minería y cemento

- **Freeport, Bagdad.** Con recomendaciones de un modelo para el molino reporta 5 % más cobre, y en un trimestre 10 % más tonelaje y un punto de recuperación ([McKinsey Quarterly](https://mckinsey.com/capabilities/mckinsey-digital/our-insights/freeport-mcmoran-turns-data-into-value)). Lo cuenta la consultora que hizo el proyecto.
- **SAG en Chile.** Un modelo estimó 4,4 % más producción si mejora la fragmentación de la voladura ([Materials, 2023](https://doi.org/10.3390/ma16083220)). Es una simulación, no una medición.
- **Cemento.** Una revisión describe control predictivo en la mezcla de crudo y en la molienda, y gemelos de física y datos ([Sustainability, 2024](https://doi.org/10.3390/su16114798), revisión).
- **La oportunidad entre áreas:** la voladura (tema 12.19) muele más barato que el molino.

## En banca

Medir ahorro contra un periodo que cambió de condiciones es atribuir a tu campaña la mejora que trajo la economía. Y optimizar pegado a una restricción es lo de siempre en una cartera: el límite que manda dice dónde conviene negociar.

## Errores comunes

1. **Atribuir al modelo un ahorro que vino de un clínker más blando.**
2. **Reportar kWh/t sin decir la finura.** Moler más grueso siempre «ahorra».
3. **Optimizar el molino y olvidar los ventiladores,** que pueden ser un quinto del consumo.
4. **Perseguir la carga circulante** como si fuera un objetivo. Es un síntoma.
5. **Saltar de golpe al punto óptimo del modelo.**

## Práctica guiada

Propón un punto de operación que reduzca kWh/t sin perder finura y diseña la prueba que lo confirma.

1. Corre el código y relaja el Blaine mínimo a 3 250. ¿Cuánto más se ahorra y qué límite manda ahora?
2. Sube el desvío del separador de 0,15 a 0,30. ¿Cuánto cuesta un separador sucio?
3. Aumenta la dureza 10 % (parámetro `dureza`) y busca el nuevo punto óptimo.
4. Calcula cuántas semanas necesitas para detectar 1,5 % con turnos al azar.
5. Escribe el plan de la prueba: turnos, qué se mide, quién decide parar y por qué.

Quedó bien si tu plan incluye la dureza y una regla para abortar.

## Preguntas de entrevista técnica

**1. ¿Qué dice la curva de Tromp?** Qué parte de cada tamaño regresa al molino. De ahí salen el corte, la nitidez y el desvío.

**2. ¿Por qué más carga circulante puede ahorrar energía?** Porque el material pasa más rápido y se saca fino a tiempo, con menos sobremolienda. Hasta que el elevador o el separador se saturan.

**3. El kWh/t bajó 7 % el mes del proyecto. ¿Lo reportas?** No hasta descontar dureza, finura y producción, y ojalá con una prueba de encendido y apagado.

**4. ¿Qué harías primero en un molino que no conoces?** Un muestreo completo y su balance. Sin eso, cualquier modelo optimiza errores de medición.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Napier-Munn, Morrell, Morrison y Kojovic, *Mineral Comminution Circuits*, y Duda, *Cement Data-Book*.
- La prueba en planta está en el tema 4.15 y el control predictivo en el 12.27.

## Comprueba que lo entendiste

1. Calcula la energía de Bond de un mineral con Wi = 12, de 8 mm a 106 µm.
2. ¿Por qué la potencia casi no depende de las toneladas y qué implica para el ahorro?
3. Tu separador devuelve 30 % de las partículas de 9 µm. ¿Qué revisas?
