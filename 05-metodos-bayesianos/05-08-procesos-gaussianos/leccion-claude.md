# Procesos gaussianos

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Un proceso gaussiano no aprende una curva: aprende cuánto se parecen dos puntos según la distancia que los separa. Con eso predice y, además, dice dónde no sabe.

## Intuición

Mides la temperatura a las 8 y a las 10. ¿Cuánto había a las 9? Apuestas por algo intermedio y con confianza, porque la temperatura no salta. ¿Y a las 3 de la mañana siguiente? Te encoges de hombros y dices «lo normal para la época».

Ese encogimiento de hombros es lo que casi ningún modelo sabe hacer. Una regresión extrapola la recta con toda seguridad. Un bosque repite el último valor que vio. Un proceso gaussiano abre los brazos: cerca de los datos la banda es angosta y lejos se ensancha hasta decir «no sé, vuelve a la media».

Lo único que tú decides es la regla de parecido, el **núcleo**. Los datos se encargan del resto.

## Definición formal

**Proceso gaussiano:** una colección de variables f(x) tal que cualquier grupo finito es normal multivariado. Se define por una media m(x) y un núcleo k(x, x′).

**Posterior con ruido σ²,** datos X, y y un punto nuevo x*:

- media = k*ᵀ·(K + σ²I)⁻¹·y
- varianza = k(x*, x*) − k*ᵀ·(K + σ²I)⁻¹·k*

La varianza no depende de y: se sabe cuánto se dudará **antes** de medir.

**Núcleos comunes** (r = distancia):

- exponencial cuadrático: s²·exp(−r²/2ℓ²), funciones muy lisas;
- Matérn 3/2: s²·(1 + √3·r/ℓ)·exp(−√3·r/ℓ), más ásperas, mejores para fenómenos físicos;
- periódico: exp(−2·sin²(πr/p)/ℓ²).

Sumar núcleos suma fenómenos; multiplicarlos los condiciona.

**Hiperparámetros** (ℓ, s, σ): se eligen maximizando la verosimilitud marginal, que premia el ajuste y castiga la complejidad sola.

**Costo:** n³ por la factorización. Con 5 000 puntos ya pesa.

**Parentesco:** kriging simple es un proceso gaussiano con media conocida. El variograma y el núcleo cuentan lo mismo: γ(h) = s² − k(h).

## Desarrollo paso a paso

**Paso 1. Escalar.** Resta la media, lleva cada entrada a un rango parecido.

**Paso 2. Elegir núcleo pensando.** ¿El fenómeno es liso? ¿Tiene ciclos? ¿Hay tendencia? Empieza con Matérn 5/2 o 3/2.

**Paso 3. Una escala por variable** (ARD). Una escala enorme significa que esa variable no importa.

**Paso 4. Ajustar hiperparámetros** desde varios puntos de partida: la verosimilitud tiene más de un máximo.

**Paso 5. Factorizar con Cholesky** y no invertir la matriz. Suma 10⁻⁸ a la diagonal si protesta.

**Paso 6. Verificar la incertidumbre.** ¿El 95 % de los puntos reservados cae dentro del intervalo de 95 %?

**Paso 7. Si n es grande,** usa puntos inductores (versiones dispersas) o vecinos cercanos.

## Ejemplo resuelto con números

**Tres puntos a mano.** Datos: f(0) = 0,5, f(1) = 1,0, f(3) = −0,2. Núcleo exponencial cuadrático con ℓ = 1, s = 1 y ruido 0,1. ¿Cuánto vale en x = 2?

- Parecido de 2 con cada dato: e⁻² = 0,135, e^(−0,5) = 0,607 y 0,607.
- Resolviendo con K salen los pesos −0,30, 0,71 y 0,51.
- Media = −0,30·0,5 + 0,71·1,0 + 0,51·(−0,2) = **0,46**. Desviación = **0,55**.
- En x = 6, lejos de todo: media 0,00 y desviación 1,00. No aprendió nada ahí y lo dice.

Fíjate en el peso negativo del punto 0. El dato en 1 ya lo tapa, y el modelo lo descuenta.

**Ley de un tajo** con 90 sondajes en 400 × 400 m:

| Núcleo | Alcance ℓ | Ruido hallado (real 0,05) | Error (RMSE) | Dentro del 95 % |
|---|---|---|---|---|
| Exponencial cuadrático | 35 m | 0,061 | 0,069 | 97 % |
| Matérn 3/2 | 39 m | 0,041 | 0,072 | 99 % |

Los datos salieron de un Matérn, y con 90 puntos **no alcanza para distinguirlos**. No pelees por el núcleo: pelea por más datos o por conocimiento del terreno.

**Dónde duda.** En el centro del tajo, 0,78 ± 0,07. En el borde, 0,66 ± 0,33. A 500 metros de distancia, 0,69 ± 0,33: volvió a la media con toda su incertidumbre. El próximo sondaje debería ir donde la desviación es mayor, en la esquina (0, 387).

**Combinar núcleos.** Una temperatura con ciclo diario y tendencia, pronosticada dos días:

| Núcleo | Error |
|---|---|
| Solo suave | 12,5 °C |
| Suave + periódico | **0,14 °C** |

El primero volvió a la media en cuanto se acabaron los datos. El segundo sabía que los días se repiten. Esa es la diferencia entre ajustar y extrapolar.

## En Python

```python
import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import minimize
rng = np.random.default_rng(3)

# 1. Posterior con tres puntos, a mano. Núcleo exponencial cuadrático, escala 1, ruido 0,1
rbf = lambda a, b, l=1.0, s=1.0: s**2*np.exp(-0.5*((a[:, None] - b[None])/l)**2)
x, y, q = np.array([0.0, 1.0, 3.0]), np.array([0.5, 1.0, -0.2]), np.array([2.0, 6.0])
K = rbf(x, x) + 0.1**2*np.eye(3); k = rbf(x, q); a = np.linalg.solve(K, y)
print("K =", K.round(3).tolist())
print("parecido de x = 2 con los datos", k[:, 0].round(3), "· pesos", np.linalg.solve(K, k[:, 0]).round(2))
v = 1 - np.sum(k*np.linalg.solve(K, k), axis=0)
print("en x = 2: media {:.2f}, desviación {:.2f} · en x = 6: {:.2f} y {:.2f}".format(
    *np.abs(np.c_[k.T @ a, np.sqrt(v)]).ravel()))

# 2. Ley de un tajo: superficie desconocida, 90 sondajes y núcleo Matérn 3/2 con hiperparámetros aprendidos
def dist(A, B): return np.sqrt(np.maximum(((A[:, None] - B[None])**2).sum(2), 0))
def matern(A, B, l, s): r = np.sqrt(3)*dist(A, B)/l; return s**2*(1 + r)*np.exp(-r)
def cuad(A, B, l, s): return s**2*np.exp(-0.5*(dist(A, B)/l)**2)
g = np.stack(np.meshgrid(np.arange(0, 400, 12.5), np.arange(0, 400, 12.5)), -1).reshape(-1, 2)
ley = 0.6 + np.linalg.cholesky(matern(g, g, 60, 0.2) + 1e-8*np.eye(len(g))) @ rng.normal(size=len(g))
i = rng.choice(len(g), 90, replace=False); otros = np.setdiff1d(np.arange(len(g)), i)
X, Y = g[i], ley[i] + rng.normal(0, 0.05, 90)
def nll(p, ker):                                 # menos el logaritmo de la verosimilitud marginal
    l, s, r = np.exp(p); C = cho_factor(ker(X, X, l, s) + r**2*np.eye(len(X)), lower=True); z = Y - Y.mean()
    return 0.5*z @ cho_solve(C, z) + np.log(np.diag(C[0])).sum() + 0.5*len(X)*np.log(2*np.pi)
def ajusta(ker):
    return min((minimize(nll, np.log([l, 0.2, 0.05]), args=(ker,), method="L-BFGS-B",
                bounds=[(1, 7), (-5, 2), (-5, 0)]) for l in (20, 60, 150)), key=lambda r: r.fun)
def predice(ker, p, Q):
    l, s, r = np.exp(p); C = cho_factor(ker(X, X, l, s) + r**2*np.eye(len(X)), lower=True); k = ker(X, Q, l, s)
    var = s**2 - (k*cho_solve(C, k)).sum(0)      # empieza en s² y baja con lo que enseñan los datos
    return Y.mean() + k.T @ cho_solve(C, Y - Y.mean()), np.sqrt(np.maximum(var, 0))
for q, ker in [("exponencial cuadrático", cuad), ("Matérn 3/2", matern)]:
    r = ajusta(ker); m, sd = predice(ker, r.x, g[otros]); e = ley[otros] - m; l, s, ru = np.exp(r.x)
    print(f"{q:23s} alcance {l:3.0f} m, amplitud {s:.2f}, ruido {ru:.3f} · log-verosimilitud {-r.fun:.1f} · "
          f"RMSE {np.sqrt(np.mean(e**2)):.3f} · dentro del 95 %: {np.mean(np.abs(e) < 1.96*sd):.0%}")

# 3. Lejos de los datos vuelve a la media, y el próximo sondaje va donde más se duda
m, sd = predice(matern, r.x, np.array([[200, 200], [430, 430], [900, 900.]]))
print("centro, borde y fuera del tajo:", [f"{a:.2f} ± {1.96*b:.2f}" for a, b in zip(m, sd)])
_, sd = predice(matern, r.x, g); print("próximo sondaje en", g[np.argmax(sd)], f"con desviación {sd.max():.2f}")

# 4. Combinar núcleos: tendencia lenta más ciclo diario en una temperatura
t, tn = np.arange(0, 10, 0.25), np.arange(10, 12, 0.25)
f = 60 + 0.8*t + 4*np.sin(2*np.pi*t) + rng.normal(0, 0.5, len(t))
per = lambda a, b: 16*np.exp(-2*np.sin(np.pi*np.abs(a[:, None] - b[None]))**2/1.0**2)
real = 60 + 0.8*tn + 4*np.sin(2*np.pi*tn)
for q, ker in [("solo suave", lambda a, b: rbf(a, b, 1.0, 6)),
               ("suave + periódico", lambda a, b: rbf(a, b, 8, 6) + per(a, b))]:
    p = f.mean() + ker(tn, t) @ np.linalg.solve(ker(t, t) + 0.25*np.eye(len(t)), f - f.mean())
    print(f"{q:18s} error a 2 días: {np.sqrt(np.mean((p - real)**2)):.2f} °C")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Ruido normal y parejo.** Con valores extremos el ajuste se tuerce. Transforma (logaritmo) o usa ruido t.
- **Estacionariedad.** El mismo alcance en todas partes. Si una zona es más variable, separa dominios.
- **Alcance pegado a un extremo.** Si ℓ sale igual al límite que pusiste, los datos no lo definen.
- **Muchas dimensiones.** Con más de 15 o 20 entradas todo queda lejos de todo y la predicción vuelve a la media.
- **Intervalos angostos de más.** Los hiperparámetros se tratan como conocidos. Con pocos datos, promedia sobre varios.

## Comparación con alternativas

| Modelo | Da incertidumbre | Datos | Extrapola |
|---|---|---|---|
| **Proceso gaussiano** | sí, natural | cientos a miles | según el núcleo |
| Boosting | con cuantiles | miles a millones | no |
| Regresión lineal | sí | pocos | en línea recta |
| Red neuronal | con trucos | muchos | mal |
| Kriging | sí | cientos | vuelve a la media |

## En minería y cemento

- **Es la base de la estimación de leyes** (tema 12.6), con otro nombre y otra tradición.
- **Dónde perforar, dónde muestrear.** El mapa de desviación convierte el presupuesto en metros bien puestos.
- **Diseño de mezclas** con pocas probetas caras: es el modelo detrás de la optimización bayesiana (tema 5.9).
- **Gemelos rápidos.** Si una simulación tarda una hora, un proceso gaussiano entrenado con 200 corridas responde al instante y dice cuándo no creerle.

## En banca

Curvas y superficies: interpolar una curva de tasas o una superficie de volatilidad con bandas. En validación, comparar un modelo contra un proceso gaussiano sencillo muestra si la forma funcional elegida deja algo afuera.

## Errores comunes

1. **Extrapolar lejos de los datos:** el proceso vuelve a la media y parece un pronóstico.
2. **Invertir la matriz** en vez de usar Cholesky.
3. **Un solo arranque** al ajustar hiperparámetros.
4. **Usar siempre el exponencial cuadrático,** que supone una lisura que pocas cosas tienen.
5. **Reportar la media y olvidar la banda,** que era la razón para usarlo.

## Práctica guiada

Interpola la ley de un tajo con un núcleo Matérn y mapea la incertidumbre.

1. Corre el código y dibuja dos mapas: media y desviación.
2. Agrega cinco sondajes donde la desviación es mayor. ¿Cuánto baja el error? Compáralo con cinco al azar.
3. Usa 30 sondajes en lugar de 90. ¿Qué le pasa al alcance estimado?
4. Implementa una escala distinta por dirección (este y norte).
5. Escribe una recomendación de perforación de cinco líneas para el geólogo.

Quedó bien si la recomendación menciona la incertidumbre en unidades de ley.

## Preguntas de entrevista técnica

**1. ¿Qué te da un proceso gaussiano que no te da un boosting?** Incertidumbre coherente con pocos datos y control explícito de la forma con el núcleo.

**2. ¿Cómo se eligen los hiperparámetros?** Maximizando la verosimilitud marginal, que equilibra ajuste y complejidad, y verificando la cobertura en datos nuevos.

**3. ¿Por qué cuesta n³?** Por factorizar la matriz de n × n. Se alivia con puntos inductores o aproximaciones por vecinos.

**4. ¿Qué relación tiene con kriging?** Es el mismo estimador. Kriging nació del variograma y el proceso gaussiano, de la covarianza y la verosimilitud.

## Dónde profundizar en tu cuaderno

- *02 - Bayesian Reasoning and Machine Learning (2011)* de David Barber, en tu cuaderno 05: por su título, para el marco bayesiano general.
- Conviene agregar: Rasmussen y Williams, *Gaussian Processes for Machine Learning*, de acceso libre.

## Comprueba que lo entendiste

1. ¿Qué pasa con la desviación en x = 2 si mides otra vez en x = 1?
2. ¿Cómo sería el núcleo de una demanda con ciclo diario, semanal y tendencia?
3. Tu alcance estimado es de 8 m y los sondajes están a 50 m. ¿Qué te está diciendo?
