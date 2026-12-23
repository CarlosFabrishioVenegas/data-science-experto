# Estimador de Kaplan-Meier: supervivencia con datos censurados

> **Nota de fuentes:** no hay informe de NotebookLM para este tema. Todo el contenido de esta lección es aporte propio del tutor. Los números del ejemplo son ilustrativos y están construidos para el cálculo; no provienen de datos reales.

## La idea en una frase

Kaplan-Meier estima la probabilidad de que un evento (falla, default, baja) **todavía no haya ocurrido** después de un tiempo t. Usa toda la información disponible, incluidas las observaciones que salieron del estudio antes de que viéramos el evento (las censuradas).

## Intuición

Piensa en 10 molinos de bolas a los que les instalas forros nuevos el mismo día. Quieres saber cuánto duran. Al cerrar el estudio:

- Algunos forros ya fallaron y conoces su duración exacta.
- A otros los cambiaste preventivamente en una parada programada.
- Otros siguen funcionando.

De esos dos últimos grupos solo sabes que duraron **al menos** hasta cierto momento. Eso es la **censura por la derecha**.

Hay dos atajos tentadores y los dos están mal:

- **Descartar los censurados.** Sesga la duración hacia abajo, porque eliminas justamente los forros que aguantaron.
- **Tratarlos como fallas.** También subestima la duración.

Kaplan-Meier resuelve el problema así. En cada momento en que ocurre una falla, se pregunta: *de los que seguían en observación justo antes, ¿qué fracción sobrevivió?* Luego multiplica esas fracciones. Un censurado aporta información mientras está en observación y después simplemente deja de contar en el denominador.

En banca la analogía es directa. Tienes una cohorte de créditos desembolsados en el mismo mes. Algunos caen en default, otros siguen al día cuando cierras la ventana de observación. Estos últimos son censurados.

## Definición formal

Sea T ≥ 0 el tiempo hasta el evento. La **función de supervivencia** es:

S(t) = P(T > t)

Observamos n unidades. Cada unidad i aporta un par (tᵢ, δᵢ):

- tᵢ es el tiempo observado.
- δᵢ = 1 si ocurrió el evento y δᵢ = 0 si fue censurada.

Sean t₍₁₎ < t₍₂₎ < … < t₍ₖ₎ los tiempos **distintos** en que ocurrió al menos un evento. Para cada t₍ⱼ₎ definimos:

- dⱼ = número de eventos en t₍ⱼ₎.
- nⱼ = número en riesgo justo antes de t₍ⱼ₎, es decir, unidades con tᵢ ≥ t₍ⱼ₎.

El estimador de Kaplan-Meier (1958) es:

Ŝ(t) = ∏_{j : t₍ⱼ₎ ≤ t} (1 − dⱼ / nⱼ)

Es una función escalonada. Vale 1 al inicio y solo baja en los tiempos de evento.

**Supuesto clave: censura no informativa.** Que una unidad sea censurada no debe estar relacionado con su riesgo de sufrir el evento.

## Desarrollo paso a paso

**Paso 1. Descomponer la supervivencia en condicionales.** Por la regla de la cadena de probabilidades, para tiempos ordenados t₍₁₎ < … < t₍ⱼ₎:

S(t₍ⱼ₎) = P(T > t₍₁₎) · P(T > t₍₂₎ | T > t₍₁₎) · … · P(T > t₍ⱼ₎ | T > t₍ⱼ₋₁₎)

Entre dos tiempos de evento consecutivos no ocurre ningún evento observado. Por eso la supervivencia estimada no cambia en esos intervalos.

**Paso 2. Estimar cada condicional.** Definimos el riesgo discreto en t₍ⱼ₎:

hⱼ = P(T = t₍ⱼ₎ | T ≥ t₍ⱼ₎)

Entonces P(sobrevivir t₍ⱼ₎ | llegar a t₍ⱼ₎) = 1 − hⱼ.

**Paso 3. Máxima verosimilitud.** En t₍ⱼ₎ hay nⱼ unidades en riesgo y dⱼ eventos. Bajo censura no informativa, la verosimilitud no paramétrica es:

L(h₁,…,hₖ) = ∏ⱼ hⱼ^{dⱼ} · (1 − hⱼ)^{nⱼ − dⱼ}

Esta verosimilitud se separa por j. Derivando el logaritmo e igualando a cero:

dⱼ / hⱼ − (nⱼ − dⱼ) / (1 − hⱼ) = 0  ⇒  ĥⱼ = dⱼ / nⱼ

Por invarianza del estimador de máxima verosimilitud:

Ŝ(t) = ∏ (1 − ĥⱼ)

**Paso 4. Dónde entra la censura.** Una unidad censurada en c cuenta en todos los nⱼ con t₍ⱼ₎ ≤ c y desaparece después. Nunca suma a ningún dⱼ.

Si un evento y una censura ocurren en el mismo instante, la convención es asumir que **la censura ocurre después del evento**. Así, el censurado sigue contando en nⱼ.

**Paso 5. Incertidumbre (fórmula de Greenwood).**

Var(Ŝ(t)) ≈ Ŝ(t)² · Σ_{t₍ⱼ₎ ≤ t} dⱼ / (nⱼ (nⱼ − dⱼ))

El intervalo ingenuo es Ŝ(t) ± 1,96 · EE. Cerca de 0 o de 1 conviene usar la transformación log(−log Ŝ(t)) para que el intervalo no se salga de [0, 1].

**Paso 6. Mediana de supervivencia.** Es el menor t tal que Ŝ(t) ≤ 0,5.

## Ejemplo resuelto con números

Tenemos 10 unidades con tiempos en meses. El signo "+" indica censura.

3, 5, 5+, 7, 8, 8, 10+, 12, 12+, 15

| t₍ⱼ₎ | nⱼ | dⱼ | 1 − dⱼ/nⱼ | Ŝ(t) |
|---|---|---|---|---|
| 3 | 10 | 1 | 9/10 | 0,9000 |
| 5 | 9 | 1 | 8/9 | 0,8000 |
| 7 | 7 | 1 | 6/7 | 0,6857 |
| 8 | 6 | 2 | 4/6 | 0,4571 |
| 12 | 3 | 1 | 2/3 | 0,3048 |
| 15 | 1 | 1 | 0 | 0 |

Cómo se mueven los números en riesgo:

- **En t = 5:** el censurado 5+ sigue en riesgo (n = 9). Después sale, por eso en t = 7 quedan 7.
- **En t = 10:** el censurado 10+ no genera escalón, pero reduce el grupo en riesgo de 4 a 3.

**Mediana.** Ŝ baja de 0,6857 a 0,4571 en t = 8. Por lo tanto, la mediana es 8 meses.

**Greenwood en t = 8:**

Σ = 1/(10·9) + 1/(9·8) + 1/(7·6) + 2/(6·4)
  = 0,01111 + 0,01389 + 0,02381 + 0,08333
  = 0,13214

Var ≈ 0,4571² · 0,13214 ≈ 0,02761  ⇒  EE ≈ 0,166

Con solo 10 unidades, la incertidumbre es grande. El intervalo ingenuo va aproximadamente de 0,13 a 0,78.

## En Python

```python
import numpy as np
import pandas as pd

# Tiempos observados y evento (1 = falla/default, 0 = censurado)
t = np.array([3, 5, 5, 7, 8, 8, 10, 12, 12, 15])
e = np.array([1, 1, 0, 1, 1, 1, 0, 1, 0, 1])

S, suma_gw, filas = 1.0, 0.0, []
for tj in np.unique(t[e == 1]):            # solo tiempos con eventos
    n = np.sum(t >= tj)                    # en riesgo (censurados en tj incluidos)
    d = np.sum((t == tj) & (e == 1))       # eventos en tj
    S *= 1 - d / n                         # producto de Kaplan-Meier
    if n > d:
        suma_gw += d / (n * (n - d))       # término de Greenwood
        ee = S * np.sqrt(suma_gw)
    else:
        ee = np.nan                        # Greenwood no definido si S cae a 0
    filas.append((tj, n, d, round(S, 4), round(ee, 4)))

tabla = pd.DataFrame(filas, columns=["t", "n_riesgo", "eventos", "S_hat", "EE"])
print(tabla)
print("Mediana:", tabla.loc[tabla.S_hat <= 0.5, "t"].min())

# En producción conviene usar una librería:
# from lifelines import KaplanMeierFitter
# KaplanMeierFitter().fit(t, e).plot_survival_function()
```

### Segunda parte: comparar cosechas y tratar bien el prepago

La prueba **log-rank** responde si varias curvas son iguales. En cada mes compara los defaults observados de cada grupo con los que le tocarían si todos tuvieran el mismo riesgo. A mano, un mes: hay 20 créditos en riesgo, 12 de la cosecha A y 8 de la B, y ocurren 2 defaults. A la A le tocarían 2 × 12/20 = 1,2. Se suman observados y esperados de todos los meses y se mide la distancia.

La **media restringida** es el área bajo la curva hasta un horizonte: meses promedio sin default dentro de esa ventana. Sirve cuando la mediana no se alcanza, que en créditos es lo normal.

```python
import numpy as np
from scipy.stats import chi2
rng = np.random.default_rng(39)

def cosecha(n, mora, prepago, meses=24):
    """Meses observados y desenlace de cada crédito: 0 vigente al cierre, 1 default, 2 prepago."""
    m = np.arange(1, meses + 1); h = mora*np.minimum(m, 9)/9*np.exp(-np.maximum(m - 9, 0)/10)
    t, e, vivo = np.full(n, meses), np.zeros(n, int), np.ones(n, bool)
    for k in range(meses):                       # la mora sube hasta el mes 9 y luego cede
        u = rng.random(n); d = vivo & (u < h[k]); p = vivo & ~d & (u < h[k] + prepago)
        t[d | p] = m[k]; e[d], e[p] = 1, 2; vivo &= ~(d | p)
    return t, e
def curvas(t, e, mes):
    """1 − Kaplan-Meier, con el prepago como censura, e incidencia acumulada, con el prepago como competidor."""
    S = libre = 1.; inc = 0.
    for k in range(1, mes + 1):
        n, d, p = np.sum(t >= k), np.sum((t == k) & (e == 1)), np.sum((t == k) & (e == 2))
        inc += libre*d/n; S *= 1 - d/n; libre *= 1 - (d + p)/n
    return 1 - S, inc
def logrank(datos):
    """Compara los defaults observados con los esperados si todas las curvas fueran iguales."""
    G = len(datos); O, E, V = np.zeros(G), np.zeros(G), np.zeros((G, G))
    for k in range(1, 25):
        n = np.array([np.sum(t >= k) for t, _ in datos])
        d = np.array([np.sum((t == k) & (e == 1)) for t, e in datos])
        N, D, w = n.sum(), d.sum(), n/n.sum(); O += d; E += D*w
        V += D*(N - D)/(N - 1)*(np.diag(w) - np.outer(w, w))
    z = (O - E)[:-1]; x = z @ np.linalg.solve(V[:-1, :-1], z); return O, E, x, chi2.sf(x, G - 1)

C = {"enero": cosecha(1500, .010, .010), "mayo": cosecha(1500, .014, .010),
     "setiembre": cosecha(1500, .010, .040)}     # setiembre tiene la mora de enero y mucho más prepago
for q, (t, e) in C.items():
    km, inc = curvas(t, e, 24)
    print(f"{q:10s} en riesgo al mes 12: {np.sum(t >= 12)}, al 24: {np.sum(t >= 24)}",
          f"· default a 24 meses: 1 − KM {km:.1%}, incidencia {inc:.1%}")
O, E, x, p = logrank(list(C.values()))
print("log-rank de las tres: observados", O.astype(int), "esperados", E.round(1), f"χ² = {x:.1f}, p = {p:.3f}")
O, E, x, p = logrank([C["enero"], C["setiembre"]]); print(f"enero contra setiembre: χ² = {x:.1f}, p = {p:.2f}")
t, e = C["enero"]; S = np.cumprod([1 - np.sum((t == k) & (e == 1))/np.sum(t >= k) for k in range(1, 25)])
print(f"media restringida a 24 meses, cosecha de enero: {1 + S[:-1].sum():.1f} meses sin default")
```

Resultado de tres cosechas de 1 500 créditos, seguidas 24 meses:

| Cosecha | En riesgo al mes 12 | Al mes 24 | 1 − Kaplan-Meier | Incidencia acumulada |
|---|---|---|---|---|
| Enero | 1 222 | 1 014 | 13,3 % | 11,7 % |
| Mayo | 1 223 | 1 015 | 15,5 % | 14,0 % |
| Setiembre, con mucho prepago | 920 | 560 | **11,1 %** | **7,8 %** |

- **El prepago como censura infla la mora.** En setiembre, Kaplan-Meier dice 11,1 % y de cada 100 créditos solo cayeron 7,8. La diferencia crece con el prepago.
- **¿Cuál usar?** La incidencia acumulada, para provisionar y contar pérdidas: es lo que ocurrió. Kaplan-Meier, para comparar el riesgo de fondo como si nadie prepagara.
- **Log-rank de las tres:** χ² = 8,7, p = 0,013. No son iguales; mayo tiene más defaults que los esperados (210 contra 181).
- **Enero contra setiembre:** p = 0,18. El riesgo mensual es el mismo; lo distinto es el prepago. Un informe que compare 11,7 % con 7,8 % concluiría, mal, que setiembre se originó mejor.

## Supuestos, casos límite y cómo diagnosticarlos

- **Censura no informativa.** Compara, con datos de origen, a los censurados con los que siguen. Si los que salen tenían peor puntaje, la curva miente.
- **Curvas que se cruzan.** El log-rank suma diferencias y las que cambian de signo se anulan. Mira el gráfico antes de la prueba.
- **Pocos en riesgo al final.** Corta el gráfico donde queden menos de unas 30 unidades y dilo.
- **Meses con muchos empates.** En datos mensuales los hay siempre. La convención de contar la censura después del evento importa más que en datos diarios.
- **Unidades repetidas.** Un cliente con tres créditos no son tres casos independientes: agrupa al calcular la varianza.
- **Fecha de inicio.** Desde el desembolso, no desde que entró a tu base.

## Comparación con alternativas

| Método | Responde | Límite |
|---|---|---|
| Tasa simple a 12 meses | cuántos cayeron en un plazo fijo | descarta cosechas jóvenes |
| **Kaplan-Meier** | curva completa con censura | un solo tipo de salida |
| Incidencia acumulada | defaults con prepago o castigo en juego | no compara riesgo de fondo |
| Log-rank | ¿son iguales las curvas? | no dice cuánto difieren |
| Cox (tema 3.10) | efecto de cada variable | supone razón de riesgos constante |
| Weibull | extrapolar más allá de lo visto | exige una forma |

## En minería y cemento

- **Componentes críticos.** Sirve para estimar la vida de forros de molino, chancadoras, fajas transportadoras, neumáticos de camiones de acarreo y campañas de refractario en el horno. La censura aparece cuando:
  - el componente se cambia preventivamente en una parada programada,
  - el equipo se reasigna, o
  - el periodo de análisis termina.
- **Mantenimiento.** La curva Ŝ(t) responde preguntas como: "¿qué probabilidad hay de que este forro llegue a la próxima parada sin fallar?". Eso sirve para planificar repuestos y paradas. Comparar curvas entre proveedores o mezclas de materia prima (con prueba log-rank) apoya la compra con evidencia.
- **Riesgo de censura informativa.** Si mantenimiento cambia preventivamente los componentes que "se ven mal", estás censurando justo a los de mayor riesgo y la curva sale optimista. Documenta el motivo de cada retiro.
- **Antes de un modelo paramétrico.** Kaplan-Meier es el paso exploratorio antes de ajustar un Weibull, que es lo habitual en confiabilidad. Si la curva de Kaplan-Meier y la Weibull ajustada no se parecen, el modelo paramétrico está mal especificado.

## En banca

- **Tiempo a default por cohorte.** Desembolsos de un mismo mes o año. Los créditos vigentes al cierre de la ventana son censurados. La curva 1 − Ŝ(t) da una PD acumulada empírica por plazo. Esto es útil como insumo exploratorio para curvas de PD de vida completa en provisiones bajo IFRS 9 [verificar práctica y requisitos regulatorios aplicables en tu entidad].
- **Otros usos:**
  - tiempo hasta la baja de clientes (churn),
  - tiempo hasta la cura en cobranzas,
  - tiempo hasta la cancelación de tarjetas.
- **La trampa bancaria clásica: el prepago.** Un crédito prepagado ya no puede caer en default. No es una censura no informativa, es un **riesgo competitivo**. Si lo tratas como censura, 1 − Ŝ(t) sobrestima la probabilidad acumulada de default. La alternativa es la función de incidencia acumulada (estimador de Aalen-Johansen).
- **Truncamiento por la izquierda.** Pasa cuando analizas una cartera que ya tenía antigüedad al empezar la observación, por ejemplo una cartera comprada o datos desde cierta fecha. Cada crédito debe entrar al conjunto en riesgo recién desde su antigüedad de ingreso.

## Errores comunes

1. **Eliminar los censurados o contarlos como eventos.** Ambas cosas sesgan la curva.
2. **Asumir censura no informativa sin pensarlo.** Los retiros preventivos selectivos y los prepagos lo violan.
3. **Tratar riesgos competitivos como censura.** Así se sobrestima la incidencia del evento de interés.
4. **Sobreinterpretar la cola.** Al final de la curva hay pocos en riesgo. Un solo evento genera un escalón enorme. Reporta siempre la tabla de "número en riesgo" bajo el gráfico.
5. **Calcular la media de supervivencia cuando la última observación está censurada.** La curva no llega a 0 y la media queda indefinida o subestimada. Prefiere la mediana o la media restringida a un horizonte τ.
6. **Comparar curvas "a ojo".** Usa la prueba log-rank. Si necesitas ajustar por covariables, pasa al modelo de Cox.
7. **Ignorar el truncamiento por la izquierda**, como en carteras con antigüedad previa.

## Práctica guiada

Estima la curva de tres cosechas de créditos y compara su mora a 12 meses con el número en riesgo a la vista.

1. Corre las dos partes del código. En la segunda, calcula también las cifras a 12 meses.
2. Dibuja las tres curvas en escalones, con el número en riesgo al mes 0, 6, 12, 18 y 24 debajo.
3. Sube el prepago de setiembre de 4 % a 8 % mensual. ¿Cuánto se separan las dos medidas?
4. Agrega el intervalo de Greenwood a los 12 meses y di qué cosechas se distinguen.
5. Escribe dos líneas para el comité: qué cosecha se originó peor y por qué no se mira solo la tasa simple.

Quedó bien si explicas por qué setiembre tiene menos defaults y no menos riesgo.

## Preguntas de entrevista técnica

**1. ¿Qué es un dato censurado?** Uno del que sabes que el evento no había ocurrido hasta cierto momento, y nada más.

**2. ¿Por qué no basta la tasa de default a 12 meses?** Obliga a esperar 12 meses y a descartar las cosechas jóvenes. Kaplan-Meier usa lo que cada una ya mostró.

**3. ¿Qué haces con el prepago?** Lo trato como riesgo competitivo si quiero contar pérdidas. Como censura solo si me interesa el riesgo de fondo, y lo digo.

**4. ¿Qué prueba el log-rank?** Que las curvas son iguales en todo el periodo. Es más potente cuando la razón de riesgos es constante.

## Dónde profundizar en tu cuaderno

- *37 - Theory of Statistics (1995) - Mark J. Schervish*: por su título, parece pertinente para el marco de verosimilitud e inferencia detrás del estimador.
- *184 - Ecological Models and Data in R (2007) Ben Bolker*: por su título, podría ser útil para la parte aplicada de ajuste de modelos y verosimilitud en R.

No conozco el contenido de ninguna de las dos fuentes. Revisa sus índices para confirmar si tratan supervivencia o censura.

## Comprueba que lo entendiste

1. En el ejemplo, ¿cómo cambiaría Ŝ(8) si la observación 10+ hubiera sido una falla en t = 10? ¿Y si se hubiera eliminado del análisis?
2. En una cartera de créditos hipotecarios con alta tasa de prepago, ¿por qué 1 − Ŝ(t) sobrestimaría la probabilidad acumulada de default? ¿Qué estimarías en su lugar?
3. Un jefe de mantenimiento retira preventivamente las fajas que muestran desgaste visible. ¿Qué supuesto de Kaplan-Meier se viola y en qué dirección se sesgaría la vida útil estimada?
