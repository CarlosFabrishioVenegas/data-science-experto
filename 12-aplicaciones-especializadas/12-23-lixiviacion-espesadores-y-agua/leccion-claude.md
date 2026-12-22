# Lixiviación, espesadores y agua

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. El caso real lleva su fuente.

## La idea en una frase

Una pila de lixiviación entrega el metal de a pocos durante meses. Saber cuánto saldrá la próxima semana exige un modelo que aprenda de celdas viejas y sirva para celdas nuevas.

## Intuición

Pones café molido en un filtro y echas agua. El primer minuto sale negro. Después cada vez más claro. Si el café es grueso, el agua no llega al centro del grano y siempre queda algo. Si es polvo, se tapa y el agua corre por un costado.

Una pila es ese filtro del tamaño de diez canchas. La solución (cianuro para oro, ácido para cobre) baja despacio, disuelve y sale por abajo. Hay celdas de diez días y de cien. La producción de hoy es la suma de todas, cada una en su punto de la curva.

El espesador es la otra cara: ahí no se busca metal sino agua. Cuanto más espeso salga el barro, menos agua se va a los relaves. En una mina del desierto o de la puna, eso define si se puede producir.

## Definición formal

**Recuperación de una celda** en el tiempo:

R(t) = R∞·(1 − e^(−k·(t − t₀))) para t > t₀

R∞: lo máximo que se puede extraer (baja con roca gruesa y con arcillas). k: velocidad (sube con el riego, baja con el tamaño). t₀: días de mojado.

**Núcleo decreciente.** Modelo físico: el reactivo avanza hacia el centro de la partícula y el metal que queda está cada vez más adentro. Explica por qué la curva se frena.

**Razón de lixiviación:** m³ de solución por tonelada de mineral. Sirve para comparar celdas con distinto riego mejor que los días.

**Espesador.** Agua recuperada por tonelada de sólido, con fracción de sólidos Cₐ en la entrada y C_d en la descarga:

W = (1/Cₐ − 1) − (1/C_d − 1), en m³/t

## Desarrollo paso a paso

**Paso 1. Armar la historia por celda.** Fecha de inicio, toneladas, ley, tamaño, arcillas, altura, riego y onzas (o libras) por día.

**Paso 2. Ajustar la curva.** Un solo ajuste para todas las celdas, con R∞ y k como funciones del tamaño, arcilla y riego. Con pocos parámetros comparten información.

**Paso 3. Validar por celda.** Lo que se quiere predecir es una celda que todavía no existe. Se dejan celdas completas fuera del entrenamiento.

**Paso 4. Proyectar la pila.** Para cada celda, metal = (R(t + 60) − R(t)) × contenido. Se suma y se da un rango.

**Paso 5. Recomendar.** Con la curva se puede preguntar: ¿conviene seguir regando la celda de 90 días o pasar esa solución a la nueva? Se compara onza por m³.

**Paso 6. Espesador.** Se controla con floculante y con la bomba de descarga. Más espeso recupera más agua y sube el torque de la rastra. El límite es que la rastra se atasque.

**Paso 7. Cuidar lo que no se negocia.** pH, cianuro en descarga y nivel de pozas son restricciones, nunca objetivos.

## Ejemplo resuelto con números

**Doce celdas, 150 días.** Se compara un modelo de boosting con la ecuación cinética:

| Modelo y validación | Error, puntos de recuperación |
|---|---|
| Boosting, días mezclados al azar | 0,9 |
| Boosting, celdas nuevas | **3,5** |
| Ecuación cinética, celdas nuevas | **1,4** |

El 0,9 parece excelente y no responde ninguna pregunta útil: el modelo vio el día 40 y el 42 y adivina el 41. Con celdas nuevas, seis parámetros con sentido físico le ganan a cientos de árboles, porque hay doce celdas y no 1 800 datos independientes.

**Proyectar 60 días.** Hoy las celdas tienen entre 10 y 90 días de riego:

| | Onzas | Diferencia |
|---|---|---|
| Real | 3 903 | |
| Ecuación | 4 196 | +7,5 % |
| Boosting | 3 232 | −17 % |

El boosting no ha visto ninguna celda pasar de 90 días y repite lo último que conoce. La ecuación se equivoca menos, pero 7,5 % en onzas es dinero: se reporta con rango y se corrige cada semana.

**Agua.** Alimentación con 30 % de sólidos:

| Descarga | Se recupera | Se va a relaves |
|---|---|---|
| 50 % | 1,33 m³/t | 1,00 m³/t |
| 55 % | 1,52 | 0,82 |
| 60 % | 1,67 | 0,67 |

Pasar de 55 % a 60 % ahorra 0,15 m³ por tonelada. Con 100 000 t/día son 15 000 m³ diarios, unos 175 litros por segundo.

## En Python

```python
import numpy as np
from scipy.optimize import least_squares
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.model_selection import KFold, GroupKFold
rng = np.random.default_rng(5)

# Pila de oro: 12 celdas con distinto tamaño de roca, permeabilidad y fecha de arranque
n, dias = 12, 150
P80 = rng.uniform(12, 32, n); arc = rng.uniform(4, 16, n); riego = rng.uniform(7, 12, n)   # mm, % finos, L/h/m2
oro = rng.uniform(.45, .85, n) * 90000 / 31.1                            # onzas por celda de 90 000 t
Rinf = 84 - .55 * (P80 - 12) - .60 * (arc - 4) + rng.normal(0, 1.2, n)    # % que se puede extraer
k = .040 * (riego / 9)**.7 * (20 / P80)**.8 * np.exp(rng.normal(0, .08, n))      # por día
t = np.arange(1, dias + 1)
R = np.array([Rinf[i] * (1 - np.exp(-k[i] * np.maximum(t - 6, 0))) for i in range(n)])      # 6 días de mojado
Y = R + np.cumsum(rng.normal(0, .12, R.shape), 1)                        # lo que mide la planta

# 1. Dos formas de validar un modelo de aprendizaje automático
g = np.repeat(np.arange(n), dias)
X = np.c_[np.tile(t, n), np.repeat(np.c_[P80, arc, riego], dias, 0)]
gb = lambda: HistGradientBoostingRegressor(max_iter=200, learning_rate=.08, random_state=0)
def mae(cv):
    return np.mean([np.abs(gb().fit(X[a], Y.ravel()[a]).predict(X[b]) - R.ravel()[b]).mean() for a, b in cv])
print(f"boosting: error {mae(KFold(5, shuffle=True, random_state=0).split(X)):.1f} puntos mezclando días, "
      f"{mae(GroupKFold(6).split(X, groups=g)):.1f} con celdas nuevas")

# 2. Ecuación cinética con parámetros que dependen de la celda (un solo ajuste para todas)
def curva(p, t, P, A, q):
    Ri = p[0] - p[1] * (P - 20) - p[2] * (A - 10); kk = np.exp(p[3]) * (q / 9)**p[4] * (20 / P)**p[5]
    return Ri * (1 - np.exp(-kk * np.maximum(t - 6, 0)))
def ajusta(X, y):
    return least_squares(lambda p: curva(p, *X.T) - y, [75, .5, .5, np.log(.03), .5, .5]).x
e = [np.abs(curva(ajusta(X[a], Y.ravel()[a]), *X[b].T) - R.ravel()[b]).mean()
     for a, b in GroupKFold(6).split(X, groups=g)]
print(f"ecuación cinética: error {np.mean(e):.1f} puntos con celdas nuevas")

# 3. Proyectar 60 días: hoy las celdas tienen entre 10 y 90 días de riego
edad = np.linspace(10, 90, n).astype(int); hoy = X[:, 0] <= np.repeat(edad, dias)
p = ajusta(X[hoy], Y.ravel()[hoy]); m = gb().fit(X[hoy], Y.ravel()[hoy])
def onzas(R60, R0): return ((R60 - R0) / 100 * oro).sum()
fut = np.c_[edad + 60, P80, arc, riego]; act = np.c_[edad, P80, arc, riego]
real = onzas(R[np.arange(n), edad + 59], R[np.arange(n), edad - 1])
ec, bo = onzas(curva(p, *fut.T), curva(p, *act.T)), onzas(m.predict(fut), m.predict(act))
print(f"onzas en los próximos 60 días: real {real:,.0f} | ecuación {ec:,.0f} | boosting {bo:,.0f}")

# 4. Espesador: agua recuperada según el % de sólidos de la descarga
for Cu in (.50, .55, .60):
    se_va = 1 / Cu - 1                                         # m3 de agua por t de sólido
    print(f"descarga a {Cu:.0%} de sólidos: se recuperan {1 / .30 - 1 - se_va:.2f} m3/t, se van {se_va:.2f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **El riego llega parejo.** Con canales preferenciales parte de la celda queda seca. Se ve en una curva que arranca bien y se aplana antes de tiempo.
- **La ley inicial es correcta.** Un error de 5 % en la ley mueve toda la curva. Compara contra el ensayo de la cola (tema 12.17).
- **Los parámetros no cambian.** Lluvia, temperatura y capas nuevas encima cambian el flujo.
- **El metal sale y llega.** Hay inventario en la solución y en el carbón. La producción de la planta no es la extracción de la pila: falta el balance (tema 12.21).
- **Torque como señal del espesador.** Sube tarde. Mejor combinarlo con presión de fondo y altura de la cama.

## Comparación con alternativas

| Método | Conviene cuando |
|---|---|
| Curva de columna de laboratorio | celda nueva, sin historia |
| Ecuación con parámetros por tipo de mineral | 5 a 50 celdas |
| Modelo jerárquico | celdas que comparten información (tema 5.6) |
| Boosting | cientos de celdas y muchas variables |
| Híbrido: ecuación más residuo | historia media, efectos raros (tema 8.16) |
| Simulación de flujo | diseño de la pila, problemas de percolación |

## En minería y cemento

- **Pucamarca (Minsur).** Un sistema de recomendación para lixiviar oro llegó a una correlación de 0,81 contra 0,60 de la ecuación de Klimpel, con un beneficio reportado de USD 1,4 millones en el primer año ([Bedregal y otros, 2025](https://www.iieta.org/download/file/fid/189668)). El artículo llama R² a ese valor en el resumen y correlación en el texto: conviene revisar el original.
- **Lo que dice el mismo trabajo:** el desempeño cae con riego irregular o cambios bruscos de permeabilidad. Es el primer supuesto de la lista.
- **Relaves.** Un espesador que entrega 5 puntos más de sólidos reduce el agua en el depósito y mejora su estabilidad (tema 12.28).

## En banca

Una pila es una cartera de cosechas. Cada celda es un mes de colocación en un punto de su curva de maduración, y la mora de hoy suma cosechas de distinta edad. También vale el error: validar mezclando meses de la misma cosecha da un resultado bonito que no sirve para la siguiente.

## Errores comunes

1. **Mezclar días de una misma celda** entre entrenamiento y prueba.
2. **Proyectar más días de los que se han visto** con un modelo de árboles.
3. **Comparar celdas por días** cuando el riego fue distinto.
4. **Confundir extracción con producción.**
5. **Buscar la máxima recuperación** y dejar la solución en celdas agotadas.
6. **Subir la densidad de descarga** sin mirar el torque.

## Práctica guiada

Proyecta la producción de una pila con 12 celdas de distinta edad y compara la ecuación cinética con un modelo de boosting.

1. Corre el código y repite con 40 celdas. ¿Cuántas necesita el boosting para alcanzar a la ecuación?
2. Construye el híbrido: ecuación más un modelo del residuo por celda.
3. Haz que dos celdas tengan canales (R∞ 15 puntos menor) y detecta cuáles son en los primeros 30 días.
4. Con 1 000 m³/h disponibles, reparte el riego para maximizar onzas en 60 días.
5. Entrega la proyección semanal con un rango de 80 %.

Quedó bien si, al avanzar una semana, tu rango contuvo lo que pasó.

## Preguntas de entrevista técnica

**1. ¿Por qué la recuperación se frena?** El metal fácil ya salió. El que queda está en el centro de las partículas y la difusión es lenta.

**2. Tienes 1 800 datos de 12 celdas. ¿Cuál es tu tamaño de muestra?** Para predecir celdas nuevas, doce.

**3. ¿Cuándo dejas de regar una celda?** Cuando la onza adicional por m³ vale menos que en otra celda, o menos que el reactivo y el bombeo.

**4. ¿Qué límite pondrías a un sistema que recomienda floculante?** Torque máximo, claridad del agua y tasa máxima de cambio. Y salida a manual.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Marsden y House, *The Chemistry of Gold Extraction*, y Schlesinger y otros, *Extractive Metallurgy of Copper*.
- La validación por grupos está en el tema 7.1.

## Comprueba que lo entendiste

1. Con R∞ = 75 %, k = 0,03 y 6 días de mojado, ¿qué recuperación hay el día 40?
2. ¿Por qué el boosting subestima las onzas futuras y no las sobrestima?
3. ¿Cuánta agua ahorra pasar de 60 % a 65 % de sólidos? ¿Más o menos que de 55 % a 60 %?
