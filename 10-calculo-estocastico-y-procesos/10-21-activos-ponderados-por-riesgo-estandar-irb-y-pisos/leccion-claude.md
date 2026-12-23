# Activos ponderados por riesgo: estándar, IRB y pisos

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los ponderadores son los del acuerdo de Basilea III final (2017); en cada país rige su propia norma [verificar].

## La idea en una frase

El capital no se calcula sobre lo que prestaste, sino sobre lo que prestaste **multiplicado por cuánto riesgo tiene**. Todo se juega en tres números por exposición: cuánto está expuesto, qué lo protege y qué peso le toca.

## Intuición

Una empresa de carga cobra el seguro según lo que llevas. Un camión de cemento y uno de explosivos pesan lo mismo en la balanza y no pagan igual.

El activo ponderado es ese «peso para el seguro». S/ 100 en hipotecas muy buenas pueden pesar 25. S/ 100 en consumo, 75. El banco pone capital sobre ese peso.

Hay dos formas de fijarlo. En la primera, la autoridad entrega una tabla: es simple y pareja. En la segunda, el banco usa sus propios modelos: más fina y con más tentación. Por eso existe un piso: por muy optimista que sea tu modelo, no puedes bajar de 72,5 % de lo que diría la tabla.

## Definición formal

**Activo ponderado por riesgo** = exposición neta × ponderador

**Exposición** = saldo usado + factor de conversión × línea sin usar

**Ratio de capital** = capital / activos ponderados

**Método estándar.** El ponderador sale de una tabla según tipo de deudor, calificación o relación préstamo-garantía (LTV). Algunos valores de Basilea III final [verificar]:

| Exposición | Ponderador |
|---|---|
| Corporativo AAA a AA− | 20 % |
| Corporativo BBB | 75 % |
| Corporativo sin calificación | 100 % |
| Pyme corporativa | 85 % |
| Minorista | 75 % |
| Hipoteca con LTV de 50 a 60 % | 25 % |
| Hipoteca con LTV de 80 a 90 % | 40 % |

**Método IRB** (basado en calificaciones internas). El ponderador sale de la fórmula del tema 10.10 con la PD del banco. En el **básico**, el banco pone la PD y la norma pone LGD y conversión. En el **avanzado**, el banco pone las tres, donde se permite.

**Pisos de entrada:** mínimos para PD, LGD y conversión, por ejemplo PD de 0,05 %.

**Piso de salida:** activos ponderados = máximo entre IRB y 72,5 % × estándar.

## Desarrollo paso a paso

**Paso 1. Clasificar la exposición.** Empresa, pyme, minorista, hipoteca, banco o gobierno. Es la decisión que más cambia el resultado.

**Paso 2. Sumar lo que aún no se usó.** Una línea comprometida convierte 40 %. Una que el banco puede cancelar cuando quiera, 10 % [verificar]. Un aval otorgado convierte 100 %.

**Paso 3. Restar lo que protege.** Tres formas:

1. **Colateral financiero** (efectivo, bonos), con un descuento por si baja su valor. Si está en otra moneda, 8 % adicional [verificar].
2. **Aval de alguien mejor:** la parte avalada toma el ponderador del que avala.
3. **Inmueble:** entra por la vía del LTV, no como resta.

**Paso 4. Aplicar el ponderador** a la exposición neta.

**Paso 5. Repetir con IRB,** si el banco está autorizado.

**Paso 6. Aplicar el piso de salida** al total, no a cada crédito.

**Paso 7. Comparar con el mínimo** y con el objetivo interno (tema 10.22).

## Ejemplo resuelto con números

**Una exposición a mano.** Empresa mediana sin calificación. Usa 25 millones, tiene 15 sin usar y dejó 10 en efectivo en dólares.

1. Exposición: 25 + 40 % · 15 = **31**.
2. Colateral: 10 · (1 − 8 %) = 9,2.
3. Neto: 31 − 9,2 = 21,8.
4. Ponderador 100 %: activo ponderado de **21,8**.

Quien aplica 100 % al saldo de 25 obtiene 25 y se equivoca dos veces: olvida la línea y olvida el colateral.

**IRB para la corporativa BBB.** PD de 0,35 % y LGD de 40 %:

- Correlación: w = 1 − e^(−0,175) = 0,1605. R = 0,12 · 0,1605 + 0,24 · 0,8395 = 0,2207.
- PD en el año extremo: Φ((−2,697 + √0,2207 · 3,090)/√0,7793) = Φ(−1,410) = 7,92 %.
- K = 0,40 · (7,92 % − 0,35 %) = 3,03 %. Con el ajuste por vencimiento de 1,38: 4,18 %.
- Ponderador: 12,5 · 4,18 % = **52 %**, contra 75 % de la tabla.

**Las ocho exposiciones** (millones de soles):

| Exposición | Estándar: expuesto | Peso | Ponderado | IRB: peso | Ponderado |
|---|---|---|---|---|---|
| Corporativa AA | 48,0 | 20 % | 9,6 | 17 % | 8,4 |
| Corporativa BBB | 34,0 | 75 % | 25,5 | 52 % | 17,8 |
| Mediana sin rating | 31,0 | 100 % | 21,8 | 66 % | 20,5 |
| Pyme | 12,0 | 85 % | 10,2 | 90 % | 10,8 |
| Hipoteca, LTV 55 % | 50,0 | 25 % | 12,5 | 16 % | 8,1 |
| Hipoteca, LTV 85 % | 20,0 | 40 % | 8,0 | 40 % | 8,1 |
| Tarjetas | 19,5 | 75 % | 14,6 | 79 % | **24,2** |
| Consumo | 18,0 | 75 % | 13,5 | 81 % | 14,6 |
| **Total** | | | **115,7** | | **112,3** |

- IRB premia a empresas grandes e hipotecas y castiga a tarjetas: la línea sin usar convierte 35 % según la historia del banco y no 10 %.
- El piso es 72,5 % · 115,7 = 83,9. No manda: cuenta IRB, 112,3.
- Con 14 millones de capital, el ratio es 12,1 % con un método y 12,5 % con el otro.

**¿Cuándo manda el piso?** En una cartera de 100 millones en hipotecas excelentes (PD de 0,3 %, LGD de 10 %), la tabla da 25,0 e IRB da 5,4. El piso es 18,1 y es lo que cuenta. El modelo dice que casi no hay riesgo; la norma no se lo cree del todo.

**Palancas.** ¿Qué pasa si se cambia algo?

| Cambio | Estándar | IRB | ¿Baja el riesgo? |
|---|---|---|---|
| Mediana: colateral de 20 en vez de 10 | −9,2 | −8,6 | sí |
| Mediana: cerrar la línea que no usa | −6,0 | −5,6 | sí |
| Mediana: llamarla «cancelable» en el papel | −4,5 | −4,2 | **no** |
| Tarjetas: línea libre de 45 a 20 | −1,9 | −6,9 | sí |

La tercera fila es la que hay que saber detectar. Cambió una palabra del contrato y el cliente usará la línea igual el día que tenga problemas.

## En Python

```python
import numpy as np
from scipy.stats import norm
# ---------- fórmula IRB (Basilea III final, 2017) ----------
def corr(tipo, pd, ventas):
    if tipo in ("hipoteca", "tarjeta"): return {"hipoteca": .15, "tarjeta": .04}[tipo]
    k, lo, hi = (35, .03, .16) if tipo == "consumo" else (50, .12, .24)
    w = (1 - np.exp(-k*pd))/(1 - np.exp(-k)); r = lo*w + hi*(1 - w)
    return r - (.04*(1 - (max(ventas, 5) - 5)/45) if tipo == "empresa" and ventas < 50 else 0)
def peso_irb(tipo, pd, lgd, M=2.5, ventas=99):
    pd = max(pd, .001 if tipo == "tarjeta" else .0005); r = corr(tipo, pd, ventas)    # piso de entrada de PD
    k = lgd*(norm.cdf((norm.ppf(pd) + np.sqrt(r)*norm.ppf(.999))/np.sqrt(1 - r)) - pd)
    if tipo == "empresa": b = (.11852 - .05478*np.log(pd))**2; k *= (1 + (M - 2.5)*b)/(1 - 1.5*b)
    return 12.5*k

# ---------- ocho exposiciones, en millones de soles ----------
C = "nombre tipo usado libre conv_est conv_irb peso pd lgd ventas colateral".split()
X = [("Corporativa AA",      "empresa",  40, 20, .40, .40, .20, .0005, .40, 99, 0),
     ("Corporativa BBB",     "empresa",  30, 10, .40, .40, .75, .0035, .40, 99, 0),
     ("Mediana sin rating",  "empresa",  25, 15, .40, .40, 1.00, .015, .40, 60, 10),
     ("Pyme",                "empresa",  12,  0, .40, .40, .85, .030, .40, 10, 0),
     ("Hipoteca, LTV 55 %",  "hipoteca", 50,  0, 0,   0,   .25, .008, .15, 99, 0),
     ("Hipoteca, LTV 85 %",  "hipoteca", 20,  0, 0,   0,   .40, .018, .22, 99, 0),
     ("Tarjetas",            "tarjeta",  15, 45, .10, .35, .75, .040, .75, 99, 0),
     ("Consumo",             "consumo",  18,  0, 0,   0,   .75, .050, .55, 99, 0)]
def cartera(X, verbo=False):
    A = np.zeros(4)                                       # exposición y activos ponderados con cada método
    for q, tipo, us, li, ce, ci, w, pd, lgd, ven, col in X:
        ee, ei, col = us + ce*li, us + ci*li, col*(1 - .08)                     # colateral en otra moneda: -8 %
        re = max(ee - col, 0)*w; wi = peso_irb(tipo, pd, lgd*max(ei - col, 0)/ei, ventas=ven)
        A += [ee, re, ei, ei*wi]
        if verbo: print(f"{q:20s}{ee:8.1f}{w:7.0%}{re:9.1f}{ei:9.1f}{wi:7.0%}{ei*wi:8.1f}")
    return A
print("                    expos. peso estándar    expos.  peso     IRB"); A = cartera(X, True)
H = cartera([("Hipotecas excelentes", "hipoteca", 100, 0, 0, 0, .25, .003, .10, 99, 0)])
for q, R in [("las ocho", A), ("solo hipotecas excelentes", H)]:
    piso = .725*R[1]; fin = max(R[3], piso)
    print(f"{q}: estándar {R[1]:.1f}, IRB {R[3]:.1f}, piso de salida {piso:.1f} → cuenta {fin:.1f} "
          f"({'IRB' if fin == R[3] else 'piso'})")
print(f"con 14 millones de capital: ratio {14/A[1]:.1%} (estándar), {14/max(A[3], .725*A[1]):.1%} (IRB)")

# ---------- palancas: cambia una exposición y mira cuánto baja cada método ----------
PAL = [("mediana: colateral de 20 en vez de 10", 2, {"colateral": 20}),
       ("mediana: cerrar la línea que no usa", 2, {"libre": 0}),
       ("mediana: llamarla «cancelable» en el papel", 2, {"conv_est": .1, "conv_irb": .1}),
       ("tarjetas: bajar de 45 a 20 la línea libre", 6, {"libre": 20})]
print("\npalanca                                      estándar     IRB")
for q, i, cambio in PAL:
    Y = [list(f) for f in X]
    for c, v in cambio.items(): Y[i][C.index(c)] = v
    B = cartera(Y); print(f"{q:44s}{B[1] - A[1]:+9.1f}{B[3] - A[3]:+8.1f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La tabla es la de Basilea.** La SBS tiene su propio reglamento de requerimiento por riesgo de crédito, con sus ponderadores y factores (Resolución N.° 14354-2009 y modificaciones) [verificar]. Rehaz el código con esa tabla antes de sacar conclusiones sobre un banco peruano.
- **Créditos en default.** Llevan otro tratamiento: ponderador mayor según cuánta provisión tengan.
- **LTV con tasación vieja.** Un inmueble tasado hace seis años puede estar dando un ponderador que ya no le corresponde.
- **Colateral que vence antes que el crédito.** Deja un tramo sin cubrir y hay que ajustarlo.
- **Datos que faltan.** Sin dato de ventas, una pyme pasa a la tabla de empresas sin calificación. Un campo vacío cuesta capital.

## Comparación con alternativas

| | Estándar | IRB básico | IRB avanzado | Capital económico (10.23) |
|---|---|---|---|---|
| ¿Quién pone la PD? | la tabla | el banco | el banco | el banco |
| ¿Y la LGD? | implícita | la norma | el banco | el banco |
| ¿Ve la concentración? | no | no | no | **sí** |
| ¿Necesita autorización? | no | sí | sí | no; es de uso interno |
| Costo | bajo | alto | muy alto | medio |

## En minería y cemento

Un plan de seguridad funciona igual. La norma da distancias mínimas por tipo de explosivo: es la tabla. Un modelo de vibraciones propio puede justificar menos distancia en tu roca: es el método interno. Y la autoridad casi siempre pone un mínimo del que no se baja, por bueno que sea el modelo.

## En banca

- **Precio.** El capital de cada crédito entra en la tasa (tema 12.15). Con 12 % de costo de capital y 10 % de requerimiento, un ponderador de 100 % suma 1,2 puntos; uno de 25 %, solo 0,3.
- **Validación.** Recalcula 50 exposiciones desde los datos de origen. Los errores suelen estar en la clasificación, el factor de conversión y las garantías vencidas, no en la fórmula.
- **Preguntas del comité.** «¿Por qué subieron los activos ponderados?» se responde separando volumen, mezcla, calidad y cambios de datos.

## Errores comunes

1. **Aplicar el ponderador al saldo** y olvidar la línea sin usar.
2. **Restar un inmueble como si fuera efectivo.**
3. **Aplicar el piso de salida crédito por crédito.** Va sobre el total.
4. **Creer que IRB siempre da menos.** En tarjetas y pymes puede dar más.
5. **Celebrar una baja de capital** que solo cambió una etiqueta.
6. **Usar la PD de provisiones** en la fórmula de capital (tema 10.20).

## Práctica guiada

Calcula el capital de ocho exposiciones con los dos métodos, aplica el piso de salida y di cuál decide.

1. Corre el código. Sube la PD de la pyme de 3 % a 6 %. ¿Cuánto cambia cada método?
2. Consigue un aval de un banco AA por 50 % de la mediana. Divide la exposición en dos y recalcula.
3. ¿Con qué proporción de hipotecas excelentes empieza a mandar el piso?
4. Reemplaza los ponderadores por los de la norma de la SBS y anota el artículo de cada uno.
5. Descompón la diferencia entre estándar e IRB en tres partes: conversión, peso y colateral.

Quedó bien si puedes explicar cada millón de diferencia entre los dos totales.

## Preguntas de entrevista técnica

**1. ¿Qué es un activo ponderado por riesgo?** La exposición neta por un factor que refleja su riesgo. Es el denominador del ratio de capital.

**2. ¿Para qué sirve el piso de salida?** Limita cuánto puede ahorrar un banco con sus modelos frente al método estándar. Con 72,5 %, el ahorro máximo es 27,5 %.

**3. ¿Cómo bajarías activos ponderados sin dejar de prestar?** Líneas que nadie usa, garantías mejores y vigentes, corrección de datos y mezcla. Descarto lo que solo cambia la etiqueta.

**4. ¿Por qué las tarjetas pesan más en IRB?** Por la parte sin usar. El banco estima cuánto se usa antes del default y suele ser bastante más que el factor fijo.

## Dónde profundizar en tu cuaderno

- Los libros de tu cuaderno 10 no tratan norma de capital, según sus títulos.
- Tus temas 10.10 (de dónde sale la fórmula), 7.14 (LGD y conversión) y 12.15 (precio) son la base.
- Conviene agregar el documento del Comité de Basilea *Basel III: Finalising post-crisis reforms* y el reglamento de la SBS para riesgo de crédito.

## Comprueba que lo entendiste

1. Una pyme usa 8 millones, tiene 4 sin usar con conversión de 40 % y ponderador de 85 %. ¿Cuál es su activo ponderado?
2. Un banco tiene IRB por 60 y estándar por 90. ¿Qué cuenta?
3. Un cliente ofrece como garantía un terreno. ¿Por qué no lo restas de la exposición como harías con efectivo?
