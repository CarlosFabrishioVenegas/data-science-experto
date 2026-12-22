# ANOVA y diseño de experimentos

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

ANOVA pregunta si las diferencias entre grupos son más grandes que el ruido dentro de ellos. El diseño decide, antes de gastar un sol, qué ensayos hacer para que esa pregunta tenga respuesta.

## Intuición

Quieres mejorar tu café. Cambias la molienda y sabe mejor. Otro día cambias la temperatura y no notas nada. Conclusión: la temperatura no importa. ¿Seguro? Quizá con molienda fina la temperatura importa mucho, y tú solo la probaste con molienda gruesa.

Mover una cosa por vez parece ordenado y es ciego a las **interacciones**. La alternativa es probar las combinaciones: fina con caliente, fina con tibia, gruesa con caliente, gruesa con tibia. Con las mismas cuatro tazas aprendes los dos efectos y si se hablan entre sí.

Y hay un segundo cuidado. Si preparas todas las tazas calientes en la mañana y las tibias en la tarde, no sabrás si te gustó la temperatura o la hora. Por eso se sortea el orden.

## Definición formal

**ANOVA de un factor.** Variación total = entre grupos + dentro de grupos.

F = [SC_entre/(k − 1)]/[SC_dentro/(N − k)]

Con F grande, las medias difieren más de lo que explica el ruido. Supone independencia, varianzas parecidas y residuos más o menos normales.

**Comparaciones múltiples.** Con 6 pares al 5 % cada uno, la chance de una falsa diferencia llega a 26 %. Tukey o Bonferroni la controlan.

**Factorial 2ᵏ.** Cada factor en dos niveles, codificados −1 y +1. El efecto de A es el promedio en + menos el promedio en −. La interacción AB usa la columna A·B.

**Fraccionado 2^(k−p).** Menos corridas a cambio de **confusión**: dos efectos comparten columna y no se pueden separar. La resolución dice qué se confunde con qué. Con resolución IV los efectos principales están limpios y las interacciones dobles se mezclan entre ellas.

**Bloques:** agrupar corridas parecidas (un día, un lote) y comparar dentro de cada bloque.

**Superficie de respuesta:** y = b₀ + Σbᵢxᵢ + Σbᵢᵢxᵢ² + Σbᵢⱼxᵢxⱼ. Se ajusta con un diseño central compuesto y se busca el óptimo.

## Desarrollo paso a paso

**Paso 1. Escribir la pregunta y la respuesta que se medirá,** con su error de ensayo.

**Paso 2. Listar factores.** Los que mueves, los que fijas y los que solo registras (humedad, turno, lote).

**Paso 3. Elegir niveles** lo bastante separados para que el efecto se note y dentro de lo seguro.

**Paso 4. Elegir el diseño por etapas.** Muchos factores: fraccionado para filtrar. Tres o cuatro: factorial. Cerca del óptimo: superficie de respuesta.

**Paso 5. Calcular réplicas** con el tamaño de efecto que te importa (tema 3.12).

**Paso 6. Aleatorizar el orden y bloquear** lo que cambia lento.

**Paso 7. Analizar:** efectos, gráfico de interacción, residuos.

**Paso 8. Confirmar** el punto elegido con dos o tres corridas nuevas.

## Ejemplo resuelto con números

**ANOVA a mano.** Residuo en 45 µm con tres aditivos, cuatro moliendas cada uno. Medias: 8,0, 6,9 y 7,5.

F = 12,1, con 2 y 9 grados de libertad, p = 0,003. Hay diferencias. ¿Cuáles? La mínima detectable con Bonferroni es 0,66. El primero y el segundo difieren en 1,1: sí. El segundo y el tercero, en 0,6: no alcanza.

**Factorial 2³:** aditivo (A), bolas (B) y tiempo (C) sobre el Blaine:

| A | B | C | Blaine |
|---|---|---|---|
| − | − | − | 2 900 |
| + | − | − | 3 040 |
| − | + | − | 3 060 |
| + | + | − | 3 380 |
| − | − | + | 3 210 |
| + | − | + | 3 330 |
| − | + | + | 3 390 |
| + | + | + | 3 690 |

Efecto de A = (3 040 + 3 380 + 3 330 + 3 690)/4 − (2 900 + 3 060 + 3 210 + 3 390)/4 = 3 360 − 3 140 = **220**.

Los demás: B = 260, C = 310, **AB = 90**, el resto casi cero. La interacción se lee así: con pocas bolas el aditivo aporta 130; con muchas, 310. Decir «el aditivo sube 220» esconde lo importante.

**Un factor a la vez contra factorial.** En un proceso donde los dos factores solo ayudan juntos, el método de uno por vez terminó en 2 930 en las mil repeticiones. El factorial llegó siempre a 3 130, con la misma cantidad de ensayos.

**¿Para qué sortear?** El molino sube 12 puntos de Blaine por corrida, sin que nadie lo sepa. El efecto verdadero del tiempo es 200:

| Orden de las 16 corridas | Efecto estimado |
|---|---|
| Estándar (primero todo el tiempo corto) | **296** ± 10 |
| Al azar | 200 ± 30 |
| Al azar dentro de dos bloques | 200 ± **18** |

El orden cómodo da un resultado preciso y falso. El sorteo da el correcto con más ruido, y el bloqueo recupera buena parte de esa precisión.

**La cuenta del fraccionado.** Ocho corridas para cuatro factores, con D = A·B·C. La columna AB resulta **idéntica** a la CD. Si AB tiene un efecto de 16, aparecerá como si fuera de CD. Es el precio de ahorrar la mitad.

## En Python

```python
import numpy as np
from itertools import product
from scipy.stats import f as F, t as tstud
rng = np.random.default_rng(10)

# 1. ANOVA de un factor a mano: residuo en 45 micras (%) con tres aditivos y cuatro moliendas cada uno
G = np.array([[8.1, 7.6, 8.4, 7.9], [7.0, 6.6, 7.3, 6.7], [7.4, 7.9, 7.2, 7.5]])
k, n = G.shape; ss_e = ((G.mean(1) - G.mean())**2).sum()*n; ss_d = ((G - G.mean(1, keepdims=True))**2).sum()
fo = (ss_e/(k - 1))/(ss_d/(k*n - k)); s = np.sqrt(ss_d/(k*n - k))
print(f"medias {G.mean(1)}, F = {fo:.1f}, p = {F.sf(fo, k - 1, k*n - k):.4f}")
lsd = tstud.ppf(1 - 0.05/3/2, k*n - k)*s*np.sqrt(2/n); print(f"diferencia mínima (Bonferroni): {lsd:.2f}")

# 2. Factorial 2³: aditivo (A), carga de bolas (B) y tiempo (C). Respuesta: Blaine
D = np.array(list(product([-1, 1], repeat=3)))[:, ::-1]          # orden estándar: A cambia más rápido
y = np.array([2900, 3040, 3060, 3380, 3210, 3330, 3390, 3690.])
COL = {"A": D[:, 0], "B": D[:, 1], "C": D[:, 2], "AB": D[:, 0]*D[:, 1], "AC": D[:, 0]*D[:, 2],
       "BC": D[:, 1]*D[:, 2], "ABC": D.prod(1)}
print("efectos:", {q: round(float(c @ y/4), 1) for q, c in COL.items()})
m = lambda a, b: y[(D[:, 0] == a) & (D[:, 1] == b)].mean()
print("efecto de A con B baja:", m(1, -1) - m(-1, -1), "· con B alta:", m(1, 1) - m(-1, 1))

# 3. Un factor a la vez contra factorial, en un proceso con interacción (se busca el máximo)
def planta(a, b, ruido=25): return 3000 + 40*a + 60*b + 90*a*b - 30*a*a - 30*b*b + rng.normal(0, ruido)
def uno_a_la_vez(rep=2):
    a = max((-1, 1), key=lambda q: np.mean([planta(q, -1) for _ in range(rep)]))
    b = max((-1, 1), key=lambda q: np.mean([planta(a, q) for _ in range(rep)])); return a, b
def factorial(rep=2):
    return max(product((-1, 1), repeat=2), key=lambda q: np.mean([planta(*q) for _ in range(rep)]))
for q, m in [("un factor a la vez", uno_a_la_vez), ("factorial", factorial)]:
    r = [m() for _ in range(1000)]
    print(f"{q:18s} encuentra la mejor combinación {np.mean([v == (1, 1) for v in r]):.0%} de las veces; "
          f"termina en {np.mean([planta(*v, 0) for v in r]):.0f}")

# 4. ¿Por qué se aleatoriza? El molino deriva 12 puntos de Blaine por corrida
def efecto_C(orden):                             # efecto verdadero del tiempo: 200
    d = np.repeat(D, 2, 0); z = 3000 + 100*d[:, 2] + rng.normal(0, 20, 16)
    pos = np.arange(16) if orden == "estándar" else rng.permutation(16)
    if orden == "bloques":                       # una réplica completa el primer día y la otra el segundo
        pos = np.zeros(16); pos[::2], pos[1::2] = rng.permutation(8), 8 + rng.permutation(8)
    z = z + 12*pos; return d[:, 2] @ z/8
for o in ("estándar", "al azar", "bloques"):
    v = [efecto_C(o) for _ in range(4000)]
    print(f"corridas en orden {o:9s} efecto {np.mean(v):.0f} ± {np.std(v):.0f}")

# 5. Fraccionado 2^(4-1) con D = ABC: 8 corridas para 4 factores
d4 = np.c_[D, D.prod(1)]; r = 100 + 5*d4[:, 0] + 8*d4[:, 0]*d4[:, 1]
cd = d4[:, 2]*d4[:, 3]
print("¿columna AB igual a CD?", np.array_equal(d4[:, 0]*d4[:, 1], cd), "· efecto que aparece en CD:", cd @ r/4)

# 6. Superficie de respuesta: diseño central compuesto en aditivo y tiempo, para el menor costo
al = np.sqrt(2); estrella = [(-al, 0), (al, 0), (0, -al), (0, al)]
X = np.array(list(product((-1, 1), repeat=2)) + estrella + [(0, 0)]*5)
costo = lambda a, t: 31 - 0.9*a - 0.6*t + 0.7*a*a + 0.9*t*t + 0.5*a*t
z = costo(X[:, 0], X[:, 1]) + rng.normal(0, 0.12, len(X))
M = np.c_[np.ones(len(X)), X, X**2, X.prod(1)]; b = np.linalg.lstsq(M, z, rcond=None)[0]
H = np.array([[2*b[3], b[5]], [b[5], 2*b[4]]]); op = -np.linalg.solve(H, b[1:3])
real = -np.linalg.solve([[1.4, 0.5], [0.5, 1.8]], [-0.9, -0.6])
print(f"óptimo estimado {op.round(2)}, real {real.round(2)}; costo S/ {costo(*op):.2f}, en el centro "
      f"{costo(0, 0):.2f}; curvaturas {np.linalg.eigvalsh(H).round(2)}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Varianzas distintas entre grupos.** Mira residuos contra ajustados. Usa Welch o una transformación.
- **Réplicas falsas.** Moler una vez y ensayar cuatro muestras no son cuatro réplicas, es una con cuatro lecturas.
- **Curvatura.** Un 2ᵏ solo ve rectas. Agrega tres puntos centrales: si su media se aparta, falta el término cuadrático.
- **Combinaciones imposibles o peligrosas.** Usa un diseño óptimo que las evite.
- **Factores difíciles de cambiar.** La temperatura del horno no se sortea cada hora. Usa parcelas divididas y analízalas como tales.

## Comparación con alternativas

| Enfoque | A favor | En contra |
|---|---|---|
| Datos históricos | gratis | todo se mueve junto |
| Un factor a la vez | fácil de explicar | ciego a interacciones |
| Factorial | limpio | crece como 2ᵏ |
| Fraccionado | barato | confusión |
| Superficie de respuesta | halla el óptimo | región pequeña |
| Bayesiana (5.9) | secuencial, pocas pruebas | menos explicación |

## En minería y cemento

- **Laboratorio metalúrgico:** colector, espumante, pH y finura en flotación. El factorial es la herramienta estándar y casi siempre aparece una interacción con el pH.
- **Molienda:** el aditivo se evalúa por la energía a igual finura, no por la finura a igual tiempo.
- **Concreto:** cemento, adición, agua y aditivo suman uno. Son diseños de **mezclas**, con reglas propias.
- **En planta** los bloques son días y el sorteo es por turnos (tema 4.15).

## En banca

Probar tasa, plazo y mensaje de una oferta es un factorial. Cambiar uno por mes confunde la oferta con la temporada. Y en validación de modelos, un factorial sobre semilla, muestra e hiperparámetros dice de dónde viene la variación del resultado.

## Errores comunes

1. **Variar un factor a la vez y perder las interacciones.**
2. **Correr en el orden de la tabla** porque es más cómodo.
3. **Confundir lecturas repetidas con réplicas.**
4. **Detenerse en F** sin decir qué grupos difieren ni cuánto.
5. **Olvidar la confusión** al presentar un fraccionado.
6. **Extrapolar la superficie** fuera de la región ensayada.

## Práctica guiada

Diseña un ensayo de molienda con dosis de aditivo, carga y tiempo, y optimízalo con superficie de respuesta.

1. Rehaz a mano los efectos B y AB del ejemplo y verifica con el código.
2. Agrega tres puntos centrales al 2³ y prueba si hay curvatura.
3. Diseña el fraccionado de cinco factores en ocho corridas y escribe su lista de confusiones.
4. Con la superficie del código, mueve el óptimo sujeto a un tiempo máximo de 0,1.
5. Escribe la hoja de campo: orden sorteado, bloques, qué registrar y qué hacer si una corrida falla.

Quedó bien si otra persona puede ejecutar tu hoja sin llamarte.

## Preguntas de entrevista técnica

**1. ¿Por qué se aleatoriza?** Para que lo que no controlo se reparta sin favorecer a ningún nivel. Convierte sesgo en ruido.

**2. ¿Por qué se bloquea?** Para quitar del error una fuente conocida de variación, como el día o el lote.

**3. ¿Qué es la confusión?** Dos efectos con la misma columna. El diseño no puede decir cuál actuó: decide el conocimiento del proceso o más corridas.

**4. ¿Por qué no hacer varias pruebas t en vez de ANOVA?** Porque se acumulan los falsos positivos y se desperdicia información sobre la varianza común.

## Dónde profundizar en tu cuaderno

- *37 - Theory of Statistics (1995) - Mark J. Schervish*, en tu cuaderno 03: por su título, para la teoría. No es un libro de diseño.
- Conviene agregar: Montgomery, *Design and Analysis of Experiments*, y Box, Hunter y Hunter, *Statistics for Experimenters*.

## Comprueba que lo entendiste

1. Calcula a mano el efecto de B en la tabla.
2. ¿Cuántas corridas tiene un 2^(6−2) y qué pierdes?
3. Solo puedes moler cuatro veces por día y necesitas ocho. ¿Cómo armas los bloques?
