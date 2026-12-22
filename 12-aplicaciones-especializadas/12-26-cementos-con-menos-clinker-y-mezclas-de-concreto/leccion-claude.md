# Cementos con menos clínker y mezclas de concreto

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

Casi todo el CO₂ del cemento está en el clínker, así que la forma más directa de bajarlo es usar menos. El problema es encontrar la mezcla que lo reemplace sin perder resistencia, cuando cada ensayo tarda 28 días.

## Intuición

Estás ajustando una receta de pan y cada horneada tarda un mes en enfriarse. No puedes probar todas las combinaciones. Tienes que elegir la siguiente prueba con cuidado: una que parezca buena según lo que ya sabes, o una que te enseñe algo de una zona que no conoces.

Eso es la optimización bayesiana. Con pocas pruebas arma un mapa de «cuánto espero» y «cuánto ignoro», y elige el punto con mejor combinación de ambas cosas.

En cemento hay además una sorpresa agradable: arcilla calcinada y caliza, juntas, reaccionan entre sí y rinden más que cada una por su lado. Una búsqueda de a una variable no la encuentra. Una que mueva varias a la vez, sí.

## Definición formal

**Factor clínker:** toneladas de clínker por tonelada de cemento.

**CO₂ del cemento** ≈ Σ (fracción × factor de emisión). Valores ilustrativos en kg de CO₂ por tonelada: clínker 830, arcilla calcinada 270, caliza molida 10, yeso 10.

**De los 830 del clínker,** alrededor de 60 % sale de la caliza al descarbonatarse y el resto del combustible. La primera parte no se reduce con eficiencia: solo con menos clínker o con captura.

**Adiciones.** Puzolana natural, escoria, ceniza volante, arcilla calcinada, caliza. Una mezcla conocida es LC3: 50 % clínker, 30 % arcilla calcinada, 15 % caliza y 5 % yeso.

**Optimización bayesiana.** Un proceso gaussiano da media μ(x) e incertidumbre s(x). Se elige el siguiente ensayo maximizando una función de adquisición. Con una exigencia de resistencia:

mejora esperada de CO₂ × P(resistencia ≥ exigencia)

**Frontera de Pareto.** Mezclas en las que no se puede bajar el CO₂ sin perder resistencia o subir el costo.

## Desarrollo paso a paso

**Paso 1. Escribir objetivo y restricciones.** Minimizar CO₂ (o costo) con resistencia a 28 días sobre la norma, resistencia a 1 día suficiente para desencofrar, trabajabilidad y límites de cada adición.

**Paso 2. Ensayos iniciales.** Ocho a doce mezclas repartidas en el espacio (tema 3.6). Repite una para medir el error del ensayo.

**Paso 3. Ajustar el modelo.** Un proceso gaussiano funciona bien con 20 a 100 datos y da su incertidumbre (tema 5.8).

**Paso 4. Elegir la siguiente.** La función de adquisición premia menos CO₂ y descuenta el riesgo de no cumplir.

**Paso 5. No esperar 28 días para cada una.** Se ensayan tandas de 4 a 6 mezclas y se usa la resistencia a 3 y 7 días como señal temprana.

**Paso 6. Confirmar.** La mezcla ganadora se ganó el puesto en parte por suerte. Se repite al menos tres veces antes de creerle.

**Paso 7. Probar durabilidad.** Resistencia no es todo: carbonatación, cloruros, sulfatos y retracción pueden descartar una mezcla fuerte.

## Ejemplo resuelto con números

**CO₂ a mano para LC3:** 0,50 · 830 + 0,30 · 270 + 0,15 · 10 + 0,05 · 10 = 415 + 81 + 1,5 + 0,5 = **498 kg/t**.

| Cemento | Factor clínker | CO₂ | Resistencia simulada |
|---|---|---|---|
| Portland | 0,95 | 789 | 54,1 MPa |
| Con 30 % de puzolana | 0,65 | 544 | sin dato |
| LC3 | 0,50 | 498 | 53,8 MPa |

LC3 emite 37 % menos con la misma resistencia en la simulación.

**Buscar una mezcla que llegue a 42,5 MPa con el menor CO₂**, con 25 ensayos y error de 1,5 MPa. Promedio de 20 búsquedas:

| Búsqueda | CO₂ | Menos que Portland | Cumple de verdad |
|---|---|---|---|
| Al azar | 481 | 39 % | 95 % |
| Bayesiana | 430 | 46 % | **80 %** |

1. Con los mismos 25 ensayos la bayesiana ahorra 51 kg más por tonelada.
2. Mira la última columna. **Una de cada cinco veces la mezcla elegida no cumple en realidad.** Trabaja pegada al límite y a veces la eligió un ensayo con suerte. Por eso existe el paso 6.
3. Una solución típica: 40 % clínker, 31 % arcilla, 24 % caliza, finura de 433 m²/kg, 42,9 MPa. Está a 0,4 MPa del límite: demasiado justa para producir.

## En Python

```python
import warnings
import numpy as np
from scipy.stats import norm
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import ConstantKernel as C, Matern, WhiteKernel
warnings.filterwarnings("ignore")                                # avisos de límites del núcleo
rng = np.random.default_rng(7)

# 1. CO2 de un cemento, kg por tonelada: clínker, arcilla calcinada, caliza y yeso (valores ilustrativos)
CO2 = np.array([830, 270, 10, 10.0])
for n, m in (("Portland", [.95, 0, 0, .05]), ("con 30 % de puzolana", [.65, 0, .0, .05]),
             ("LC3-50", [.50, .30, .15, .05])):
    extra = .30 * 15 if n[0] == "c" else 0                       # la puzolana natural solo se muele
    print(f"{n:21s} factor clínker {m[0]:.2f}, {CO2 @ np.array(m) + extra:.0f} kg CO2/t")

# 2. La «realidad» que no conocemos: resistencia a 28 días según la mezcla (MPa)
def resistencia(x, ruido=0.0):
    ck, arc, cal, fin = np.atleast_2d(x).T                       # fracciones y finura en m2/kg / 100
    sinergia = 68 * np.minimum(arc, 2.2 * cal)          # arcilla y caliza se ayudan 2 a 1
    relleno = 45 * np.maximum(cal - .5 * arc, 0)                 # la caliza que sobra solo diluye
    fino = 5 * (fin - 3.8) - .75 * (fin - 3.8)**2
    f = 57 * ck + sinergia - relleno - 160 * np.maximum(arc - .32, 0) + fino
    return f + rng.normal(0, ruido, len(f))
def azar(n):                                                     # 5 % de yeso fijo; el resto suma 95 %
    d = rng.dirichlet([4, 2, 1.2], n * 3) * .95
    d = d[(d[:, 0] > .40) & (d[:, 1] < .42)][:n]
    return np.c_[d, rng.uniform(3.5, 6.0, len(d))]
co2 = lambda x: np.atleast_2d(x)[:, :3] @ CO2[:3] + .5 + 9 * (np.atleast_2d(x)[:, 3] - 3.5)
REQ, S = 42.5, 1.5                                               # exigencia a 28 días y error del ensayo

def busca(metodo, total=25, inicio=8):
    X = azar(inicio); y = resistencia(X, S)
    while len(y) < total:
        K = azar(1500)
        if metodo == "azar":
            x = K[0]
        else:
            Z = lambda q: (q - [.6, .2, .12, 4.7]) / [.12, .1, .08, .7]
            nucleo = C(1) * Matern([2, 2, 2, 2], (.5, 20), nu=2.5) + WhiteKernel(.05, (.005, .5))
            gp = GaussianProcessRegressor(nucleo, normalize_y=True, random_state=0).fit(Z(X), y)
            mu, s = gp.predict(Z(K), return_std=True)
            ok = y > REQ + S; mejor = co2(X[ok]).min() if ok.any() else 700
            x = K[np.argmax(np.maximum(mejor - co2(K), 0) * norm.cdf((mu - REQ - S) / s))]
        X = np.vstack([X, x]); y = np.r_[y, resistencia(x, S)]
    ok = y > REQ + S                                             # se acepta con un margen de un error de ensayo
    i = np.flatnonzero(ok)[np.argmin(co2(X[ok]))] if ok.any() else np.argmax(y)
    return co2(X[i])[0], resistencia(X[i])[0], X[i]
R = {m: [busca(m) for _ in range(20)] for m in ("azar", "bayesiana")}
base = co2([.95, 0, 0, 3.8])[0]
for m, r in R.items():
    c = np.mean([q[0] for q in r])
    print(f"búsqueda {m:9s}: CO2 {c:.0f} kg/t ({1 - c / base:.0%} menos), "
          f"cumple de verdad {np.mean([q[1] >= REQ for q in r]):.0%}")
x = R["bayesiana"][int(np.argmin([q[0] if q[1] >= REQ else 9e9 for q in R["bayesiana"]]))]
print("una buena mezcla: clínker, arcilla, caliza", x[2][:3].round(2),
      f"finura {x[2][3] * 100:.0f} m2/kg, {x[1]:.1f} MPa, {x[0]:.0f} kg CO2/t")
for n, q in (("Portland", [.95, 0, 0, 3.8]), ("LC3-50", [.50, .30, .15, 5.0])):
    print(f"{n}: {resistencia(q)[0]:.1f} MPa")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La materia prima es constante.** Una arcilla con 40 % de caolinita no es la de 70 %. Agrega la reactividad como variable o el modelo servirá para una sola cantera.
- **El error del ensayo es conocido.** Si lo subestimas, el modelo persigue ruido.
- **La superficie es suave.** Al cambiar de aditivo o de mezclador hay saltos. Trátalos como otra categoría.
- **No se extrapola.** Fuera de la región ensayada la incertidumbre crece, y hay que hacerle caso.
- **Los factores de emisión son tuyos.** Los 830 kg dependen del combustible y del horno. Usa los de tu planta, con su límite de inventario escrito.

## Comparación con alternativas

| Método | Ensayos | Conviene cuando |
|---|---|---|
| Una variable a la vez | muchos | casi nunca: pierde interacciones |
| Diseño de mezclas y superficie de respuesta | 15 a 30 de una vez | pocos componentes, un solo ciclo |
| Optimización bayesiana | 20 a 60 por tandas | varios objetivos, ensayos caros |
| Modelo con miles de datos históricos | cero al inicio | hay historia limpia y variada |
| Termodinámica de hidratación | pocos | entender por qué, descartar mezclas |

## En minería y cemento

- **Meta, Amrize y la Universidad de Illinois** hallaron con optimización bayesiana una mezcla de concreto que gana resistencia 43 % más rápido, con 35 % menos carbono ([Engineering News-Record, 2025](https://www.enr.com/articles/61140-amrize-meta-partner-on-low-carbon-concrete-for-minnesota-data-center), nota de prensa). El modelo, BOxCrete, y sus datos son abiertos ([Engineering at Meta, 2026](https://engineering.fb.com/2026/03/30/data-center-engineering/ai-for-american-produced-cement-and-concrete/)): sirven para practicar.
- **Límite de los ensayos de rutina.** Un estudio con cementos de varios productores examina hasta dónde se puede predecir el desempeño con la caracterización habitual ([arXiv, 2026](https://arxiv.org/pdf/2607.22512), sin revisión de pares).
- **Perú.** Hay puzolanas naturales y norma para cementos adicionados. Revisa los límites vigentes de cada tipo antes de proponer una mezcla [verificar NTP vigente].

## En banca

Buscar la mejor política de crédito con experimentos caros se parece: cada prueba tarda 12 meses en madurar. Se prueban varios cortes a la vez, se usa la mora a 3 meses como señal temprana y se confirma antes de extender. El ganador también suele tener algo de suerte.

## Errores comunes

1. **Extrapolar a una adición que no estaba en los ensayos.**
2. **Anunciar la mezcla ganadora sin repetirla.**
3. **Optimizar solo la resistencia a 28 días** y descubrir que a un día no desencofra.
4. **Comparar CO₂ por tonelada de cemento** cuando el concreto lleva más cemento para compensar. Compara por m³ y por MPa.
5. **Olvidar la energía** de calcinar la arcilla y de moler más fino.
6. **Probar en laboratorio con arena y agua ideales.**

## Práctica guiada

Halla en 25 ensayos simulados una mezcla con 30 % menos CO₂ que cumpla la resistencia a 28 días.

1. Corre el código con exigencia de 52,5 MPa. ¿Sigue ganando la bayesiana?
2. Agrega costo por componente y dibuja la frontera entre costo y CO₂.
3. Elige por tandas de 5 en lugar de una por una.
4. Confirma: reensaya la ganadora tres veces y calcula cuántas veces cambia tu decisión.
5. Escribe la ficha de la mezcla: composición, rango permitido, riesgo y pruebas que faltan.

Quedó bien si tu ficha propone un margen sobre la norma y dice cuánto CO₂ cuesta ese margen.

## Preguntas de entrevista técnica

**1. ¿Por qué un proceso gaussiano y no boosting?** Con 25 datos necesito una incertidumbre razonable entre puntos. El boosting da un valor sin decir cuánto ignora.

**2. ¿Qué es explorar y explotar aquí?** Explorar es ensayar donde la incertidumbre es alta. Explotar es refinar cerca de la mejor mezcla. La función de adquisición reparte.

**3. ¿Por qué el mejor resultado suele empeorar al repetirlo?** Porque se eligió por ser el más alto, y eso favorece errores a favor. Es regreso a la media.

**4. ¿Cómo defenderías un cemento con 40 % de clínker ante un cliente?** Con resistencia a todas las edades, durabilidad, ensayos con sus agregados y un margen sobre la norma.

## Dónde profundizar en tu cuaderno

- Los temas 5.8 (procesos gaussianos), 5.9 (optimización bayesiana) y 3.6 (diseño de experimentos) son la base.
- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Hewlett y Liska, *Lea's Chemistry of Cement and Concrete*.

## Comprueba que lo entendiste

1. Calcula el CO₂ de un cemento con 70 % de clínker, 10 % de arcilla calcinada, 15 % de caliza y 5 % de yeso.
2. Si exiges que la mezcla cumpla en 95 % de los casos, ¿qué margen sobre 42,5 MPa pondrías con un error de 1,5?
3. ¿Qué cambiarías en la función de adquisición si un ensayo fallido costara diez veces más?
