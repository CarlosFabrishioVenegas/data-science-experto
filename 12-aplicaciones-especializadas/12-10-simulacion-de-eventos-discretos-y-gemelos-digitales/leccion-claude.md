# Simulación de eventos discretos y gemelos digitales

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

Cuando hay colas, el promedio engaña. Simular es vivir el mismo día cientos de veces en la computadora y ver qué cambia de verdad si agregas un carril.

## Intuición

Un consultorio atiende a un paciente cada 10 minutos y llega uno cada 11, en promedio. En papel sobra tiempo. En la sala, la gente espera una hora. ¿Por qué? Porque unas consultas duran 5 minutos y otras 25, y porque los pacientes llegan en grupo a las nueve.

La hoja de cálculo ve los promedios. La simulación ve los grupos.

Se arma como un juego de mesa: fichas (camiones), casilleros con cupo (balanza, carriles) y un reloj que **salta** de evento en evento. No hace falta mover el reloj cada segundo; solo cuando algo ocurre.

Un gemelo digital es ese juego conectado a la planta real: las fichas empiezan donde están los camiones ahora.

## Definición formal

**Entidad:** lo que fluye. **Recurso:** lo que atiende, con capacidad. **Cola:** lo que espera. **Evento:** instante en que cambia el estado.

**Dos tipos de estudio:**

- **con final** (terminating): el día empieza vacío y termina. No hay calentamiento que descartar;
- **de régimen permanente:** se descarta el inicio (calentamiento) porque arrancar vacío no es lo normal.

**Réplica:** una corrida completa con otra semilla. El intervalo se calcula **entre réplicas**, nunca entre camiones de una misma corrida, que se parecen entre sí.

**Números comunes:** comparar dos diseños con los mismos camiones. La diferencia tiene mucho menos ruido.

**Referencia exacta, M/M/c.** Llegadas al azar con tasa λ, c servidores con tasa μ. La espera en cola de Erlang C sirve para verificar el programa.

**Little:** L = λ·W. Camiones adentro = llegadas por hora × horas de permanencia. Vale siempre.

## Desarrollo paso a paso

**Paso 1. Pregunta y medida.** «¿Conviene un cuarto carril de bolsa? Lo mediré con la permanencia media y el porcentaje que pasa de una hora».

**Paso 2. Seguir a diez camiones a pie.** Con cronómetro. Siempre aparece un paso que nadie mencionó.

**Paso 3. Ajustar entradas.** Llegadas por hora del día, tiempos de atención por tipo. Los tiempos suelen tener cola a la derecha: lognormal o gamma.

**Paso 4. Construir** lo más simple que responda la pregunta.

**Paso 5. Verificar:** ¿el programa hace lo que creo? Compara con una fórmula conocida y sigue un camión paso a paso.

**Paso 6. Validar:** ¿se parece a la planta? Simula un mes pasado y compara permanencia y colas reales.

**Paso 7. Experimentar** con réplicas suficientes y números comunes.

**Paso 8. Decidir** con la diferencia, su intervalo y el costo.

**¿Cuándo es un gemelo digital?** Cuando el modelo se sincroniza solo con datos vivos, predice las próximas horas y alguien decide con él. Si no hay sincronización, es una simulación, y está bien que lo sea.

## Ejemplo resuelto con números

**Verificación.** Tres servidores, un cliente cada 2 minutos, atención media de 5. La fórmula da 7,02 minutos de espera. Doce réplicas dan 7,21 ± 0,48. El motor está bien.

**A mano, Little.** 149 camiones en un día de 16 horas útiles son 9,3 por hora. Con 37,2 minutos de permanencia hay en promedio 9,3 · 0,62 = **5,8 camiones** adentro.

**El despacho de cemento.** Una balanza para entrada y salida, tres carriles de bolsa y dos de granel:

- permanencia media: 37,2 ± 1,1 minutos; el 10 % más lento pasa de 60;
- un solo día puede salir en 26 o en **77** minutos. Con una sola corrida puedes demostrar lo que quieras.

**¿Qué conviene hacer?**

| Alternativa | Media | Cambio | Ruido sin números comunes |
|---|---|---|---|
| Un carril más de bolsa | 35,8 | −1,4 ± 0,2 | ± 1,6 |
| **Segunda balanza** | 29,1 | **−8,0 ± 0,8** | ± 1,2 |
| **Citas repartidas** | 30,3 | **−6,9 ± 1,0** | ± 1,2 |
| Carril y balanza | 26,3 | −10,9 ± 0,9 | ± 1,1 |

El pedido era «un carril más». La simulación dice que casi no ayuda: **el cuello es la balanza**, que cada camión usa dos veces. Y repartir citas, que no necesita obra, logra casi lo mismo que comprar otra balanza.

Mira también la última columna. Sin números comunes, el efecto del carril (1,4) queda tapado por su propio ruido (1,6). Con ellos se ve con claridad y sin gastar más cómputo.

## En Python

```python
import numpy as np
import simpy                                     # en Colab: !pip install simpy
from math import factorial

# 1. Verificar el motor contra una fórmula conocida: cola M/M/c
def mmc(lam, mu, c):                             # espera media en cola, fórmula de Erlang C
    a = lam/mu; p0 = 1/(sum(a**k/factorial(k) for k in range(c)) + a**c/factorial(c)*c/(c - a))
    return p0*a**c/factorial(c)*c/(c - a)/(c*mu - lam)
def prueba(semilla, lam=0.5, mu=0.2, c=3, T=40_000, calor=4_000):
    rng = np.random.default_rng(semilla); env = simpy.Environment(); srv = simpy.Resource(env, c); esp = []
    def cliente():
        t = env.now
        with srv.request() as r:
            yield r
            if t > calor: esp.append(env.now - t)                # descarta el calentamiento
            yield env.timeout(rng.exponential(1/mu))
    def llegadas():
        while True: yield env.timeout(rng.exponential(1/lam)); env.process(cliente())
    env.process(llegadas()); env.run(T); return np.mean(esp)
ic = lambda v: 1.96*np.std(v, ddof=1)/np.sqrt(len(v))
v = [prueba(s) for s in range(12)]
print(f"espera M/M/3: fórmula {mmc(.5, .2, 3):.2f} min; simulada {np.mean(v):.2f} ± {ic(v):.2f} (12 réplicas)")

# 2. Despacho de cemento: balanza única, carriles de bolsa y de granel, de 6 a 22 horas
HORA, CAM = [0, 5, 7, 9, 12, 15, 19, 22, 23], [0, 2, 12, 14, 8, 11, 5, 1, 0]
TASA = np.interp(np.arange(24), HORA, CAM)       # camiones por hora a lo largo del día
def dia(semilla, bolsa=3, granel=2, balanzas=1, citas=False):
    """Un día completo. Cada camión trae sus propios números al azar, los mismos en todos los escenarios."""
    rng = np.random.default_rng(semilla); env = simpy.Environment(); tot = []
    bal = simpy.Resource(env, balanzas)
    car = {"b": simpy.Resource(env, bolsa), "g": simpy.Resource(env, granel)}
    t = np.sort(np.concatenate([h*60 + rng.uniform(0, 60, rng.poisson(TASA[h])) for h in range(24)]))
    if citas: t = np.linspace(6*60, 20*60, len(t)) + rng.normal(0, 12, len(t)); t = np.sort(np.maximum(t, 330))
    n = len(t); ln = lambda m, cv: m*np.exp(rng.normal(0, cv, n))
    tipo = np.where(rng.random(n) < 0.6, "b", "g")
    pesa1, pesa2 = ln(2.0, 0.25), ln(2.4, 0.25); carga = np.where(tipo == "b", ln(16, 0.35), ln(13, 0.3))
    def camion(k):
        yield env.timeout(t[k]); ini = env.now
        for rec, dur in [(bal, pesa1[k]), (car[tipo[k]], carga[k] + 3), (bal, pesa2[k])]:
            with rec.request() as r:
                yield r
                yield env.timeout(dur)
        tot.append(env.now - ini)
    for k in range(n): env.process(camion(k))
    env.run(); x = np.array(tot); return x.mean(), np.quantile(x, 0.9), (x > 60).mean(), n
REP = 200; base = np.array([dia(s) for s in range(REP)])
m, p90, hora, cam = base.mean(0)
print(f"hoy: {cam:.0f} camiones; media {m:.1f} ± {ic(base[:, 0]):.1f} min; P90 {p90:.0f}; "
      f"más de una hora {hora:.0%}; un solo día va de {base[:, 0].min():.0f} a {base[:, 0].max():.0f} min")
# 3. Alternativas, con los mismos camiones (números comunes)
for q, kw in [("un carril más de bolsa", {"bolsa": 4}), ("segunda balanza", {"balanzas": 2}),
              ("citas repartidas", {"citas": True}), ("carril y balanza", {"bolsa": 4, "balanzas": 2})]:
    alt = np.array([dia(s, **kw) for s in range(REP)])[:, 0]; dif = alt - base[:, 0]
    otra = np.array([dia(s + 9_000, **kw) for s in range(REP)])[:, 0]                # con otros camiones
    suelto = 1.96*np.sqrt(otra.var(ddof=1)/REP + base[:, 0].var(ddof=1)/REP)
    print(f"{q:23s} {alt.mean():5.1f} min; cambio {dif.mean():+.1f} ± {ic(dif):.1f} "
          f"(sin números comunes ± {suelto:.1f})")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Tiempos independientes.** Si el turno de noche es más lento, modela el turno.
- **Nadie se va.** Un chofer que ve 20 camiones quizá se retira. Agrega un límite de paciencia.
- **Distribuciones ajustadas con pocos datos.** Prueba con ±10 % en las medias y mira si la decisión cambia.
- **Uso cercano al 100 %.** La espera explota y el intervalo también. Necesitarás muchas más réplicas.
- **Validar solo el promedio.** Compara también los percentiles y la hora pico.

## Comparación con alternativas

| Herramienta | A favor | En contra |
|---|---|---|
| Promedios en hoja de cálculo | minutos | no ve colas |
| Fórmulas de colas | exactas | casos simples |
| **Eventos discretos** | casi cualquier regla | datos y validación |
| Basada en agentes | comportamiento | difícil de calibrar |
| Optimización (tema 1.15) | decide sola | ignora el azar |

Se complementan: la optimización propone y la simulación prueba.

## En minería y cemento

- **Qué se está haciendo.** Una revisión de gemelos digitales con IA en minería entre 2015 y 2025 encuentra que la mayoría trata equipos, plantas y sistemas de operación ([Technologies, 2026](https://www.mdpi.com/2227-7080/14/5/269), revisión).
- **Buenos usos:** despacho de cemento, puerto, taller de mantenimiento, chancado con pila intermedia (tema 12.9), flota (tema 12.7).
- **Mal uso:** pagar un «gemelo» con gráficos en 3D cuando la pregunta era si faltaba una balanza.
- **SimPy es gratuito** y corre en Colab. Los paquetes comerciales agregan animación, que ayuda a convencer.

## En banca

Agencias, centros de contacto y mesas de aprobación son colas. La misma lección sorprende ahí: agregar analistas en la etapa equivocada no mueve el plazo total. Y los números comunes son la técnica que reduce el ruido al comparar dos carteras con los mismos escenarios (tema 2.8).

## Errores comunes

1. **Sacar conclusiones de una sola corrida.**
2. **Usar promedios como tiempos fijos.** Desaparecen las colas que querías estudiar.
3. **Calcular el intervalo con todos los camiones** como si fueran independientes.
4. **Simular todo el detalle** y no terminar nunca.
5. **Llamar gemelo digital** a un modelo sin conexión con la planta.

## Práctica guiada

Simula el despacho de cemento desde la llegada del camión hasta la salida y evalúa un carril más.

1. Corre el código y sube la demanda 15 %. ¿Qué alternativa aguanta mejor?
2. Agrega pesaje automático que baja el tiempo de balanza a la mitad. Compáralo con la segunda balanza.
3. Haz que 10 % de los camiones llegue sin documentos y vuelva a la cola.
4. Calcula cuántas réplicas necesitas para un intervalo de ±0,5 minutos.
5. Prepara la recomendación con costo por minuto ahorrado de cada opción.

Quedó bien si tu recomendación sobrevive a un ±10 % en los tiempos.

## Preguntas de entrevista técnica

**1. ¿Verificar y validar es lo mismo?** No. Verificar: el programa hace lo que quise. Validar: lo que quise se parece a la realidad.

**2. ¿Cuántas réplicas haces?** Las que den el ancho de intervalo que la decisión necesita. Parto de 20, mido la desviación y calculo.

**3. ¿Qué son los números comunes?** Usar los mismos sorteos en los dos diseños. Como ambos viven el mismo día difícil, la diferencia queda limpia.

**4. ¿Cuándo no simularías?** Cuando una fórmula o un promedio responde, o cuando no hay datos para validar.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Law, *Simulation Modeling and Analysis*.
- La teoría de colas está en el tema 10.11, la simulación Monte Carlo en el 2.8 y las colas de la flota en el 12.7.

## Comprueba que lo entendiste

1. Con 12 camiones por hora y 45 minutos de permanencia, ¿cuántos hay adentro?
2. ¿Por qué un proceso con 85 % de uso puede tener colas largas?
3. Tu simulación da 30 minutos y la planta 48. ¿Qué tres cosas revisas?
