# Validación de modelos de crédito: Gini, KS, PSI y backtesting

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los umbrales son de uso común, no una norma.

## La idea en una frase

Validar es responder tres preguntas con evidencia independiente: ¿el modelo ordena bien?, ¿sus probabilidades son correctas?, ¿la población sigue siendo la misma? Un modelo puede pasar una y fallar las otras.

## Intuición

Un termómetro de horno puede fallar de tres formas. Puede no distinguir caliente de frío: no ordena. Puede ordenar bien pero marcar siempre 50 grados de más: está mal calibrado. O puede estar perfecto y servir para otro horno: lo están usando con un material distinto.

El Gini detecta lo primero. La prueba de calibración, lo segundo. El PSI, lo tercero. Ninguno reemplaza a los demás, y los tres juntos no reemplazan a la pregunta inicial: ¿para qué decisión se usa este modelo?

El validador no repite el trabajo del desarrollador. Busca dónde se puede romper.

## Definición formal

**Discriminación**

- **KS** = máx |F_malos(s) − F_buenos(s)|: la mayor distancia entre las acumuladas de malos y buenos.
- **AUC** = P(un malo al azar tiene peor puntaje que un bueno al azar). **Gini** = 2 · AUC − 1.

**Calibración**

- **Binomial por grado:** si el grado tiene n clientes y PD p, los defaults deberían seguir una Binomial(n, p).
- **Hosmer-Lemeshow:** Σ (observados − esperados)² / [n·p·(1 − p)] sobre los grupos.
- **Brier:** promedio de (y − p)².

**Estabilidad**

- **PSI** = Σ (aᵢ − eᵢ) · ln(aᵢ/eᵢ), con aᵢ la proporción actual y eᵢ la de desarrollo en el tramo i.

## Desarrollo paso a paso

**Paso 1. Entender el uso.** Qué decide, sobre quién, con qué frecuencia y qué pasa si falla. De ahí salen la severidad de los hallazgos y las pruebas que importan.

**Paso 2. Reproducir.** Con los datos y la documentación, vuelve a obtener los coeficientes y las métricas. Si no se puede, ese es el primer hallazgo.

**Paso 3. Revisar los datos.** Definición de default, exclusiones, ventana, conciliación con la fuente y fuga de información.

**Paso 4. Discriminar.** Calcula Gini y KS en desarrollo, prueba y fuera de tiempo, y por segmento. Siempre con intervalo.

- El error estándar del AUC (Hanley y McNeil) depende sobre todo del número de malos. Con 100 malos, el Gini tiene más o menos 0,1 de margen.
- Una caída de 0,61 a 0,55 puede ser ruido. Mira la tendencia y no un punto.

**Paso 5. Calibrar.** Compara por grado la PD con la tasa observada. La prueba binomial supone defaults independientes. No lo son: comparten la economía. Con una correlación de 0,05 el rango aceptable se ensancha mucho. Reporta las dos versiones y di cuál usas para concluir.

**Paso 6. Estabilidad.** PSI del puntaje y de cada variable. El PSI dice que algo cambió, no si es malo. Después hay que buscar la causa: canal nuevo, campaña, cambio de sistema.

| PSI | Lectura habitual |
|---|---|
| menos de 0,10 | sin cambio relevante |
| 0,10 a 0,25 | revisar |
| más de 0,25 | cambio importante |

**Paso 7. Retar.** Construye un modelo alternativo simple y uno más flexible. Si el simple empata, sobra complejidad. Si el flexible gana mucho, falta información.

**Paso 8. Sensibilidad.** Mueve supuestos: definición 60+, otra ventana, sin la variable principal, escenarios extremos.

**Paso 9. Concluir.** Cada hallazgo lleva evidencia, impacto, severidad, recomendación, responsable y plazo. El dictamen dice si se puede usar, con qué condiciones y hasta cuándo.

## Ejemplo resuelto con números

**Discriminación.** 1 000 clientes en deciles, del peor puntaje al mejor, con 100 malos:

| Decil | Malos | Buenos | % acum. malos | % acum. buenos | Diferencia |
|---|---|---|---|---|---|
| 1 | 36 | 64 | 36 | 7,1 | 28,9 |
| 2 | 23 | 77 | 59 | 15,7 | 43,3 |
| 3 | 14 | 86 | 73 | 25,2 | **47,8** |
| 4 | 9 | 91 | 82 | 35,3 | 46,7 |
| 5 | 7 | 93 | 89 | 45,7 | 43,3 |
| 6 a 10 | 11 | 489 | 100 | 100 | 0 |

- KS = 47,8, en el tercer decil.
- AUC por trapecios = 0,806. Gini = **0,611**, con intervalo de 0,505 a 0,717.

**Calibración.** Un grado con PD de 4 % tiene 500 clientes y 29 defaults. Se esperaban 20.

- Con independencia: P(X ≥ 29) = 3,1 %. Se rechaza al 5 %: la PD parece baja.
- Con correlación de 0,05: P(X ≥ 29) = 18,9 %. No se rechaza: un año algo malo lo explica.

La conclusión honesta: hay indicios de subestimación, no prueba. Se vigila el siguiente año y se mira si otros grados van en la misma dirección.

**Estabilidad.** Desarrollo con 10 % en cada decil. Hoy: 14, 12, 11, 10, 10, 9, 9, 9, 8 y 8 %. PSI = 0,030: sin cambio relevante, aunque la gente se está moviendo hacia los deciles malos. Con 24, 16, 12, 10, 9, 8, 7, 6, 5 y 3 %, PSI = 0,31: cambio importante.

## En Python

```python
import numpy as np
from scipy.stats import binom, norm

# Tabla por deciles, del peor puntaje al mejor (100 clientes por decil)
malos = np.array([36, 23, 14, 9, 7, 4, 3, 2, 1, 1])
buenos = 100 - malos
cm, cb = np.cumsum(malos) / malos.sum(), np.cumsum(buenos) / buenos.sum()
ks = cm - cb
auc = np.sum(np.diff(np.r_[0, cb]) * (np.r_[0, cm[:-1]] + cm) / 2)      # trapecios
print("KS por decil:", (100 * ks).round(1), "| KS:", (100 * ks.max()).round(1))
print(f"AUC {auc:.4f} | Gini {2 * auc - 1:.4f}")

# Error estándar del AUC (Hanley y McNeil) y su intervalo
nm, nb = malos.sum(), buenos.sum()
q1, q2 = auc / (2 - auc), 2 * auc**2 / (1 + auc)
ee = np.sqrt((auc*(1-auc) + (nm-1)*(q1-auc**2) + (nb-1)*(q2-auc**2)) / (nm*nb))
print(f"IC 95% del Gini: ({2*(auc-1.96*ee)-1:.3f}, {2*(auc+1.96*ee)-1:.3f})")

# Calibración de un grado: 500 clientes, PD 4 %, 29 defaults
n, pd, obs = 500, 0.04, 29
print(f"binomial: P(X >= {obs}) = {binom.sf(obs - 1, n, pd):.4f}, límite 95 % = {binom.ppf(0.95, n, pd):.0f}")
rho = 0.05                                             # con correlación entre defaults
rng = np.random.default_rng(2)
z = rng.standard_normal(200_000)
pc = norm.cdf((norm.ppf(pd) - np.sqrt(rho) * z) / np.sqrt(1 - rho))
X = rng.binomial(n, pc)
print(f"con correlación {rho}: P(X >= {obs}) = {(X >= obs).mean():.4f}, "
      f"límite 95 % = {np.quantile(X, .95):.0f}")

# Estabilidad: PSI entre desarrollo y hoy
dev = np.full(10, 0.10)
hoy = np.array([.14, .12, .11, .10, .10, .09, .09, .09, .08, .08])
print("PSI:", round(np.sum((hoy - dev) * np.log(hoy / dev)), 4))
hoy2 = np.array([.24, .16, .12, .10, .09, .08, .07, .06, .05, .03])
print("PSI con un cambio fuerte:", round(np.sum((hoy2 - dev) * np.log(hoy2 / dev)), 4))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Pocos defaults.** Con menos de 30, el Gini casi no informa. Usa métodos para carteras de bajo incumplimiento, agrupa o compara con datos externos.
- **La ventana no terminó.** No puedes medir calibración a 12 meses con 5 meses de datos. Usa indicadores tempranos y dilo.
- **El modelo cambió a la población.** Si rechazas a los de peor puntaje, el Gini entre aprobados baja aunque el modelo sea bueno: ya no hay malos fáciles de separar. Compáralo en la población completa o ajusta por rango.
- **PSI con tramos vacíos.** El logaritmo de cero explota. Une tramos o suma una constante pequeña.
- **Muchas pruebas.** Con 40 pruebas al 5 % esperas dos alarmas falsas.

## Comparación con alternativas

| Pregunta | Medida | Lo que no dice |
|---|---|---|
| ¿Ordena? | Gini, KS | si la PD es correcta |
| ¿Ordena donde se decide? | captura en el peor 10 %, Gini parcial | el resto del rango |
| ¿La PD es correcta? | binomial, Hosmer-Lemeshow, curva de calibración | si ordena |
| ¿Ambas a la vez? | Brier, log-loss | cuál de las dos falla |
| ¿Cambió la gente? | PSI | si cambió el riesgo |
| ¿Cambió la relación? | Gini y calibración en el tiempo | por qué |

## En minería y cemento

Un modelo que predice la resistencia a 28 días se valida con las mismas tres preguntas: si ordena los lotes, si el error medio es cero por tipo de cemento y si la materia prima actual está en el rango con que se entrenó.

## En banca

- **Backtesting de LGD y EAD.** Compara por segmento lo estimado y lo realizado. Para LGD, espera a que los casos cierren o usa curvas parciales.
- **Gobierno.** La validación es independiente del desarrollo. En Perú lo fija el [Reglamento de Gestión de Riesgos de Modelo](https://busquedas.elperuano.pe/dispositivo/NL/2141173-1) (Resolución SBS N.° 00053-2023). Pide validación al inicio y periódica, con análisis de sensibilidad, comparación con un modelo de referencia y backtesting, y réplica completa en las categorías más altas (art. 20). Para riesgo de crédito rige desde el 30 de junio de 2024 en los niveles más altos y desde el 31 de mayo de 2025 en los demás, según la [Resolución N.° 03884-2024](https://intranet2.sbs.gob.pe/dv_int_cn/2452/v1.0/Adjuntos/3884-2024.R.pdf) [verificar el texto vigente].
- **Frecuencia.** Seguimiento trimestral o mensual de PSI y Gini; validación completa anual o según criticidad.
- **El informe.** Una página de dictamen, una de hallazgos y el detalle en anexos. Quien decide lee la primera.

## Errores comunes

1. **Aprobar por buen Gini un modelo mal calibrado.** Ordena bien y provisiona mal.
2. **Reportar un Gini sin intervalo** y celebrar o alarmarse por dos puntos.
3. **Concluir con la prueba binomial** sin mencionar la correlación.
4. **Usar los umbrales de PSI como semáforo automático.** 0,24 y 0,26 son lo mismo.
5. **Validar con los datos que entregó el desarrollador** sin conciliarlos con la fuente.
6. **Escribir hallazgos sin impacto.** «Falta documentación» no dice qué puede salir mal.

## Práctica guiada

Valida un modelo de PD de principio a fin y presenta tres hallazgos priorizados.

1. Toma la scorecard del tema 7.13 o simula una. Pide (o crea) desarrollo, prueba y fuera de tiempo.
2. Reproduce los coeficientes. Anota cualquier diferencia.
3. Calcula Gini, KS con intervalo, calibración por grado con y sin correlación, y PSI por variable.
4. Introduce dos fallas a propósito: una variable con fuga y un segmento mal calibrado. Comprueba que tus pruebas las encuentran.
5. Escribe tres hallazgos con evidencia, impacto en soles, severidad y plan.

Quedó bien si alguien que no leyó los anexos entiende si puede usar el modelo y con qué cuidado.

## Preguntas de entrevista técnica

**1. El Gini bajó de 0,60 a 0,52 en un año. ¿Qué haces?** Pongo intervalos, separo por segmento y por variable, miro PSI y política de aprobación, y decido entre recalibrar, reajustar o rediseñar según la causa.

**2. ¿Se puede tener buen Gini y mala calibración? ¿Y al revés?** Sí a ambas. Multiplicar todas las PD por dos no cambia el orden. Y dar a todos la tasa promedio calibra en el total y no ordena nada.

**3. ¿Por qué importa la correlación en la prueba binomial?** Porque los defaults se agrupan en años malos. Ignorarla rechaza modelos correctos cada vez que la economía empeora.

**4. ¿Cómo validas una cartera con 5 defaults?** Uso cotas superiores de PD, orden según expertos, comparación con carteras similares y mucho análisis de sensibilidad. Y declaro la incertidumbre.

## Dónde profundizar en tu cuaderno

- *159 - Designing Machine Learning Systems (2022) - Chip Huyen* y *282 - Introducing MLOps (2020) - Mark Treveil et al.*: por sus títulos, para monitoreo y gobierno.
- Tus temas 7.9 y 7.10 desarrollan las métricas y la calibración.
- Conviene agregar el Working Paper 14 del Comité de Basilea, *Studies on the Validation of Internal Rating Systems*.

## Comprueba que lo entendiste

1. Calcula KS y Gini con malos de 30, 20, 15, 10, 8, 6, 5, 3, 2 y 1 por decil (100 clientes cada uno).
2. Un grado con 800 clientes y PD de 2 % tuvo 25 defaults. ¿Qué dice la prueba binomial y qué agregarías antes de concluir?
3. El PSI del puntaje es 0,03 y el de una variable es 0,40. ¿Cómo es posible y qué revisas?
