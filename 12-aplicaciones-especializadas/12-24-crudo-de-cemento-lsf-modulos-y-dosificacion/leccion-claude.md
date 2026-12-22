# Crudo de cemento: LSF, módulos y dosificación

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Dosificar el crudo es resolver una mezcla para que la química salga igual aunque la cantera cambie todos los días. Se calcula con álgebra lineal, se abarata con programación lineal y se mantiene estable con control.

## Intuición

Una panadería recibe harina distinta cada mañana: a veces húmeda, a veces floja. El pan debe salir igual. El panadero prueba la masa y corrige con agua y sal. Si corrige demasiado, la siguiente masa sale mal hacia el otro lado.

El horno de cemento es más delicado que un horno de pan. Pide una proporción exacta de cal contra sílice, alúmina y hierro. Si falta cal, el cemento sale débil. Si sobra, queda cal libre y hay que quemar de más. La cantera, mientras tanto, no sabe de proporciones.

Por eso hay tres defensas: la pila que mezcla varios días de cantera, la dosificación que corrige cada hora y el silo que empareja lo que quedó.

## Definición formal

Con los óxidos en % del crudo:

- **LSF** (factor de saturación de cal) = 100·CaO / (2,8·SiO₂ + 1,18·Al₂O₃ + 0,65·Fe₂O₃). Cerca de 100, toda la cal puede combinarse. Se trabaja entre 92 y 98.
- **Módulo de sílice**, MS = SiO₂ / (Al₂O₃ + Fe₂O₃). Entre 2,3 y 2,8. Alto: menos fase líquida, más difícil de quemar.
- **Módulo de alúmina**, MA = Al₂O₃ / Fe₂O₃. Entre 1,3 y 2. Regula la viscosidad del líquido.

**Mezcla.** Si x son las fracciones y C la matriz de composiciones (óxidos por materiales), el crudo es C·x, con Σx = 1 y x ≥ 0.

**Factor de homogeneización** de una pila: H = desviación a la entrada / desviación a la salida.

## Desarrollo paso a paso

**Paso 1. Volver lineal un cociente.** LSF = 96 parece no lineal. Multiplica por el denominador:

CaO − 0,96·(2,8·SiO₂ + 1,18·Al₂O₃ + 0,65·Fe₂O₃) = 0

Eso ya es lineal en x. Lo mismo con los módulos.

**Paso 2. Contar ecuaciones.** Tres módulos más «suma 1» son cuatro ecuaciones. Con cuatro materiales hay una solución única. Con tres materiales solo puedes fijar dos módulos.

**Paso 3. Pasar a rangos.** Si aceptas 95 ≤ LSF ≤ 97 aparece holgura, y con ella la opción de elegir la mezcla más barata. Es un programa lineal.

**Paso 4. Corregir la ceniza.** El carbón deja ceniza rica en sílice y alúmina que entra al clínker. El LSF del crudo se apunta más alto que el del clínker para compensar.

**Paso 5. Controlar con retraso.** El análisis llega tarde. Si corriges el 100 % de un error que ya cambió, sumas tu corrección al cambio natural. Con retraso d y corrección fuerte, el lazo oscila. Se corrige una fracción.

**Paso 6. Adelantarse.** Un analizador sobre la faja mide el material antes de mezclarlo. Deja de ser corregir y pasa a ser calcular la receta correcta para lo que viene.

## Ejemplo resuelto con números

| Material | CaO | SiO₂ | Al₂O₃ | Fe₂O₃ | S/ por t |
|---|---|---|---|---|---|
| Caliza | 50,0 | 5,0 | 1,2 | 0,6 | 12 |
| Arcilla | 3,0 | 60,0 | 17,0 | 7,0 | 15 |
| Arena | 0,5 | 92,0 | 3,0 | 1,5 | 38 |
| Hierro | 1,0 | 8,0 | 3,0 | 82,0 | 160 |

**Exacta** (LSF 96, MS 2,5, MA 1,5): 84,06 % caliza, 13,16 % arcilla, 1,85 % arena, 0,93 % hierro. Cuesta S/ 14,26 por tonelada.

**Más barata dentro de rangos:** 83,79 %, 15,52 %, 0 % y 0,69 %. Cuesta S/ 13,49 y queda en LSF 97, MS 2,33 y MA 1,70. El programa se fue a tres esquinas a la vez. Ahorra S/ 0,77 por tonelada y elimina la arena, pero deja cero margen: cualquier variación saca al crudo del rango. **Lo óptimo en el papel es frágil en la faja.**

**Sensibilidad.** Un punto más de caliza sube el LSF 5,4 puntos. Por eso la balanza de caliza necesita estar bien calibrada.

**Ocho semanas con caliza variable y laboratorio con dos horas de retraso:**

| Estrategia | Desviación del LSF | Fuera de 96 ± 2 | Mueve la receta |
|---|---|---|---|
| Sin corregir | 3,25 | 51 % | no |
| Corrige todo | **4,86** | **66 %** | 0,72 puntos por hora |
| Corrige la mitad | 1,97 | 32 % | 0,15 |
| Corrige un cuarto | 2,06 | 33 % | 0,08 |
| Analizador en faja | 0,85 | 2 % | receta nueva cada hora |

Corregir todo es peor que no hacer nada. Corregir un cuarto logra casi lo mismo que la mitad moviendo la mitad. Y ninguna regla con laboratorio tardío se acerca a medir antes de mezclar.

**La pila.** Con 200 capas la desviación baja de 1,70 a 0,05.

## En Python

```python
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(5)

#             caliza arcilla arena hierro
C = np.array([[50.0,  3.0,  0.5,  1.0],      # CaO
              [ 5.0, 60.0, 92.0,  8.0],      # SiO2
              [ 1.2, 17.0,  3.0,  3.0],      # Al2O3
              [ 0.6,  7.0,  1.5, 82.0]])     # Fe2O3
costo = np.array([12, 15, 38, 160.0])        # S/ por tonelada
def modulos(x, C=C):
    ca, si, al, fe = C @ x
    return 100 * ca / (2.8 * si + 1.18 * al + 0.65 * fe), si / (al + fe), al / fe

# 1. Cuatro materiales, tres módulos exactos: un sistema de 4 x 4
def exacta(lsf, ms, ma, C=C):
    A = np.array([C[0] - lsf / 100 * (2.8 * C[1] + 1.18 * C[2] + 0.65 * C[3]),
                  C[1] - ms * (C[2] + C[3]), C[2] - ma * C[3], np.ones(4)])
    return np.linalg.solve(A, [0, 0, 0, 1])
x = exacta(96, 2.5, 1.5)
print("mezcla exacta %", (100 * x).round(2), "costo", round(costo @ x, 2),
      "| módulos", np.round(modulos(x), 2))

# 2. Con rangos en vez de puntos: programa lineal
L = lambda k: 2.8 * C[1] + 1.18 * C[2] + 0.65 * C[3]
A = [-(C[0] - .95 * L(0)), C[0] - .97 * L(0), -(C[1] - 2.3 * (C[2] + C[3])), C[1] - 2.7 * (C[2] + C[3]),
     -(C[2] - 1.3 * C[3]), C[2] - 1.7 * C[3]]
r = linprog(costo, A_ub=A, b_ub=np.zeros(6), A_eq=[np.ones(4)], b_eq=[1], bounds=(0, 1))
print("más barata %   ", (100 * r.x).round(2), "costo", round(r.fun, 2),
      "| módulos", np.round(modulos(r.x), 2))

# 3. Ocho semanas: la caliza varía y el resultado del laboratorio llega dos horas después
n = 24 * 7 * 8
def ar(phi, sd):
    v, e = np.zeros(n), rng.normal(0, sd * np.sqrt(1 - phi**2), n)
    for i in range(1, n):
        v[i] = phi * v[i - 1] + e[i]
    return v
dca, dsi = ar(.9, .7), ar(.9, .5)
GAN = (modulos(x + np.array([.01, -.0085, -.0015, 0]))[0] - 96)        # efecto de 1 punto de caliza
print(f"un punto de caliza mueve el LSF {GAN:.1f} puntos")
def corre(k=0.0, adelanta=False):
    y, u, lab, mov = np.zeros(n), 0.0, [96.0, 96.0], 0.0   # u: puntos de caliza que se agregan
    for i in range(n):
        Ci = C.copy(); Ci[0, 0] += dca[i]; Ci[1, 0] += dsi[i]
        if adelanta:                                       # analizador en faja: corrige antes de mezclar
            Cm = C.copy(); Cm[0, 0] += dca[i] + rng.normal(0, .15)
            Cm[1, 0] += dsi[i] + rng.normal(0, .15)
            m = exacta(96, 2.5, 1.5, Cm)
        else:
            d = -k * (lab[i] - 96) / GAN; u += d; mov += abs(d) / n
            m = x + np.array([u, -u * .85, -u * .15, 0]) / 100
        y[i] = modulos(m, Ci)[0]
        lab.append(y[i] + rng.normal(0, .5))               # se usa dos horas más tarde
    return y, mov
casos = {"sin corregir": corre(), "corrige todo": corre(1.0), "corrige la mitad": corre(.5),
         "corrige un cuarto": corre(.25), "analizador en faja": corre(adelanta=True)}
for nombre, (y, mov) in casos.items():
    print(f"{nombre:19s} LSF medio {y.mean():.1f}, desviación {y.std():.2f}, "
          f"fuera de 96 ± 2: {np.mean(abs(y - 96) > 2):.0%}, mueve {mov:.2f} puntos por hora")

# 4. Pila de prehomogeneización: capas horizontales, recuperación en cortes
capas = 50 + np.repeat(rng.normal(0, 1.5, 100), 4)         # 400 capas, la cantera cambia cada 4
for N in (50, 200, 400):
    cortes = np.array([(capas[:N] + rng.normal(0, .8, N)).mean() for _ in range(300)])
    print(f"{N} capas: desviación de entrada {np.hypot(1.5, .8):.2f}, de salida {cortes.std():.2f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Los materiales son cuatro composiciones fijas.** Son cuatro distribuciones. Actualiza C con muestras recientes y usa su variación para dejar margen en el programa lineal.
- **Las balanzas dosifican lo que dicen.** Un sesgo de 2 % en la caliza mueve el LSF cerca de 9 puntos. Contrasta consumo contra inventario.
- **Base seca.** La arcilla puede traer 15 % de agua. Dosifica en húmedo, calcula en seco.
- **Capas independientes.** La pila mezcla bien lo que cambia rápido. Una veta que dura una semana pasa entera.
- **Elementos menores.** Magnesio, álcalis, azufre y cloro también tienen límites. Agrégalos como restricciones.

## Comparación con alternativas

| Método | Conviene cuando |
|---|---|
| Ecuaciones exactas | receta base, comprobar a mano |
| Programa lineal | varios materiales y costos distintos |
| Lineal con margen o estocástico | composiciones muy variables |
| Corrección parcial con laboratorio | no hay analizador en línea |
| Control predictivo con analizador | variación rápida, silo pequeño |

## En minería y cemento

- **Dónde se usa el control predictivo.** Una revisión sobre IA y energía en cemento lo describe justo en la mezcla de crudo y en la molienda ([Sustainability, 2024](https://doi.org/10.3390/su16114798)).
- **Efecto en el horno.** Bajar la variación del LSF permite acercar el objetivo de cal libre a su límite (tema 12.25). El ahorro de la dosificación se cobra en el horno.
- **Plan de cantera.** La mejor corrección es no necesitarla: secuenciar frentes de alta y baja ley para que la pila reciba un promedio estable (tema 12.18).
- **En una concentradora** la mezcla de minerales por dureza y ley se plantea igual, con el tonelaje del molino como restricción.

## En banca

Una cartera de inversiones con límites por sector y calificación es la misma matriz: activos en lugar de materiales y límites en lugar de módulos. La lección de la esquina también vale. El portafolio óptimo que toca tres límites a la vez incumple con el primer movimiento de mercado.

## Errores comunes

1. **Corregir cada muestra por completo** y hacer oscilar el LSF.
2. **Olvidar la ceniza del combustible.**
3. **Calcular con óxidos en base distinta** (calcinada contra sin calcinar).
4. **Entregar el óptimo sin margen.**
5. **Mirar solo el promedio.** Un LSF medio de 96 puede venir de 90 y 102.
6. **Culpar al operador** cuando la causa es el retraso del laboratorio.

## Práctica guiada

Dosifica cuatro materias primas con química variable y compara control fijo, proporcional y óptimo.

1. Comprueba a mano el LSF de la mezcla exacta con los óxidos de la tabla.
2. Agrega MgO (2 % en la caliza, máximo 2,2 % en el crudo) y mira si la solución cambia.
3. Prueba retrasos de 1, 2 y 4 horas. Para cada uno busca la fracción de corrección que da menor desviación.
4. En el programa lineal, exige que se cumpla con la composición en tres escenarios a la vez. ¿Cuánto sube el costo?
5. Dibuja LSF y movimientos de la receta de las cinco estrategias.

Quedó bien si puedes decir cuánto cuesta por tonelada el margen que evita salirse del rango.

## Preguntas de entrevista técnica

**1. ¿Qué pasa si el LSF del crudo es 102?** Hay más cal de la que puede combinarse. Quedará cal libre aunque quemes más.

**2. ¿Por qué necesitas un material por cada módulo más uno?** Porque cada objetivo es una ecuación y la suma igual a uno es otra. Con menos materiales no hay grados de libertad.

**3. El LSF oscila con un periodo de unas cuatro horas. ¿Qué sospechas?** Un lazo con corrección excesiva para su retraso. Bajo la ganancia antes de buscar otra causa.

**4. ¿Analizador en faja o más muestras de laboratorio?** Si la variación es rápida y el silo es chico, el analizador: actúa antes de mezclar. Más muestras tardías siguen siendo tardías.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Taylor, *Cement Chemistry*, y Alsop, *Cement Plant Operations Handbook*.
- El sistema lineal está en el tema 1.2 y la programación lineal en el 1.15.

## Comprueba que lo entendiste

1. Con LSF exacto de 96 y un punto más de caliza, ¿en qué valor queda? ¿Y si la balanza marca 1 % de menos?
2. ¿Por qué la solución barata usa cero arena? ¿Qué restricción tendría que apretar para que vuelva?
3. Deduce la forma lineal de la restricción MS ≥ 2,3.
