# Balance metalúrgico y reconciliación de datos

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Los instrumentos de una planta nunca cierran entre sí. Reconciliar es mover cada medición lo mínimo, y más las menos confiables, hasta que la masa y el metal que entran sean iguales a los que salen.

## Intuición

Tres personas cuentan el dinero de una caja en distintos momentos. Una es contadora y las otras dos contaron apuradas. Los números no cuadran. Nadie en su sano juicio reparte la diferencia en partes iguales: le creerías más a la contadora.

En la planta la contadora es el pesómetro de la faja de alimentación, con 1 % de error. Las apuradas son los flujómetros de pulpa y las muestras de espuma. La física pone la regla que no se negocia: lo que entra sale. La estadística dice a quién mover.

Hay un regalo extra. Si para cuadrar todo hay que mover muchísimo un solo medidor, probablemente ese es el que está mal.

## Definición formal

**Balance en un nodo.** Masa: Σ F entrada = Σ F salida. Metal: Σ F·x entrada = Σ F·x salida, con F en t/h y x en %.

**Recuperación.** R = metal en el concentrado / metal en la alimentación.

**Fórmula de dos productos.** Usa solo leyes: R = c(f − t) / [f(c − t)], con f, c y t las leyes de alimentación, concentrado y cola.

**Reconciliación.** Con mediciones m y varianzas V, buscar z que minimice

Σ (mᵢ − zᵢ)²/σᵢ², sujeto a g(z) = 0

donde g junta los balances de masa y de metal. Si las restricciones son lineales, la solución es directa:

z = m − V Aᵀ (A V Aᵀ)⁻¹ A m

Con leyes por flujos es bilineal, y se resuelve repitiendo esa fórmula con el jacobiano J en lugar de A.

**Redundancia.** Una variable es redundante si se podría calcular sin medirla. Solo las redundantes se pueden corregir. **Observable** es la que no se mide pero se puede deducir.

## Desarrollo paso a paso

**Paso 1. Dibujar el circuito.** Nodos (celdas, mezclas, ciclones) y flujos. La matriz de incidencia N tiene +1 si el flujo entra al nodo y −1 si sale.

**Paso 2. Poner un error a cada medición.** Sale de la calibración, de duplicados (tema 12.17) o de la variación en estado estable. Este paso decide el resultado.

**Paso 3. Por qué aparece V.** Con multiplicadores de Lagrange, la corrección de cada medición es proporcional a su varianza. Un medidor con el doble de desviación se mueve cuatro veces más.

**Paso 4. Iterar.** Como el metal es F·x, la restricción se linealiza alrededor del punto actual. En tres o cuatro vueltas cierra con error despreciable.

**Paso 5. Buscar errores gruesos.** Divide cada ajuste entre su desviación esperada: zᵢ = aᵢ/sᵢ. Si no hay error grueso, se comporta como una normal estándar. Un valor sobre 2 llama la atención. Como se prueban varios a la vez, el límite prudente sube a cerca de 2,9.

**Paso 6. Calcular lo que importa con lo reconciliado.** Recuperación, metal fino, carga circulante. Y dar su intervalo.

## Ejemplo resuelto con números

Circuito con mezcla, rougher y limpieza. La cola de limpieza recircula.

| Flujo | Error del medidor | Medido t/h | Reconciliado t/h | % Cu medido | % Cu reconciliado |
|---|---|---|---|---|---|
| 1 Alimentación | 1 % | 993 | 995 | 0,79 | 0,78 |
| 2 Entrada a rougher | 5 % | 1 051 | 1 060 | 0,93 | 0,93 |
| 3 Concentrado rougher | 8 % | 100 | 92 | 9,36 | 9,59 |
| 4 Cola final | 4 % | 998 | 968 | 0,10 | 0,10 |
| 5 Concentrado final | 2 % | 27 | 27 | 25,09 | 25,03 |
| 6 Cola de limpieza | 8 % | 60 | 65 | 3,24 | 3,21 |

1. Con lo medido, del rougher salen 46,6 t/h más de las que entran: 100 + 998 contra 1 051.
2. La reconciliación mueve 30 t/h la cola, 8 el concentrado rougher y solo 2 la alimentación.
3. Ahora todos los nodos cierran.

**Recuperación.** La verdadera es 87,5 %. En este turno las tres formas dan casi lo mismo, 87,0 a 87,1. La diferencia se ve al repetir 3 000 turnos:

| Forma de calcular | Desviación, puntos de recuperación |
|---|---|
| Flujos y leyes medidos | 3,53 |
| Fórmula de dos productos | 0,75 |
| Reconciliada | 0,63 |

Quien usa el flujo del concentrado sin reconciliar verá subir y bajar la recuperación 3 o 4 puntos sin que nada haya pasado. La fórmula de dos productos es buena cuando las leyes son buenas, pero no avisa si algo anda mal.

**El medidor que miente.** Se simula que el flujómetro 2 marca 15 % de más. Los |z| por flujo son 1,7; **2,9**; 1,0; 0,6; 0,0 y 1,7. El mayor señala al culpable. Fíjate en el 1 y el 6: suben porque comparten nodo con el 2.

## En Python

```python
import numpy as np
rng = np.random.default_rng(4)

# Flujos: 1 alimentación, 2 entrada a rougher, 3 concentrado rougher, 4 cola final,
#         5 concentrado final, 6 cola de limpieza que recircula
N = np.array([[1, -1, 0, 0, 0, 1],          # mezcla:   1 + 6 = 2
              [0, 1, -1, -1, 0, 0],         # rougher:  2 = 3 + 4
              [0, 0, 1, 0, -1, -1]])        # limpieza: 3 = 5 + 6
F = np.array([1000, 1060, 88, 972, 28, 60.0])                       # t/h
x = np.array([.80, 9.8 / 1060 * 100, 10.0, 1.0 / 972 * 100, 25.0, 3.0])   # % Cu
sF, sx = np.array([.01, .05, .08, .04, .02, .08]) * F, np.array([.03, .03, .04, .05, .015, .05]) * x

def reconcilia(mF, mx):
    """Mínimos cuadrados ponderados con balance de masa y de cobre (Gauss-Newton)."""
    m, V = np.r_[mF, mx], np.diag(np.r_[sF, sx] ** 2)
    z = m.copy()
    for _ in range(20):
        f, l = z[:6], z[6:]
        g = np.r_[N @ f, N @ (f * l)]
        J = np.block([[N, np.zeros_like(N)], [N * l, N * f]])
        z = m - V @ J.T @ np.linalg.solve(J @ V @ J.T, g + J @ (m - z))
    a = m - z                                                        # ajustes
    s = np.sqrt(np.diag(V @ J.T @ np.linalg.solve(J @ V @ J.T, J @ V)))
    return z[:6], z[6:], a / s

rec2 = lambda l: 100 * l[4] * (l[0] - l[3]) / (l[0] * (l[4] - l[3]))   # fórmula de dos productos
rec = lambda f, l: 100 * f[4] * l[4] / (f[0] * l[0])

mF, mx = F + rng.normal(0, sF), x + rng.normal(0, sx)
f, l, z = reconcilia(mF, mx)
print("medido     t/h", mF.round(0), " %Cu", mx.round(2))
print("reconcilia t/h", f.round(0), " %Cu", l.round(2))
print("cierre de masa medido", (N @ mF).round(1), "-> reconciliado", np.abs(N @ f).max().round(6))
print(f"recuperación: verdadera {rec(F, x):.1f} | dos productos {rec2(mx):.1f} | "
      f"F5 x5 / F1 x1 {rec(mF, mx):.1f} | reconciliada {rec(f, l):.1f}")

# Error de cada forma de calcular la recuperación, en 3 000 turnos
A = []
for _ in range(3000):
    a, b = F + rng.normal(0, sF), x + rng.normal(0, sx)
    r = reconcilia(a, b); A.append((rec2(b), rec(a, b), rec(r[0], r[1])))
print("desviación en puntos: dos productos %.2f | flujos medidos %.2f | reconciliada %.2f"
      % tuple(np.std(A, 0)))

# Un flujómetro con sesgo: el 2 marca 15 % de más
mal = mF.copy(); mal[1] = F[1] * 1.15
_, _, z = reconcilia(mal, mx)
print("prueba de ajuste |z| por flujo:", np.abs(z[:6]).round(1), "| límite 1,96 a 2,9")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Estado estacionario.** Lo que entra ahora sale ahora. Con tanques grandes o arranques no se cumple: usa promedios de turno o agrega el cambio de inventario.
- **Errores sin sesgo.** Un sesgo se reparte entre los vecinos y los ensucia. Por eso el paso 5 va antes de aceptar el resultado.
- **Errores independientes.** Dos flujos medidos con el mismo instrumento comparten error. Pon la covarianza en V.
- **Sin redundancia no hay corrección.** Con un solo camino para calcular algo, el balance cierra siempre y no revela nada.
- **Leyes muy bajas.** Cerca del límite de detección, un error absoluto pequeño es enorme en términos relativos. Usa un piso de error.

## Comparación con alternativas

| Método | Conviene cuando |
|---|---|
| Fórmula de dos productos | dos salidas, buenas leyes, sin flujos |
| Reconciliación estacionaria | circuito con varias mediciones por turno |
| Reconciliación con inventarios | tanques o pilas que cambian |
| Filtro de Kalman | balance en línea, minuto a minuto |
| Repartir a prorrata | nunca: ignora quién mide mejor |

## En minería y cemento

- **Etiqueta de los modelos.** Si entrenas un modelo de recuperación con la recuperación cruda, le enseñas 3,5 puntos de ruido. Con la reconciliada, 0,6. Es la mejora más barata que existe.
- **Conciliación mina-planta.** El factor entre lo que declara la mina y lo que recibe la planta es un balance con dos dueños. Los errores de ley, tonelaje y humedad se discuten mejor con sus desviaciones sobre la mesa.
- **Molienda de cemento.** Alimentación, gruesos que regresan y producto forman un nodo con la finura como «ley». De ahí sale la carga circulante.
- **Horno.** El balance de calor es lo mismo con energía: lo que no cierra va a «pérdidas no explicadas», y su tamaño dice cuánto creerle.

## En banca

La conciliación contable tiene la misma forma: saldo inicial más movimientos es igual a saldo final, por cartera. La diferencia es que en contabilidad no se ajusta por varianza: se busca el asiento. Pero la idea de que la partida que más desentona señala el error vale en los dos mundos.

## Errores comunes

1. **Repartir el descuadre en partes iguales.**
2. **Inventar los errores de los medidores** para que el balance salga bonito.
3. **Reconciliar datos con el circuito en transición.**
4. **Aceptar el resultado sin mirar los ajustes.**
5. **Reportar la recuperación sin intervalo.** Un cambio de 0,4 puntos entre turnos puede no ser nada.
6. **Corregir el dato reconciliado a mano** cuando no gusta.

## Práctica guiada

Reconcilia un circuito con siete flujos, encuentra el flujómetro con sesgo y reporta la recuperación con su intervalo.

1. Agrega al código un banco scavenger: recibe la cola del rougher y devuelve su concentrado a la mezcla.
2. Escribe la nueva matriz N y comprueba que los valores verdaderos la cumplen.
3. Simula 30 turnos. En los últimos 10, un flujómetro que elijas al azar marca 10 % de más.
4. Sigue |z| turno a turno y di cuándo lo detectas y si aciertas cuál es.
5. Calcula la recuperación de cada turno con su intervalo por simulación.

Quedó bien si identificas el medidor en menos de cinco turnos y no culpas a uno sano en los primeros veinte.

## Preguntas de entrevista técnica

**1. ¿Por qué se pondera con la inversa de la varianza?** Porque el ajuste debe caer en lo que menos se sabe. Con errores normales es la estimación de máxima verosimilitud.

**2. ¿Cómo distingues un error grueso de mala suerte?** Con el ajuste estandarizado, un límite que considere cuántas mediciones se prueban y la repetición en varios turnos.

**3. ¿Qué pasa si asignas 1 % de error a un medidor que en realidad tiene 8 %?** La reconciliación lo respeta demasiado y estropea a sus vecinos, que no tenían culpa.

**4. ¿Cuándo no se puede reconciliar?** Cuando no hay redundancia o cuando el circuito está cambiando más rápido de lo que se mide.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Narasimhan y Jordache, *Data Reconciliation and Gross Error Detection*, y Wills y Finch, *Wills' Mineral Processing Technology*.
- Los multiplicadores del paso 3 están en el tema 1.12 y los mínimos cuadrados en el 3.4.

## Comprueba que lo entendiste

1. Calcula a mano la recuperación con f = 0,80, c = 25 y t = 0,10. ¿Cuánto cambia si t es 0,11?
2. En la tabla, ¿por qué la cola se movió 30 t/h y la alimentación solo 2?
3. Tienes un circuito sin medición de la cola. ¿Qué variable se vuelve observable y cuál deja de ser corregible?
