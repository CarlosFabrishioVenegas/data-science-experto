# Modelos lineales generalizados

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Un modelo lineal generalizado conserva la suma de efectos de la regresión, pero cambia dos piezas: qué tipo de azar tiene la respuesta y en qué escala se suman los efectos. Con eso sirve para probabilidades, conteos y montos.

## Intuición

La regresión lineal supone que la respuesta puede ser cualquier número y que el error es parejo. Eso no describe una parada de molino (0, 1, 2, …), un crédito (cae o no cae) ni un monto de pérdida (positivo y con cola larga).

La solución no es inventar un modelo para cada caso. Es usar el mismo armazón con otro traje. La suma b₀ + b₁x₁ + … se mantiene, pero ya no predice la respuesta directamente: predice su transformación. Para conteos, el logaritmo: así la media nunca es negativa. Para probabilidades, el logit: así queda entre 0 y 1.

El precio es la lectura. En la escala del logaritmo, un efecto ya no suma paradas: las multiplica. «El forro gastado agrega 3 paradas» pasa a ser «el forro gastado multiplica las paradas por 2,5».

## Definición formal

Tres piezas:

1. **Componente aleatorio:** y sigue una distribución de la familia exponencial con media μ y varianza φ·V(μ).
2. **Predictor lineal:** η = β₀ + β₁x₁ + … + βₖxₖ.
3. **Función de enlace:** g(μ) = η.

| Respuesta | Familia | V(μ) | Enlace usual | e^β se lee como |
|---|---|---|---|---|
| continua simétrica | normal | 1 | identidad | (β suma) |
| sí o no | Bernoulli | μ(1 − μ) | logit | razón de odds |
| conteo | Poisson | μ | log | razón de tasas |
| conteo disperso | binomial negativa | μ + αμ² | log | razón de tasas |
| monto positivo | gamma | μ² | log | razón de medias |
| monto con ceros | Tweedie | μ^p, 1 < p < 2 | log | razón de medias |

**Offset:** si el conteo se observó durante una exposición E, se modela la tasa: ln(μ) = ln(E) + η. El coeficiente de ln(E) queda fijo en 1.

**Devianza:** 2·(log-verosimilitud del modelo perfecto − la del modelo). Hace el papel de la suma de cuadrados.

## Desarrollo paso a paso

**Paso 1. La verosimilitud.** Para Poisson, ln L = Σ [yᵢ ln μᵢ − μᵢ − ln yᵢ!], con ln μᵢ = xᵢᵀβ.

**Paso 2. El gradiente.** Como ∂μᵢ/∂β = μᵢxᵢ:

∇ = Σ (yᵢ − μᵢ) xᵢ = Xᵀ(y − μ)

La misma forma sale con la logística y con la normal: residuo por variable. Ocurre siempre que se usa el enlace canónico.

**Paso 3. Resolver.** No hay fórmula cerrada. Se repite una regresión ponderada (IRLS):

- respuesta de trabajo: zᵢ = ηᵢ + (yᵢ − μᵢ)/(dμ/dη)ᵢ
- pesos: wᵢ = (dμ/dη)ᵢ² / V(μᵢ)
- actualización: β = (XᵀWX)⁻¹ XᵀWz

Converge en pocas vueltas. En el ejemplo de 8 datos del código, la pendiente pasa de 0,476 a 0,583 y llega a 0,594.

**Paso 4. Inferir.** Var(β) ≈ φ(XᵀWX)⁻¹. Se comparan modelos anidados con la diferencia de devianzas, que sigue una χ² con tantos grados de libertad como parámetros de diferencia.

**Paso 5. Revisar la dispersión.** En Poisson la varianza debe igualar a la media. Se estima φ = χ² de Pearson / (n − p). Si es cercano a 1, bien. Si es 3, los errores estándar están subestimados cerca de √3 = 1,7 veces.

**Paso 6. Corregir.** Cuasi-Poisson escala los errores por √φ. La binomial negativa agrega un parámetro α que modela el exceso. Si sobran ceros por otra razón (equipos apagados), usa un modelo con exceso de ceros.

## Ejemplo resuelto con números

**Conteo con exposición, a mano.** El molino A tuvo 12 paradas en 600 horas y el B 9 en 300.

- Por conteo, A parece peor. Por tasa: A = 2,0 y B = 3,0 por cada 100 horas.
- Con log y offset: ln(12) = ln(6) + b₀ → b₀ = ln 2 = 0,693. ln(9) = ln(3) + b₀ + b₁ → b₁ = ln(3/2) = 0,405.
- e^0,405 = 1,5: B para 50 % más por hora de operación.

**Con 300 molinos-mes simulados** y el desgaste del forro (0 nuevo, 1 gastado):

|  | Coeficiente del desgaste | Error estándar | AIC |
|---|---|---|---|
| Poisson | 0,938 | 0,103 | 1 658 |
| Binomial negativa | 0,922 | 0,176 | 1 434 |

1. La dispersión de Poisson es 2,97. Su error estándar es demasiado optimista: 0,103 contra 0,176.
2. Los coeficientes casi no cambian. Lo que cambia es la confianza.
3. Pasar de forro nuevo a gastado multiplica las paradas por e^0,922 = 2,5.
4. Ceros observados: 14,3 %. Poisson esperaba 4,5 %. Es otra señal de que no describe los datos.

## En Python

```python
import numpy as np
import statsmodels.api as sm

rng = np.random.default_rng(5)
n = 300                                                   # molino-mes
horas = rng.uniform(300, 720, n)                          # exposición
desgaste = rng.uniform(0, 1, n)
mu = horas / 100 * np.exp(-0.9 + 1.1 * desgaste)
paradas = rng.negative_binomial(2, 2 / (2 + mu))          # más dispersas que una Poisson
X = sm.add_constant(desgaste)
off = np.log(horas / 100)

po = sm.GLM(paradas, X, family=sm.families.Poisson(), offset=off).fit()
print(f"Poisson: b {po.params.round(3)}, EE {po.bse.round(3)}, "
      f"dispersión {po.pearson_chi2 / po.df_resid:.2f}")
nb = sm.NegativeBinomial(paradas, X, offset=off).fit(disp=0)
print(f"Binomial negativa: b {nb.params[:2].round(3)}, EE {nb.bse[:2].round(3)}, alfa {nb.params[2]:.2f}")
print(f"AIC: Poisson {po.aic:.0f}, binomial negativa {nb.aic:.0f}")
print(f"efecto de pasar de forro nuevo a gastado: x{np.exp(nb.params[1]):.2f}")
print(f"ceros: observados {np.mean(paradas == 0):.3f}, Poisson {np.exp(-po.mu).mean():.3f}")

# IRLS a mano para una logística: mínimos cuadrados ponderados repetidos
x = np.column_stack([np.ones(8), [1, 2, 3, 4, 5, 6, 7, 8]]); y = np.array([0, 0, 1, 0, 1, 0, 1, 1.])
b = np.zeros(2)
for k in range(7):
    eta = x @ b; p = 1 / (1 + np.exp(-eta)); w = p * (1 - p)
    z = eta + (y - p) / w                                 # respuesta de trabajo
    b = np.linalg.solve(x.T @ (w[:, None] * x), x.T @ (w * z))
    if k in (0, 1, 6): print(f"iteración {k + 1}: {b.round(4)}")
print("statsmodels  :", sm.GLM(y, x, family=sm.families.Binomial()).fit().params.round(4))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La media está bien descrita.** Grafica residuos contra cada variable. Una curva pide una transformación o un spline.
- **La varianza sigue la forma supuesta.** Compara varianza y media por grupos: si crece como el cuadrado, usa gamma o binomial negativa.
- **Observaciones independientes.** Meses del mismo molino se parecen. Usa errores por grupo, GEE o un modelo mixto.
- **Separación en la logística.** Si una variable separa perfecto, el coeficiente crece sin límite. Regulariza o usa Firth.
- **Exposición correcta.** Si la planta estuvo parada medio mes, las horas del calendario no son la exposición.
- **Extrapolar en escala log.** Un pequeño aumento de x se vuelve exponencial. Vigila las predicciones en los extremos.

## Comparación con alternativas

| Opción | Frente a un GLM |
|---|---|
| Regresión lineal sobre log(y) | no admite ceros y predice la mediana, no la media |
| Regresión lineal directa | predice negativos y supone varianza constante |
| GAM | mismo marco con efectos suaves |
| Boosting con pérdida Poisson o gamma | más flexible, menos legible, sin inferencia |
| Modelo mixto generalizado | agrega efectos por grupo |

## En minería y cemento

- **Paradas, fallas, incidentes:** Poisson o binomial negativa con horas de operación como offset.
- **Duración de cada parada:** gamma con enlace log.
- **Costo mensual de mantenimiento** con meses en cero: Tweedie, o dos modelos, uno para si hubo costo y otro para cuánto.
- **Seguridad.** Comparar accidentes entre turnos sin horas-hombre señala al turno más grande, no al más riesgoso.

## En banca

- **PD:** logística. **Severidad:** gamma o fraccional. **Número de eventos operacionales:** Poisson o binomial negativa.
- **Tasas por segmento.** Un GLM de Poisson con el número de créditos como offset da tasas de default con intervalos y razones entre segmentos.
- **Enlace alternativo.** Probit y logit dan casi lo mismo en el centro. El log-log complementario sirve para riesgos por periodo en tiempo discreto.
- **Validación.** Pide la prueba de dispersión, el sustento de la familia, los residuos por segmento y la comparación con un modelo más simple.

## Errores comunes

1. **Ignorar la exposición y comparar conteos de periodos distintos.**
2. **Usar Poisson sin mirar la dispersión.** Casi todos los conteos reales tienen más varianza que media.
3. **Leer β como un cambio en unidades de y.** En escala log es un factor.
4. **Tomar log(y + 1) y aplicar regresión lineal.** El 1 es arbitrario y cambia el resultado.
5. **Comparar devianzas de familias distintas.** Usa AIC o validación.
6. **Elegir la familia por la forma del histograma de y.** Lo que importa es la distribución de y dado x.

## Práctica guiada

Modela las paradas de un molino con exposición en horas y compara Poisson con binomial negativa.

1. Usa la simulación del código y agrega dureza del mineral y turno.
2. Ajusta Poisson sin offset y con offset. ¿Qué coeficiente cambia de lectura?
3. Calcula la dispersión y decide.
4. Grafica observado contra predicho por decil de predicción.
5. Escribe el efecto del forro con su intervalo y la decisión que apoya (a qué nivel de desgaste conviene cambiarlo).

Quedó bien si el intervalo de la binomial negativa contiene el 1,1 con que se simuló y si tu frase final no usa la palabra «coeficiente».

## Preguntas de entrevista técnica

**1. ¿Qué es la función de enlace?** La transformación de la media en la que los efectos se suman. Mantiene la predicción dentro del rango posible.

**2. ¿Qué diferencia hay entre transformar y y usar enlace log?** Transformar modela la media del logaritmo. El enlace modela el logaritmo de la media, que es la que suele interesar y no necesita corrección.

**3. Tu Poisson tiene dispersión 4. ¿Qué haces?** Reviso variables omitidas, valores extremos y agrupación. Si persiste, binomial negativa o cuasi-Poisson. Las conclusiones con errores de Poisson no valen.

**4. ¿Por qué la logística tiene el mismo gradiente que la lineal?** Porque ambas usan su enlace canónico: la derivada de la verosimilitud se simplifica a Xᵀ(y − μ).

## Dónde profundizar en tu cuaderno

- *184 - Ecological Models and Data in R (2007) - Ben Bolker*: por su título, para modelos con respuestas que no son normales.
- *37 - Theory of Statistics (1995) - Mark J. Schervish*: por su título, para la familia exponencial.
- En tu cuaderno 07 tienes *11 - Generalized Additive Models - Simon Wood (2017)*, que extiende este marco.

## Comprueba que lo entendiste

1. Elige familia y enlace para: número de reclamos por agencia, monto de pérdida por fraude y proporción de línea usada. Justifica.
2. Deduce el gradiente de la verosimilitud de Poisson con enlace log.
3. Un turno tuvo 8 incidentes con 20 000 horas-hombre y otro 5 con 9 000. Calcula la razón de tasas y di qué falta para concluir.
