# Datos de planta: historiador, laboratorio y mantenimiento

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. El caso real lleva su fuente.

## La idea en una frase

Un modelo de planta vale lo que vale su tabla de datos. La mayor parte del trabajo es lograr que cada fila diga qué hacía el equipo, qué producto salía y si los sensores decían la verdad, todo en el mismo momento.

## Intuición

Pides la historia de un molino y recibes tres cosas que no se hablan. El historiador tiene un dato por segundo, pero nadie anotó cuándo se paró. El laboratorio tiene la finura cada dos horas, con la hora en que se registró y no la hora en que se tomó. Mantenimiento tiene «cambio de rodamiento» con la fecha en que se cerró la orden.

Si las unes por hora sin pensar, la finura de las 10:00 queda al lado de condiciones que no la produjeron. El modelo aprenderá algo, siempre aprende algo, y será falso.

Preparar datos de planta es reconstruir la historia. Primero cuándo estaba en marcha, después qué sensores creer, y al final qué causa va con qué efecto.

## Definición formal

**La cadena del dato.** Sensor → PLC (control local) → DCS o SCADA (control y pantalla) → historiador (guarda la serie) → tabla analítica. Cada paso puede filtrar, redondear o perder.

**Excepción y compresión.** El historiador no guarda todo. Guarda un valor si cambió más que una banda (excepción) o si la recta entre puntos ya no representa la señal (compresión). Una señal «plana» puede ser un proceso quieto, una banda muy ancha o un sensor muerto.

**Etiqueta y modelo de activos.** Cada señal tiene un nombre como 340-WT-101. El modelo de activos dice a qué equipo y a qué área pertenece. La norma ISA-95 ordena esos niveles, del sensor a la empresa.

**Alineación.** Si una muestra tomada en t representa material que pasó por el equipo θ minutos antes, la fila correcta es (x en t − θ, y en t). θ junta tiempo de residencia, transporte y espera.

**Régimen.** Estado de operación: detenido, arranque, estable, cambio de producto. Un modelo se ajusta dentro de un régimen.

## Desarrollo paso a paso

**Paso 1. Escribir la pregunta y su tiempo.** ¿Qué se decide, cada cuánto y con qué se cuenta en ese instante? Eso fija la frecuencia de la tabla.

**Paso 2. Marcar la marcha.** Usa dos señales: corriente o potencia sobre un umbral y alimentación mayor que cero. Quita también los minutos posteriores al arranque, hasta que el equipo se estabilice.

**Paso 3. Revisar cada señal.** Cuatro pruebas simples:

- huecos: porcentaje de minutos sin dato;
- congelada: desviación cero en una hora con el equipo en marcha;
- fuera de rango: valores imposibles para el equipo;
- salto de nivel: cambio brusco que coincide con una calibración o un cambio de instrumento.

**Paso 4. Agregar con sentido.** Un promedio de flujos se hace con toneladas y no con minutos. Los consumos específicos son suma de energía entre suma de toneladas. Nunca promedies cocientes.

**Paso 5. Encontrar el retardo.** Prueba varios θ y mira dónde el ajuste es mejor. Contrástalo con el tiempo físico: volumen del equipo entre caudal. Si no coinciden, investiga antes de aceptar.

**Paso 6. Unir mantenimiento.** La fecha útil es la de la falla o de la parada, que se ve en las señales, y no la del cierre de la orden. Usa la orden para saber qué fue.

**Paso 7. Entregar con un informe.** La tabla viaja con su ficha: periodo, filtros, porcentaje descartado, retardo usado, sensores dudosos.

## Ejemplo resuelto con números

Un molino, 30 días con un dato por minuto, 14 paradas y un separador cuyo sensor se congela 15 horas.

**Informe de calidad.** 2,1 % de huecos en potencia. Detenido 10,5 % del tiempo. El detector encuentra 14 de las 15 horas congeladas: pierde la primera porque necesita una hora de ventana.

**Lo que hace una parada.** Con promedios horarios que incluyen paradas, la carga media es 109 t/h y la potencia parece subir **28,5 kW por cada t/h** adicional. En marcha, la carga media es 121 t/h y la pendiente es **11,0**, que es la verdadera. La primera recta no mide el molino: une el punto «detenido» con el punto «en marcha».

**El retardo.** Una regresión simple de la finura con velocidad del separador y carga:

| Retardo usado | R² |
|---|---|
| 0 min | 0,80 |
| 15 min | 0,92 |
| **25 min** | **0,96** |
| 35 min | 0,88 |
| 60 min | 0,70 |

El verdadero es 25. Con retardo cero el R² de 0,80 parece bueno, y ahí está el peligro: nadie busca un error en un modelo que «ya funciona».

**Lo que guarda el historiador.** Con una banda de 0,5 %, de 2 000 lecturas quedan 567. Alcanza para ver tendencias. No alcanza para analizar vibraciones ni oscilaciones rápidas de un lazo.

## En Python

```python
import numpy as np
import pandas as pd
rng = np.random.default_rng(3)

n = 30 * 1440                                   # 30 días de un molino, un dato por minuto
def lento(sd, tau):                             # perturbación que cambia despacio
    x, e = np.zeros(n), rng.normal(0, sd * np.sqrt(2 / tau), n)
    for i in range(1, n):
        x[i] = x[i - 1] * (1 - 1 / tau) + e[i]
    return x

marcha = np.ones(n, bool)
for i in rng.choice(n - 500, 14, replace=False):     # paradas de 1,5 a 8 horas
    marcha[i:i + rng.integers(90, 480)] = False
carga = np.where(marcha, 120 + lento(7, 300), 0)      # t/h
vel = np.where(marcha, 1000 + lento(40, 200), 0)      # separador, rpm
pot = np.where(marcha, 3600 + 11 * (carga - 120) + rng.normal(0, 25, n), 95)   # kW
finura = 3500 + 4 * (vel - 1000) - 9 * (carga - 120)

d = pd.DataFrame({"carga": carga, "vel": vel, "pot": pot, "marcha": marcha},
                 index=pd.date_range("2026-03-01", periods=n, freq="min"))
k = next(i for i in range(0, n, 60) if marcha[i:i + 900].all())
d.iloc[k:k + 900, 1] = d.iloc[k, 1]                   # el sensor se congela 15 horas
d.loc[d.sample(900, random_state=1).index, "pot"] = np.nan

# 1. Informe de calidad: huecos, señal congelada y tiempo detenido
quieta = d.vel.rolling(60).std().lt(1e-9) & d.marcha
print(f"huecos en potencia {d.pot.isna().mean():.1%} | horas congeladas {quieta.sum() / 60:.1f} "
      f"| detenido {1 - marcha.mean():.1%}")

# 2. Las paradas inventan relaciones: kW por cada t/h adicional
h = d.resample("h").mean(numeric_only=True).dropna()
m = d[d.marcha].dropna()
pend = lambda q: np.polyfit(q.carga, q.pot, 1)[0]
print(f"carga media {h.carga.mean():.0f} t/h con paradas, {m.carga.mean():.0f} en marcha | "
      f"pendiente {pend(h):.1f} kW por t/h con paradas, {pend(m):.1f} en marcha")

# 3. ¿De qué momento es la muestra del laboratorio? Se toma cada 2 horas
lab = pd.Series(finura, index=d.index).shift(25)[::120] + rng.normal(0, 30, n // 120)
sel = d.marcha.rolling(90).min().eq(1)[::120] & ~quieta.rolling(90).max().astype(bool)[::120]
R = {}
for r in range(0, 61, 5):                             # retardos de 0 a 60 minutos
    x = d[["vel", "carga"]].rolling(5).mean().shift(r)[::120][sel]
    A = np.c_[np.ones(len(x)), x]
    b, *_ = np.linalg.lstsq(A, lab[sel], rcond=None)
    e = lab[sel] - A @ b
    R[r] = round(float(1 - e.var() / lab[sel].var()), 2)
print("muestras útiles", int(sel.sum()),
      "| R2 por retardo en minutos:", {r: R[r] for r in (0, 15, 25, 35, 60)})

# 4. Lo que guarda el historiador con una banda muerta de 0,5 %
v = d.vel[-2000:].to_numpy(); guard = [v[0]]
for x in v:
    if abs(x - guard[-1]) > 0.005 * 1000:
        guard.append(x)
print(f"de {len(v)} lecturas se guardan {len(guard)}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **El reloj es el mismo en todos los sistemas.** El laboratorio puede estar en hora local y el historiador en UTC. Compruébalo con un evento que se vea en ambos, como una parada larga.
- **El retardo es constante.** Cambia con la carga: a mitad de caudal, el doble de tiempo. Si la carga varía mucho, calcula θ = volumen/caudal en cada fila.
- **La muestra es puntual.** Muchas son compuestas de dos horas. Entonces la causa es un promedio de esas dos horas y no un instante.
- **El sensor mide lo que dice.** Contrasta balances: si la suma de salidas supera a la entrada, algún medidor miente (tema 12.21).
- **Interpolación.** Rellenar un hueco de ocho horas con una recta inventa estabilidad. Rellena minutos, no turnos.

## Comparación con alternativas

| Forma de trabajar | A favor | En contra |
|---|---|---|
| Exportar a Excel cada vez | rápido para una pregunta | no se repite igual dos veces |
| Script con filtros escritos | repetible, revisable | hay que mantenerlo |
| Tablas curadas por equipo | todos usan la misma verdad | exige dueño y presupuesto |
| Modelar con datos crudos | ninguno | aprende paradas y sensores muertos |

## En minería y cemento

- **Antamina** contó su experiencia en ese orden: primero la arquitectura de datos, después los modelos en operación ([Revista Minería, 2024](https://revistamineria.com.pe/actualidad/mineria-del-futuro:-como-la-arquitectura-de-datos-potencia-el-machine-learning-y-la-ia), dato de la empresa).
- **Concentradora.** El analizador en línea recorre varios flujos y cada uno se actualiza cada 10 a 20 minutos. Entre lecturas, el historiador repite el último valor: no son datos nuevos.
- **Horno.** Entre el silo de crudo y el clínker pasan 30 a 60 minutos. La muestra de clínker de las 12:00 se explica con el crudo y la llama de las 11:00.
- **Seguridad.** El análisis se hace sobre una copia. Un script no debe tener permiso de escritura en la red de control.

## En banca

Es el mismo problema con otros nombres. La fecha de registro y la fecha del evento difieren, el saldo de fin de mes esconde lo que pasó en medio y una tabla «congelada» suele ser una carga que falló. La respuesta también es la misma: tabla a fecha de corte, con su informe de calidad.

## Errores comunes

1. **Promediar por hora sin quitar las paradas.**
2. **Usar la hora en que el laboratorio registró** y no la hora en que se tomó la muestra.
3. **Tratar el último valor repetido como dato nuevo.** Infla el tamaño de muestra.
4. **Promediar cocientes** (kWh/t de cada hora) en vez de sumar arriba y abajo.
5. **Borrar atípicos sin preguntar.** El arranque es raro y es real.
6. **No guardar los filtros.** Dentro de seis meses nadie sabrá por qué faltan 40 días.

## Práctica guiada

Une un año de datos de molino, laboratorio y órdenes de trabajo, y entrega una tabla horaria lista para modelar.

1. Genera con el código un año de molino y agrega 20 órdenes de trabajo con su fecha de cierre, uno a tres días después de la falla.
2. Marca marcha, arranque (primeros 30 minutos) y operación estable.
3. Detecta huecos, señales congeladas y un salto de nivel que tú mismo introduzcas.
4. Halla el retardo del laboratorio y explica si es creíble con el volumen del equipo.
5. Entrega la tabla y una página de calidad: qué se descartó, cuánto y por qué.

Quedó bien si otra persona, con tu página, puede reconstruir la tabla y obtiene el mismo número de filas.

## Preguntas de entrevista técnica

**1. ¿Qué revisas primero cuando te dan datos de un historiador?** Cuándo estaba en marcha el equipo, qué señales están congeladas y con qué criterio guarda el historiador.

**2. ¿Cómo alineas una medición de laboratorio con el proceso?** Con el tiempo físico de residencia y transporte, confirmado con el retardo que mejor ajusta. Si la carga cambia, el retardo también.

**3. El R² es 0,80 a la primera. ¿Estás contento?** Todavía no. Pruebo el retardo, quito paradas y reviso si la relación se mantiene dentro del rango normal de operación.

**4. ¿Por qué no promediar kWh/t por hora?** Porque una hora con 5 toneladas pesa igual que una con 120. Se suma la energía y se divide entre las toneladas.

## Dónde profundizar en tu cuaderno

- *Python for Data Analysis*, en tu cuaderno 06: por su título, para series de tiempo y uniones por fecha con pandas.
- Conviene agregar al cuaderno: Reis y Housley, *Fundamentals of Data Engineering*, y un resumen de la norma ISA-95.

## Comprueba que lo entendiste

1. Un tanque de 60 m³ recibe 180 m³/h. ¿Qué retardo esperas y qué harías si el mejor ajuste sale en 5 minutos?
2. ¿Por qué la pendiente con paradas (28,5) es mayor que la real (11,0)? Dibújalo.
3. Escribe la regla que usarías para decidir que un caudalímetro está congelado y no estable.
