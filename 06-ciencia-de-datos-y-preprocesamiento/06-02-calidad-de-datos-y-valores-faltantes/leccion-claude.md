# Calidad de datos y valores faltantes

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Un dato que falta casi nunca falta por casualidad. Antes de rellenarlo hay que preguntarse por qué no está, porque de esa respuesta depende si el relleno corrige el problema o lo esconde.

## Intuición

En una planta, el sensor de temperatura del horno deja de reportar. Si fue un corte de red al azar, no pasa nada: usas los datos que tienes. Si falla cuando la temperatura pasa de 1 500 °C, los datos que te quedan son los de los días tranquilos. El promedio saldrá bajo y dirás que el horno opera bien.

En banca, el ingreso falta más en quienes trabajan por su cuenta. Si borras esas filas, tu modelo no conocerá a los independientes. Si rellenas con el promedio, les inventas un sueldo de asalariado.

Rellenar no recupera información. Solo hace explícito lo que supones sobre lo que falta.

## Definición formal

Sea R el indicador de que un dato está presente.

- **MCAR** (completamente al azar): P(R) no depende de nada. Borrar no sesga, solo pierde precisión.
- **MAR** (al azar dado lo observado): P(R) depende de variables que sí ves. Se corrige usando esas variables.
- **MNAR** (no al azar): P(R) depende del propio valor que falta. No se corrige solo con los datos: hace falta un supuesto o información externa.

**Dimensiones de calidad:** completitud, unicidad, validez (rango y formato), consistencia entre campos, exactitud contra una fuente y oportunidad.

**Imputación múltiple:** crear m bases completas, estimar en cada una y combinar con las reglas de Rubin:

- Estimación: Q = promedio de las m estimaciones.
- Varianza total: T = W + (1 + 1/m) · B, con W la varianza promedio dentro de cada base y B la varianza entre bases.

B mide lo que no sabes por culpa de los faltantes. Con una sola imputación, B se pierde y los intervalos salen falsamente angostos.

## Desarrollo paso a paso

**Paso 1. Perfilar.** Por columna: tipo, porcentaje de faltantes, valores distintos, mínimo, máximo, valores frecuentes. Busca faltantes disfrazados: 0, 999, «N/D», 1900-01-01.

**Paso 2. Escribir reglas.** Cada regla es una frase que se puede probar: la clave no se repite; la fecha de desembolso es anterior a la de vencimiento; el saldo no es negativo; el atraso es entero; la suma de saldos cuadra con contabilidad. Ponlas a correr en cada carga.

**Paso 3. Mirar el patrón.** ¿Faltan solos o en bloque? ¿Desde una fecha? ¿En un canal? Un bloque que empieza un día exacto es un cambio de sistema, no un comportamiento.

**Paso 4. Diagnosticar el mecanismo.** Crea el indicador «falta» y trata de predecirlo con las demás variables. Si se puede, no es MCAR. Que sea MAR o MNAR no se prueba con datos: se argumenta con quien conoce el proceso.

**Paso 5. Elegir el tratamiento.**

| Situación | Tratamiento razonable |
|---|---|
| Pocos faltantes al azar | borrar filas o imputar simple |
| Depende de otras variables | imputar con un modelo que las use |
| Que falte informa | conservar un indicador o un tramo propio |
| Depende del valor oculto | conseguir el dato, acotar, análisis de sensibilidad |
| Más de la mitad falta | preguntarse si la variable sirve en producción |

**Paso 6. Llevarlo a producción.** El imputador se ajusta solo con entrenamiento y se guarda con el modelo. Define también qué pasa cuando llegue vacía una variable que hoy siempre está llena.

**Paso 7. Medir el efecto.** Compara la conclusión con dos tratamientos distintos. Si cambia, el problema de datos es parte del resultado y se reporta.

## Ejemplo resuelto con números

**Tres mecanismos.** 50 000 personas con ingreso medio real de S/ 3 400. Falta un 35 % de los ingresos:

| Mecanismo | Borrar filas | Rellenar con la media | Rellenar con un modelo |
|---|---|---|---|
| MCAR | 3 400 | 3 400 | 3 399 |
| MAR (depende de la edad) | 3 137 | 3 137 | 3 396 |
| MNAR (depende del ingreso) | 2 963 | 2 963 | 3 100 |

1. Con MCAR todo funciona.
2. Con MAR, borrar se equivoca en 263 soles y el modelo que usa la edad lo corrige.
3. Con MNAR, el modelo recupera solo una parte. Ninguna técnica llega a 3 400, porque la causa no está en los datos.

**El daño que no se ve en la media.** La desviación real es 920. Al rellenar con la media baja a 743, aun con MCAR: creaste miles de personas idénticas. Con el modelo sube a 823, y con el modelo más ruido vuelve a 924. Si rellenas sin ruido, las correlaciones y los intervalos quedan mal.

**Rubin a mano.** Cinco imputaciones dan 10,2; 9,8; 10,5; 10,1 y 9,9, cada una con varianza 0,25.

- Q = 10,1. W = 0,25.
- B = (0,01 + 0,09 + 0,16 + 0 + 0,04)/4 = 0,075.
- T = 0,25 + 1,2 · 0,075 = 0,34. Error estándar = 0,58, no 0,50.
- 26 % de la varianza viene de lo que falta.

## En Python

```python
import numpy as np

rng = np.random.default_rng(12)
n = 50_000
edad = rng.normal(40, 10, n)
ingreso = 1000 + 60 * edad + rng.normal(0, 700, n)           # media real cercana a 3 400

def faltan(mec):
    if mec == "MCAR": p = np.full(n, 0.35)                   # al azar
    if mec == "MAR":  p = 1 / (1 + np.exp(-(edad - 45) / 5)) # depende de la edad, que se ve
    if mec == "MNAR": p = 1 / (1 + np.exp(-(ingreso - 3800) / 400))  # depende del propio ingreso
    return rng.random(n) < p

print(f"media real {ingreso.mean():.0f}")
for mec in ("MCAR", "MAR", "MNAR"):
    f = faltan(mec); ok = ~f
    X = np.column_stack([np.ones(n), edad])
    b = np.linalg.lstsq(X[ok], ingreso[ok], rcond=None)[0]
    regr = np.where(f, X @ b, ingreso)                       # imputar con un modelo
    s = np.std(ingreso[ok] - X[ok] @ b)
    azar = np.where(f, X @ b + rng.normal(0, s, n), ingreso) # y sumar el ruido que falta
    media = np.where(f, ingreso[ok].mean(), ingreso)
    print(f"{mec}: faltan {f.mean():.0%} | borrar {ingreso[ok].mean():.0f} | con la media {media.mean():.0f}"
          f" | con modelo {regr.mean():.0f} | desviación: real {ingreso.std():.0f}, media {media.std():.0f},"
          f" modelo {regr.std():.0f}, modelo con ruido {azar.std():.0f}")

# Reglas de Rubin con cinco imputaciones
q = np.array([10.2, 9.8, 10.5, 10.1, 9.9]); u = np.full(5, 0.25)
W, B, m = u.mean(), q.var(ddof=1), len(q)
T = W + (1 + 1 / m) * B
print(f"estimación {q.mean():.2f}, W {W:.3f}, B {B:.3f}, varianza total {T:.3f}, "
      f"error estándar {T**.5:.3f}")
print(f"parte de la varianza que viene de lo que falta: {(1 + 1/m) * B / T:.0%}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **El modelo de imputación incluye lo que importa.** Debe tener todas las variables del modelo final. Si después usarás una interacción, inclúyela.
- **No se usa el resultado para imputar en producción.** En investigación se puede incluir y; en un modelo predictivo, no: no la tendrás al puntuar.
- **La causa del faltante es estable.** Si hoy falta por un formulario y mañana por otra razón, el indicador «falta» cambia de significado.
- **Los tipos se respetan.** Imputar 1,7 hijos o una categoría inexistente crea errores aguas abajo.

## Comparación con alternativas

| Método | A favor | En contra |
|---|---|---|
| Borrar filas | simple, válido con MCAR | sesga con MAR y pierde datos |
| Media o mediana | rápido, predecible en producción | encoge la varianza, rompe relaciones |
| Modelo con ruido | conserva la distribución | una sola versión de lo que no sabes |
| Imputación múltiple | intervalos correctos | más trabajo, pensada para inferencia |
| Indicador de faltante | captura que faltar informa | puede confundir a modelos lineales |
| Dejar el vacío (árboles) | cada corte decide a dónde va | menos claro de explicar |

Para predecir suele bastar un relleno simple más el indicador. Para estimar un efecto con su intervalo, usa imputación múltiple.

## En minería y cemento

- **Sensores.** Separa sensor caído, sensor pegado (repite el mismo valor) y equipo detenido. Los tres se ven como datos raros y se tratan distinto.
- **Laboratorio.** Los ensayos se piden cuando algo va mal. El promedio de ensayos no es el promedio de la producción: es MNAR.
- **Rellenar huecos cortos** con interpolación está bien. Un hueco de seis horas en un horno no se interpola: se marca.

## En banca

- **Ingreso declarado.** Falta más y miente más. Cruza con abonos y planilla, y conserva la fuente de cada valor.
- **Buró.** «Sin historial» no es un faltante cualquiera: es una población. Merece su tramo o su propio modelo.
- **Cambios de sistema.** Una migración puede vaciar una columna desde un mes. Grafica el porcentaje de faltantes por mes antes de modelar.
- **Conciliación.** El saldo de la base debe cuadrar con el balance. Es la primera prueba que hará un validador.
- **Trazabilidad.** Guarda qué valores son originales y cuáles imputados, con el método y la fecha.

## Errores comunes

1. **Imputar con la media y no registrar que el dato faltaba.** Se pierde la señal y se encoge la varianza.
2. **Ajustar el imputador con toda la base** antes de partirla.
3. **Tratar 0 y vacío como lo mismo.** Un cliente con deuda 0 no es un cliente sin dato de deuda.
4. **Suponer MCAR porque es cómodo.**
5. **Limpiar en silencio.** Si quitaste 4 % de las filas, dilo con la cuenta y el motivo.
6. **Arreglar el dato en el modelo y no en la fuente.** Volverá el mes que viene.

## Práctica guiada

Borra datos de tres maneras y mide cuánto se sesga la media con cada método.

1. Toma una base completa con ingreso, edad, zona y mora.
2. Borra 30 % del ingreso con los tres mecanismos.
3. Aplica borrar, mediana, modelo con ruido e imputación múltiple con m = 20.
4. Compara media, desviación, correlación con edad y el coeficiente del ingreso en una logística.
5. En el caso MNAR, supón que los que faltan ganan 10, 20 y 30 % más que lo imputado. ¿En qué punto cambia tu conclusión?

Quedó bien si el modelo con ruido recupera la desviación y si puedes mostrar el rango de respuestas del paso 5 en una tabla.

## Preguntas de entrevista técnica

**1. ¿Cómo distingues MAR de MNAR?** Con los datos no puedo. Uso el proceso (por qué se deja vacío), una muestra recuperada llamando a los que faltan y análisis de sensibilidad.

**2. ¿Por qué no imputar con la media?** Porque reduce la varianza, debilita correlaciones y mete a todos los faltantes en un punto que quizá no existe. Sirve como línea base en producción si va con un indicador.

**3. ¿Cuántas imputaciones usas?** Una guía es un número parecido al porcentaje de casos incompletos. Con pocas, el error estándar cambia al repetir.

**4. Una variable importante empezó a llegar vacía ayer. ¿Qué hace tu modelo?** Debe estar decidido antes: usar un valor por defecto documentado, un modelo de respaldo o derivar a revisión, y avisar.

## Dónde profundizar en tu cuaderno

- *Python for Data Analysis*: por su título, para limpiar y transformar.
- *2.Practical Data Science* y *Ciencia de datos con Python*: por sus títulos, para el flujo completo.

## Comprueba que lo entendiste

1. Da un ejemplo de MCAR, MAR y MNAR con la variable «ley de mineral» o «ingreso».
2. Con cuatro imputaciones de 5,0; 5,4; 4,8 y 5,2 y varianza interna de 0,10, calcula la estimación y su error estándar.
3. Escribe cinco reglas de calidad para una tabla de pagos y di qué harías si falla cada una.
