# Programación lineal y entera

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Se escribe qué se decide, qué se quiere y qué no se puede pasar, todo con sumas y multiplicaciones por constantes. El solver entrega la mejor decisión y algo igual de valioso: cuánto vale aflojar cada límite.

## Intuición

Tienes 100 horas de molino y 70 de ensacado. Un producto deja más dinero pero come más molino. ¿Cuánto haces de cada uno?

Dibuja todas las combinaciones posibles: sale un polígono. La ganancia es una regla inclinada que deslizas hacia afuera. El último punto que toca antes de salirse es siempre una **esquina**. Por eso basta mirar esquinas, y de eso vive el método simplex.

Con decisiones de sí o no (abrir una cantera, encender un molino) el polígono se convierte en puntos sueltos. Ya no hay regla que deslizar con comodidad. El solver resuelve primero la versión sin esa exigencia, obtiene una cota («mejor que esto no puede ser») y va dividiendo el problema en casos.

## Definición formal

**Programa lineal:** minimizar cᵀx sujeto a A·x ≤ b, x ≥ 0.

**Dual:** cada restricción tiene un precio sombra λ. En el óptimo, el valor del primal es igual al del dual. λ dice cuánto mejora el objetivo por cada unidad extra del recurso, **mientras la solución no cambie de esquina**. Si una restricción sobra, su precio es cero (holgura complementaria).

**Programa entero mixto:** algunas variables son enteras o binarias.

**Brecha de optimalidad** = (mejor solución encontrada − cota)/mejor solución. Con brecha 0 % está probado que es óptima.

**Trucos de lógica con binarias y:**

- usar x solo si se abre: x ≤ M·y;
- mínimo si se usa: x ≥ m·y;
- a lo más dos de cuatro: y₁ + y₂ + y₃ + y₄ ≤ 2;
- si A entonces B: y_A ≤ y_B.

**Cocientes.** LSF ≥ 94 no es lineal, pero al multiplicar por el denominador sí lo es.

## Desarrollo paso a paso

**Paso 1. Variables con unidades.** «x = toneladas de caliza alta por tonelada de crudo». Si no puedes decir la unidad, el modelo está mal.

**Paso 2. Objetivo.** Una sola suma en soles. Si hay dos objetivos, pon uno como restricción.

**Paso 3. Restricciones.** Balances, capacidades, calidad, política. Escríbelas en palabras antes que en código.

**Paso 4. Resolver y revisar.** ¿La solución se puede ejecutar? Una dosis de 0,1 % no existe si la balanza parte de 0,5 %.

**Paso 5. Leer los precios sombra.** Ahí están los proyectos de mejora.

**Paso 6. Agregar enteras solo donde hacen falta.** Cada binaria encarece el cálculo.

**Paso 7. Ajustar las M.** La M debe ser el máximo real de x: la capacidad, no un millón.

**Paso 8. Fijar una brecha aceptable.** 1 % con datos que tienen 5 % de error es de sobra.

## Ejemplo resuelto con números

**A mano.** Maximizar 50x + 40y con 2x + y ≤ 100 (molino), x + y ≤ 70 (ensacado), x ≤ 45.

Esquinas: (0, 70) da 2 800; (45, 0) da 2 250; (45, 10) da 2 650; (30, 40) da **3 100**.

Precios sombra: 2λ₁ + λ₂ = 50 y λ₁ + λ₂ = 40 → λ₁ = 10, λ₂ = 30. Una hora más de ensacado vale S/ 30 y una de molino, S/ 10. El tope de x vale cero: sobra. Comprueba: 100·10 + 70·30 = 3 100.

**La mezcla de crudo.** Seis materiales, cinco óxidos, límites de módulos y de MgO:

| Material | Solo costo variable | Con cargo fijo y dosis mínima |
|---|---|---|
| Caliza alta | 13,9 % | 26,6 % |
| Caliza media | 20,8 % | **0** |
| Caliza marga | 64,5 % | 72,2 % |
| Arena | 0,1 % | 0,5 % |
| Mineral de hierro | 0,7 % | 0,7 % |
| Costo con cargos fijos | S/ 19,40 | **S/ 18,49** |

La primera solución es óptima para un problema mal planteado: olvida que mantener abierta una cantera cuesta. Las enteras cierran la caliza media y bajan 5 %.

**Qué límite conviene negociar:**

| Aflojar | Ahorro por tonelada |
|---|---|
| MgO de 1,5 a 1,6 % | **S/ 0,41** |
| LSF mínimo de 94 a 93 | S/ 0,07 |
| MS máximo de 2,6 a 2,7 | 0 |

Con 1,5 millones de toneladas de crudo al año, esa décima de MgO vale unos S/ 600 000. Es una conversación con calidad, no con el solver.

**El costo de una M perezosa.** Abrir canteras para abastecer 50 obras, el mismo problema escrito tres veces:

| M | Brecha inicial | Nodos |
|---|---|---|
| La capacidad real | 10 % | **11** |
| 10 mil | 70 % | 847 |
| Mil millones | 72 % | 810 |

La respuesta es la misma y el trabajo, 75 veces mayor. En problemas grandes eso separa «resuelto» de «sigue corriendo».

## En Python

```python
import numpy as np
from scipy.optimize import linprog, milp, LinearConstraint, Bounds

# 1. Dos productos, a mano y con el solver: máx 50x + 40y; molino 2x + y ≤ 100, ensacado x + y ≤ 70, x ≤ 45
r = linprog([-50, -40], A_ub=[[2, 1], [1, 1], [1, 0]], b_ub=[100, 70, 45])
print("solución", r.x, "valor", -r.fun, "precios sombra", -r.ineqlin.marginals)

# 2. Mezcla de crudo: % de óxidos, humedad aparte, costo en S/ por t puesta en planta
MAT = ["caliza alta", "caliza media", "caliza marga", "arcilla", "arena", "mineral de hierro"]
#            CaO   SiO2  Al2O3 Fe2O3 MgO
OX = np.array([[52.8, 2.6, 0.7, 0.4, 0.8], [46.0, 9.5, 2.6, 1.3, 2.3], [39.5, 17.8, 4.9, 2.2, 1.4],
               [3.5, 60.5, 17.0, 7.2, 1.9], [1.2, 91.0, 3.9, 1.6, 0.4], [2.0, 12.0, 3.5, 74.0, 0.9]])
COSTO = np.array([24., 13, 11, 16, 21, 95])
FIJO = np.array([1.6, 2.2, 1.3, 0.5, 0.3, 0.2])  # S/ por t de crudo por tener abierta la cantera
C, S, A, F, M = OX.T
def filas(lsf=(94, 97), ms=(2.3, 2.6), ma=(1.35, 1.7), mgo=1.5):
    """Los módulos son cocientes, pero al multiplicar por el denominador quedan lineales."""
    k = 2.8*S + 1.18*A + 0.65*F
    return np.array([lsf[0]*k - 100*C, 100*C - lsf[1]*k, ms[0]*(A + F) - S, S - ms[1]*(A + F), ma[0]*F - A,
                     A - ma[1]*F, M - mgo])      # todas ≤ 0 por cada unidad de mezcla
NOM = ["LSF mín", "LSF máx", "MS mín", "MS máx", "MA mín", "MA máx", "MgO máx"]
def mezcla(**kw): return linprog(COSTO, A_ub=filas(**kw), b_ub=np.zeros(7), A_eq=np.ones((1, 6)), b_eq=[1])
m = mezcla(); ver = lambda x: ", ".join(f"{q} {100*v:.1f}" for q, v in zip(MAT, x) if v > 1e-6)
print(f"mezcla (%): {ver(m.x)}; costo S/ {m.fun:.2f} por t")
print("límites que frenan:", [q for q, v in zip(NOM, m.ineqlin.marginals) if v < -1e-9])
for q, kw in [("MgO hasta 1,6", {"mgo": 1.6}), ("LSF desde 93", {"lsf": (93, 97)}),
              ("MS hasta 2,7", {"ms": (2.3, 2.7)})]:
    print(f"  aflojar {q}: {mezcla(**kw).fun - m.fun:+.2f} S/ por t")

# 3. Cargo fijo por abrir cada cantera y dosis mínima de 0,5 %: variables 0-1
def entera(minimo=0.005):
    I, Z, U = np.eye(6), np.zeros((7, 6)), np.r_[np.ones(6), np.zeros(6)]
    R = [LinearConstraint(np.c_[filas(), Z], -np.inf, 0), LinearConstraint(U, 1, 1),
         LinearConstraint(np.c_[I, -I], -np.inf, 0), LinearConstraint(np.c_[-I, minimo*I], -np.inf, 0)]
    return milp(np.r_[COSTO, FIJO], constraints=R, integrality=1 - U, bounds=Bounds(0, 1))
e = entera(); g = m.x > 1e-6
print(f"mezcla lineal con sus cargos fijos S/ {m.fun + FIJO[g].sum():.2f}")
print(f"con enteras S/ {e.fun:.2f}: {ver(e.x[:6])}")

# 4. El big-M: abrir canteras para abastecer 50 obras
def red(tipo, M=None, I=20, J=50, semilla=3):
    rng = np.random.default_rng(semilla); d = rng.uniform(20, 80, J); cap = rng.uniform(220, 420, I)
    p, q = rng.uniform(0, 100, (I, 2)), rng.uniform(0, 100, (J, 2)); f = rng.uniform(4000, 9000, I)
    c = np.sqrt(((p[:, None] - q[None])**2).sum(2)); n = I*J; X = np.arange(n).reshape(I, J)
    dem = np.zeros((J, n + I)); cp = np.zeros((I, n + I)); lig = []
    for j in range(J): dem[j, X[:, j]] = 1
    for i in range(I): cp[i, X[i]] = 1
    if tipo == "ajustado": cp[:, n:] = -np.diag(cap); ub = np.zeros(I)             # M = capacidad de la cantera
    elif tipo == "enorme": lig = [np.c_[cp[:, :n], -M*np.eye(I)]]; ub = cap
    R = [LinearConstraint(dem, d, d), LinearConstraint(cp, -np.inf, ub)]
    R += [LinearConstraint(L, -np.inf, 0) for L in lig]
    B = Bounds(0, np.r_[np.full(n, np.inf), np.ones(I)]); k = np.r_[c.ravel(), f]
    rel = milp(k, constraints=R, bounds=B).fun                   # sin exigir enteros: la primera cota
    s = milp(k, constraints=R, bounds=B, integrality=np.r_[np.zeros(n), np.ones(I)])
    return rel, s.fun, s.mip_node_count
for q, a in [("M = capacidad", ("ajustado",)), ("M = 10 mil", ("enorme", 1e4)), ("M = 1e9", ("enorme", 1e9))]:
    rel, op, nod = red(*a)
    print(f"{q:17s} cota inicial {rel:,.0f} · óptimo {op:,.0f} · brecha inicial {1 - rel/op:.0%} · nodos {nod}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Linealidad.** Un descuento por volumen o una curva de potencia se aproximan por tramos.
- **Datos exactos.** La solución vive en una esquina, así que pequeños errores de composición la sacan de especificación. Deja un margen en los módulos.
- **Problema infactible.** Agrega holguras con un costo alto y mira cuáles se usan: ahí está el conflicto.
- **Problema no acotado.** Falta una restricción física.
- **M enorme y tolerancia.** El solver acepta una binaria de 0,000001 como cero. Con M = 10⁹ eso deja pasar 1 000 unidades sin pagar el cargo.

## Comparación con alternativas

| Herramienta | Cuándo |
|---|---|
| Programación lineal | mezcla, transporte, flujos |
| Entera mixta | abrir, encender, secuenciar |
| Convexa (tema 1.10) | varianzas, penalidades cuadráticas |
| Programación dinámica (tema 12.8) | decisiones por etapas |
| Heurísticas | instancias enormes o reglas raras |
| Simulación (tema 12.10) | colas y azar; evalúa, no optimiza |

## En minería y cemento

- **Dosificación de crudo y de concreto:** se resuelve en milisegundos, cada vez que cambia un análisis. Tema 12.24.
- **Plan de mina:** qué bloque y en qué periodo, con precedencias. Es entera y grande (tema 12.18).
- **Despacho de flota:** el plan de flujos por turno es lineal (tema 12.7).
- **Molienda en horas baratas:** encender y apagar es entero; con un costo por arranque evitas planes imposibles (tema 12.30).

## En banca

Asignar ofertas a clientes con presupuesto, cartera con límites de concentración, cobertura de cajeros. El precio sombra del capital es la rentabilidad mínima que debe pedir un crédito. Y un tope regulatorio con precio alto es una señal para revisar la mezcla de productos.

## Errores comunes

1. **Elegir un big-M enorme:** debilita la relajación y crea inestabilidad numérica.
2. **Redondear la solución lineal** y creer que es la entera. Puede ser infactible o cara.
3. **Extrapolar un precio sombra** lejos del punto actual.
4. **Usar enteras para cantidades grandes.** 4 327 bolsas no necesitan ser enteras en el modelo.
5. **No revisar unidades:** toneladas húmedas con análisis en base seca.

## Práctica guiada

Optimiza una mezcla de crudo al mínimo costo, con límites de módulos y un cargo fijo por usar cada cantera.

1. Corre el código y duplica el costo de la caliza alta. ¿Se reabre la media?
2. Agrega un límite de álcalis y mira qué precio sombra aparece.
3. Impón «a lo más tres canteras de caliza o arcilla» con binarias.
4. Varía cada óxido ± su error y cuenta cuántas veces la mezcla sale de especificación.
5. Escribe un correo a calidad con el valor en soles de aflojar el MgO.

Quedó bien si el correo no menciona la palabra «dual».

## Preguntas de entrevista técnica

**1. ¿Por qué el óptimo está en una esquina?** Porque el objetivo es lineal: si un punto interior fuera óptimo, moverse en la dirección de mejora daría uno igual o mejor hasta topar con un borde.

**2. ¿Qué es la brecha de optimalidad?** La distancia entre lo mejor encontrado y la mejor cota. Dice cuánto podría faltar en el peor caso.

**3. ¿Cómo modelas un cargo fijo?** Con una binaria y x ≤ M·y, con M igual al máximo real de x.

**4. Tu modelo entero no termina. ¿Qué revisas?** Las M, la simetría entre variables iguales, restricciones que refuercen la relajación, y si de verdad necesito brecha cero.

## Dónde profundizar en tu cuaderno

- *58 - Matrix Analysis and Applications (2017) Xian-Da Zhang*, en tu cuaderno 01: por su título, para la base matricial, no para el tema en sí.
- Conviene agregar: Bertsimas y Tsitsiklis, *Introduction to Linear Optimization*, y Williams, *Model Building in Mathematical Programming*.

## Comprueba que lo entendiste

1. En el ejemplo a mano, ¿qué pasa con el valor si el molino sube a 104 horas?
2. Escribe con binarias: «si uso arcilla, no uso marga».
3. ¿Por qué un precio sombra de cero no significa que el recurso no importe?
