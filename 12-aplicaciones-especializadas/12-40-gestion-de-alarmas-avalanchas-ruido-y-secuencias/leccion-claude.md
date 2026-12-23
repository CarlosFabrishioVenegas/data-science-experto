# Gestión de alarmas: avalanchas, ruido y secuencias

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Una alarma es un pedido de acción a una persona. Si suena y no hay nada que hacer, no es una alarma: es ruido que tapa a la siguiente.

## Intuición

El detector de humo de tu cocina suena cada vez que tuestas pan. A la semana le sacas la pila. El día del incendio no suena nada.

En una sala de control pasa igual, con miles de avisos al mes. El operador aprende a apretar «reconocer» sin leer. No es descuido: es lo único posible.

## Definición formal

**Alarma:** aviso que exige una acción del operador, con una consecuencia si no actúa y un tiempo para hacerlo. Si falta una de las tres, es un evento y va al registro.

- **Tasa:** alarmas por hora y por operador. Las guías ISA-18.2 y EEMUA 191 usan como referencia cerca de **una cada 10 minutos** [verificar en la norma].
- **Avalancha:** diez o más en diez minutos.
- **Alarma que parpadea:** entra y sale muchas veces en poco tiempo.
- **Alarma permanente:** lleva más de un día encendida.
- **Banda muerta:** cuánto debe bajar la señal del límite para apagar la alarma.
- **Retardo:** cuánto tiempo seguido debe pasar el límite para que suene.

## Desarrollo paso a paso

**Paso 1. Sacar el registro** de alarmas de un mes: hora, etiqueta, prioridad, entrada, salida y reconocimiento.

**Paso 2. Medir:** tasa, porcentaje del tiempo en avalancha, parpadeo, permanentes y las diez peores.

**Paso 3. Atacar a las peores.** Suelen ser unas pocas señales. No hace falta un proyecto de dos años.

**Paso 4. Ajustar banda muerta y retardo** según la señal: segundos para una presión, un minuto para un nivel. Nunca más retardo que el tiempo que tiene el operador para actuar.

**Paso 5. Racionalizar.** Por cada alarma, escribir qué significa, qué hacer, qué pasa si no y en cuánto tiempo. Sin respuesta, se retira.

**Paso 6. Suprimir por estado.** Con el molino parado, su «flujo bajo» no es una alarma.

**Paso 7. Buscar secuencias.** Agrupar las avalanchas, ver quién suena primero y mostrar esa.

**Paso 8. Comprobar** que ningún evento real quedó sin avisar y cuánto se demoró cada uno.

## Ejemplo resuelto con números

**Un mes de un molino,** 12 señales y 120 eventos reales que sí exigían acción:

| Configuración | Alarmas por hora | Tiempo en avalancha | Las 3 peores | Eventos sin avisar | Demora |
|---|---|---|---|---|---|
| Como está | **24,6** | 1,85 % | 99 % | 0 | 40 s |
| Subir el límite 2 desviaciones | 1,2 | 0,46 % | 46 % | **2** | 55 s |
| Banda muerta de 1 desviación | 20,0 | 0,14 % | 99 % | 1 | 40 s |
| **Banda muerta y retardo de 60 s** | **0,5** | 0 % | 74 % | **0** | 100 s |

- 24,6 por hora son 4 cada diez minutos: cuatro veces la referencia. En el mes, 17 700 avisos para 120 eventos. **Uno de cada 148 importaba.**
- Tres señales hacen 99 % del ruido: nivel de cajón (7 120), presión de ciclón (5 900) y vibración de motor (4 458).
- Subir el límite también calla. Y calla dos eventos de verdad.
- La banda muerta sola casi no baja la cuenta. Quita el parpadeo, y el retardo quita los picos de una lectura.
- El silencio cuesta **60 segundos** más de demora. En un nivel de cajón es aceptable. En la presión de aceite de una chumacera, no: ahí el retardo se pone en segundos.

**Por qué parpadea, a mano.** El nivel de cajón opera a 1,6 desviaciones del límite. Una señal normal pasa ese valor 5,5 % del tiempo. Con 259 200 lecturas al mes son 14 200 lecturas sobre el límite sin que pase nada. La planta trabaja pegada a la alarma: o el límite está mal puesto o la consigna lo está.

**Las avalanchas tienen orden.** Quedan 9 grupos de seis o más alarmas seguidas. En **8 de 9 suena primero la presión del agua de sello**. Los pasos que más se repiten: agua de sello → flujo de agua (8), flujo de agua → corriente de bomba (6), corriente de bomba → nivel de cajón (5).

El operador ve diez alarmas y corre al nivel, que es lo que rebalsa. El problema está en el agua. Una sola línea, «falla de agua de sello, siguen nueve», vale más que las diez.

## En Python

```python
import numpy as np
from collections import Counter
rng = np.random.default_rng(40); D = 30; n = D*8640; HORAS = D*24      # un mes, una lectura cada 10 segundos
TAG = ["presión agua de sello", "flujo de agua", "nivel de cajón", "densidad", "presión de ciclón",
       "potencia del molino", "carga del molino", "temp. chumacera", "vibración de motor",
       "corriente de bomba", "nivel lubricante", "flujo de reactivo"]
CERCA = np.array([5.5, 5.0, 1.6, 4.6, 1.8, 4.8, 5.0, 5.2, 2.0, 4.9, 5.5, 4.4])   # límite, en desviaciones
MEM = np.array([.90, .90, .80, .95, .70, .95, .97, .97, .60, .90, .97, .90])     # memoria de cada señal
X = np.stack([np.convolve(rng.normal(size=n), a**np.arange(80))[:n]*np.sqrt(1 - a*a) for a in MEM])
# ---------- eventos reales: 30 aislados y 9 cascadas que nacen en el agua de sello ----------
REAL = []
def evento(i, k, dur):
    X[i, k:k + dur] += (CERCA[i] + rng.uniform(.8, 3))*np.minimum(1, np.arange(1, dur + 1)/6)
    REAL.append((i, k, dur))
for k in rng.choice(np.arange(500, n - 500), 30, replace=False):
    evento(rng.integers(12), k, rng.integers(48, 240))
ORDEN = [0, 1, 9, 2, 3, 4, 6, 5, 8, 11]                                # cómo se propaga
for k in np.sort(rng.choice(np.arange(20, n//500 - 2), 9, replace=False))*500:
    for j, i in enumerate(ORDEN): evento(i, k + 6*j + rng.integers(0, 4), 90)
def suena(sube=0., banda=0., retardo=0):                               # cuándo se anuncia cada alarma
    A = []
    for i in range(12):
        L = CERCA[i] + sube; alto = np.convolve(X[i] > L, np.ones(retardo + 1))[:n] > retardo + .5
        z = np.where(alto, 1, np.where(X[i] < L - banda, -1, 0)); z[0] = -1
        q = z[np.maximum.accumulate(np.where(z != 0, np.arange(n), 0))] == 1
        A += [(k, i) for k in np.flatnonzero(q[1:] & ~q[:-1]) + 1]
    return np.array(sorted(A))
def informe(nombre, A):
    por10 = np.bincount(A[:, 0]//60, minlength=n//60); c = Counter(A[:, 1].tolist()); v = []
    for i, k, dur in REAL:
        a = A[A[:, 1] == i, 0]; a = a[(a >= k) & (a < k + dur)]; v += [10*(a[0] - k)] if a.size else []
    top = sum(x for _, x in c.most_common(3))/len(A)
    print(f"{nombre:34s}{len(A)/HORAS:7.1f}{(por10 >= 10).mean():10.2%}{top:12.0%}"
          f"{len(REAL) - len(v):11d}{np.median(v):11.0f} s")
    return c
print(f"{len(REAL)} eventos reales en el mes")
print("configuración                     por hora  avalancha  las 3 peores  sin avisar    demora")
c0 = informe("como está", suena()); informe("subir el límite 2 desviaciones", suena(sube=2.))
informe("banda muerta de 1 desviación", suena(banda=1.)); A = suena(banda=1., retardo=6)
informe("banda muerta y retardo de 60 s", A)
print("las peores: " + "; ".join(f"{TAG[i]} {x:,}" for i, x in c0.most_common(4)))
# ---------- avalanchas: ¿quién suena primero? ----------
g = [x for x in np.split(A, np.flatnonzero(np.diff(A[:, 0]) > 24) + 1) if len(set(x[:, 1])) >= 6]
uno = Counter(TAG[x[0, 1]] for x in g).most_common(3)
print(f"\ngrupos de seis o más alarmas seguidas: {len(g)}; la primera: {uno}")
par = Counter((a, b) for x in g for a, b in zip(list(dict.fromkeys(x[:, 1])), list(dict.fromkeys(x[:, 1]))[1:]))
print("pasos más repetidos:", "; ".join(f"{TAG[a]} → {TAG[b]} ({m})" for (a, b), m in par.most_common(3)))
print(f"con cada grupo como una sola alarma: {(len(A) - sum(len(x) - 1 for x in g))/HORAS:.1f} por hora")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Sabes cuáles eventos eran reales.** Aquí se simularon. En planta, júntalos de órdenes de trabajo, paradas y entrevistas a operadores antes de tocar un ajuste.
- **El retardo esconde fallas rápidas.** Pon un límite más alto sin retardo para lo que evoluciona en segundos.
- **Las alarmas de seguridad no se tocan.** Un enclavamiento o un detector de gas se cambia solo con gestión de cambios y con el área de seguridad.
- **La primera en sonar no siempre es la causa.** Puede ser la señal que se lee más seguido. Revisa la frecuencia de lectura.
- **Menos alarmas no es mejor proceso.** Si el nivel sigue pegado al límite, arregla el lazo.

## Comparación con alternativas

| Medida | Qué logra | Riesgo |
|---|---|---|
| Subir el límite | silencio inmediato | se pierden eventos |
| Banda muerta | quita el parpadeo | la alarma tarda más en apagarse |
| Retardo | quita picos | demora el aviso |
| Supresión por estado | calla equipos parados | si el estado está mal, calla lo que no debe |
| **Agrupar por primera causa** | explica la avalancha | necesita historia y mantenimiento |
| Detección de anomalías (9.10) | ve lo que no tiene límite | puede volverse otra fuente de ruido |

## En minería y cemento

- **Un modelo también es una alarma.** Si tu detector avisa 10 veces por turno, compite con el sistema de control. Pásalo por la misma ficha: acción, consecuencia y tiempo.
- **Cemento.** En una parada de horno suenan cientos de avisos en minutos. Las útiles son tiro, CO, llama y refrigeración del casco.
- **Operación a distancia.** Heidelberg Materials controla plantas desde un centro en Texas: revisar alarmas y tendencias es parte del puesto.
- **Estabilizar primero.** En un congreso de cemento varios expositores advirtieron que primero hay que estabilizar el proceso y después ponerle control basado en datos ([Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026)).
- **Qué piden los anuncios.** Analizar alarmas, eventos y su lógica; crear alertas nuevas; dar soporte remoto a incidentes.

## En banca

Son las alertas de lavado de activos. Miles de avisos, casi todos falsos, y un analista que cierra por costumbre. Se arregla igual: umbral por segmento, agrupar por cliente, medir cuántos casos reales se pierden al bajar el ruido (tema 12.12).

## Errores comunes

1. **Subir el límite para que se calle.**
2. **Poner prioridad alta a todo.**
3. **Usar la alarma como registro** de lo que pasó.
4. **Un mismo retardo para todas las señales.**
5. **Agregar las alertas del modelo encima** sin retirar ninguna.
6. **Arreglar una vez** y no volver a medir. El ruido vuelve con cada proyecto.

## Práctica guiada

Audita un mes de alarmas, baja la carga a menos de seis por hora y demuestra que no se perdió nada.

1. Corre el código. ¿Con qué retardo mínimo se logra menos de seis por hora?
2. Sube el retardo a 5 minutos. ¿Qué eventos se avisan tarde?
3. Aplica banda muerta y retardo solo a las tres peores. ¿Alcanza?
4. Escribe la ficha de «nivel de cajón alto»: qué significa, qué hacer, qué pasa si no y en cuánto tiempo.
5. Diseña el aviso agrupado de la falla de agua de sello.

Quedó bien si un operador acepta tu lista de alarmas retiradas.

## Preguntas de entrevista técnica

**1. ¿Qué convierte un aviso en alarma?** Que exija una acción del operador, que haya consecuencia si no actúa y que tenga tiempo de hacerlo.

**2. ¿Banda muerta o retardo?** Resuelven cosas distintas. La banda evita que entre y salga alrededor del límite. El retardo evita que una lectura suelta la dispare. Para una señal ruidosa uso los dos.

**3. ¿Cómo demuestras que no se perdió nada?** Vuelvo a pasar la historia con los ajustes nuevos y comparo contra una lista de eventos reales: avisados, no avisados y demora.

**4. ¿Dónde entra la ciencia de datos?** En encontrar secuencias y primeras causas, en proponer ajustes con historia, en suprimir por estado y en no agregar más ruido con modelos.

## Dónde profundizar en tu cuaderno

- Las fuentes de este cuaderno no tratan gestión de alarmas, según sus títulos.
- Tus temas 9.10 (anomalías en series), 12.3 (cartas de control), 12.27 (control) y 12.45 (causa raíz) son la base.
- Conviene agregar a Hollifield y Habibi, *The Alarm Management Handbook*, y leer la norma ISA-18.2.

## Comprueba que lo entendiste

1. Una señal opera a 2 desviaciones de su límite (2,3 % del tiempo por encima). Con una lectura por segundo, ¿cuántas lecturas al día lo pasan sin que ocurra nada?
2. ¿Por qué subir el límite y poner un retardo no son lo mismo?
3. En una avalancha suenan nivel, corriente y flujo. ¿Qué miras para saber cuál fue primero de verdad?
