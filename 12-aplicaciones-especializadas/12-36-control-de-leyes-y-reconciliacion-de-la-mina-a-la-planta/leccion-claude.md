# Control de leyes y reconciliación de la mina a la planta

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Cada camión va a la planta o al botadero según una ley **estimada**. El control de leyes busca equivocarse poco donde equivocarse cuesta mucho, y la reconciliación dice en qué eslabón nace el error.

## Intuición

Compras paltas para revender. Si botas una buena, pierdes la venta. Si llevas una mala, pierdes el flete. No es lo mismo.

Y si al final del mes la caja cuadra, puede ser que contaste bien o que te equivocaste dos veces en sentido contrario. Para saberlo hay que contar por separado cuántas llevaste y a cuánto las vendiste.

## Definición formal

- **Ley de corte:** ley a la que procesar una tonelada ni gana ni pierde. Corte = costo de proceso / valor por punto de ley.
- **Dilución:** parte de lo enviado a planta que en verdad es desmonte.
- **Pérdida:** parte del mineral verdadero que se fue al botadero.
- **Valor de un bloque enviado:** toneladas · (K · ley − costo).

**Factores de reconciliación** (Parker, 2012), siempre separados en tonelaje, ley y metal:

- **F1** = control de leyes / modelo de largo plazo. Mide al modelo geológico.
- **F2** = recibido en planta / control de leyes. Mide a la mina y a las balanzas.
- **F3** = F1 · F2 = planta / modelo de largo plazo.

metal = tonelaje · ley. Un factor de metal de 1,00 puede esconder dos errores.

## Desarrollo paso a paso

**Paso 1. Muestrear los pozos de voladura.** El detrito se separa por tamaño y pierde finos. El método de toma decide el error (tema 12.17).

**Paso 2. Estimar cada bloque** con las muestras vecinas, no solo con la suya (kriging, tema 12.6).

**Paso 3. Dibujar polígonos** que la pala pueda seguir. Un bloque de mineral rodeado de desmonte no se puede sacar solo.

**Paso 4. Corregir el movimiento.** La voladura desplaza el material varios metros. Si el polígono no se mueve, la pala carga otra cosa.

**Paso 5. Medir lo cargado,** si hay sensor en pala o en faja, y calibrarlo contra ensayos.

**Paso 6. Calcular dilución, pérdida y dinero.** No solo aciertos.

**Paso 7. Reconciliar cada mes** F1, F2 y F3 en tonelaje, ley y metal.

**Paso 8. Corregir el eslabón más grande** y volver a medir.

## Ejemplo resuelto con números

**Cuánto cuesta equivocarse.** Procesar cuesta 14 US$/t y cada 1 % de cobre vale 70 US$/t. Ley de corte: 14 / 70 = **0,20 %**. Un bloque pesa 2 000 t.

- Mineral de 0,30 % al botadero: (70 · 0,30 − 14) · 2 000 = **14 000 US$** perdidos.
- Desmonte de 0,15 % a planta: (14 − 70 · 0,15) · 2 000 = **7 000 US$**.
- Mineral de 0,21 % al botadero: (14,7 − 14) · 2 000 = 1 400 US$.

Cerca del corte casi no importa. Lejos, sí. Contar aciertos trata igual los tres casos.

**Cinco formas de decidir** en 42 bancos simulados:

| Cómo se decide | Dilución | Pérdida | US$/t minada | Perdido en 20 Mt, millones |
|---|---|---|---|---|
| Un pozo mal muestreado por bloque | 17,1 % | 25,4 % | 4,54 | **14,8** |
| Los mismos pozos, promediados | 16,6 % | 14,2 % | 4,88 | 7,9 |
| Pozos bien muestreados y promediados | 9,1 % | 7,4 % | 5,17 | 2,2 |
| Pozos mal muestreados y sensor en pala | 8,3 % | 5,9 % | 5,19 | 1,7 |
| Pozos bien muestreados y sensor en pala | 5,6 % | 4,4 % | 5,24 | **0,8** |
| Ley perfecta | 0 % | 0 % | 5,28 | 0 |

- Promediar con los vecinos recupera casi la mitad de lo perdido y no cuesta nada.
- Muestrear bien recupera otros 5,7 millones. Es un procedimiento, no una compra.
- Con buenas muestras, el sensor en pala suma **1,4 millones**. Con malas, 6,2. La diferencia no es mérito del sensor: está tapando un problema que se arregla con un procedimiento.

**Seis meses de reconciliación.** Desde el mes 4, el laboratorio de mina lee 6 % bajo y la balanza de la faja también:

| Mes | F1 t | F1 ley | F1 metal | F2 t | F2 ley | F2 metal |
|---|---|---|---|---|---|---|
| 1 | 0,86 | 1,13 | 0,97 | 0,99 | 0,99 | 0,98 |
| 2 | 0,87 | 1,12 | 0,98 | 1,00 | 1,00 | 1,00 |
| 3 | 0,91 | 1,13 | 1,04 | 0,99 | 1,01 | 1,01 |
| 4 | 0,77 | 1,00 | 0,77 | **0,94** | **1,05** | 0,98 |
| 5 | 0,88 | 1,01 | 0,88 | **0,94** | **1,07** | 1,01 |
| 6 | 0,96 | 1,08 | 1,03 | **0,93** | **1,08** | **1,00** |

- El mes 6 cierra con metal de 1,00 y hay dos instrumentos malos. La reunión que mira solo el metal aplaude.
- En F1, el modelo largo anuncia más toneladas con menos ley que las que aparecen. Es típico de un modelo **suavizado** (tema 12.37).
- Un solo mes dice poco. F1 de metal va de 0,77 a 1,04: ahí se mezclan la geología y un laboratorio que lee bajo. Conviene mirar acumulado de tres meses y por zona.

## En Python

```python
import numpy as np
from scipy.ndimage import gaussian_filter, uniform_filter
rng = np.random.default_rng(36); K = 70.       # US$/t por cada 1 % de Cu
COSTO = 14.; CORTE = COSTO/K                                    # procesar cuesta 14 US$/t: ley de corte 0,20 %
B, L = 42, 32                                                  # 42 bancos de 32 x 32 bloques
def campo(r, rango):                                          # ruido suavizado y normalizado, un banco por capa
    z = gaussian_filter(r.normal(size=(B, L, L)), (0, rango, rango), mode="wrap"); return z/z.std()
g = .24*np.exp(.62*(.80*campo(rng, 3.) + .60*campo(rng, .55)) - .19)     # ley verdadera, %
print(f"ley media {g.mean():.2f} %; sobre el corte de {CORTE:.2f} % hay {(g > CORTE).mean():.0%} de bloques")
pozo = lambda err: g*np.exp(rng.normal(0, err, g.shape) - err**2/2)              # muestra de un pozo por bloque
def krig(m, err):                                         # promedio local que pesa según el error de la muestra
    v_ruido = err**2; loc = uniform_filter(m, (0, 3, 3), mode="wrap"); w = .10/(.10 + v_ruido)
    return w*m + (1 - w)*loc
def cuenta(nombre, estima):                                    # se manda a planta lo que se cree sobre el corte
    a = estima > CORTE; gana = (np.where(a, K*g - COSTO, 0)).mean(); ideal = np.maximum(K*g - COSTO, 0).mean()
    dil = (a & (g < CORTE)).sum()/a.sum(); per = (~a & (g > CORTE)).sum()/(g > CORTE).sum()
    print(f"{nombre:40s}{dil:9.1%}{per:9.1%}{gana:12.2f}{(ideal - gana)*20:12.1f}"); return a
malo, bueno = pozo(.45), pozo(.18)
print("\ncómo se decide                          dilución  pérdida  US$/t minada  millones perdidos en 20 Mt")
cuenta("un pozo mal muestreado por bloque", malo); cuenta("los mismos pozos, promediados", krig(malo, .45))
gc = krig(bueno, .18); cuenta("pozos bien muestreados y promediados", gc)
cub = g*np.exp(rng.normal(0, .12, g.shape)); w = .6      # sensor en pala: mide el bloque entero, con otro error
cuenta("pozos mal muestreados y sensor en pala", w*cub + (1 - w)*krig(malo, .45))
cuenta("pozos bien muestreados y sensor en pala", w*cub + (1 - w)*gc); cuenta("ley perfecta", g)
# ---------- reconciliación de seis meses: modelo largo, control de leyes y planta ----------
lp = gaussian_filter(g, (0, 1.6, 1.6), mode="wrap")*np.exp(rng.normal(0, .10, (B, 1, 1)))  # modelo largo
print("\nmes   F1: control / modelo largo      F2: planta / control")
print("      t      ley    metal            t      ley    metal")
for m in range(6):
    s = slice(7*m, 7*m + 7); sesgo = .94 if m >= 3 else 1.; bal = .94 if m >= 3 else 1.        # desde el mes 4
    a = gc[s] > CORTE; t1, g1 = (lp[s] > CORTE).sum(), lp[s][lp[s] > CORTE].mean()
    t2, g2 = a.sum(), gc[s][a].mean()*sesgo                             # laboratorio de mina, lee bajo
    t3, g3 = a.sum()*bal*rng.normal(1, .01), g[s][a].mean()*rng.normal(1, .01)      # balanza de faja, baja
    f = lambda t, x, t0, x0: f"{t/t0:6.2f}{x/x0:9.2f}{t*x/t0/x0:9.2f}"
    print(f"{m + 1:3d}{f(t2, g2, t1, g1)}     {f(t3, g3, t2, g2)}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Aquí la pala sigue el polígono exacto.** En la realidad hay movimiento por voladura y ancho de cuchara. Suma dilución que este ejemplo no tiene.
- **Muestra y sensor sin sesgo.** Un error que se va promediando no es lo mismo que un sesgo. Mándales a los dos el mismo material conocido y compara (tema 12.17).
- **El corte es fijo.** Cambia con el precio, el costo y lo que limita la planta. Con planta llena, el corte sube.
- **Inventarios.** Mineral que se queda en una pila descuadra F2. Hay que sumar lo que entra y sale de pilas.
- **La planta como verdad.** También mide con error. Reconcíliala antes (tema 12.21).

## Comparación con alternativas

| Método | Ventaja | Límite |
|---|---|---|
| Polígono con la muestra más cercana | simple | hereda todo el error de la muestra |
| **Kriging de pozos** | usa a los vecinos | suaviza y no da riesgo |
| Simulación (12.37) | elige el destino que menos dinero pierde | más trabajo y más explicación |
| Sensor en pala | mide lo que se carga | calibración por tipo de mineral |
| Sensor en faja | corrige la mezcla | llega tarde para desviar un camión |

## En minería y cemento

- **Perú.** Dos de los anuncios revisados, en Lima, son para analizar datos de sensores montados en palas: comparar sus lecturas con ensayos, medir exactitud y precisión, y explicar el resultado al cliente.
- **Recursos.** Un reporte menciona a Buenaventura por usar IA en la estimación de recursos ([Actualidad Minera, 2025](https://actualidadminera.com/peru-acelera-adopcion-de-ia-en-mineria-y-gana-presencia-en-el-ecosistema-global-de-innovacion/)).
- **Cemento.** En una cantera de caliza el control es por carbonato, magnesio y álcalis. No hay desmonte y mineral: hay mezcla. Equivocarse no manda un camión al botadero, desvía el factor de saturación (tema 12.24).

## En banca

Es aprobar créditos. Rechazar a un buen cliente es la pérdida y aprobar a uno malo es la dilución. No cuestan igual, y cerca del corte da casi lo mismo. Y si la mora del mes cuadra con lo previsto, puede ser que dos errores se cancelaron (tema 12.33).

## Errores comunes

1. **Mirar solo el factor de metal.**
2. **Medir aciertos** en lugar de dinero.
3. **Comprar un sensor para tapar un mal muestreo.**
4. **Corregir el modelo con un factor** sin buscar la causa. El mes siguiente el factor cambia.
5. **Comparar meses sin contar las pilas.**
6. **Culpar a la planta o a la mina** antes de separar tonelaje y ley.

## Práctica guiada

Decide el destino de 42 bancos y encuentra el error de seis meses.

1. Corre el código. ¿Cuánto vale el sensor si los pozos están mal muestreados?
2. Dale al sensor un sesgo de −8 % en una zona. ¿Cuánto pierdes y cómo lo detectarías?
3. Desplaza la ley verdadera un bloque hacia el este para imitar la voladura. ¿Qué pasa con la dilución?
4. Quita uno de los dos errores del mes 4. ¿Cómo se ve ahora F2?
5. Escribe la nota del mes 6: qué factor miras, qué sospechas y qué prueba pides.

Quedó bien si puedes decir qué instrumento revisar primero.

## Preguntas de entrevista técnica

**1. ¿Qué diferencia hay entre dilución y pérdida?** Dilución es desmonte enviado a planta. Pérdida es mineral enviado al botadero. Se mueven en sentido contrario al mover el corte, y su costo por tonelada es distinto.

**2. F2 de metal es 1,00. ¿Está todo bien?** No lo sé hasta separar tonelaje y ley. Si uno es 0,94 y el otro 1,07, hay dos problemas.

**3. ¿Cómo validas un sensor de ley en la pala?** Contra ensayos del mismo material, por tipo de mineral, separando sesgo de precisión. Y después en dinero: cuántos camiones cambian de destino y cuánto valen.

**4. ¿Por qué el modelo de largo plazo predice más toneladas y menos ley?** Porque se estimó con pocos sondajes y suaviza. Los extremos desaparecen y más bloques quedan sobre un corte bajo.

## Dónde profundizar en tu cuaderno

- Las fuentes de este cuaderno no tratan control de leyes, según sus títulos.
- Tus temas 12.17 (muestreo), 12.6 (modelo de bloques), 12.21 (balance) y 12.20 (sensores) son la base.
- Conviene agregar a Rossi y Deutsch, *Mineral Resource Estimation*, y los artículos de Verly (2005) sobre clasificación y de Parker (2012) sobre reconciliación.

## Comprueba que lo entendiste

1. El costo de proceso es 12 US$/t y cada punto vale 60. ¿Cuál es el corte y cuánto pierdes si mandas al botadero 2 000 t de 0,35 %?
2. F2: tonelaje 1,08, ley 0,93. ¿Cuánto da el metal y qué revisas?
3. ¿Por qué el valor de un sensor depende de qué tan bien muestreas hoy?
