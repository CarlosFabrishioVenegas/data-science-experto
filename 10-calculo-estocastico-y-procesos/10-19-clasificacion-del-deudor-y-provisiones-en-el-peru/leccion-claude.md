# Clasificación del deudor y provisiones en el Perú

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Lo normativo lleva enlace o la marca [verificar]: lee el texto vigente antes de aplicarlo.

## La idea en una frase

La norma peruana no te pide un modelo para provisionar: te pide poner a cada deudor en una categoría y aplicar la tasa de una tabla. El trabajo fino está en la categoría, y ahí también cuenta lo que el cliente debe en otras entidades.

## Intuición

Piensa en el semáforo de un colegio. No importa si el alumno faltó por flojera o por enfermedad: con ocho faltas sigue en verde, con nueve pasa a amarillo y con treinta y una a naranja. Es una regla tosca, igual para todos, y por eso se puede revisar.

La NIIF 9 trabaja al revés. Le pregunta a cada colegio cuántos alumnos cree que van a repetir y le deja usar su propio modelo. Es más precisa y mucho más difícil de comparar.

Un banco peruano que forma parte de un grupo que reporta con NIIF hace las dos cuentas cada mes. Son dos respuestas a preguntas distintas, y a ti te van a pedir que expliques la diferencia.

## Definición formal

**Las cinco categorías.** Normal, Con Problemas Potenciales (CPP), Deficiente, Dudoso y Pérdida. Los días de atraso que separan una de otra dependen del tipo de crédito:

| Categoría | Consumo, micro y pequeña empresa | Hipotecario | Mediana, grande y corporativo |
|---|---|---|---|
| Normal | hasta 8 | hasta 30 | paga puntual |
| CPP | 9 a 30 | 31 a 60 | hasta 60 |
| Deficiente | 31 a 60 | 61 a 120 | 61 a 120 |
| Dudoso | 61 a 120 | 121 a 365 | 121 a 365 |
| Pérdida | más de 120 | más de 365 | más de 365 |

En empresas medianas y grandes el atraso no basta: se miran también la situación financiera, el flujo de caja y el sector [verificar].

**Provisión** = tasa de la categoría × saldo. Es **genérica** para los deudores en Normal y **específica** para los demás. Una garantía preferida baja la tasa.

**Alineamiento.** Tu cliente hereda, en parte, la peor categoría que le puso otra entidad.

**Qué norma rige.** El reglamento vigente es la Resolución SBS N.° 11356-2008 con sus modificaciones [verificar]. En 2026 la SBS puso en consulta un reemplazo, la [Resolución N.° 01250-2026](https://microfinanzas.pe/las-entidades-financieras-tendran-que-provisionar-mas-por-tarjetas-de-credito-bajo-el-nuevo-reglamento-de-la-sbs/). En julio de 2026 seguía siendo un proyecto. Esta lección usa el [texto del proyecto](https://intranet2.sbs.gob.pe/preproyectosApp/download.asp?f=9232US4SNPTG6CEECRXIHVRG42LKTYSOX6A.PDF) para las reglas de clasificación, cuyos días de atraso son los de la tabla.

## Desarrollo paso a paso

**Paso 1. Tipo de crédito.** Define qué columna de días y qué tasas usas. Un crédito mal tipificado queda mal clasificado aunque todo lo demás esté bien.

**Paso 2. Categoría propia.** Se clasifica al deudor, no al crédito: manda su peor situación contigo.

**Paso 3. Alineamiento.** Con los datos del Reporte Crediticio de Deudores del mes, el proyecto (art. 20) pide:

1. mirar las entidades que tienen al menos 20 % de la deuda total del cliente;
2. tomar la peor categoría entre ellas y admitir un nivel de diferencia;
3. en consumo y micro, aplicarlo solo si el resultado es Dudoso o Pérdida.

**Paso 4. Tasa.** Categoría final, tipo de crédito y garantía. Hay excepciones. En el proyecto, un cliente que contigo está en Normal o CPP y por alineamiento queda en Dudoso o Pérdida paga la tasa de CPP B (art. 28.3).

**Paso 5. Créditos modificados.** Un **refinanciado** es un crédito cambiado porque el cliente no podía pagar. Sube una categoría cada seis meses de pago puntual (art. 44.2). Un **reprogramado** se cambia por otro motivo y no puede tener más de 15 días de atraso (art. 47.2). Confundirlos es el hallazgo clásico de una auditoría.

**Paso 6. Castigo.** Un crédito en Pérdida, provisionado al 100 % y con evidencia de que no se recuperará, sale del balance por acuerdo del directorio (art. 53.1). La deuda sigue existiendo y se sigue cobrando.

**Qué cambia el proyecto:**

- Parte CPP en dos: **A**, para quien volvió a 8 días o menos y aún no cumple seis meses así, y **B**, de 9 a 30 días.
- Sube las tasas de tarjetas y baja algunas de empresas grandes.
- Elimina la provisión procíclica, la que se activaba según el crecimiento del PBI.
- Desde diciembre de 2027, una entidad podría pedir permiso para usar modelos internos de pérdida esperada alineados con la NIIF 9. La nota de prensa no detalla los requisitos.

La gradualidad también hay que leerla en la versión final: la prensa habla de ajustes hasta 2030 y el texto en consulta pone sus tasas finales desde diciembre de 2029.

## Ejemplo resuelto con números

**Tres clientes al día contigo.** Los tres tienen 5 días de atraso en tu banco, o sea, Normal.

| Cliente | Atraso en otra entidad | Parte de su deuda allá | Cuenta | Resultado |
|---|---|---|---|---|
| Rosa | 75 días (Dudoso) | 40 % | Dudoso menos un nivel = Deficiente; en consumo no aplica | Normal |
| Luis | 200 días (Pérdida) | 40 % | Pérdida menos un nivel = Dudoso; aplica | **Dudoso** |
| Ana | 200 días (Pérdida) | 12 % | menos de 20 %: no cuenta | Normal |

Luis te paga puntual y aun así tu provisión sube. Con S/ 6 000 de tarjeta y las tasas del proyecto pasa de 2,9 % a 22,5 %: de S/ 174 a S/ 1 350.

**El salto de un día.** Deuda de S/ 10 000 en tarjeta:

| Días de atraso | Tabla vigente | Proyecto |
|---|---|---|
| 8 | 1 % = S/ 100 | 2,9 % = S/ 290 |
| 9 | 5 % = S/ 500 | 22,5 % = S/ 2 250 |
| 31 | 25 % = S/ 2 500 | 35 % = S/ 3 500 |

Una llamada de cobranza el día 7 vale hoy S/ 400 de provisión. Con el proyecto valdría S/ 1 960.

**Una cartera de 60 000 tarjetas,** simulada mes a mes con una cadena de tramos de atraso. Las tasas son las que cita la prensa para consumo revolvente sin garantía:

| Categoría | Saldo S/ MM | Vigente | Proyecto | Pérdida esperada a 12 meses |
|---|---|---|---|---|
| Normal | 198,3 | 1,0 % | 2,9 % | 1,0 % |
| CPP A | 9,7 | 1,0 % | 6,0 % | 5,0 % |
| CPP B | 2,7 | 5,0 % | 22,5 % | 17,1 % |
| Deficiente | 1,1 | 25,0 % | 35,0 % | 40,6 % |
| Dudoso | 1,0 | 60,0 % | 70,0 % | 57,6 % |
| Pérdida | 10,6 | 100,0 % | 100,0 % | 72,0 % |
| **Total** | 223,4 | **S/ 13,7 MM** | **S/ 18,6 MM** | S/ 11,5 MM |

Cómo leerla:

- Los totales engañan: S/ 10,6 millones vienen de Pérdida, que está al 100 % en las dos tablas. Sin ella, la provisión pasa de **3,1 a 8,0 millones**.
- La mayor parte del aumento sale de los clientes sanos: 1,9 puntos más sobre 198 millones son S/ 3,8 millones.
- En esta cartera, la tabla vigente se queda corta en CPP (5 % contra 17,1 %) y la del proyecto cobra de más en Normal. Con otra cartera sería distinto. Una tabla única no puede acertar en todas.

**Un banco de empresas grandes** va al revés. Con 97 % de su saldo en Normal, la mezcla supuesta pasa de 1,61 % a 1,38 %.

## En Python

```python
import numpy as np
rng = np.random.default_rng(5); CAT = ["Normal", "CPP A", "CPP B", "Deficiente", "Dudoso", "Pérdida"]
VIG = np.array([1, 1, 5, 25, 60, 100])/100       # vigente, sin garantía; quien vuelve a 8 días vuelve a Normal
PRO = np.array([2.9, 6, 22.5, 35, 70, 100])/100  # tarjetas y otro consumo revolvente, tasa final del proyecto

# ---------- 1. Categoría por días de atraso y alineamiento (reglas del proyecto de 2026) ----------
CORTES = {"consumo": [8, 30, 60, 120], "hipoteca": [30, 60, 120, 365]}
def categoria(dias, tipo="consumo", seis_meses_limpio=True):
    k = np.searchsorted(CORTES[tipo], dias)              # 0 Normal, 1 CPP, 2 Deficiente, 3 Dudoso, 4 Pérdida
    return 1 if k == 0 and not seis_meses_limpio else [0, 2, 3, 4, 5][k]
def alinear(propia, otras):                              # otras: [(categoría, parte de la deuda total)]
    peor = max([c for c, w in otras if w >= 0.20], default=0)   # solo cuenta quien tiene 20 % o más
    res = max(peor - 1, 0)                               # se admite un nivel de diferencia
    return max(propia, res) if res >= 4 else propia      # consumo y micro: solo si da Dudoso o Pérdida
for nom, otra, w in [("Rosa", 75, .40), ("Luis", 200, .40), ("Ana", 200, .12)]:
    p = categoria(5); a = alinear(p, [(categoria(otra), w)]); tasa = PRO[2] if p <= 2 and a >= 4 else PRO[a]
    print(f"{nom}: 5 días contigo; {otra} días en otra entidad con {w:.0%} de su deuda → {CAT[a]}, {tasa:.1%}")
print("45 días de atraso:", {t: CAT[categoria(45, t)] for t in CORTES})
for d in (8, 9, 30, 31):
    k = categoria(d)
    print(f"S/ 10 000 con {d:2d} días: vigente S/ {1e4*VIG[k]:6.0f}, proyecto S/ {1e4*PRO[k]:6.0f}")

# ---------- 2. Una cartera de 60 000 tarjetas: 24 meses de historia y 12 de futuro ----------
n = 60_000; tipo = rng.choice(3, n, p=[.78, .17, .05]); entra = np.array([.004, .035, .13])[tipo]
saldo = np.exp(rng.normal(7.9, .8, n))
P = np.array([[0, 0, 0, 0, 0], [.55, .15, .30, 0, 0], [.20, .12, .10, .58, 0], [.06, .02, .05, .42, .45],
              [.01, 0, 0, 0, .99]])
def paso(e):                                                      # un mes de la cadena de tramos de atraso
    s = (rng.random(n)[:, None] > np.cumsum(P[e], 1)).sum(1).clip(0, 4)
    return np.where(e == 0, (rng.random(n) < entra).astype(int), s)
e = np.zeros(n, int); H = []
for _ in range(24): e = paso(e); H.append(e)
cat = np.where(e == 0, np.where(np.max(H[-6:], 0) == 0, 0, 1), e + 1)
f = e.copy(); cae = e == 4
for _ in range(12): f = paso(f); cae |= f == 4                    # caer = pasar de 120 días
pe = np.array([0.72*np.average(cae[cat == k], weights=saldo[cat == k]) for k in range(6)])      # LGD de 72 %
S = np.array([saldo[cat == k].sum() for k in range(6)])/1e6
print(f"\n{'categoría':11s}{'saldo S/ MM':>12s}{'vigente':>9s}{'proyecto':>10s}{'pérdida esperada':>18s}")
for k in range(6): print(f"{CAT[k]:11s}{S[k]:12.1f}{VIG[k]:9.1%}{PRO[k]:10.1%}{pe[k]:18.1%}")
for q, t in [("tabla vigente", VIG), ("tabla del proyecto", PRO), ("pérdida esperada", pe)]:
    print(f"{q:19s} S/ {S@t:4.1f} MM, {S@t/S.sum():.1%} del saldo. Sin contar Pérdida: S/ {S[:5]@t[:5]:.1f} MM")

# ---------- 3. Un banco de empresas grandes, con una mezcla supuesta ----------
mez = np.array([97, .4, .8, .9, .6, .3])/100
print(f"\nempresas grandes: vigente {mez@np.array([.7, .7, 5, 25, 60, 100]):.2f} %, "
      f"proyecto {mez@np.array([.6, .7, 2.25, 20, 50, 100]):.2f} % del saldo")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La cadena de atrasos es inventada.** Cambia la tabla de la derecha, no las tasas. Con tus datos, la última columna es la pregunta interesante: ¿en qué categoría la norma te cubre y en cuál no?
- **Quien vuelve a 8 días o menos vuelve a Normal** en la tabla vigente. Es el supuesto usado para la columna «vigente» de CPP A [verificar].
- **El reporte del sistema llega con retraso.** Alineas con la foto del mes anterior. Mide cuántos clientes cambian de categoría solo por eso.
- **Un 20 % que se mueve.** Si el cliente te paga una parte, el peso de la otra entidad sube y puede cruzar el umbral. La provisión sube porque tu cliente te pagó.
- **Tipo mal asignado.** Una pequeña empresa que creció y sigue como micro. El proyecto cambia el criterio de tamaño a ventas anuales, así que habrá que reclasificar.

## Comparación con alternativas

| Pregunta | Tabla de la SBS | Pérdida esperada NIIF 9 (10.9 y 10.18) | Capital (10.10) |
|---|---|---|---|
| ¿Qué cubre? | deterioro según categoría | lo que se espera perder | lo que excede a lo esperado |
| ¿Quién fija el número? | la norma | el modelo del banco | la norma o un modelo autorizado |
| ¿Mira al futuro? | poco | sí, con escenarios | un año muy malo |
| ¿Mira otras entidades? | sí, por alineamiento | solo si el modelo lo usa | no |
| ¿Salto brusco? | al cambiar de tramo | al pasar a etapa 2 | no |

## En minería y cemento

Una cementera vende a crédito a cientos de ferreterías y provisiona con una **matriz**: 0,5 % al día, 3 % de 1 a 30 días, 15 % de 31 a 60. Es la misma idea, categoría por días y una tasa por categoría, con una diferencia importante: las tasas salen de su propia historia y no de una norma. El alineamiento también existe de hecho. Si un distribuidor dejó de pagarle al proveedor de fierro, conviene saberlo antes de despacharle el siguiente camión.

## En banca

- **Dos libros.** Cada mes se concilian la provisión regulatoria y la pérdida esperada. Las diferencias típicas: la tabla no mira escenarios, la etapa 2 no coincide con CPP y el alineamiento no existe en la NIIF 9.
- **Efecto en el producto.** Si la tasa de Normal sube de 1 % a 2,9 %, una tarjeta nueva nace con más gasto. Entra directo al precio y al corte (tema 12.15).
- **Cobranza temprana.** El día 8 es una frontera contable. Mira cuántos clientes pagan entre el 6 y el 8 y qué cuesta empujarlos.
- **Prepararse para modelos internos.** Si el proyecto se aprueba como está, lo que se pida se va a parecer a lo que ya sabes validar: PD, LGD, exposición, escenarios y monitoreo.

## Errores comunes

1. **Quedarse con la categoría propia** y olvidar el alineamiento.
2. **Clasificar por crédito** y no por deudor.
3. **Llamar reprogramado a un refinanciado** para que no baje de categoría.
4. **Comparar totales** sin separar Pérdida, que tapa todo lo demás.
5. **Explicar la diferencia con la NIIF 9 como un error.** Son dos medidas distintas; el trabajo es descomponer la diferencia.
6. **Usar las tasas de un proyecto como si fueran ley.**

## Práctica guiada

Calcula la provisión de tu cartera simulada con las dos tablas y explica dónde sube más.

1. Corre el código. Baja a la mitad la entrada a mora. ¿Qué parte de la provisión cambia y cuál no?
2. Agrega el alineamiento a la cartera: 3 % de los clientes al día contigo está en Pérdida en otra entidad con más de 20 %. ¿Cuánto sube la provisión con cada tabla?
3. Cambia la mezcla: 60 % tarjetas y 40 % empresas grandes. ¿Desde qué proporción el proyecto sale neutro?
4. Escribe la conciliación entre tabla y pérdida esperada en cuatro líneas: por Normal, por CPP, por Deficiente y Dudoso, y por Pérdida.
5. Busca si el proyecto ya se aprobó, actualiza las tasas y anota la fecha de tu fuente.

Quedó bien si alguien de contabilidad puede seguir tu conciliación sin preguntarte.

## Preguntas de entrevista técnica

**1. Un cliente te paga puntual y su provisión subió. ¿Por qué?** Alineamiento: otra entidad con 20 % o más de su deuda lo tiene en una categoría mucho peor. También podría ser un refinanciado en observación o un cambio de tipo de crédito.

**2. ¿En qué se diferencian la provisión de la SBS y la pérdida esperada?** La primera aplica una tabla por categoría, igual para todos. La segunda estima PD, LGD y exposición propias, con escenarios y etapas. Se concilian por categoría.

**3. ¿Refinanciado o reprogramado?** Importa el motivo. Si el cambio se hizo porque no podía pagar, es refinanciado. Reviso el atraso previo, el ingreso y si hubo cambio de cuota.

**4. Si la norma permite modelos internos, ¿conviene pedirlos?** Compararía la provisión con la tabla y con el modelo, en un año bueno y en uno malo, y sumaría el costo de datos, validación y gobierno. Una provisión menor no es el único criterio.

## Dónde profundizar en tu cuaderno

- Los libros de tu cuaderno 10 tratan procesos estocásticos, según sus títulos, y no la norma local.
- Tus temas 10.9 (pérdida esperada), 6.10 (definición de default) y 12.14 (cobranza) completan este.
- Conviene agregar el reglamento vigente de clasificación y provisiones de la SBS, el proyecto en consulta y el Reglamento de Gestión de Riesgo de Crédito.

## Comprueba que lo entendiste

1. Un cliente de consumo tiene 20 días de atraso contigo y 130 días en una caja que concentra 35 % de su deuda. ¿Qué categoría le toca con las reglas del ejemplo?
2. ¿Cuánto sube la provisión de una tarjeta de S/ 4 000 al pasar de 30 a 31 días con cada tabla?
3. Un banco dice que su pérdida esperada es menor que la provisión regulatoria, «así que estamos bien». ¿Qué le preguntarías?
