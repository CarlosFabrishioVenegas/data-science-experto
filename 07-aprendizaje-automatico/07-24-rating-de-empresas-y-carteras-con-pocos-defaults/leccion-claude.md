# Rating de empresas y carteras con pocos defaults

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los puntos regulatorios llevan la marca [verificar].

## La idea en una frase

Con personas tienes miles de malos de dónde aprender. Con empresas grandes puedes tener nueve en diez años. El modelo se apoya entonces en los estados financieros, el mercado y el criterio del analista, y la estadística se dedica a decir qué tan poco sabes.

## Intuición

Un médico general ve cien gripes por semana y las reconoce sin pensar. Un especialista en una enfermedad rara vio tres casos en su vida. No puede guiarse por la frecuencia: necesita entender el mecanismo, mirar análisis y consultar a otros.

El segundo médico tiene otra obligación. Si nunca vio morir a un paciente con cierto cuadro, no puede decir «riesgo cero». Vio pocos.

Un banco con 90 empresas de primer nivel y ningún default está en ese lugar. «No ha pasado» y «no puede pasar» son frases distintas. La diferencia entre ambas se calcula.

## Definición formal

**Rating:** ordenar empresas en grados y asignar a cada grado una PD. Suele combinar tres bloques: razones financieras, cuestionario cualitativo (gestión, sector, grupo económico) y ajustes con reglas escritas.

**Z de Altman** (1968), para una empresa industrial que cotiza:

Z = 1,2·X₁ + 1,4·X₂ + 3,3·X₃ + 0,6·X₄ + 1,0·X₅

Las X son capital de trabajo, utilidades retenidas y utilidad operativa sobre activos; valor de mercado del patrimonio sobre pasivos; y ventas sobre activos. Más de 2,99 es zona segura; menos de 1,81, zona de peligro.

**Modelo de Merton** (1974). El patrimonio es una opción de compra sobre los activos: los dueños se quedan con lo que sobre después de pagar la deuda, o con nada. De ahí sale la **distancia al default**:

DD = [ ln(V/D) + (r − σ²/2)·T ] / (σ·√T),  PD = Φ(−DD)

V es el valor de los activos, σ su volatilidad y D la deuda. Ni V ni σ se observan: se despejan del precio de la acción y de su volatilidad.

**Pluto y Tasche** (2005), para grados con pocos defaults. La PD de un grado es la más alta que todavía es creíble con lo observado, juntando ese grado **con todos los peores**:

P( X ≤ d ) = 1 − confianza, con X binomial(n, PD)

**Escala maestra:** la lista de grados, con su PD central y sus límites, que usa todo el banco. Permite comparar una hipoteca con un crédito corporativo.

## Desarrollo paso a paso

**Paso 1. Segmentar.** Grandes, medianas, agroindustria, inmobiliarias. Una razón corriente de 1,1 es normal en un supermercado y alarma en una constructora.

**Paso 2. Limpiar los estados financieros.** ¿Auditados? ¿De qué fecha? ¿Consolidados con el grupo? Un balance de hace 18 meses describe a otra empresa.

**Paso 3. Bloque financiero.** Endeudamiento, cobertura de intereses, liquidez, rentabilidad y tamaño. Pocas variables y con signo claro.

**Paso 4. Bloque cualitativo.** Preguntas que se respondan igual entre dos analistas. «¿La gestión es buena?» no sirve. «¿Hay un gerente financiero con más de tres años en el cargo?» sí.

**Paso 5. Ajustes.** El analista puede mover el rating uno o dos grados, con motivo escrito. Se cuenta cuántas veces ocurre, hacia dónde y si acertó.

**Paso 6. PD por grado.** Con defaults suficientes, promedio de largo plazo (tema 10.20). Con pocos, un tope como el de Pluto y Tasche, un enfoque bayesiano o datos externos de una población parecida.

**Paso 7. Probar.** Orden, estabilidad de las migraciones entre grados y comparación con agencias o con el mercado cuando exista.

**Financiamiento especializado.** Una central eléctrica o un edificio se paga con lo que produce, no con una empresa detrás. La norma permite ubicarlo en categorías de supervisión (fuerte, bueno, satisfactorio, débil) con ponderadores fijos [verificar].

## Ejemplo resuelto con números

**Z de Altman.** Razones 0,12; 0,18; 0,09; 0,85 y 1,10:

0,144 + 0,252 + 0,297 + 0,510 + 1,100 = **2,30**. Zona gris: ni condena ni absuelve.

**Merton para tres empresas** (millones; plazo de un año y tasa de 5,5 %):

| Empresa | Patrimonio | Volatilidad de la acción | Deuda | Activos | Distancia | PD |
|---|---|---|---|---|---|---|
| Sólida | 600 | 30 % | 400 | 979 | 5,07 | 0,00 % |
| Más deuda | 300 | 55 % | 700 | 962 | 2,06 | 1,98 % |
| Mercado nervioso | 180 | 85 % | 700 | 832 | 0,99 | 16,09 % |

Comprueba la segunda: ln(962/700) = 0,318. Más 0,055 − 0,174²/2 = 0,040. Dividido entre 0,174 da 2,06. Los activos tienen que caer unas dos desviaciones para no alcanzar a pagar.

**El grado sin defaults.** 90 empresas y ninguna caída. ¿Qué PD es creíble? Si la PD fuera 3,3 %, no ver ninguna caída tendría 5 % de probabilidad: 0,967⁹⁰ ≈ 0,05. Regla rápida: **3/n**. Con 90 empresas, 3/90 = 3,3 %. No puedes descartar 3 %, aunque hayas visto cero.

**La cartera completa:** 800 empresas, siete grados, nueve caídas.

| Grado | Empresas | Caídas | Observada | Pluto-Tasche 75 % | Con correlación | Bayes |
|---|---|---|---|---|---|---|
| 1 | 90 | 0 | 0,00 % | **1,49 %** | 3,02 % | 0,55 % |
| 2 | 150 | 0 | 0,00 % | 1,67 % | 3,34 % | 0,33 % |
| 3 | 190 | 1 | 0,53 % | 2,12 % | 4,06 % | 0,79 % |
| 5 | 110 | 2 | 1,82 % | 4,81 % | 7,85 % | 2,25 % |
| 7 | 30 | 3 | 10,00 % | 16,44 % | 20,87 % | 11,29 % |

Cómo sale el 1,49 % del grado 1: se junta con todos los demás, 800 empresas y 9 caídas. Es la PD con la que ver 9 o menos ocurre 25 % de las veces.

Lo que hay que saber antes de usarlo:

- Es un **tope**, no una estimación. Con esas PD esperarías 27,9 caídas y viste 9.
- La confianza es una decisión, no un dato. Entre 50 % y 90 %, el grado 1 va de 1,21 % a 1,77 %.
- Si las empresas caen juntas en los años malos, el tope se duplica.
- La columna de Bayes deja al grado 2 mejor que al 1. Grado por grado, con cero caídas en ambos, manda el tamaño. Hay que imponer el orden.

Un uso habitual es quedarse con la **forma** y llevarla al nivel observado. El 75 % reescalado a 9 caídas da 0,48; 0,54; 0,68; 0,94; 1,55; 2,62 y 5,30 %. Mantiene el orden, no deja ceros y suma lo que se vio. El margen de prudencia se agrega aparte.

**Escala maestra** con centros que se duplican: 0,05; 0,10; 0,20; 0,40; 0,80; 1,60; 3,20; 6,40 y 12,80 %. Una PD de 0,9 % cae en el grado 5; una de 1,3 %, en el 6.

## En Python

```python
import numpy as np
from scipy.stats import norm, beta, binom
from scipy.optimize import fsolve, brentq
# ---------- 1. Merton: el patrimonio es una opción de compra sobre los activos ----------
def merton(E, sE, D, r=.055, T=1.0):                     # patrimonio, su volatilidad, deuda, tasa, plazo
    def f(x):
        V, s = np.exp(x); d1 = (np.log(V/D) + (r + s*s/2)*T)/(s*np.sqrt(T)); d2 = d1 - s*np.sqrt(T)
        return [V*norm.cdf(d1) - D*np.exp(-r*T)*norm.cdf(d2) - E, V/E*norm.cdf(d1)*s - sE]
    V, s = np.exp(fsolve(f, [np.log(E + D), np.log(sE*E/(E + D))]))
    dd = (np.log(V/D) + (r - s*s/2)*T)/(s*np.sqrt(T)); return V, s, dd, norm.cdf(-dd)
print("empresa                 activos  volatilidad  distancia al default     PD")
for q, *x in [("sólida", 600, .30, 400), ("más deuda", 300, .55, 700), ("mercado nervioso", 180, .85, 700)]:
    V, s, dd, pd_ = merton(*x); print(f"{q:22s}{V:9.0f}{s:13.1%}{dd:22.2f}{pd_:9.2%}")
# ---------- 2. Z de Altman para una empresa que cotiza ----------
x = dict(ct=.12, ur=.18, uo=.09, pm=.85, v=1.10)        # razones: capital de trabajo, utilidades retenidas, ...
print(f"Z de Altman = {1.2*x['ct'] + 1.4*x['ur'] + 3.3*x['uo'] + .6*x['pm'] + x['v']:.2f}")

# ---------- 3. Pocos defaults: 800 empresas, siete grados, nueve caídas ----------
N = np.array([90, 150, 190, 170, 110, 60, 30]); D = np.array([0, 0, 1, 1, 2, 2, 3])
def tope(d, n, conf): return brentq(lambda p: binom.cdf(d, n, p) - (1 - conf), 1e-9, .999)   # lo peor creíble
def pluto(conf): return np.array([tope(D[g:].sum(), N[g:].sum(), conf) for g in range(7)])  # con los peores
def pluto_corr(conf, rho=.12, m=20_000):             # lo mismo, pero las empresas caen juntas en los años malos
    z = np.sort(np.random.default_rng(1).normal(size=m)); out = []
    for g in range(7):
        d, n = D[g:].sum(), N[g:].sum(); k = lambda p: norm.cdf((norm.ppf(p) - np.sqrt(rho)*z)/np.sqrt(1 - rho))
        out.append(brentq(lambda p: binom.cdf(d, n, k(p)).mean() - (1 - conf), 1e-8, .9))
    return np.array(out)
P50, P75, P90 = (pluto(c) for c in (.50, .75, .90)); PC = pluto_corr(.75); by = (D + .5)/(N + 1)
print("\ngrado empresas defaults  observada  P-T 50 %  P-T 75 %  P-T 90 %  75 % con correlación  Bayes")
for g in range(7):
    print(f"{g+1:4d}{N[g]:9d}{D[g]:9d}{D[g]/N[g]:12.2%}{P50[g]:10.2%}{P75[g]:10.2%}{P90[g]:10.2%}"
          f"{PC[g]:17.2%}{by[g]:11.2%}")
print(f"grado 1 solo, 90 empresas sin caídas: tope al 95 % {tope(0, 90, .95):.2%}; regla 3/n = {3/90:.2%}")
print("empresas que se esperaría ver caer:", {q: round(float(N@p), 1) for q, p in
      [("50 %", P50), ("75 %", P75), ("90 %", P90), ("75 % corr.", PC), ("Bayes", by)]}, "observadas", D.sum())
esc = P75*D.sum()/(N@P75); print("75 % llevado a 9 caídas:", " ".join(f"{p:.2%}" for p in esc))

# ---------- 4. Escala maestra: cada grado, el doble de PD que el anterior ----------
centro = .0005*2.0**np.arange(9); corte = np.sqrt(centro[:-1]*centro[1:])
grado = lambda p: int(np.searchsorted(corte, p)) + 1; print("centros:", " ".join(f"{c:.2%}" for c in centro))
print("una empresa con PD de 0,9 % va al grado", grado(.009), "y con 1,3 % al", grado(.013))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Merton supone una acción que se negocia todos los días.** En Lima son pocas. Con baja negociación, la volatilidad observada sale falsa y baja. Sirve como señal de empresas comparables, no como PD directa.
- **Su PD no es la real.** Usa la tasa libre de riesgo y una distribución normal. Ordena bien y subestima las empresas sólidas: nadie tiene PD de 0,00 %.
- **Independencia.** Pluto y Tasche sin correlación se queda corto si nueve caídas salieron de un solo año malo.
- **Grupo económico.** Cuatro empresas del mismo dueño no son cuatro observaciones.
- **Ajustes que siempre suben.** Si 80 % de los cambios del analista mejoran el rating, el problema no es el modelo.

## Comparación con alternativas

| Situación | Enfoque | Cuidado |
|---|---|---|
| Miles de pymes | logística con balances y comportamiento | calidad de los balances |
| **Pocos defaults** | orden experto más tope estadístico | confundir tope con estimación |
| Empresas que cotizan | Merton y precios de bonos | ruido del mercado |
| Bancos y países | calificación externa con mapeo | depender de la agencia |
| Proyectos | categorías de supervisión | criterio poco uniforme |

## En minería y cemento

Es el mismo problema que estimar la probabilidad de rotura de una presa de relaves o de un accidente fatal. «Nunca nos ha pasado» con 12 años de historia permite descartar muy poco: 3/12 = 25 % anual. Por eso se junta información de otras operaciones y se razona con mecanismos, no solo con el conteo propio.

## En banca

- **Minería como cliente.** El rating de una contratista depende de un solo comprador. La concentración de ingresos va en el bloque cualitativo con regla y tope.
- **Validación.** Con nueve defaults, el Gini tiene un intervalo enorme. Mira más el orden contra otra fuente, la estabilidad y si los ajustes del analista acertaron.
- **Escala única.** Si banca minorista y empresas usan escalas distintas, el comité compara peras con camiones.

## Errores comunes

1. **Poner PD cero** a un grado porque nunca tuvo un default.
2. **Tomar el tope por la mejor estimación** y encima sumar un margen.
3. **Elegir la confianza** después de ver qué PD sale.
4. **Usar la PD de Merton** de una empresa que se negocia dos veces al mes.
5. **Preguntas cualitativas** que cada analista responde a su manera.
6. **Calificar a la empresa** sin mirar a su grupo.

## Práctica guiada

Da una PD a siete grados de una cartera de 800 empresas con nueve defaults, y explica la del grado que no tuvo ninguno.

1. Corre el código. Pasa la caída del grado 3 al grado 1. ¿Qué cambia y por qué tan poco?
2. Cambia la correlación de 0,12 a 0,24 y compara la columna.
3. Multiplica por tres los años de historia: 2 400 empresas-año y 27 caídas. ¿Cuánto baja el tope del grado 1?
4. Toma una empresa que cotice en Lima, calcula su volatilidad con precios diarios y estima su distancia al default. Anota cuántos días no se negoció.
5. Escribe cinco preguntas cualitativas y dáselas a dos colegas con el mismo caso. ¿En cuántas coinciden?

Quedó bien si puedes defender una PD mayor que cero ante quien te dice «esa empresa jamás ha fallado».

## Preguntas de entrevista técnica

**1. ¿Cómo asignas una PD a un grado sin defaults?** Con un tope de confianza sobre la muestra juntada con los grados peores, un enfoque bayesiano o datos externos. Luego lo llevo al nivel de la cartera y muestro la prudencia por separado.

**2. ¿Qué hace Pluto y Tasche?** Busca la PD más alta que todavía es compatible con lo observado, con una confianza elegida. Al juntar cada grado con los peores, garantiza el orden.

**3. ¿Qué es la distancia al default?** Cuántas desviaciones tendría que caer el valor de los activos para no cubrir la deuda. Sale del precio de la acción y de su volatilidad.

**4. ¿Cómo validas un rating con diez defaults?** Con intervalos y no con un Gini suelto; con migraciones, comparación con agencias o con el mercado, revisión de ajustes y casos: qué rating tenía cada empresa un año antes de caer.

## Dónde profundizar en tu cuaderno

- Los libros de tu cuaderno 7 son de aprendizaje automático general, según sus títulos.
- Tus temas 5.2 (priors conjugados), 3.5 (modelos lineales generalizados) y 10.20 (calibración) son la base.
- Conviene agregar el artículo de Pluto y Tasche, *Estimating Probabilities of Default for Low Default Portfolios*, y a Löffler y Posch, *Credit Risk Modeling Using Excel and VBA*.

## Comprueba que lo entendiste

1. Un grado con 150 empresas no tuvo caídas en un año. ¿Qué PD no puedes descartar con 95 % de confianza?
2. ¿Por qué el tope del grado 1 sube cuando cae una empresa del grado 7?
3. Una empresa tiene activos por 1 000, deuda por 800 y volatilidad de activos de 20 %. Sin contar la tasa, ¿cuál es su distancia al default?
