# Detección de anomalías en series

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Raro no significa alto ni bajo: significa distinto de lo que tocaba en ese momento. Primero se modela lo normal y después se decide cuánta sorpresa merece levantar el teléfono.

## Intuición

Tu perro ladra. A las seis de la tarde, cuando llega el cartero, no te levantas. A las tres de la mañana, sí. El volumen es el mismo; cambia lo que esperabas a esa hora.

Un umbral fijo es alguien que solo reacciona al volumen. Si lo pone bajo, se levanta todas las tardes. Si lo pone alto, duerme mientras entran a robar en silencio.

Hay además varias clases de rareza. Un ladrido aislado. Un perro que ladra normal pero a otra hora. Un perro que desde el martes ladra un poquito menos. Y un perro que lleva seis horas en silencio absoluto. **Ninguna regla detecta las cuatro.**

## Definición formal

**Tipos.** Puntual: un valor aislado. Contextual: valor normal en mal momento. De tramo: un segmento con forma extraña. Cambio de régimen: el nivel o la variación cambian y se quedan.

**Residuo** = observado − esperado. Lo esperado puede ser la mediana de esa hora, un pronóstico o un suavizado.

**Escala robusta:** MAD = mediana(|r − mediana(r)|), y σ ≈ 1,4826·MAD. No se infla con los mismos valores raros que buscas.

**CUSUM:** S = máx(0, S + z − k). Acumula desvíos chicos y sostenidos. Alarma cuando S > h.

**Detección de cambios fuera de línea.** Partir la serie en tramos que minimicen Σ costo(tramo) + β·(número de cambios). **PELT** lo resuelve exacto y rápido. β evita ver cambios en todas partes.

**Matriz de perfiles:** para cada ventana, la distancia a su ventana más parecida. La que no se parece a ninguna es la anómala.

**Medidas útiles:** eventos detectados, **retraso** y falsas alarmas por mes. La precisión por punto casi no dice nada.

## Desarrollo paso a paso

**Paso 1. Preguntar qué se hará con la alarma.** Si nadie actuará, no la construyas.

**Paso 2. Listar qué anomalías importan** y elegir una regla para cada una.

**Paso 3. Definir lo normal** con un periodo limpio y confirmado por operación.

**Paso 4. Calcular residuos** contra su contexto: hora, carga, tipo de mineral.

**Paso 5. Fijar el umbral por falsas alarmas al mes.** Simula o usa datos sanos. Dos por mes por equipo es un buen punto de partida.

**Paso 6. Agrupar.** Veinte alarmas seguidas son un evento.

**Paso 7. Contrastar con la bitácora:** cambio de forros, parada, calibración. Muchas anomalías son mantenimientos que nadie avisó.

**Paso 8. Aprender de cada caso.** Etiqueta: real, esperada, sensor. En seis meses tendrás datos para un modelo.

## Ejemplo resuelto con números

**CUSUM a mano** con k = 0,5 y h = 4. Residuos en sigmas: 0,8, 1,2, 0,9, 1,6, 1,1, 1,5, 1,3.

S: 0,3 → 1,0 → 1,4 → 2,5 → 3,1 → 4,1. Alarma en el **sexto** dato. Ninguno pasó de 2 sigmas.

**Un molino, 45 días, medición cada media hora.** Baja carga de 18 a 23 horas por tarifa. Cuatro clases de evento, 60 series distintas:

| Regla | Pico | Contexto | Nivel (−2 %) | Sensor pegado | Falsas al mes |
|---|---|---|---|---|---|
| Umbral fijo de 3 sigmas | 0 % | 0 % | 0 % | 0 % | 0,0 |
| **Contra su hora** | **100 %** | **100 %** | 95 %, en 49,5 h | 12 % | 0,2 |
| **CUSUM** | 2 % | 100 % | **100 %, en 3,8 h** | 38 % | 2,5 |
| **Sin movimiento** | 0 % | 0 % | 0 % | **100 %, en 2,5 h** | 0,0 |

Lo primero que salta: el umbral fijo **no vio nada en 60 series**. No falló una vez; está mal planteado. La baja nocturna infla tanto su sigma que un pico de 420 kW cabe adentro. Y su cero de falsas alarmas se ve muy bien en un reporte.

Lo segundo: cada regla es experta en una cosa. Tres reglas sencillas juntas cubren todo, con menos de tres falsas alarmas al mes.

**¿Cuándo cambió el régimen?** El 2 % de caída empezó en el día 27,2 (forros nuevos):

| PELT | Cambios encontrados |
|---|---|
| Suponiendo datos independientes | días 20,1, 20,2 y 27,1 |
| **Corregido por autocorrelación** | **día 27,1** |

Los datos vecinos se parecen, y sin corregir eso el método ve cambios que no son. Con la penalidad corregida queda uno, a dos horas de lo que dice la bitácora.

## En Python

```python
import numpy as np
rng = np.random.default_rng(15)
D, H = 45, 48                                    # días y medias horas; potencia de un molino en kW
n = D*H; t = np.arange(n); h = t % H
perfil = 3900 + 260*np.cos(2*np.pi*(h - 6)/H) - 380*((h >= 36) & (h < 46))     # baja carga de 18 a 23 h

def serie(rng, con_eventos=True):
    e = np.zeros(n); w = rng.normal(0, 45, n)
    for k in range(1, n): e[k] = 0.4*e[k - 1] + w[k]
    x = perfil + e; ev = []
    if con_eventos:
        for d in (17, 23, 38): k = d*H + 20; x[k] += 420; ev.append(("pico", k, k + 1))
        k = 20*H + 6; x[k:k + 6] = 3520 + rng.normal(0, 45, 6); ev.append(("contexto", k, k + 6))
        k = 27*H + 10; x[k:] -= 75; ev.append(("nivel", k, 38*H))              # 2 % menos: forros nuevos
        k = 41*H + 8; x[k:k + 10] = x[k]; ev.append(("pegado", k, k + 10))
    return x, ev
APR = 14*H                                       # las dos primeras semanas, sin fallas, sirven de referencia
def residuo(x):                                  # contra la mediana de cada media hora, en unidades de MAD
    med = np.median(x[:APR].reshape(-1, H), axis=0)[h]; r = x - med
    return r/(1.4826*np.median(np.abs(r[:APR])))
def fijo(x): m, s = x[:APR].mean(), x[:APR].std(); return np.abs(x - m) > 3*s
def estacional(x): return np.abs(residuo(x)) > 4.5
def cusum(x, k=0.5, lim=12):
    z = np.clip(residuo(x), -3, 3); s = np.zeros(2); a = np.zeros(n, bool)
    for i in range(APR, n):                      # recorta los picos para que uno solo no la dispare
        s = np.maximum(0, s + np.array([z[i], -z[i]]) - k)
        if s.max() > lim: a[i] = True; s[:] = 0
    return a
def quieto(x, m=5): return np.array([i >= m and np.ptp(x[i - m:i + 1]) == 0 for i in range(n)])
REGLAS = {"umbral fijo, 3 sigmas": fijo, "contra su hora": estacional, "CUSUM": cusum, "sin movimiento": quieto}

# 1. ¿Qué ve cada regla y con cuánto retraso? 60 series distintas
hallado = {q: {} for q in REGLAS}; falsas = {q: 0 for q in REGLAS}; R = 60
for _ in range(R):
    x, ev = serie(rng); lim, _ = serie(rng, False)
    for q, f in REGLAS.items():
        a = f(x); falsas[q] += f(lim)[APR:].sum()/R/(D - 14)*30
        for tipo, i, j in ev:
            k = np.flatnonzero(a[i:j]); hallado[q].setdefault(tipo, []).append(k[0]/2 if len(k) else np.nan)
for q, r in hallado.items():
    c = [f"{u} {np.mean(~np.isnan(v)):.0%}" + (f" en {np.nanmedian(v):.1f} h" if np.any(~np.isnan(v)) else "")
         for u, v in r.items()]
    print(f"{q:24s}", " · ".join(c), f"· falsas al mes {falsas[q]:.1f}")

# 2. ¿Cuándo cambió el régimen? Partición óptima con poda (PELT) sobre el residuo por media hora
def pelt(z, pen):
    s1, s2 = np.r_[0, np.cumsum(z)], np.r_[0, np.cumsum(z**2)]; m = len(z)
    F, ant, cand = np.r_[-pen, np.full(m, np.inf)], np.zeros(m + 1, int), np.array([0])
    for j in range(1, m + 1):
        c = F[cand] + s2[j] - s2[cand] - (s1[j] - s1[cand])**2/(j - cand)
        k = c.argmin(); F[j] = c[k] + pen; ant[j] = cand[k]; cand = np.r_[cand[c <= F[j]], j]
    out, j = [], m
    while ant[j] > 0: j = ant[j]; out.append(j)
    return out[::-1]
x, ev = serie(np.random.default_rng(2)); z = np.clip(residuo(x), -3, 3); r = np.corrcoef(z[1:], z[:-1])[0, 1]
for q, c in [("supone datos independientes", 1), ("corregida por autocorrelación", (1 + r)/(1 - r))]:
    dias = [round(float(k/H), 1) for k in pelt(z, 2*np.log(n)*c*z.var())]
    print(f"PELT, {q}: cambios en los días {dias}; la bitácora dice {ev[4][1]/H:.1f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **El periodo de referencia era normal.** Si incluía una falla, la aprendiste como normal.
- **Lo normal cambia.** Tras un cambio de régimen confirmado, recalcula la referencia o alarmará para siempre.
- **Autocorrelación.** Infla las falsas alarmas. Mídela y ajusta el umbral, o trabaja con residuos de un modelo.
- **Muchos sensores.** Con 500 señales y una falsa alarma al año en cada una, tienes más de una por día. Agrupa por equipo.
- **Anomalía conjunta.** Dos señales normales por separado e imposibles juntas: T² (tema 12.3) o un autocodificador (tema 8.8).

## Comparación con alternativas

| Método | Mejor para | Cuidado |
|---|---|---|
| Umbral fijo | límites de seguridad | series con ciclos |
| Residuo robusto | picos y contexto | referencia limpia |
| CUSUM, EWMA | cambios chicos | hay que reiniciar |
| PELT | análisis posterior | no es en línea |
| Matriz de perfiles | formas repetidas | elegir la ventana |
| Isolation Forest | muchas variables | ignora el tiempo |
| Clasificador | con etiquetas | pocas fallas |

## En minería y cemento

- **Molinos, fajas, bombas:** potencia, presión, temperatura. Empieza con las tres reglas del ejemplo antes de comprar nada.
- **Relaves y taludes.** Aquí el retraso puede costar vidas. El umbral lo fija el ingeniero responsable con criterios de seguridad, y el modelo avisa **además**, nunca en reemplazo (temas 12.20 y 12.28).
- **Sensores.** Muchas alarmas son el instrumento y no el proceso. Una regla de «no se mueve» y otra de «salto imposible» limpian el resto.
- **Antes del mantenimiento predictivo.** Cuando no hay fallas etiquetadas, este es el camino (tema 12.1).

## En banca

Fraude, lavado de activos y monitoreo de modelos. La anomalía contextual es la compra de monto normal a una hora y en un país que no tocaban. Y el PSI de una variable que cambia de golpe es un cambio de régimen: pregunta primero si cambió el sistema de origen.

## Errores comunes

1. **Usar un umbral fijo en una serie estacional.**
2. **Celebrar cero falsas alarmas** sin preguntar qué se dejó pasar.
3. **Medir por punto** y no por evento.
4. **Calcular sigma con los mismos valores raros adentro.**
5. **Mandar cada alarma a todos.** En un mes nadie las lee.
6. **Borrar las anomalías** antes de entender si eran el dato más importante.

## Práctica guiada

Detecta cambios de régimen en un molino y contrasta con el registro de operación.

1. Corre el código y baja el cambio de nivel a 1 %. ¿Cuánto tarda CUSUM?
2. Mueve su límite entre 6 y 20 y dibuja retraso contra falsas alarmas.
3. Agrega un cambio de **variación** sin cambio de nivel y diseña una regla para él.
4. Prueba la matriz de perfiles (librería stumpy) con el evento de contexto.
5. Arma una tabla: alarma, qué decía la bitácora, conclusión.

Quedó bien si cada alarma de tu tabla tiene una explicación o una tarea.

## Preguntas de entrevista técnica

**1. ¿Cómo eliges el umbral?** Por falsas alarmas que el equipo puede atender al mes, verificado con datos sanos. Después miro qué retraso me deja.

**2. ¿Qué diferencia hay entre un valor aislado y un cambio de nivel?** El aislado vuelve solo; el cambio se queda. Se separan mirando los puntos siguientes o con CUSUM que recorta picos.

**3. ¿Por qué MAD y no desviación estándar?** Porque unos pocos valores extremos inflan la desviación y esconden justo lo que busco.

**4. No tienes etiquetas. ¿Cómo evalúas?** Inyecto anomalías realistas en datos sanos, mido detección y retraso, y contrasto las alarmas reales con la bitácora.

## Dónde profundizar en tu cuaderno

- *Forecasting: Principles and Practice - Hyndman y Athanasopoulos* y *Análisis de Series Temporales - Daniel Peña*, en tu cuaderno 09: por sus títulos, para modelar lo normal y los atípicos.
- Conviene agregar: Basseville y Nikiforov, *Detection of Abrupt Changes*.

## Comprueba que lo entendiste

1. Sigue el CUSUM a mano con residuos 0,4, 0,3, 1,0, −0,5, 1,2 y k = 0,5. ¿Cuánto vale al final?
2. ¿Por qué «cero falsas alarmas» puede ser una mala noticia?
3. Tu detector alarma todos los lunes a las 7. ¿Qué revisas?
