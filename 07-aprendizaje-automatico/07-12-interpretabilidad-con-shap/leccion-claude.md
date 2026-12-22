# Interpretabilidad con SHAP

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

SHAP reparte la predicción de un caso entre sus variables, como quien divide una cuenta según lo que aportó cada uno. Explica qué hizo el modelo, no por qué ocurren las cosas.

## Intuición

Tres personas ganan un premio de 18. Solas, una habría ganado 12, otra 4 y otra nada. Dos de ellas juntas hacen algo que ninguna lograría por separado. ¿Cuánto le toca a cada una?

Shapley propuso en 1953: haz que lleguen en todos los órdenes posibles, anota cuánto sube el premio cuando entra cada una y promedia. Es la única forma de repartir que cumple a la vez cuatro condiciones razonables, entre ellas que la suma dé exactamente el total y que quien no aporta nada reciba cero.

En un modelo, el premio es la distancia entre la predicción de un cliente y la predicción promedio. Las personas son sus variables.

## Definición formal

Sea v(S) la predicción esperada cuando solo se conocen las variables del conjunto S. El valor de Shapley de la variable j es:

φⱼ = Σ_{S sin j} [ |S|!·(p − |S| − 1)! / p! ] · [ v(S ∪ {j}) − v(S) ]

**Propiedades:**

- **Eficiencia:** v(∅) + Σ φⱼ = predicción del caso.
- **Simetría:** dos variables que aportan siempre lo mismo reciben lo mismo.
- **Nulidad:** si nunca cambia nada, φ = 0.
- **Aditividad:** los valores de una suma de modelos son la suma de los valores.

**Dos maneras de definir v(S):**

- **Intervencional:** las variables que no están en S se toman de una muestra de fondo, rompiendo su relación con las demás. Responde: ¿de qué depende el modelo?
- **Condicional:** se promedian según su distribución dado S. Responde: ¿qué informa cada variable?

## Desarrollo paso a paso

**Paso 1. Contar órdenes.** Con p variables hay p! órdenes. El peso |S|!(p − |S| − 1)!/p! es la proporción de órdenes en que j llega justo después de S.

**Paso 2. El caso lineal.** Si f(x) = b₀ + Σ bⱼxⱼ y las variables son independientes, φⱼ = bⱼ(xⱼ − media de xⱼ). Una scorecard ya trae sus valores SHAP: son los puntos menos los puntos promedio.

**Paso 3. Calcularlo de verdad.** Con 30 variables hay mil millones de subconjuntos. Salidas: muestrear órdenes (cualquier modelo), KernelSHAP (regresión ponderada) o TreeSHAP (exacto y rápido para árboles).

**Paso 4. Elegir la escala.** En clasificación, los aportes suman en el logit. En probabilidad también se puede, pero el reparto cambia. Di en qué escala estás.

**Paso 5. Gráficos que sirven.**

- Resumen: φ de cada variable para todos los casos.
- Dependencia: φⱼ contra xⱼ. Debe tener sentido.
- Cascada: un caso, del promedio a su predicción.

**Paso 6. Complementar.** Permutación mide cuánto pierde el modelo sin una variable. Dependencia parcial y ALE muestran la forma del efecto. Un contrafactual dice qué tendría que cambiar para otra decisión.

## Ejemplo resuelto con números

La PD promedio es 8 %. Un cliente tiene 26 %. Se conoce v(S) para cada combinación:

| Se conoce | PD | Se conoce | PD |
|---|---|---|---|
| nada | 0,08 | atraso y uso | 0,30 |
| atraso | 0,20 | atraso y antigüedad | 0,17 |
| uso | 0,12 | uso y antigüedad | 0,10 |
| antigüedad | 0,07 | las tres | 0,26 |

**Aporte del atraso.** Pesos: 1/3 si entra primero, 1/6 si entra después de una, 1/3 si entra al final.

- Primero: 0,20 − 0,08 = 0,12
- Después de uso: 0,30 − 0,12 = 0,18
- Después de antigüedad: 0,17 − 0,07 = 0,10
- Al final: 0,26 − 0,10 = 0,16

φ = 0,12/3 + 0,18/6 + 0,10/6 + 0,16/3 = **0,140**

De la misma forma: uso **0,065** y antigüedad **−0,025**. Suma: 0,08 + 0,140 + 0,065 − 0,025 = 0,26 ✓.

Lectura para el cliente: el atraso reciente explica la mayor parte de la diferencia; el uso alto de la línea agrega; la antigüedad ayudó un poco.

**Caso lineal.** Con b = (0,9; 0,6; −0,3), medias (0,2; 0,4; 5) y x = (1; 0,8; 2), los aportes al logit son 0,72; 0,24 y 0,90. El tercero sube el riesgo porque tiene 2 cuando lo normal es 5.

**Dos variables gemelas.** Un modelo usa solo x₀, y x₁ es casi una copia. La versión intervencional da 1,98 y 0. La condicional da 1,02 y 0,98. Ninguna está mal: responden preguntas distintas. Si explicas un rechazo, quieres la primera: x₁ no influyó en la decisión.

## En Python

```python
import itertools
import math
import numpy as np

# Valores de Shapley exactos con tres variables: v(S) es la PD media al conocer S
v = {(): .08, ("atraso",): .20, ("uso",): .12, ("antig",): .07,
     ("atraso", "uso"): .30, ("antig", "atraso"): .17, ("antig", "uso"): .10, ("antig", "atraso", "uso"): .26}
jug = ["atraso", "uso", "antig"]
val = lambda s: v[tuple(sorted(s))]
phi = {}
for j in jug:
    otros = [k for k in jug if k != j]
    phi[j] = sum(math.factorial(len(S)) * math.factorial(3 - len(S) - 1) / 6 * (val(S + (j,)) - val(S))
                 for r in range(3) for S in itertools.combinations(otros, r))
print({k: round(x, 4) for k, x in phi.items()}, "| suma + base:", round(sum(phi.values()) + v[()], 4))

# En un modelo lineal con variables independientes: phi_j = b_j * (x_j - media_j)
b, media, x = np.array([0.9, 0.6, -0.3]), np.array([0.2, 0.4, 5.0]), np.array([1.0, 0.8, 2.0])
print("aporte al logit:", (b * (x - media)).round(3), "suma", (b * (x - media)).sum().round(3))

# Muestreo de permutaciones para un modelo cualquiera (versión intervencional)
rng = np.random.default_rng(0)
f = lambda X: 1 / (1 + np.exp(-(-2.5 + 1.1*X[:, 0] + 0.7*X[:, 1] + 0.8*X[:, 0]*X[:, 1] - 0.4*X[:, 2])))
fondo = rng.normal(size=(500, 3)); xi = np.array([1.5, 1.0, -0.5])
def shap(xi, m=4000):
    s = np.zeros(3)
    for _ in range(m):
        z = fondo[rng.integers(500)].copy(); antes = f(z[None])[0]
        for j in rng.permutation(3):
            z[j] = xi[j]; ahora = f(z[None])[0]; s[j] += ahora - antes; antes = ahora
    return s / m
s = shap(xi)
print(f"base {f(fondo).mean():.3f} + aportes {s.round(3)} = {f(fondo).mean() + s.sum():.3f} | "
      f"predicción {f(xi[None])[0]:.3f}")

# Dos variables casi iguales: el modelo usa una, la explicación depende de cómo se trate la otra
g = lambda X: 2 * X[:, 0]                                  # solo usa x0
z = rng.normal(size=(5000, 1)); D = np.hstack([z, z + 0.1 * rng.normal(size=(5000, 1))])
xo = np.array([1.0, 1.0])
interv = [2 * (xo[0] - D[:, 0].mean()), 0.0]
cerca = np.abs(D[:, 1] - 1.0) < 0.05                       # condicionar en x1 también informa de x0
e1 = g(D[cerca]).mean() - g(D).mean()
print("intervencional:", np.round(interv, 2), "| condicional:", np.round([(2 + (2 - e1)) / 2, e1 / 2], 2))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La muestra de fondo.** Explicar contra toda la población o contra los aprobados da respuestas distintas. Para un rechazo suele tener más sentido comparar con los aprobados.
- **Variables correlacionadas.** La versión intervencional evalúa el modelo en combinaciones que no existen (ingreso alto y línea mínima). La condicional reparte crédito a variables que el modelo no usa.
- **Estabilidad.** Repite con otra semilla o fondo. Si el primer motivo cambia, no se lo digas al cliente todavía.
- **Interacciones.** φ las reparte entre las variables y las esconde. Mira los valores de interacción o el gráfico de dependencia coloreado.
- **Categorías.** Con variables expandidas en columnas, suma los φ de la misma variable.

## Comparación con alternativas

| Herramienta | Responde | Límite |
|---|---|---|
| Coeficientes o puntos | cómo decide un modelo lineal | solo modelos simples |
| Permutación | cuánto se pierde sin la variable | la redundancia la esconde |
| Dependencia parcial | forma promedio del efecto | mezcla casos imposibles |
| ALE | forma local, mejor con correlación | menos intuitivo |
| SHAP | reparto exacto de cada caso | no es causal, depende del fondo |
| LIME | aproximación local | inestable |
| Contrafactual | qué cambiar para otra decisión | puede pedir lo imposible |
| Modelo interpretable (GAM, EBM) | todo a la vista | a veces algo menos preciso |

## En minería y cemento

Un modelo predice cal libre alta en el próximo ensayo. SHAP señala la temperatura de zona de quemado y el módulo de sílice. Eso orienta la conversación con el operador, pero no ordena mover la temperatura: el modelo aprendió de cómo se operó, no de un experimento.

## En banca

- **Motivos de rechazo.** Toma los φ que más subieron el riesgo, júntalos por concepto y tradúcelos a frases que el cliente entienda y pueda usar. «Utilizas más del 80 % de tu línea» sirve; «feature_37» no.
- **Contraste con la scorecard.** Para los mismos clientes, los motivos de ambos modelos deberían parecerse. Las diferencias son buenos casos para revisar.
- **Validación.** Usa SHAP para buscar fugas (una variable domina), signos raros y proxies. Pide que la explicación se genere con el mismo código que irá a producción.
- **Decisiones automáticas.** Quien reclame puede necesitar una explicación y una revisión humana [verificar el alcance en la norma vigente].

## Errores comunes

1. **Leer SHAP como causalidad.** «Si baja su uso, bajará su riesgo» no se deduce de φ.
2. **Mezclar escalas.** Un φ de 0,7 en logit no son 70 puntos de probabilidad.
3. **Usar el promedio de |φ| como prueba de importancia causal o de negocio.**
4. **Explicar un modelo malo.** La explicación será clara y estará equivocada.
5. **Olvidar el fondo** y comparar explicaciones hechas con muestras distintas.
6. **Mostrar el gráfico de abejas a un comité** sin decir qué deben mirar.

## Práctica guiada

Genera los tres motivos de rechazo de un cliente y contrástalos con los de la scorecard.

1. Entrena una scorecard y un boosting con los mismos datos.
2. Elige 20 rechazados y calcula φ con el muestreo de órdenes del código.
3. Agrupa variables por concepto y escribe los tres motivos en lenguaje simple.
4. Compara con los puntos perdidos en la scorecard. ¿En cuántos coincide el primer motivo?
5. Cambia el fondo de «todos» a «aprobados» y mira qué cambia.

Quedó bien si alguien que no conoce el modelo entiende los motivos y si puedes explicar cada desacuerdo.

## Preguntas de entrevista técnica

**1. ¿Qué garantiza la eficiencia?** Que los aportes sumen exactamente la diferencia entre la predicción y el promedio. No sobra ni falta nada por explicar.

**2. ¿Intervencional o condicional?** Para explicar qué usó el modelo, intervencional. Para saber qué informa cada variable en los datos, condicional.

**3. Una variable tiene φ alto y permutación baja. ¿Cómo?** El modelo la usa, pero hay otra que la reemplaza: al desordenarla, el desempeño casi no cae.

**4. ¿Preferirías un modelo interpretable a SHAP?** Si pierde poco, sí. La explicación es el modelo mismo y no una aproximación sujeta a elecciones.

## Dónde profundizar en tu cuaderno

- *Building Machine Learning Powered Applications* y *Hands-On Machine Learning - Aurélien Géron*: por sus títulos, para llevarlo a un producto.
- *11 - Generalized Additive Models - Simon Wood (2017)*: por su título, para la alternativa interpretable.

## Comprueba que lo entendiste

1. Calcula a mano el φ del uso en el ejemplo.
2. Un cliente pregunta: «si pago mi tarjeta, ¿me aprueban?». ¿Por qué SHAP no lo responde y qué herramienta usarías?
3. ¿Qué cambia si el fondo son solo clientes con atraso? Piensa en el φ del atraso.
