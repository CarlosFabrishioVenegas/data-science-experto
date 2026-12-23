# Datos industriales en tiempo real: OPC UA, MQTT y borde

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Entre el sensor y tu modelo hay una cadena que comprime, corta, repite y desordena. Si no sabes qué le hizo cada eslabón al dato, tu modelo aprende la cadena y no la máquina.

## Intuición

Pides a un amigo que te cuente un partido por mensajes. Resume («nada importante en diez minutos»), se queda sin señal y luego manda todo junto, y un mensaje te llega dos veces.

Si cuentas goles por la hora en que **recibiste** cada mensaje, te sale otro partido. Hay que contar por la hora en que **ocurrió** cada gol, sin repetir y esperando lo atrasado.

## Definición formal

**La cadena:** sensor → PLC (controla en milisegundos) → DCS o SCADA (opera la planta) → historiador (guarda) → servidor de borde → nube.

- **OPC UA:** estándar para leer equipos de distintas marcas. Cada dato viene con tipo, unidad, hora y **calidad**. Trae seguridad.
- **MQTT:** mensajería ligera. Cada equipo publica en un tema y un intermediario reparte. Entrega «a lo más una vez», «al menos una vez» o «exactamente una vez».
- **Sparkplug B:** reglas sobre MQTT para nombres, tipos y aviso de equipo caído.
- **Hora del evento y hora de llegada:** cuándo pasó y cuándo lo supiste.
- **Espera (watermark):** cuánto se aguarda a los atrasados antes de cerrar una ventana.
- **Contrato de datos:** acuerdo escrito sobre nombre, unidad, frecuencia, rango y qué hacer si algo cambia.

**Compresión del historiador.** Con una tolerancia E, guarda solo los puntos que hacen falta para que una recta no se aleje más de E de los datos.

## Desarrollo paso a paso

**Paso 1. Inventario de señales.** Nombre, unidad, frecuencia real, compresión y dueño.

**Paso 2. Pedir los parámetros del historiador:** excepción y compresión de cada etiqueta. Es una pregunta de cinco minutos que evita meses.

**Paso 3. Decidir qué necesita dato crudo.** Vibración, picos de presión y oscilaciones, sí. Un nivel de tanque, no.

**Paso 4. Usar la hora del evento** y un número de secuencia por equipo.

**Paso 5. Quitar repetidos** con la clave equipo + secuencia.

**Paso 6. Publicar y corregir.** Dar el minuto a los 60 segundos y volver a escribirlo cuando llega lo atrasado, sobre la misma clave.

**Paso 7. Guardar y reenviar.** Si se corta la red, el borde guarda. La planta no puede depender de la nube para operar.

**Paso 8. Separar redes.** El dato sale de la red de control hacia afuera. Nada de afuera escribe en un PLC (norma IEC 62443: zonas y conductos).

## Ejemplo resuelto con números

**Qué borra la compresión.** Un día de temperatura de un rodamiento, un dato por segundo. A las 16:40 aparece una oscilación de 0,35 °C cada 40 segundos, señal de un problema.

| Tolerancia | Datos guardados | Error típico | Variación por minuto, antes | Variación, con oscilación |
|---|---|---|---|---|
| Crudo | 100 % | 0 | 0,080 | **0,249** |
| 0,1 °C | 26,5 % | 0,07 | 0,069 | 0,240 |
| 0,3 °C | 1,6 % | 0,15 | 0,004 | 0,130 |
| 0,6 °C | 0,1 % | 0,36 | 0,002 | **0,006** |

Con 0,6 °C el error parece aceptable y la falla desapareció del archivo. No hay modelo que la recupere.

**Entrenar con uno y servir con otro.** Con el historiador de 0,6 °C, el umbral de «variación rara» sale 0,003. En el borde, con datos crudos y la máquina sana, la variación es 0,080. El modelo avisa **100 % de los minutos**. No está mal el modelo: vio otra señal.

**Contar toneladas por minuto.** Un pesómetro cada 5 segundos, tres cortes de red de 10 a 40 minutos y 3 % de mensajes repetidos:

| Forma de contar | Toneladas del día | Minutos con más de 2 % de error |
|---|---|---|
| Verdad | 11 720 | 0 % |
| Por hora de llegada | 12 072 | 45,4 % |
| Por hora del evento, con repetidos | 12 072 | 30,2 % |
| Sin repetidos, espera de 10 s | 11 212 | 4,9 % |
| Sin repetidos, espera de 60 s | 11 229 | 4,5 % |
| **Sin repetidos, y corrige cuando llega** | **11 720** | **0 %** |

- Los repetidos inventan 352 t en un día: 12 072 − 11 720.
- Esperar 60 s y no corregir pierde 491 t, las de los cortes.
- Subir la espera de 10 a 60 segundos casi no ayuda. El problema no es el desorden de segundos: son los cortes de minutos. Por eso se publica pronto y **se corrige después**.

**¿Borde o nube?** A mano: 40 acelerómetros · 10 000 datos por segundo · 2 bytes · 86 400 s = **69 GB al día**. Si el borde calcula 12 indicadores por minuto: 40 · 12 · 8 bytes · 1 440 = **5,5 MB**. La cuenta decide sola: el espectro se calcula en el borde y se suben los indicadores, más unos segundos de señal cruda cuando algo se ve raro.

## En Python

```python
import numpy as np
rng = np.random.default_rng(13)
# ---------- 1. un día de temperatura de un rodamiento, un dato por segundo ----------
n = 86_400; t = np.arange(n); base = 62 + 3*np.sin(2*np.pi*t/n) + np.cumsum(rng.normal(0, .002, n))
osc = np.where(t > 60_000, .35*np.sin(2*np.pi*t/40), 0.)              # una oscilación corta aparece a las 16:40
y = base + osc + rng.normal(0, .08, n)
def puerta(t, y, tol):                                                   # compresión de puerta giratoria
    guarda = [0]; i0 = 0; a, b = np.inf, -np.inf
    for i in range(1, y.size):
        dt = t[i] - t[i0]; a = min(a, (y[i] + tol - y[i0])/dt); b = max(b, (y[i] - tol - y[i0])/dt)
        if b > a:                                                   # la recta ya no cabe: se guarda el anterior
            i0 = i - 1; guarda.append(i0); a, b = y[i] + tol - y[i0], y[i] - tol - y[i0]
    return np.array(guarda + [y.size - 1])
s = lambda z: z.reshape(-1, 60).std(1); viejo, nuevo = slice(0, 1000), slice(1000, None)  # variación por minuto
print("tolerancia   datos guardados   error típico   variación por minuto antes y con la oscilación")
H = {}; print(f"  crudo          100.0%             0.00{s(y)[viejo].mean():15.3f}{s(y)[nuevo].mean():8.3f}")
for tol in (.1, .3, .6):
    g = puerta(t, y, tol); H[tol] = r = np.interp(t, t[g], y[g])
    print(f"  {tol:.1f} °C{g.size/n:15.1%}{np.sqrt(((r - y)**2).mean()):17.2f}"
          f"{s(r)[viejo].mean():15.3f}{s(r)[nuevo].mean():8.3f}")
um = np.quantile(s(H[.6])[viejo], .999)
print(f"umbral aprendido del historiador: {um:.3f}; en crudo y sano avisa {(s(y)[viejo] > um).mean():.0%}")
# ---------- 2. lo que llega por la red: desorden, repetidos y cortes ----------
m = 17_280; ev = np.arange(m)*5; carga = 480 + 40*np.sin(ev/9000) + rng.normal(0, 12, m)          # t/h cada 5 s
llega = ev + rng.exponential(2., m)
for ini, dur in ((20_000, 900), (47_000, 2400), (70_000, 600)):      # corte: se guarda en el borde y se reenvía
    c = (ev >= ini) & (ev < ini + dur); llega[c] = ini + dur + rng.uniform(0, 60, c.sum())
rep = rng.choice(m, 520, replace=False); idx = np.r_[np.arange(m), rep]  # «al menos una vez»: 3 % repetido
lle = np.r_[llega, llega[rep] + rng.exponential(5., 520)]; o = np.argsort(lle); idx, lle = idx[o], lle[o]
MIN = m*5//60; ton = lambda k, v: np.bincount(k, v, MIN + 2)[:MIN]*5/3600                         # t por minuto
real = ton(ev//60, carga)
def cuenta(nombre, k, v):
    x = ton(k, v); print(f"  {nombre:44s}{x.sum():9.0f} t{(np.abs(x/real - 1) > .02).mean():10.1%}")
print(f"\nforma de contar                                toneladas   minutos con más de 2 % de error")
cuenta("verdad", ev//60, carga); cuenta("por hora de llegada", (lle//60).astype(int), carga[idx])
cuenta("por hora del evento, sin quitar repetidos", ev[idx]//60, carga[idx])
_, uno = np.unique(idx, return_index=True)                        # la primera copia de cada número de secuencia
for espera in (10, 60, 3000):
    ok = uno[lle[uno] <= (ev[idx[uno]]//60 + 1)*60 + espera]
    cuenta(f"evento, sin repetidos, espera {espera} s", ev[idx[ok]]//60, carga[idx[ok]])
# ---------- 3. ¿borde o nube? ----------
crudo = 40*10_000*2*86_400/1e9; res = 40*12*8*1440/1e6
print(f"\n40 acelerómetros a 10 kHz: {crudo:.0f} GB al día crudos, {res:.1f} MB en 12 indicadores por minuto")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Los relojes coinciden.** Si el PLC está tres minutos adelantado, todas las causas salen antes que los efectos. Compara un mismo evento en dos sistemas.
- **La secuencia no se reinicia.** Al reemplazar el equipo empieza de cero y se pierden datos por «repetidos». Usa equipo + arranque + secuencia.
- **Calidad «buena» no es valor correcto.** Un sensor congelado también dice «bueno». Vigila la variación.
- **Un valor constante** puede ser compresión y no congelamiento. Mira los parámetros antes de acusar al sensor.
- **El borde también se cae.** Necesita dueño, parches y repuesto.

## Comparación con alternativas

| Dónde | Bueno para | Límite |
|---|---|---|
| Historiador | tendencias de meses y balances | comprime y borra lo rápido |
| **Borde** | señales rápidas y operar sin red | poca capacidad, muchos equipos que cuidar |
| Nube | entrenar con años y varias plantas | demora y dependencia de la red |
| Archivo exportado a mano | empezar mañana | se queda viejo y nadie sabe de dónde salió |

## En minería y cemento

- **Mina.** Un camión pierde señal en el fondo del tajo y vacía su memoria al volver. En subterránea pasa en cada turno (tema 12.38).
- **Cemento.** La temperatura del casco del horno se mide girando: un dato por ángulo y no solo por hora. Si se promedia antes de guardar, el punto caliente se diluye.
- **Datos primero.** Antamina cuenta que construyó la arquitectura de datos antes de poner modelos en operación ([Revista Minería 556](https://revistamineria.com.pe/actualidad/mineria-del-futuro:-como-la-arquitectura-de-datos-potencia-el-machine-learning-y-la-ia)).
- **Ciberseguridad.** En la encuesta de EY a 400 directivos, solo 18 % dice ver completos sus sistemas de control industrial ([EY, 2027](https://www.ey.com/en_sg/insights/mining-metals/risks-opportunities)).
- **Qué piden los anuncios.** OPC UA, MQTT, Sparkplug B, PI, Seeq, Kafka, cómputo en el borde y contratos de datos.

## En banca

Es el fraude con tarjeta. Las compras llegan desordenadas, algunas se reenvían y hay comercios sin red que mandan todo en la noche. Se cuenta por hora de la compra, con un identificador único y corrigiendo lo atrasado.

## Errores comunes

1. **Entrenar con el historiador y servir con el borde** sin comparar las dos señales.
2. **Agrupar por hora de llegada.**
3. **Confiar en que nada llega dos veces.**
4. **Subir todo a la nube** y descubrir la factura.
5. **Escribir desde la nube a un PLC.** Es un riesgo para las personas.
6. **Cambiar el nombre de una etiqueta sin avisar.** Sin contrato, el modelo recibe ceros.

## Práctica guiada

Procesa una señal con cortes, repetidos y atrasos, y entrega indicadores por minuto correctos.

1. Corre el código. ¿Con qué tolerancia se detecta todavía la oscilación con un umbral de tres veces lo normal?
2. Sube los repetidos a 10 %. ¿Cuánto inventa cada forma de contar?
3. Programa la corrección: publica cada minuto a los 60 s y cuenta cuántos minutos se reescriben.
4. Calcula el tráfico de tu caso: sensores, frecuencia, bytes. ¿Qué dejarías en el borde?
5. Escribe el contrato de datos de una señal: nombre, unidad, frecuencia, compresión, rango, dueño y qué pasa si cambia.

Quedó bien si el total del día coincide con la verdad aunque la red se corte.

## Preguntas de entrevista técnica

**1. ¿OPC UA o MQTT?** Se complementan. OPC UA describe el equipo, con tipos, unidades y calidad. MQTT reparte mensajes livianos por redes malas. Es común leer con OPC UA en planta y publicar con MQTT hacia afuera.

**2. ¿Qué es la hora del evento?** El momento en que ocurrió la medición, puesto por el equipo. Las ventanas se arman con ella, no con la hora en que llegó.

**3. ¿Cómo manejas datos atrasados?** Publico pronto, guardo la clave de la ventana y la reescribo cuando llega lo que faltaba. El consumidor sabe qué minutos son provisionales.

**4. ¿Por qué tu modelo falló al ponerlo en línea?** Primero comparo la señal de entrenamiento con la de servicio: frecuencia, compresión, filtros y unidades. Suele estar ahí.

## Dónde profundizar en tu cuaderno

- Las fuentes de este cuaderno no tratan OPC UA ni MQTT, según sus títulos.
- Tus temas 6.17 (historiador), 13.5 (despliegue), 6.15 (Spark y ventanas) y 13.16 (seguridad) son la base.
- Conviene agregar a Akidau, Chernyak y Lax, *Streaming Systems*, y las guías públicas de OPC Foundation y de MQTT 5.0.

## Comprueba que lo entendiste

1. Un historiador guarda 0,2 % de los datos. ¿Para qué te sirve y para qué no?
2. Llegaron 1 030 mensajes de 1 000 mediciones. ¿Qué configuración de entrega explica eso y cómo lo arreglas?
3. ¿Por qué un corte de 40 minutos no se resuelve subiendo la espera a 60 segundos?
