# Pruebas de hipótesis y p-valor

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

El p-valor mide qué tan raro sería lo que viste si no pasara nada. No mide la probabilidad de que no pase nada, ni si la diferencia importa.

## Intuición

Un amigo dice que adivina cómo cae una moneda. Acierta 8 de 10. ¿Tiene un don? Piensa al revés: si **no** tuviera ningún don, ¿qué tan seguido acertaría 8 o más? Cerca de 5 de cada 100 veces. Es raro, no imposible.

Ese 5 % es el p-valor. Ahora, ¿le crees que es adivino? Seguro que no. Porque antes de lanzar la moneda ya sabías que los adivinos casi no existen. El p-valor **no incluye ese conocimiento**. Tú tienes que ponerlo.

Si en cambio fuera un mecánico que dice «este ruido es el rodamiento» y acierta 8 de 10, con el mismo p-valor sí le creerías.

Mismo número, dos conclusiones. Lo que cambia es lo plausible que era la idea.

## Definición formal

**Hipótesis nula H₀:** no hay efecto. **Alternativa H₁:** hay.

**p-valor** = P(un resultado tan extremo o más | H₀ cierta).

**Errores.** Tipo I: ver un efecto que no existe (α, por costumbre 5 %). Tipo II: no ver uno que existe (β). **Potencia** = 1 − β (tema 3.12).

**Dos proporciones:** z = (p₂ − p₁)/√(p·(1 − p)·(1/n₁ + 1/n₂)), con p la tasa conjunta.

**Ji cuadrado:** Σ (observado − esperado)²/esperado. En una tabla de 2 × 2 es exactamente z².

**Dualidad:** un intervalo de 95 % que no contiene el cero equivale a p < 0,05. El intervalo dice más: dice **cuánto**.

**Neyman-Pearson:** entre las pruebas con el mismo α, la que compara verosimilitudes es la más potente para dos hipótesis simples.

## Desarrollo paso a paso

**Paso 1. Escribir la pregunta de negocio** y qué se hará con cada respuesta.

**Paso 2. Formular H₀** en términos medibles: «la mora a 90 días de los dos canales es la misma, para clientes aprobados con la misma política».

**Paso 3. Fijar antes** α, el tamaño de muestra y la métrica. Por escrito.

**Paso 4. Identificar la unidad independiente.** ¿Es la cuota, el crédito o el cliente? De esto depende todo lo demás.

**Paso 5. Elegir la prueba:** dos proporciones o ji cuadrado para tasas, t de Welch para medias, permutación o rangos cuando dudas de los supuestos (tema 3.8).

**Paso 6. Reportar efecto, intervalo y p,** en ese orden.

**Paso 7. Preguntar si importa.** Traduce el intervalo a soles.

**Paso 8. Escribir la conclusión** sin la palabra «demostrado».

## Ejemplo resuelto con números

**¿Difiere la mora de dos canales?** Agencia: 210 malos de 5 000 (4,20 %). Digital: 268 de 5 200 (5,15 %).

- Tasa conjunta p = 478/10 200 = 0,0469. Error estándar = √(0,0469·0,9531·(1/5 000 + 1/5 200)) = 0,00419.
- z = 0,0095/0,00419 = **2,28**. p = **0,023**.
- Diferencia: 0,95 puntos, con intervalo de **0,14 a 1,77**.

**Cómo lo escribiría para un comité:** «La mora del canal digital es 0,95 puntos mayor (intervalo de 0,14 a 1,77). Con 5 200 créditos al año de S/ 8 000 y pérdida de 60 %, son entre S/ 35 mil y S/ 440 mil. Los clientes digitales son más jóvenes: antes de culpar al canal hay que comparar perfiles iguales».

**Con mucha muestra todo es significativo.** La misma diferencia ridícula, 0,12 puntos:

| Por grupo | p |
|---|---|
| 5 000 | 0,78 |
| 50 000 | 0,39 |
| 500 000 | **0,006** |

El efecto no cambió. Cambió la lupa.

**El p-valor no es la probabilidad de la nula.** 20 000 estudios simulados:

| Ideas que de verdad sirven | «Significativos» que son falsos | Con p entre 0,03 y 0,05 |
|---|---|---|
| 1 de cada 2 | 8 % | 20 % |
| 1 de cada 10 | **46 %** | **71 %** |

Si pruebas cincuenta ideas y pocas son buenas, casi la mitad de tus hallazgos con p < 0,05 serán espejismos. Y los que salen con 0,04 son peores que el promedio.

**Mirar todos los días.** Sin ningún efecto real, quien espera al final se equivoca 5 % de las veces. Quien mira a diario y para en cuanto ve p < 0,05, **28 %**.

**La unidad equivocada.** Seis cuotas por cliente contadas como seis casos independientes: las falsas alarmas suben de 5 % a **15 %**. Agregar por cliente lo arregla.

## En Python

```python
import numpy as np
from scipy import stats
rng = np.random.default_rng(3)

# 1. ¿Difiere la mora de dos canales? Agencia: 210 malos de 5 000. Digital: 268 de 5 200
def dos_tasas(m1, n1, m2, n2):
    p1, p2 = m1/n1, m2/n2; p = (m1 + m2)/(n1 + n2)
    z = (p2 - p1)/np.sqrt(p*(1 - p)*(1/n1 + 1/n2)); ee = np.sqrt(p1*(1 - p1)/n1 + p2*(1 - p2)/n2)
    return p2 - p1, z, 2*stats.norm.sf(abs(z)), (p2 - p1 - 1.96*ee, p2 - p1 + 1.96*ee)
d, z, p, ic = dos_tasas(210, 5000, 268, 5200)
print(f"agencia {210/5000:.2%}, digital {268/5200:.2%}: diferencia {d:.2%} [{ic[0]:.2%} a {ic[1]:.2%}], "
      f"z = {z:.2f}, p = {p:.3f}")
T = np.array([[210, 4790], [268, 4932]]); chi, pc, _, _ = stats.chi2_contingency(T, correction=False)
print(f"ji cuadrado {chi:.2f} (z al cuadrado: {z**2:.2f}), p = {pc:.3f}")

# 2. Con mucha muestra, todo es significativo: misma diferencia mínima, distinto tamaño
for n in (5_000, 50_000, 500_000):
    d, z, p, ic = dos_tasas(.0500*n, n, .0512*n, n); print(f"n = {n:7,d} por grupo: +0,12 puntos, p = {p:.4f}")

# 3. Un p-valor no es la probabilidad de que la hipótesis nula sea cierta
def estudios(real, n=2000, k=20_000, base=.05, efecto=.015):
    """k estudios; en una fracción 'real' el efecto existe. ¿Cuántos «significativos» son falsos?"""
    hay = rng.random(k) < real; a = rng.binomial(n, base, k)/n; b = rng.binomial(n, base + efecto*hay, k)/n
    q = (a + b)/2; p = 2*stats.norm.sf(np.abs(b - a)/np.sqrt(2*q*(1 - q)/n)); s = p < .05
    return (s & ~hay).sum()/s.sum(), s[hay].mean(), np.mean(~hay[(p > .03) & (p < .05)])
for r in (.5, .1):
    f, pot, c = estudios(r)
    print(f"si {r:.0%} de las ideas sirve: {f:.0%} de lo «significativo» es falso (potencia {pot:.0%}); "
          f"con p entre 0,03 y 0,05, {c:.0%}")

# 4. Mirar todos los días y parar cuando sale p < 0,05 (no hay ningún efecto)
def espia(dias, por_dia=200, k=4000):
    a = rng.binomial(por_dia, .05, (k, dias)).cumsum(1); b = rng.binomial(por_dia, .05, (k, dias)).cumsum(1)
    n = por_dia*np.arange(1, dias + 1); q = (a + b)/2/n; return np.abs(a - b)/n/np.sqrt(2*q*(1 - q)/n) > 1.96
E = espia(30)
print(f"falsas alarmas mirando solo al final {E[:, -1].mean():.0%}; mirando cada día {E.any(1).mean():.0%}")

# 5. Clientes repetidos: 1 000 clientes con 6 cuotas cada uno, tratadas como 6 000 filas
def repetidos(k=3000, c=500, m=6, rho=.4):       # rho: cuánto se parecen las cuotas de un mismo cliente
    r = np.zeros((k, 2))
    grupo = lambda: np.sqrt(rho)*rng.normal(size=(c, 1)) + np.sqrt(1 - rho)*rng.normal(size=(c, m)) > 1.4
    for i in range(k):
        a, b = grupo(), grupo(); r[i, 0] = dos_tasas(a.sum(), a.size, b.sum(), b.size)[2] < .05
        r[i, 1] = stats.ttest_ind(a.mean(1), b.mean(1)).pvalue < .05
    return r.mean(0)
f = repetidos(); print(f"sin efecto real, por filas {f[0]:.0%} de falsas alarmas; por cliente {f[1]:.0%}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Independencia.** El supuesto que más se rompe: clientes repetidos, días seguidos, agencias. Agrega o usa errores por grupo (tema 3.14).
- **Pocos eventos.** Con menos de 5 malos esperados en una celda usa la prueba exacta de Fisher.
- **Normalidad.** Con cientos de casos la media se comporta bien aunque los datos no. Con 12, mira el gráfico.
- **p = 0,051.** No es distinto de 0,049. Reporta el intervalo y deja que hable.
- **No significativo no es igual.** Puede faltar muestra. Para afirmar que son iguales existe la prueba de equivalencia (tema 3.12).

## Comparación con alternativas

| Enfoque | Responde |
|---|---|
| p-valor | ¿es raro si no pasa nada? |
| **Intervalo de confianza** | ¿cuánto puede ser? |
| Tamaño de efecto | ¿importa? |
| Bayesiano (5.1) | ¿qué tan probable es, con lo que sabía? |
| Permutación (3.7) | lo mismo que p, sin fórmula |
| Validación en datos nuevos | ¿se repite? |

## En minería y cemento

- **¿El aditivo nuevo muele mejor?** Las muestras de la misma hora no son independientes. La unidad es el turno.
- **¿Dos laboratorios miden igual?** Prueba pareada sobre las mismas muestras, no dos grupos sueltos.
- **Muchas variables contra la recuperación.** Con 200 señales, diez saldrán significativas por azar. Tema 3.12.

## En banca

- **Validación de modelos.** Una prueba binomial por tramo de PD tiene la misma debilidad: con carteras enormes rechaza por diferencias sin importancia y con carteras chicas no rechaza nada. Acompáñala siempre del intervalo y del efecto en provisión.
- **Independencia de los defaults.** En una crisis caen juntos. La binomial supone que no, así que exagera la evidencia (tema 10.10).
- **Comité.** Nadie pregunta por el p-valor. Preguntan «¿cuánto y qué hacemos?». Empieza por ahí.

## Errores comunes

1. **Leer el p-valor como la probabilidad de que la hipótesis nula sea cierta.**
2. **Concluir «son iguales»** porque p = 0,30.
3. **Probar muchas cosas y contar solo la que salió.**
4. **Parar cuando sale significativo.**
5. **Usar filas en vez de clientes.**
6. **Reportar p sin el efecto.**

## Práctica guiada

Contrasta si la tasa de mora de dos canales difiere y redacta la conclusión para un comité.

1. Rehaz a mano el z del ejemplo y compáralo con el código.
2. Cambia a 30 malos de 600 y 45 de 700. ¿Qué dice el intervalo?
3. En la simulación de miradas diarias, usa el umbral 2,8 en vez de 1,96. ¿Cuánto baja el error?
4. Agrega una variable de edad y compara canales dentro de cada grupo de edad.
5. Escribe el párrafo del comité en menos de 70 palabras, sin «significativo».

Quedó bien si alguien de negocio puede decidir leyendo solo ese párrafo.

## Preguntas de entrevista técnica

**1. ¿Qué es un p-valor?** La probabilidad de ver algo tan extremo o más si la hipótesis nula fuera cierta. No es la probabilidad de la hipótesis.

**2. p = 0,03. ¿Lanzas el cambio?** Miro el tamaño del efecto, el intervalo, si estaba planeado, cuántas cosas se probaron y qué cuesta equivocarse.

**3. ¿Cuándo usas ji cuadrado y cuándo t?** Ji cuadrado para conteos en categorías; t para comparar medias. En dos proporciones, ji cuadrado y z son la misma prueba.

**4. ¿Qué es p-hacking?** Probar variantes hasta que una dé p < 0,05 y contar solo esa. Se evita fijando el plan antes y reportando todo lo probado.

## Dónde profundizar en tu cuaderno

- *37 - Theory of Statistics (1995) - Mark J. Schervish*, en tu cuaderno 03: por su título, para el marco formal y el lema de Neyman-Pearson.
- Conviene agregar: Wasserstein y Lazar, *The ASA Statement on p-Values* (2016), un documento corto y claro.

## Comprueba que lo entendiste

1. Calcula z para 40 malos de 1 000 contra 55 de 1 000.
2. ¿Por qué con una idea poco plausible p = 0,04 convence menos?
3. Tu analista dice «no hubo diferencia, p = 0,4» con 200 casos. ¿Qué le pides?
