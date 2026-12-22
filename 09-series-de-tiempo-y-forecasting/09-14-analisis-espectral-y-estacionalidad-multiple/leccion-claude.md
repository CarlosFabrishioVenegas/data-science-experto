# Análisis espectral y estacionalidad múltiple

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Toda serie se puede escribir como suma de ondas. Mirar cuánta energía lleva cada frecuencia revela ciclos y fallas que en la gráfica del tiempo no se ven.

## Intuición

Escuchas un acorde de guitarra. El oído recibe un solo sonido, y sin embargo un músico te dice «son tres notas: do, mi y sol». Separó la mezcla en sus frecuencias.

La transformada de Fourier es ese oído. Le das una hora de vibración de una bomba y contesta: «hay una nota fuerte a 29 Hz, que es el giro del eje, y algo raro a 105».

Con la demanda de electricidad pasa igual, solo que las notas son lentas: una vuelta al día, otra a la semana, otra al año.

Dos trampas esperan. Si miras muy poco seguido, una nota rápida se disfraza de lenta, como las ruedas que parecen girar al revés en las películas. Y si la serie tiene tendencia, el análisis cree que hay una onda larguísima y no ve nada más.

## Definición formal

**Transformada discreta:** X(f) = Σ xₜ·e^(−2πi·f·t). **Periodograma:** P(f) ∝ |X(f)|². Es el reparto de la varianza por frecuencias.

**Resolución:** con T segundos de registro, dos frecuencias se distinguen si difieren más de 1/T.

**Nyquist:** muestreando a fs solo se ve hasta fs/2. Lo que está por encima aparece reflejado: |f − fs|. Eso es **aliasing** y no se corrige después; hay que filtrar **antes** de digitalizar.

**Fuga espectral:** un registro que corta la onda a medio ciclo reparte su energía a los lados. Una **ventana** (Hann) suaviza los bordes y la reduce.

**Welch:** promediar periodogramas de tramos. Menos ruido, menos resolución.

**Estacionalidad con Fourier:** para un periodo p se agregan K pares sen(2πkt/p), cos(2πkt/p). K se elige con AIC o validación.

**Rodamiento, pista externa:** f = (n/2)·f_giro·(1 − (d/D)·cos φ), con n bolas, d su diámetro y D el del círculo de paso.

**Envolvente:** filtrar alrededor de una resonancia y tomar la amplitud (Hilbert). Recupera el ritmo de los golpes.

## Desarrollo paso a paso

**Paso 1. Fijar la frecuencia de muestreo:** al menos 2,5 veces la mayor que te interesa, con filtro previo.

**Paso 2. Quitar tendencia y media.** Sin eso el primer pico es falso.

**Paso 3. Periodograma con ventana** y mirar en escala logarítmica.

**Paso 4. Nombrar los picos** en periodos (horas, días) o en múltiplos del giro.

**Paso 5. Reconocer armónicos.** Un ciclo que no es una onda perfecta deja picos en el doble, el triple… No son ciclos nuevos.

**Paso 6. Para pronosticar,** usar esos periodos como términos de Fourier en una regresión o un ARIMA. Para descomponer, MSTL.

**Paso 7. Para vibraciones,** calcular las frecuencias de falla del rodamiento y buscarlas en la envolvente.

**Paso 8. Seguirlas en el tiempo.** Importa más el crecimiento del pico que su altura de un día.

## Ejemplo resuelto con números

**Frecuencia de falla a mano.** Motor a 1 750 rpm (29,17 Hz), 9 bolas, d/D = 0,2:

f = 4,5·29,17·0,8 = **105 Hz**.

**Demanda horaria de 16 semanas:**

| | Picos principales |
|---|---|
| Con tendencia | 2 688 h (53 %), 1 344 h (13 %), 24 h (8 %) |
| **Sin tendencia** | **24 h (61 %), 168 h (19 %), 12 h (7 %)** |

2 688 horas es la longitud del registro: no es un ciclo, es la rampa disfrazada. El de 12 horas es armónico del diario, no una segunda jornada.

**Aliasing.** Una vibración de 47 Hz medida 50 veces por segundo aparece en **3 Hz**. Nada en los datos te avisa.

**Fuga.** Un tono fuerte en 100,5 Hz y otro cien veces menor en 130 Hz. Con ventana rectangular el débil sobresale 3 dB: invisible. Con Hann, **55 dB**.

**El rodamiento.** Cada golpe de la bola es corto y hace sonar la carcasa a 3 000 Hz:

| Dónde se busca | Altura del pico de 105 Hz |
|---|---|
| Espectro directo | 2,6 veces su entorno |
| **Envolvente** | **96 veces** |

El golpe no «suena» a 105 Hz: suena agudo 105 veces por segundo. Por eso el espectro directo casi no lo muestra.

**Pronóstico de una semana:**

| Modelo | Error (RMSE) | AIC |
|---|---|---|
| Igual que ayer | 45,8 | |
| Igual que hace una semana | 29,5 | |
| 1 par diario | 22,7 | 15 867 |
| 2 pares diarios | 21,0 | 15 379 |
| **2 diarios y 1 semanal** | **13,8** | **13 255** |
| 8 diarios y 6 semanales | 13,9 | 13 277 |

El ruido puesto en la simulación era de 14: no hay nada más que ganar. Agregar 11 pares extra no ayudó y el AIC lo notó.

## En Python

```python
import numpy as np
from scipy.signal import butter, filtfilt, hilbert, periodogram, welch
rng = np.random.default_rng(7)

# 1. Demanda horaria de 16 semanas: ¿qué ciclos tiene? Con y sin quitar la tendencia
n = 16*168; t = np.arange(n)
dia = 40*np.sin(2*np.pi*(t - 8)/24) + 14*np.sin(4*np.pi*(t - 3)/24); semana = 22*np.sin(2*np.pi*(t - 30)/168)
y = 500 + 0.12*t + dia + semana + rng.normal(0, 14, n)
def picos(x, k=4):
    f, P = periodogram(x - x.mean()); o = np.argsort(P[1:])[::-1][:k] + 1
    return ", ".join(f"{1/f[i]:.0f} h ({P[i]/P[1:].sum():.0%})" for i in o)
recta = np.polyval(np.polyfit(t, y, 1), t)
print("ciclos con tendencia:", picos(y)); print("ciclos sin tendencia:", picos(y - recta, 3))

# 2. Aliasing: una vibración de 47 Hz medida a 50 muestras por segundo
fs = 50; s = np.arange(0, 8, 1/fs); f, P = periodogram(np.sin(2*np.pi*47*s), fs)
print(f"47 Hz medidos a {fs} Hz aparecen en {f[P.argmax()]:.0f} Hz")

# 3. Fuga espectral: un tono fuerte tapa a otro débil si la ventana es rectangular
fs = 1000; s = np.arange(0, 1, 1/fs); x = np.sin(2*np.pi*100.5*s) + 0.01*np.sin(2*np.pi*130*s)
for v in ("boxcar", "hann"):
    f, P = periodogram(x, fs, window=v); piso = np.median(P[(f > 115) & (f < 145)])
    pico = P[np.abs(f - 130) < 1].max()
    print(f"ventana {v:7s} el tono de 130 Hz sobresale {10*np.log10(pico/piso):.0f} dB")

# 4. Rodamiento con falla en la pista externa: 9 bolas, 1 750 rpm, relación de diámetros 0,2
fr = 1750/60; bpfo = 9/2*fr*(1 - 0.2); fs = 12_000; T = 4; s = np.arange(0, T, 1/fs)
x = 0.6*np.sin(2*np.pi*fr*s) + 0.25*np.sin(4*np.pi*fr*s) + rng.normal(0, 0.35, len(s))
for g in np.arange(0, T, 1/bpfo):                # cada golpe hace sonar la carcasa a 3 000 Hz
    g += rng.normal(0, 0.01/bpfo); k = (s >= g) & (s < g + 0.006); u = s[k] - g
    x[k] += 0.75*np.exp(-900*u)*np.sin(2*np.pi*3000*u)
def fuerza(z, f0):                               # altura del pico contra sus vecinos
    f, P = welch(z - z.mean(), fs, nperseg=fs); c = np.abs(f - f0) <= 1.5; v = (np.abs(f - f0) < 20) & ~c
    return P[c].max()/np.median(P[v])
b, a = butter(4, [2500/(fs/2), 3500/(fs/2)], "band"); envol = np.abs(hilbert(filtfilt(b, a, x)))
print(f"falla teórica en {bpfo:.0f} Hz; pico en el espectro directo, {fuerza(x, bpfo):.1f} veces su entorno; "
      f"en la envolvente, {fuerza(envol, bpfo):.0f}")
f, P = welch(envol - envol.mean(), fs, nperseg=fs); print(f"máximo de la envolvente en {f[P.argmax()]:.0f} Hz")

# 5. Pronosticar una semana con dos estacionalidades: términos de Fourier
def fourier(t, kd, ks):
    c = [np.ones_like(t, float), t/n]
    for p, K in ((24, kd), (168, ks)):
        for k in range(1, K + 1): c += [np.sin(2*np.pi*k*t/p), np.cos(2*np.pi*k*t/p)]
    return np.stack(c, 1)
h = 168; tr = n - h
def rmse(p): return np.sqrt(np.mean((p - y[tr:])**2))
print(f"RMSE: como ayer {rmse(np.tile(y[tr - 24:tr], 7)):.1f}; como hace una semana {rmse(y[tr - 168:tr]):.1f}")
for kd, ks in ((1, 0), (2, 0), (2, 1), (8, 6)):
    X = fourier(t[:tr], kd, ks); b, *_ = np.linalg.lstsq(X, y[:tr], rcond=None); e = y[:tr] - X @ b
    aic, r = tr*np.log(e @ e/tr) + 2*X.shape[1], rmse(fourier(t[tr:], kd, ks) @ b)
    print(f"Fourier con {kd} pares diarios y {ks} semanales: RMSE {r:.1f} · AIC {aic:,.0f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Frecuencia constante.** Si el motor cambia de velocidad, los picos se embarran. Muestrea por vuelta y no por tiempo.
- **Datos parejos en el tiempo.** Con huecos, usa Lomb-Scargle.
- **Ciclos que cambian de forma.** El patrón de verano difiere del de invierno. MSTL o términos que varíen lentamente.
- **Picos por azar.** Entre 1 000 frecuencias, algunas sobresalen siempre. Compara con el nivel de ruido y repite con otro tramo.
- **Eventos cortos.** Fourier promedia todo el registro. Para algo que dura un segundo usa onditas o un espectrograma.

## Comparación con alternativas

| Herramienta | Úsala para |
|---|---|
| Periodograma | descubrir ciclos |
| Autocorrelación | verlos en el tiempo |
| MSTL, STL | separar tendencia y ciclos |
| Fourier en regresión | pronosticar con varios periodos |
| Onditas | eventos cortos, cambios |
| Red convolucional 1D (8.5) | clasificar señales con ejemplos |

## En minería y cemento

- **Vibraciones de reductores, molinos y ventiladores.** El espectro dice **qué** falla: desbalance en 1 vez el giro, desalineación en 2, engranajes en su frecuencia de engrane, rodamientos en la envolvente.
- **Etapas de una falla.** Primero sube la envolvente y mucho después el nivel global. Ahí se ganan las semanas del tema 12.1.
- **Horno y circuitos.** Una oscilación de 40 minutos en la temperatura suele ser un lazo mal sintonizado, no el proceso (tema 12.27).
- **Demanda de la planta.** Los ciclos diario y semanal de la tarifa se ven en el consumo.

## En banca

Pagos con ciclo quincenal y mensual, retiros con ciclo semanal, consumo con ciclo anual. Son estacionalidades múltiples y se modelan igual. Cuidado con el mes: dura 28, 30 o 31 días, así que conviene usar «día antes del pago» y no un periodo fijo.

## Errores comunes

1. **Interpretar picos de una serie con tendencia sin quitarla.**
2. **Llamar ciclo a un armónico.**
3. **Muestrear lento** y culpar al método.
4. **Usar la ventana rectangular** con tonos muy distintos.
5. **Agregar pares de Fourier** hasta copiar el ruido.

## Práctica guiada

Halla la frecuencia de falla de un rodamiento o los ciclos de una demanda horaria.

1. Corre el código y cambia la velocidad a 1 180 rpm. Calcula a mano la nueva frecuencia y encuéntrala.
2. Baja la fuerza de los golpes a la mitad. ¿Hasta cuándo la envolvente la detecta?
3. Agrega un ciclo anual a dos años de demanda y un término de Fourier para él.
4. Haz el espectrograma de un arranque de motor.
5. Descarga un registro público de rodamientos y encuentra la pista dañada.

Quedó bien si puedes decir la frecuencia esperada antes de mirar la gráfica.

## Preguntas de entrevista técnica

**1. ¿Qué es el aliasing y cómo se evita?** Una frecuencia mayor que la mitad del muestreo aparece como otra menor. Se evita con un filtro analógico antes de digitalizar.

**2. ¿Para qué sirve una ventana?** Para reducir la fuga: baja los bordes del registro y deja ver tonos débiles junto a fuertes, a cambio de picos algo más anchos.

**3. ¿Cómo modelas estacionalidad diaria y semanal a la vez?** Términos de Fourier para cada periodo, con K elegido por AIC o validación, y errores autocorrelacionados.

**4. ¿Por qué se usa la envolvente en rodamientos?** Porque los golpes excitan una resonancia de alta frecuencia y su ritmo está en la amplitud, no en el tono.

## Dónde profundizar en tu cuaderno

- *49 - Time Series Analysis (1994) - James D. Hamilton* y *Análisis de Series Temporales - Daniel Peña*, en tu cuaderno 09: por sus títulos, para la teoría de series.
- Conviene agregar: Shumway y Stoffer, *Time Series Analysis and Its Applications*, y Randall, *Vibration-based Condition Monitoring*.

## Comprueba que lo entendiste

1. ¿En qué frecuencia aparece un tono de 70 Hz muestreado a 100 Hz?
2. ¿Cuántos segundos necesitas para separar 29,2 de 29,7 Hz?
3. En una serie diaria ves picos de 7 y 3,5 días. ¿Cuántos ciclos hay?
