# Minería subterránea: ventilación, ciclos y reingreso

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. No reemplaza al reglamento ni al área de seguridad de la mina.

## La idea en una frase

Bajo tierra el aire es un recurso que se programa, igual que un camión. Los datos sirven para mandarlo a donde hay gente y equipos, y para saber cuándo **ir a medir** antes de entrar. Nunca para saltarse la medición.

## Intuición

En tu casa no dejas todas las luces prendidas porque en algún cuarto puede haber alguien. Prendes donde hay gente. Con el aire de una mina pasa lo mismo, y con una diferencia: si te equivocas de cuarto, alguien se queda sin aire.

Por eso no se trabaja con promedios. Que la casa tenga luz «en promedio» no le sirve al que está en la escalera.

## Definición formal

**Ciclo de una labor:** perforar, cargar y volar, ventilar, limpiar, sostener. La labor avanza al ritmo de la tarea que más demora.

**Aire que exige una labor,** en m³/min (D.S. N.° 024-2016-EM y modificatorias, artículos 247, 248 y 254):

- Personas: **3** por persona hasta 1 500 m de altitud. Sube por tramos hasta **6** sobre los 4 000 m [verificar texto vigente].
- Equipos diésel: **3** por cada HP.
- Velocidad del aire: entre **20 y 250 m/min** en labores de explotación, y no menos de 25 si se usa ANFO.

demanda = máximo(velocidad mínima · área, personas + diésel), más las fugas

**Ley del ventilador:** en el mismo circuito, la potencia crece con el **cubo** del caudal.

**Dilución de gases:** C(t) = C₀ · e^(−k·t). Tiempo hasta el límite: t = ln(C₀ / límite) / k.

## Desarrollo paso a paso

**Paso 1. Inventario:** área de cada labor, personas, equipos con su potencia y tareas por turno.

**Paso 2. Calcular la demanda** por labor y por tarea. Manda la mayor de las dos exigencias, no la suma.

**Paso 3. Sumar lo que ocurre a la vez,** hora por hora, más fugas. No la suma de los máximos.

**Paso 4. Ventilar a demanda:** el caudal sigue al programa y a la ubicación de personas y equipos, con un piso y un margen.

**Paso 5. Verificar labor por labor.** El total puede sobrar y faltar en el fondo. Ahí mandan las compuertas y los ventiladores auxiliares.

**Paso 6. Reingreso.** Un sensor fijo lee el gas después de la voladura. El modelo estima cuándo conviene ir a medir. Entra primero quien mide, con su detector, y autoriza el supervisor.

**Paso 7. Contar con cortes de red.** Sin señal, el sistema vuelve al caudal máximo. La falla debe ser hacia lo seguro.

## Ejemplo resuelto con números

**Una labor a mano.** Mina a 4 200 m. Área 12,2 m², 4 personas, equipo de 270 HP.

- Perforando, sin diésel: personas 4 · 6 = 24; velocidad 20 · 12,2 = 244. Manda la velocidad: **244 m³/min**.
- Limpiando, con diésel: 24 + 3 · 270 = **834 m³/min**.

La misma labor pide más del triple según la hora.

**Doce labores.** Si se suma el máximo de cada una: 9 658 m³/min. El pico real, porque no todas limpian a la vez: **6 442**. El promedio: 5 400.

| Operación de los ventiladores | m³/min medio | Potencia | US$ al año | Horas bajo lo exigido |
|---|---|---|---|---|
| Todo al máximo, siempre | 9 658 | 900 kW | 544 320 | 0 % |
| Al promedio que se necesita | 5 400 | 157 kW | 95 142 | **50 %** |
| **A demanda, con 10 % de margen** | 6 245 | 251 kW | **151 901** | 0 % |

- El promedio es lo más barato y deja la mitad de las horas por debajo de la norma, hasta 16 % menos de aire. No es una opción.
- A demanda se usa 65 % del caudal y se gasta 28 % de la energía: 0,65³ = 0,27.
- Ahorro: 392 000 dólares al año a 7 centavos el kWh.

**Reingreso.** Después de 1 500 voladuras simuladas, el CO baja de 25 ppm en 22 minutos de mediana, con casos de 10 y de 44.

| Cuándo ir a medir | Espera media | Todavía hay gas | Minutos de más |
|---|---|---|---|
| 30 minutos fijos | 30 min | **23,2 %** | 8 |
| 60 minutos fijos | 60 min | 0,3 % | 36 |
| Mediana del modelo | 24 min | 49,1 % | 1 |
| **95 % del modelo** | **31 min** | 4,4 % | 7 |

- Media hora fija parece prudente y falla casi una de cada cuatro veces.
- Con la **mediana** se llega con gas la mitad de las veces. Es lo que significa mediana.
- El percentil 95 espera casi lo mismo que la regla de 30 minutos y falla cinco veces menos. Sigue sin ser cero: por eso se mide antes de entrar, siempre.

## En Python

```python
import numpy as np
rng = np.random.default_rng(38)
# ---------- aire que exige cada labor, en m³/min, en una mina a 4 200 m ----------
ALT = 4200; POR_PERSONA = 3 if ALT <= 1500 else 4 if ALT <= 3000 else 5 if ALT <= 4000 else 6
L, H = 12, 24*30; area = rng.choice([12.2, 16., 20.2], L); gente = rng.integers(3, 6, L)
hp = rng.choice([150, 200, 270], L)
TAREA = {"perforar": (3, 0, 20), "cargar y volar": (1, 0, 25), "ventilar": (1, 0, 40),
         "limpiar": (3, 1, 20), "sostener": (3, 0, 20), "sin gente": (1, 0, 0)}   # horas, ¿diésel?, m/min
def pide(i, t):                                        # lo mayor entre velocidad mínima y gente + equipo diésel
    _, diesel, vel = TAREA[t]
    return 0. if t == "sin gente" else max(vel*area[i], POR_PERSONA*gente[i] + 3*hp[i]*diesel)
ciclo = [t for t, (h, _, _) in TAREA.items() for _ in range(h)]
plan = [[ciclo[(h + d) % len(ciclo)] for h in range(H)] for d in rng.integers(0, 12, L)]
Q = np.array([[pide(i, t) for t in plan[i]] for i in range(L)])*1.15               # con 15 % de fugas
print(f"labor 1: {area[0]} m², {gente[0]} personas, equipo de {hp[0]} HP")
print("  " + "; ".join(f"{t} {pide(0, t):.0f}" for t in TAREA)); total, QN = Q.sum(0), Q.max(1).sum()
print(f"suma de los máximos {QN:,.0f}; pico real {total.max():,.0f}; promedio {total.mean():,.0f} m³/min")
# ---------- tres formas de operar los ventiladores; la potencia crece con el cubo del caudal ----------
def informa(n, q):
    kw = 900*(q/QN)**3; falta = 1 - np.minimum(1, q/total)
    print(f"{n:32s}{q.mean():10,.0f}{kw.mean():12.0f} kW{kw.sum()*.07*12:12,.0f}"
          f"{(falta > 0).mean():12.0%}{falta.max():12.0%}")
print("\noperación                       m³/min medio   potencia    US$ al año   horas cortas  peor faltante")
informa("todo al máximo, siempre", np.full(H, QN))
informa("al promedio que se necesita", np.full(H, total.mean()))
informa("a demanda, con 10 % de margen", np.maximum(np.maximum(total, np.roll(total, -1))*1.10, .4*QN))
# ---------- reingreso después de la voladura: el CO se diluye ----------
LIM, n = 25., 1500; C0 = rng.lognormal(np.log(700), .35, n)                       # ppm
k = rng.uniform(420, 820, n)*rng.uniform(.45, .95, n)/rng.uniform(1500, 4200, n)  # renovaciones por minuto
def estima(C0, k, t=np.arange(4, 16, 2.)):             # seis lecturas de un sensor, sin que entre nadie
    y = np.log(C0) - k*t + rng.normal(0, .12, 6); X = np.c_[np.ones(6), t]
    b, r = np.linalg.lstsq(X, y, rcond=None)[:2]; S = r[0]/4*np.linalg.inv(X.T@X)
    B = b + rng.multivariate_normal([0, 0], S, 2000)/np.sqrt(rng.chisquare(4, 2000)/4)[:, None]
    return np.quantile((B[:, 0] - np.log(LIM))/np.maximum(-B[:, 1], .01), [.5, .95])
real = np.log(C0/LIM)/k; P = np.array([estima(a, b) for a, b in zip(C0, k)])
a, m, b = np.quantile(real, [.05, .5, .95])
print(f"\ntiempo real hasta {LIM:.0f} ppm: mediana {m:.0f} min, de {a:.0f} a {b:.0f}")
print("cuándo ir a medir             espera media   todavía hay gas   minutos de más")
for n, t in {"30 minutos fijos": real*0 + 30, "60 minutos fijos": real*0 + 60,
             "mediana del modelo": P[:, 0], "95 % del modelo": P[:, 1]}.items():
    print(f"{n:28s}{t.mean():10.0f} min{(t < real).mean():16.1%}{np.maximum(t - real, 0).mean():16.0f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Un solo gas.** Aquí es CO. El NO₂ de los explosivos y del diésel tiene límites más bajos y se queda en zonas muertas. Hay que medir todos.
- **Mezcla pareja.** En un tope ciego el aire no llega al fondo si la manga está lejos. El sensor en la entrada puede decir 10 ppm con 200 adentro.
- **El programa se cumple.** Las labores se atrasan. La demanda debe seguir a la ubicación real de personas y equipos, no al plan de ayer.
- **Ley cúbica.** Vale si el circuito no cambia. Al mover compuertas cambia la resistencia.
- **Temperatura y madera** también suman aire en la norma. Aquí no se incluyeron.

## Comparación con alternativas

| Enfoque | Ventaja | Límite |
|---|---|---|
| Máximo permanente | simple y seguro | caro |
| Por turno | fácil de operar | no ve los cambios dentro del turno |
| **A demanda con ubicación** | barato y sigue a la gente | red, sensores y mantenimiento |
| Equipos eléctricos | quitan los 3 m³/min por HP | inversión y calor |
| Simulador de redes de ventilación | diseño y cambios de circuito | no opera minuto a minuto |

## En minería y cemento

- **Perú.** Buena parte de las minas medianas es subterránea y está sobre los 4 000 m, donde la exigencia por persona es la más alta. Tres de los anuncios revisados piden o valoran experiencia subterránea, y uno de centro de control menciona ventilación a demanda y ubicación de personas.
- **Datos con huecos.** La señal se pierde en rampas y tajeos. Los equipos guardan y mandan al volver (tema 13.19). Un «sin datos» no es un «sin gente».
- **Productividad.** Treinta minutos menos por voladura, con dos por día y por labor, son una hora diaria de ciclo. Solo vale si la ventilación era el cuello de botella (tema 12.39).
- **Cemento.** Las canteras son a cielo abierto. Aplica en espacios confinados: entrar a un ciclón o a un silo exige medir gases con el mismo rigor.

## En banca

No aplica directo. La lección que viaja es de decisión: cuando equivocarse hacia un lado daña a una persona, no se usa el valor más probable. Se usa un percentil alto y se verifica.

## Errores comunes

1. **Dimensionar por el promedio.**
2. **Sumar todos los máximos** y comprar ventiladores que nunca se necesitan.
3. **Mirar solo el caudal total** y no el que llega a cada labor.
4. **Tomar el pronóstico como permiso de ingreso.**
5. **Leer «sin señal» como «sin gente».**
6. **Olvidar la altitud** en la exigencia por persona y en la potencia real de los motores.

## Práctica guiada

Calcula el aire de una mina a 4 200 m, prográmalo por hora y estima cuándo ir a medir.

1. Corre el código. Baja la mina a 2 800 m. ¿Cuánto cambia la demanda y por qué tan poco?
2. Cambia todos los equipos por eléctricos. ¿Cuánto baja el pico?
3. Coordina las labores para que no limpien más de cinco a la vez. ¿Cuánta energía ahorras?
4. Reduce las lecturas de gas de seis a tres. ¿Qué pasa con la espera del percentil 95?
5. Escribe el procedimiento de reingreso: qué dice el modelo, quién mide, con qué y quién autoriza.

Quedó bien si en ninguna línea de tu procedimiento el modelo autoriza a entrar.

## Preguntas de entrevista técnica

**1. ¿Por qué la ventilación a demanda ahorra tanto?** Porque la potencia crece con el cubo del caudal. Con 65 % del aire se usa cerca de 28 % de la energía.

**2. ¿Qué exigencia manda en una labor sin diésel?** Casi siempre la velocidad mínima por el área. Con diésel, los 3 m³/min por HP.

**3. ¿Qué percentil usarías para el reingreso?** Uno alto, 95 o 99, y solo para decidir cuándo ir a medir. El ingreso lo autoriza la medición.

**4. ¿Qué haces cuando se cae la red de ubicación?** El sistema pasa a caudal máximo y se avisa. La falla debe ir hacia el lado seguro.

## Dónde profundizar en tu cuaderno

- Las fuentes de este cuaderno no tratan ventilación de minas, según sus títulos.
- Tus temas 12.10 (simulación), 1.15 (programación lineal), 12.29 (seguridad) y 13.19 (tiempo real) son la base.
- Conviene agregar a McPherson, *Subsurface Ventilation Engineering*, y el [reglamento peruano actualizado](https://lpderecho.pe/reglamento-de-seguridad-y-salud-ocupacional-en-mineria-ds-024-2016-em/), subcapítulo de ventilación.

## Comprueba que lo entendiste

1. Labor de 16 m², 5 personas y un equipo de 200 HP a 4 500 m. ¿Cuánto aire pide limpiando?
2. Bajas el caudal a 80 %. ¿Qué parte de la energía gastas?
3. El modelo dice 28 minutos y el detector marca 40 ppm a los 30. ¿Qué haces y qué revisas después?
