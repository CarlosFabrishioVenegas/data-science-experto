# Medidas de riesgo: VaR y CVaR

> Nota: no hay material de NotebookLM para este tema. Todo lo que sigue es aporte del tutor. Los datos regulatorios están marcados con [verificar].

## La idea en una frase

El VaR responde "¿qué pérdida se supera solo 1 de cada 100 días?". El CVaR responde "y cuando ese día es peor que eso, ¿cuánto pierdo en promedio?".

## Intuición

Piensa en el horno de clínker de una planta de cemento. Cada mes hay paradas no programadas que cuestan dinero. Si ordenas 100 meses de historia de menor a mayor pérdida:

- El **VaR al 95 %** es la pérdida del mes número 95. Solo 5 meses de cada 100 fueron peores. Es un umbral.
- El **CVaR al 95 %** es el promedio de esos 5 meses peores. Te dice qué tan profundo es el hoyo una vez que caes en él.

En banca la analogía es directa. Una mesa de trading con VaR diario al 99 % de S/ 1 millón espera perder más de ese monto aproximadamente 1 día de cada 100. El VaR no dice nada sobre si ese día malo cuesta S/ 1,1 millones o S/ 20 millones. El CVaR sí lo dice.

Por eso el VaR mira la puerta de la cola de la distribución y el CVaR mira lo que hay dentro de la cola.

## Definición formal

Sea L una variable aleatoria de pérdida (positiva = pérdida) en un horizonte fijo h, con función de distribución F(ℓ) = P(L ≤ ℓ). Sea α ∈ (0, 1) el nivel de confianza, típicamente 0,95, 0,99 o 0,975.

**Value at Risk:**

VaR_α(L) = inf { ℓ ∈ ℝ : F(ℓ) ≥ α }

Es el cuantil α de la pérdida. Si F es continua y estrictamente creciente, VaR_α = F⁻¹(α).

**Conditional Value at Risk** (también llamado Expected Shortfall, ES):

CVaR_α(L) = (1 / (1 − α)) · ∫ₐ¹ VaR_u(L) du

Es el promedio de los VaR en todos los niveles de confianza peores que α. Si F es continua, equivale a:

CVaR_α(L) = E[ L | L ≥ VaR_α(L) ]

Siempre se cumple que CVaR_α ≥ VaR_α.

**Coherencia.** Una medida de riesgo ρ es coherente si cumple cuatro propiedades:

1. Monotonía: si L₁ ≤ L₂, entonces ρ(L₁) ≤ ρ(L₂).
2. Invarianza por traslación: ρ(L + c) = ρ(L) + c.
3. Homogeneidad positiva: ρ(λL) = λ·ρ(L) para λ ≥ 0.
4. Subaditividad: ρ(L₁ + L₂) ≤ ρ(L₁) + ρ(L₂).

El CVaR cumple las cuatro. El VaR **no** cumple la subaditividad en general. Eso significa que el VaR puede castigar la diversificación.

## Desarrollo paso a paso

**Paso 1. Pérdida sobre un horizonte, vista como proceso.** Sea Vₜ el valor de una cartera. La pérdida en [t, t+h] es L = −(V_{t+h} − Vₜ). Si el log-retorno sigue un movimiento browniano con deriva, el retorno en el horizonte h es aproximadamente normal:

R_h ~ N(μh, σ²h)

Por tanto la pérdida es aproximadamente L ≈ −Vₜ·R_h.

**Paso 2. VaR paramétrico normal.** Si L ~ N(m, s²), estandarizamos con Z = (L − m)/s ~ N(0,1):

P(L ≤ ℓ) = α ⇔ Φ((ℓ − m)/s) = α ⇔ ℓ = m + s·Φ⁻¹(α)

Con m = −Vₜμh y s = Vₜσ√h:

VaR_α = Vₜ·(σ√h·z_α − μh), donde z_α = Φ⁻¹(α)

De aquí sale la "regla de la raíz del tiempo": si μ ≈ 0, VaR a h días ≈ √h · VaR a 1 día. Esta regla vale solo si los retornos son independientes, idénticamente distribuidos y normales.

**Paso 3. CVaR paramétrico normal.** Para Z ~ N(0,1), la cola truncada cumple:

E[Z | Z ≥ z_α] = φ(z_α) / (1 − α)

donde φ es la densidad normal estándar. Por linealidad:

CVaR_α = m + s · φ(z_α) / (1 − α)

**Paso 4. La fórmula de Rockafellar–Uryasev.** Este resultado es la clave práctica del CVaR. Define la función:

G(c) = c + (1/(1 − α)) · E[(L − c)⁺], donde (x)⁺ = max(x, 0)

Al derivar respecto de c:

G'(c) = 1 − P(L > c)/(1 − α)

Igualando a cero se obtiene P(L > c) = 1 − α, es decir, c* = VaR_α. Al evaluar G en c* resulta:

CVaR_α = min_c G(c), con argmin en VaR_α

Esto tiene dos consecuencias:

- Con una sola optimización obtienes ambos números: el punto óptimo es el VaR y el valor óptimo es el CVaR.
- Si L depende linealmente de los pesos de una cartera, minimizar el CVaR se convierte en un problema lineal sobre escenarios. Eso es muy útil en optimización.

**Paso 5. Versión empírica.** Con N escenarios de pérdida ordenados de menor a mayor, L₍₁₎ ≤ … ≤ L₍N₎:

- VaR_α ≈ L₍⌈αN⌉₎
- CVaR_α ≈ promedio de las pérdidas iguales o superiores a ese umbral (con ajuste fraccional si αN no es entero)

**Paso 6. Pérdidas por saltos (proceso de Poisson compuesto).** En riesgo operacional o en paradas de planta, la pérdida acumulada en un periodo suele modelarse como:

S = X₁ + X₂ + … + X_N, con N ~ Poisson(λ) y Xᵢ i.i.d. independientes de N

Sus dos primeros momentos son:

- E[S] = λ·E[X]
- Var(S) = λ·E[X²]

Esta distribución no tiene forma cerrada en general. Por eso VaR y CVaR se estiman por simulación de Monte Carlo.

## Ejemplo resuelto con números

Los datos son ilustrativos.

**Datos de partida:**

- Cartera: Vₜ = 10 000 000.
- Retorno diario: μ = 0, σ = 1 %.
- Nivel de confianza: α = 0,99.
- Horizonte: h = 1 día.

**1. Cuantil normal.** z₀,₉₉ = Φ⁻¹(0,99) ≈ 2,3263.

**2. VaR:**

VaR = 10 000 000 · 0,01 · 2,3263 ≈ 232 630

**3. Densidad en el cuantil:**

φ(2,3263) = (1/√(2π)) · e^(−2,3263²/2) ≈ 0,39894 · e^(−2,7059) ≈ 0,39894 · 0,06681 ≈ 0,02665

**4. CVaR:**

CVaR = 10 000 000 · 0,01 · 0,02665 / 0,01 = 100 000 · 2,665 ≈ 266 500

**Lectura.** En el 1 % de días peores pierdes en promedio unos 266 500, alrededor de 15 % más que el VaR. Bajo normalidad la brecha es pequeña. Con colas pesadas, como una t de Student con pocos grados de libertad, la brecha crece mucho. Ese es justamente el riesgo que el VaR no ve.

**5. Horizonte de 10 días** (raíz del tiempo, con supuesto i.i.d.):

VaR₁₀ ≈ 232 630 · √10 ≈ 735 640

**Mini-ejemplo discreto: el VaR no es subaditivo.** Hay dos préstamos independientes. Cada uno pierde 100 con probabilidad 4 % y 0 en otro caso. Tomamos α = 0,95.

- **Cada préstamo por separado:** P(L > 0) = 4 % < 5 %, así que VaR₀,₉₅ = 0 para cada uno. La suma de los VaR individuales es 0.
- **La cartera conjunta:** P(al menos una pérdida) = 1 − 0,96² = 7,84 % > 5 %. Por tanto VaR₀,₉₅(cartera) = 100.

El VaR de la cartera (100) supera la suma de los VaR individuales (0). El VaR "dice" que diversificar empeora el riesgo, lo cual no tiene sentido. El CVaR no tiene este problema.

## En Python

```python
import numpy as np
from scipy.stats import norm

rng = np.random.default_rng(42)
alpha = 0.99

# --- 1) Paramétrico normal ---
V, sigma = 10_000_000, 0.01
z = norm.ppf(alpha)
var_p = V * sigma * z
cvar_p = V * sigma * norm.pdf(z) / (1 - alpha)
print(f"Normal  -> VaR: {var_p:,.0f} | CVaR: {cvar_p:,.0f}")

# --- 2) Empírico sobre escenarios (aquí retornos t-Student, colas pesadas) ---
ret = 0.01 * rng.standard_t(df=3, size=100_000) / np.sqrt(3)  # var ≈ σ²
loss = -V * ret
var_e = np.quantile(loss, alpha)
cvar_e = loss[loss >= var_e].mean()
print(f"t(3)    -> VaR: {var_e:,.0f} | CVaR: {cvar_e:,.0f}")

# --- 3) Poisson compuesto: pérdidas por paradas de planta ---
lam = 3.0                      # paradas esperadas por mes (supuesto)
n = rng.poisson(lam, 50_000)   # número de paradas por mes simulado
S = np.array([rng.lognormal(mean=10, sigma=1, size=k).sum() for k in n])
var_s = np.quantile(S, 0.95)
cvar_s = S[S >= var_s].mean()
print(f"Paradas -> VaR95: {var_s:,.0f} | CVaR95: {cvar_s:,.0f}")
```

El primer bloque reproduce el ejemplo resuelto. El segundo muestra que, con la misma varianza pero colas pesadas, el CVaR se separa más del VaR. El tercero simula pérdidas mensuales por paradas con un proceso de Poisson compuesto.

### Segunda parte: tres métodos y su examen

Calcular un VaR es fácil. Lo que importa es si **resiste el backtesting**. Se comparan tres métodos en una cartera de dos posiciones, con volatilidad que cambia y colas pesadas:

- **Normal:** desviación de los últimos 250 días por 2,33.
- **Histórico:** la tercera peor pérdida de los últimos 250 días.
- **Histórico filtrado:** igual, con las pérdidas escaladas a la volatilidad **de hoy**.

Y dos pruebas. **Kupiec:** ¿el número de excepciones es compatible con 1 %? **Christoffersen:** ¿vienen sueltas o en racimos?

```python
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from scipy.stats import binom, chi2, norm
rng = np.random.default_rng(108)

# 1. Dos posiciones, 1 500 días, 200 historias posibles: volatilidad que cambia (GARCH) y colas pesadas (t)
H, N, V = 200, 1500, np.array([6e6, 4e6]); s2 = np.array([.010, .016])**2; a, b = .12, .86
L = np.linalg.cholesky([[1, .5], [.5, 1]]); h = np.tile(s2, (H, 1)); R = np.zeros((H, N, 2))
for d in range(N):
    e = rng.normal(size=(H, 2)) @ L.T*np.sqrt(3/rng.chisquare(5, (H, 1)))
    R[:, d] = np.sqrt(h)*e; h = s2*(1 - a - b) + a*R[:, d]**2 + b*h
X = -(R*V).sum(2)                                # pérdida diaria de la cartera

# 2. VaR y pérdida esperada en la cola (ES) al 99 % para mañana, mirando los 250 días anteriores
z, k = norm.ppf(.99), norm.pdf(norm.ppf(.99))/.01
def cola(u): o = -np.sort(-u, axis=1)[:, :3]; return o[:, 2], o.mean(1)   # tercera peor y promedio de tres
def normal(x): s = sliding_window_view(x[:-1], 250).std(1); return z*s, k*s
def historico(x): return cola(sliding_window_view(x[:-1], 250))
def filtrado(x):                                 # histórico, escalado a la volatilidad de hoy (EWMA 0,94)
    v = np.empty(N); v[0] = x[:50].var()
    for i in range(1, N): v[i] = .94*v[i - 1] + .06*x[i - 1]**2
    q, m = cola(sliding_window_view((x/np.sqrt(v))[:-1], 250)); return q*np.sqrt(v[250:]), m*np.sqrt(v[250:])

# 3. ¿El modelo resiste? Número de excepciones (Kupiec) y si vienen en racimos (Christoffersen)
def kupiec(x, n): return chi2.sf(2*(binom.logpmf(x, n, max(x, .5)/n) - binom.logpmf(x, n, .01)), 1)
def racimos(e):
    n = np.array([[np.sum((e[:-1] == i) & (e[1:] == j)) for j in (0, 1)] for i in (0, 1)]) + 1e-9
    l = lambda s: (s*np.log(s/s.sum())).sum(); return chi2.sf(2*(l(n[0]) + l(n[1]) - l(n.sum(0))), 1)
print("1 250 días de prueba; al 99 % se esperan 12,5 excepciones")
for q, f in (("normal", normal), ("histórico", historico), ("filtrado", filtrado)):
    r = []
    for x in X:
        v, es = f(x); y = x[250:]; e = (y > v).astype(int)
        r.append((e.sum(), kupiec(e.sum(), len(e)) < .05, racimos(e) < .05, y[e == 1].mean()/es[e == 1].mean()))
    m = np.mean(r, 0)
    print(f"  {q:10s} {m[0]:.1f} excepciones en promedio, {r[0][0]} en la primera historia ·",
          f"rechazado por número {m[1]:.0%}, por racimos {m[2]:.0%} · cola real/ES {m[3]:.2f}")
s = np.cov(R[0].T)
print(f"VaR normal: por posición {(z*np.sqrt(np.diag(s))*V).round()}, suma {z*np.sqrt(np.diag(s)) @ V:,.0f},",
      f"cartera {z*np.sqrt(V @ s @ V):,.0f}")
```

Con 1 250 días se esperan 12,5 excepciones. En 200 historias simuladas:

| Método | Excepciones en promedio | Rechazado por número | Rechazado por racimos | Pérdida en la cola/ES |
|---|---|---|---|---|
| Normal | 24,5 | **82 %** | 20 % | 1,24 |
| Histórico | 17,5 | 30 % | 18 % | 1,12 |
| **Filtrado** | 15,0 | **4 %** | 2 % | 1,08 |

- El **normal** tiene el doble de excepciones de las que promete, y los días malos cuestan 24 % más que su ES.
- El **histórico** corrige las colas y reacciona tarde: cuando sube la volatilidad, sigue mirando un año tranquilo.
- El **filtrado** casi siempre pasa. No por usar una fórmula más fina, sino por mirar la volatilidad de hoy.

**Kupiec a mano.** 24 excepciones en 1 250 días son 1,92 %. La razón de verosimilitud compara ese 1,92 % con el 1 % prometido y da 8,4; por encima de 3,84 se rechaza al 5 %.

**La diversificación.** En la primera historia, la suma de los VaR normales por posición es 266 869 y el de la cartera, 223 983. Con distribuciones elípticas el VaR sí premia diversificar. El ejemplo de los dos préstamos muestra dónde deja de hacerlo.

## Supuestos, casos límite y cómo diagnosticarlos

- **La cartera no cambia** durante el horizonte. Si la mesa opera todo el día, el VaR de cierre no la describe.
- **El pasado contiene lo malo.** Un histórico de 250 días tranquilos no conoce una crisis. Agrega un periodo de estrés fijo.
- **Mercados que se cierran.** Con precios viejos la volatilidad parece baja. Cuenta los días sin movimiento.
- **Excepciones con causa.** Cada una se explica: ¿mercado, datos o modelo?
- **Muy pocas excepciones** también es una señal. Cero en 1 250 días indica un VaR inflado, y capital de más.

## Comparación con alternativas

| Medida | Dice | No dice |
|---|---|---|
| Volatilidad | cuánto se mueve | si las caídas son peores |
| **VaR** | umbral que se supera 1 de 100 días | cuánto se pierde ese día |
| **CVaR** | promedio de los días peores | es difícil de comprobar con pocos datos |
| Prueba de estrés | pérdida en un escenario con nombre | su probabilidad |
| Valores extremos (2.11) | colas más allá de lo visto | el día a día |

## En minería y cemento

**Cash-Flow-at-Risk en minería.** El flujo de caja de una mina de cobre depende del precio del metal, del tipo de cambio y del costo energético. Se simulan trayectorias de precio, por ejemplo con un proceso con reversión a la media. Con esas trayectorias se calcula el VaR o el CVaR del flujo trimestral. Eso sirve para:

- decidir cuánta producción cubrir con derivados;
- dimensionar la liquidez mínima.

**Paradas no programadas.** Las fallas de un molino SAG, de un chancador o del horno de clínker llegan como eventos discretos. Se pueden modelar como un proceso de Poisson compuesto: frecuencia λ estimada de la historia de mantenimiento y severidad tomada del costo por hora de parada × duración. Con ese modelo:

- el CVaR al 95 % de pérdida mensual da un número defendible para justificar repuestos críticos o redundancia;
- también sirve para negociar la cobertura de un seguro de lucro cesante.

**Inventario y continuidad.** En la cadena de cemento, el CVaR de días sin despacho, por ejemplo por bloqueos de vía o falta de combustible, ayuda a fijar el stock de seguridad de clínker. Es mejor criterio que el promedio porque el costo de quedarse sin producto es muy asimétrico.

## En banca

**Riesgo de mercado.** Es el uso histórico del VaR, calculado por tres vías:

- simulación histórica;
- método paramétrico (varianza-covarianza);
- Monte Carlo.

El marco de Basilea en su revisión FRTB reemplaza el VaR al 99 % por el Expected Shortfall al 97,5 % para capital de mercado [verificar el estado de adopción por jurisdicción y si la SBS de Perú lo ha incorporado].

**Backtesting.** Se cuentan las excepciones, es decir, los días en que la pérdida real superó el VaR. Con α = 99 % se esperan alrededor de 2,5 excepciones por año de 250 días. Para contrastarlo formalmente se usan pruebas como la de Kupiec. Backtestear el CVaR es más difícil porque no es "elicitable" por sí solo.

**Riesgo de crédito.** La pérdida de cartera es L = Σ EADᵢ · LGDᵢ · 𝟙{defaultᵢ}. Su cuantil alto, menos la pérdida esperada, se interpreta como pérdida inesperada y se asocia al capital económico.

**Riesgo operacional.** El enfoque de distribución de pérdidas (LDA) usa justamente Poisson compuesto: frecuencia de eventos × severidad. El capital se lee en un cuantil muy alto.

**Optimización.** Con la formulación de Rockafellar–Uryasev puedes armar una cartera de inversiones o un límite de exposición minimizando el CVaR sobre escenarios mediante programación lineal.

## Errores comunes

1. **Leer el VaR como pérdida máxima.** Es un umbral que se excede con probabilidad 1 − α. No dice cuánto se pierde al excederlo.
2. **Suponer normalidad por defecto.** Retornos financieros, precios de metales y costos de falla suelen tener colas pesadas. El VaR normal subestima la cola y el CVaR normal también.
3. **Aplicar √h sin pensar.** Con autocorrelación, volatilidad cambiante (GARCH) o reversión a la media, escalar por √h falla.
4. **Confundir signos.** Hay que decidir si trabajas con pérdidas positivas o con retornos y cuantil bajo (1 − α). Mezclar convenciones da VaR negativos absurdos.
5. **Sumar VaR de unidades para obtener el VaR total.** No es válido en general: ignora correlaciones y puede violar la subaditividad.
6. **CVaR con pocos datos.** Al 99 % con 250 observaciones promedias unas 2 o 3 pérdidas. El estimador es muy ruidoso. Conviene usar teoría de valores extremos o simulación.
7. **Olvidar el horizonte y la liquidez.** Un VaR diario no sirve para una posición que tarda semanas en deshacerse.

## Práctica guiada

Compara los tres métodos en una cartera de dos posiciones durante 500 días.

1. Corre la segunda parte con 500 días de prueba. ¿Cuántas historias rechazan ahora al método normal? ¿Por qué menos?
2. Cambia la ventana de 250 a 500 días. ¿Quién mejora y quién empeora?
3. Dibuja 300 días de pérdidas con los tres VaR encima y marca las excepciones.
4. Calcula el aporte de cada posición: baja 1 % una de ellas y mira cuánto cambia el VaR.
5. Escribe el dictamen de backtesting en cinco líneas: número, racimos, causa de las tres peores y qué harías.

Quedó bien si tu dictamen no dice «pérdida máxima» en ningún lado.

## Preguntas de entrevista técnica

**1. ¿Qué es un VaR de S/ 1 millón al 99 % a un día?** Que se espera perder más de un millón 1 de cada 100 días. No dice cuánto más.

**2. ¿Por qué preferir Expected Shortfall?** Mira toda la cola y es subaditivo. A cambio, es más difícil de comprobar.

**3. ¿Qué prueba Kupiec y qué le falta?** El número de excepciones. No ve si vienen juntas: para eso está Christoffersen.

**4. Tu VaR histórico tuvo cinco excepciones en dos semanas. ¿Qué pasó?** Subió la volatilidad y la ventana no se enteró. Lo confirmo con un VaR filtrado y propongo un límite temporal.

## Dónde profundizar en tu cuaderno

- **163 - Stochastic Processes (2011), Richard F. Bass.** Por el título, parece pertinente para la base de procesos como el movimiento browniano, que sustenta los modelos de pérdida sobre un horizonte.
- **61 - Poisson Processes (1993), J. F. C. Kingman.** Por el título, parece pertinente para modelar pérdidas por eventos discretos (paradas de planta, eventos operacionales) con procesos de Poisson y Poisson compuesto.

## Comprueba que lo entendiste

1. Una cartera A y una cartera B tienen el mismo VaR al 99 %, pero el CVaR de B es el doble que el de A. ¿Qué dice esto sobre sus distribuciones de pérdida y cuál preferirías para fijar capital?
2. En la fórmula de Rockafellar–Uryasev, ¿por qué el valor de c que minimiza G(c) es precisamente el VaR? Explícalo con la derivada y con palabras.
3. Modelas paradas de horno como Poisson compuesto con λ = 2 por mes. Si un programa de mantenimiento reduce λ a 1, pero las paradas que quedan son más largas, ¿qué esperarías que pase con la pérdida esperada, el VaR y el CVaR? ¿Por qué podrían moverse en direcciones distintas?
