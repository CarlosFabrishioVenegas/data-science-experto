# Definición de default, ventanas y cosechas

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Lo que depende de una norma va marcado con [verificar].

## La idea en una frase

Antes de modelar la PD hay que decidir qué es un malo, cuánto tiempo se espera para saberlo y a quién se observa. Esa definición pesa más en el resultado que el algoritmo.

## Intuición

Quieres saber si una receta de clínker es buena. No la juzgas al día siguiente: esperas los 28 días, porque antes la resistencia todavía sube. Tampoco esperas dos años, porque para entonces la materia prima ya cambió.

Con los créditos pasa igual. Un préstamo desembolsado ayer está al día, pero eso no dice nada: no tuvo tiempo de caer. Uno de hace cuatro años ya mostró todo, pero se aprobó con reglas que ya no existen. La **ventana de desempeño** es el punto medio: el tiempo suficiente para que la mayoría de los que van a caer ya haya caído.

Y hay que definir «caer». Alguien con 5 días de atraso olvidó pagar. Alguien con 100 días tiene un problema serio. ¿Dónde se corta? Los datos lo muestran: hay un punto a partir del cual casi nadie regresa.

## Definición formal

- **Default (referencia internacional).** Más de 90 días de atraso en una obligación material, o señales de que es improbable que pague sin ejecutar garantías [verificar el texto vigente de Basilea y de la SBS]. La NIIF 9 presume incumplimiento a los 90 días, y esa presunción se puede refutar con evidencia.
- **Materialidad.** Un umbral mínimo de deuda vencida, para no marcar como malo a quien debe S/ 3.
- **Contagio.** Si un cliente cae en un producto, ¿caen los demás? En minorista se suele decidir por operación; en empresas, por deudor.
- **Cura.** Cuánto tiempo y qué pagos hacen falta para dejar de ser malo.
- **Punto de observación t₀.** La fecha de la solicitud (admisión) o el cierre de mes (comportamiento).
- **Ventana de observación.** El periodo antes de t₀ del que salen las variables.
- **Ventana de desempeño.** El periodo después de t₀ en el que se busca el evento.
- **Bueno, malo e indeterminado.** Bueno: siempre al día o casi. Malo: tocó el umbral. Indeterminado: quedó en medio.
- **Cosecha (vintage).** Los créditos desembolsados en un mismo periodo.

Las categorías de la SBS para consumo usan otros tramos: normal hasta 8 días, problema potencial de 9 a 30, deficiente de 31 a 60, dudoso de 61 a 120 y pérdida desde 121. En hipotecario los cortes son 30, 60, 120 y 365 días [verificar la versión vigente del reglamento]. Clasificar no es lo mismo que definir default para un modelo, pero ambas definiciones deben poder conciliarse.

## Desarrollo paso a paso

**Paso 1. Encontrar el umbral de atraso.** Para cada tramo, calcula qué fracción de los que lo tocan termina en castigo. Con estos conteos:

| Tocan | Clientes | Terminan en castigo | Proporción |
|---|---|---|---|
| 30+ | 1 000 | 236 | 23,6 % |
| 60+ | 420 | 234 | 55,7 % |
| 90+ | 270 | 232 | 85,9 % |

A 30 días, tres de cada cuatro se recuperan: marcarlos como malos mezcla olvidadizos con insolventes. A 90, seis de cada siete ya no regresan. 90+ es el punto de no retorno. 60+ es aceptable si hacen falta más eventos.

**Paso 2. Construir la tabla de cosechas.** Filas: mes de desembolso. Columnas: meses transcurridos. Celda: % acumulado de créditos que ya tocaron 90+.

**Paso 3. Leer la maduración.** Baja por cada fila hasta ver dónde la curva se aplana. Mide el crecimiento relativo entre columnas: (celda − anterior) / celda. Cuando es bajo, la mayoría de los malos ya apareció.

**Paso 4. Fijar la ventana.** Es un equilibrio: larga captura más malos; corta usa datos más recientes. Si la norma o el uso piden 12 meses (como la PD a 12 meses), se modela a 12 y se documenta qué parte queda fuera.

**Paso 5. Tratar a los indeterminados.** Se excluyen del entrenamiento y se incluyen al medir en la población real. Si son más de 10 a 15 %, la definición necesita revisión.

**Paso 6. Definir exclusiones.** Fraude, fallecidos, empleados, operaciones reprogramadas y créditos sin tiempo suficiente. Cada una con conteo y motivo.

**Paso 7. Armar la base.** Una fila por crédito en t₀, variables hasta t₀ y objetivo entre t₀ y el fin de la ventana. Solo entran créditos con la ventana completa.

**Paso 8. Probar alternativas.** Repite el modelo con 60+ y con 90+, a 12 y a 18 meses. Si el orden de los clientes casi no cambia, la definición es robusta.

## Ejemplo resuelto con números

Seis cosechas mensuales de 2 000 créditos. Porcentaje acumulado que tocó 90+:

| Cosecha | 6 m | 9 m | 12 m | 15 m | 18 m | 21 m | 24 m |
|---|---|---|---|---|---|---|---|
| 1 | 1,9 | 4,5 | 6,6 | 7,6 | 8,5 | 8,8 | 9,0 |
| 2 | 2,2 | 4,7 | 6,3 | 7,6 | 8,5 | 8,6 | 8,9 |
| 3 | 1,6 | 3,6 | 5,8 | 7,0 | 7,3 | 7,8 |  |
| 4 | 1,6 | 3,9 | 5,9 | 7,0 | 8,0 |  |  |
| 5 | 2,0 | 3,8 | 5,6 | 6,8 | 7,2 |  |  |
| 6 | 1,7 | 4,4 | 6,3 | 7,6 |  |  |  |

Las celdas vacías son meses que aún no ocurren. No son ceros.

1. Crecimiento relativo de la curva media: 31 % al llegar a 12 meses, 16 % a 15, 8 % a 18, 7 % a 21 y 6 % a 24.
2. A 12 meses ya apareció alrededor de 70 % de los malos que se ven a 24 (6,6 de 9,0 en la primera cosecha). A 18, más de 90 % (8,5 de 9,0).
3. Decisión razonable: 18 meses para un puntaje de admisión. Si la PD debe ser a 12 meses, se modela a 12 y se deja escrito que falta cerca de 30 % de los malos.
4. Indeterminados: de 1 000 créditos, 20 son exclusiones, 60 malos y 40 indeterminados. La tasa es 60/980 = 6,12 % si los cuentas y 60/940 = 6,38 % si los excluyes. Declara cuál usas.

## En Python

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(3)
filas = []
for cosecha in range(6):                              # seis meses de desembolso
    for c in range(2000):
        # mes en que el crédito llega a 90 días de atraso (si llega antes de 24 meses)
        t = 3 + rng.weibull(1.5) * 8
        filas.append((cosecha, t if rng.random() < 0.08 else np.inf))
df = pd.DataFrame(filas, columns=["cosecha", "mes_malo"])

meses = np.arange(3, 25, 3)
hoy = 26                                              # antigüedad de la primera cosecha
tab = pd.DataFrame({m: df.groupby("cosecha").mes_malo.apply(lambda s: (s <= m).mean()) for m in meses})
for k in tab.index:                                   # lo que aún no ocurrió no se muestra
    tab.loc[k, [m for m in meses if m > hoy - 2 * k]] = np.nan
print((100 * tab).round(1).to_string())

curva = tab.mean()                                    # curva media de maduración
crec = curva.diff() / curva
print("Crecimiento relativo por trimestre:", (100 * crec).round(0).to_dict())

# Punto de no retorno: de los que tocan cada tramo, ¿cuántos terminan en castigo?
tocan = pd.Series({"30+": 1000, "60+": 420, "90+": 270})
castigo = pd.Series({"30+": 236, "60+": 234, "90+": 232})
print("Terminan en castigo:", (100 * castigo / tocan).round(1).to_dict())

# Efecto de excluir indeterminados en la tasa de malos
n, malos, indet, excl = 1000, 60, 40, 20
print(f"Con indeterminados: {malos/(n-excl):.4f} | sin ellos: {malos/(n-excl-indet):.4f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Las cosechas maduran parecido.** Si las filas se separan con el tiempo, cambió la política, la economía o el canal. Compara cosechas al mismo número de meses, nunca al mismo cierre.
- **La definición no cambió.** Un cambio en cómo se cuentan los días de atraso crea un salto falso. Grafica la tasa por mes y busca escalones.
- **Las reprogramaciones no esconden malos.** Un crédito reprogramado vuelve a cero días. Decide si la reprogramación por dificultad cuenta como evento.
- **Hay suficientes malos.** Con menos de unos cientos, el modelo será inestable. Amplía cosechas o usa 60+.
- **El prepago.** Quien cancela a los 4 meses no tuvo tiempo de caer. Si son muchos, usa métodos de supervivencia.

## Comparación con alternativas

| Definición | A favor | En contra |
|---|---|---|
| 90+ a 12 meses | se concilia con normas y PD a 12 meses | pocos eventos, pierde los tardíos |
| 60+ a 12 meses | más eventos | incluye más que se recuperan |
| 90+ a 18 o 24 meses | captura casi todo | datos más viejos |
| Primer pago impago | señal rápida de fraude o mala originación | no es riesgo de crédito en general |
| Tiempo hasta default | usa todos los datos, también los incompletos | modelo y explicación más complejos |

## En minería y cemento

No hay un equivalente directo de la norma, pero el razonamiento es el mismo en fallas de equipos: qué cuenta como falla (parada, degradación o cambio preventivo), cuánto se observa después de instalar y qué se hace con los componentes retirados antes de fallar.

## En banca

- **Admisión** usa la fecha de solicitud y suele tolerar ventanas de 12 a 24 meses, según el producto.
- **Comportamiento** toma a los clientes vigentes en un cierre y mira 12 meses adelante. Un mismo cliente puede aparecer en varios cierres: valida agrupando por cliente.
- **Hipotecario** madura mucho más lento que consumo. Copiar la ventana de tarjetas lo deja sin malos.
- **Provisiones.** La definición de default para NIIF 9 debe ser coherente con la que usa la gestión de riesgo. Si difieren, documenta la conciliación [verificar].
- **Qué mirará un validador:** el conteo de cada exclusión, la tabla de cosechas con las celdas incompletas vacías, el sustento del umbral y la prueba con definiciones alternativas.

## Errores comunes

1. **Mezclar en la base clientes que no tuvieron tiempo de caer.** Bajan la tasa de malos y enseñan al modelo que los nuevos son buenos.
2. **Rellenar con cero las celdas futuras** de la tabla de cosechas. La cosecha más reciente parecerá la mejor.
3. **Definir malo con el estado actual** y no con el peor estado de la ventana. Quien tocó 90 y luego se puso al día desaparece.
4. **Dejar fuera a los indeterminados también al medir.** El Gini sale inflado: quitaste los casos difíciles.
5. **Elegir la ventana por costumbre.** «Siempre usamos 12» no es un sustento.
6. **Copiar la definición entre productos.**

## Práctica guiada

Calcula a mano una tabla de cosechas y fija la ventana.

1. Inventa cuatro cosechas de 100 créditos con el mes en que cada malo tocó 90+ (entre 6 y 10 malos por cosecha).
2. Llena la tabla acumulada a 3, 6, 9, 12, 15 y 18 meses. Deja vacías las celdas que aún no ocurrieron.
3. Calcula la curva media usando solo cosechas con dato y su crecimiento relativo.
4. Elige la ventana y escribe en dos líneas qué parte de los malos dejas fuera.
5. Repite con el código y 20 000 créditos.

Quedó bien si otra persona llega a la misma tabla con tus reglas escritas y si puedes decir qué pasaría con la tasa de malos al cambiar a 60+.

## Preguntas de entrevista técnica

**1. ¿Por qué 90 días y no 30?** Porque a 30 la mayoría se recupera y a 90 casi nadie. Lo demuestro con la proporción que termina en castigo desde cada tramo, y además se concilia con la norma.

**2. La cosecha de junio muestra 2 % de malos y la de enero 7 %. ¿Mejoramos?** No se puede saber: junio tiene menos meses. Comparo ambas a la misma antigüedad.

**3. ¿Qué haces con los indeterminados?** Los excluyo al entrenar para dar una señal limpia, los incluyo al medir y reporto cuántos son. Si son muchos, la definición está mal puesta.

**4. ¿Cómo eliges la ventana con una cartera nueva de 10 meses?** Uso 60+ a 6 o 9 meses como objetivo temprano, compruebo con una cartera parecida cuánto anticipa a 90+ a 12, y planifico la revisión cuando madure.

## Dónde profundizar en tu cuaderno

- *Data_Science_for_Business*: por su título, para el planteo del objetivo.
- Conviene agregar a este cuaderno a Siddiqi, *Intelligent Credit Scoring* (2.ª ed.), y a Baesens, Roesch y Scheule, *Credit Risk Analytics*: ambos tratan este tema de forma directa.

## Comprueba que lo entendiste

1. Con la tabla del ejemplo, ¿qué ventana elegirías si el producto cambia de política cada 9 meses? Justifica con números.
2. Escribe una definición de malo para tarjeta con umbral, materialidad, contagio y cura.
3. Tienes solicitudes de enero de 2023 a junio de 2025, cierre a diciembre de 2025 y una ventana de 12 meses. ¿Qué solicitudes entran a la base? ¿Y con 18 meses?
