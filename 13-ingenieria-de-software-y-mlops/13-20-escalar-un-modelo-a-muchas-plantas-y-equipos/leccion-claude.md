# Escalar un modelo a muchas plantas y equipos

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Un piloto demuestra que un modelo puede funcionar una vez. Escalar es otro problema: que cada planta nueva empiece con lo que ya aprendieron las demás, y que una sola persona pueda vigilar cientos de modelos.

## Intuición

Abres una segunda panadería. No sirve la receta exacta de la primera, porque el horno y la harina son otros. Tampoco empiezas de cero. Usas la receta conocida y la corriges con las primeras tandas.

Con cuatro tandas te fías casi todo de la receta. Con cien, de tu horno.

## Definición formal

Para la planta *p*:

y = β₀ₚ + β₁ₚ · dureza + β₂ₚ · finura + ruido

Tres formas de estimar los β:

- **Uno para todas:** los mismos β. Ignora que las plantas difieren.
- **Uno por planta:** β con sus datos nada más. Con pocos datos, inventa.
- **Intermedio (efectos por planta):** βₚ ~ Normal(μ, Σ). Cada planta se acerca a la media según cuántos datos tiene.

**Peso de los datos propios** en un coeficiente:

w = varianza entre plantas / (varianza entre plantas + ruido² / n)

**Arranque en frío:** planta sin historia. Se usa μ, que es w = 0.

**Tasa de falsos descubrimientos:** de los avisos de hoy, qué parte es falsa.

## Desarrollo paso a paso

**Paso 1. Una configuración por planta y un solo código.** Lo que cambia (nombres de etiquetas, límites, unidades) va en un archivo. Si alguien copia el cuaderno, ya son dos modelos que se separan.

**Paso 2. Mapa de etiquetas.** «Potencia del molino» se llama distinto en cada sitio. Una tabla traduce al nombre común, con unidad y rango.

**Paso 3. Lista de preparación de planta:** señales mínimas, laboratorio, lazos en automático, dueño del proceso. Sin eso no se instala.

**Paso 4. Entrenar en forma intermedia** y validar **dejando una planta entera fuera.** Mezclar filas de todas las plantas infla el resultado.

**Paso 5. Entrar en sombra** con la media y corregir cada semana con los datos propios.

**Paso 6. Vigilar todos los modelos juntos,** controlando la proporción de avisos falsos.

**Paso 7. Dueño, versión y retiro.** Cada modelo tiene responsable, fecha de revisión y condición para apagarlo (tema 13.9).

## Ejemplo resuelto con números

**Cuánto se acerca cada planta a la media.** La planta nueva tiene 7 días de datos. El ruido es 2,5 kWh/t y el efecto de la finura varía ±0,7 entre plantas.

- Varianza del dato propio: 2,5² / 7 = 0,89. Entre plantas: 0,7² = 0,49.
- Peso propio: 0,49 / (0,49 + 0,89) = **35 %**.
- Sus datos dicen 4,0 y la media es 2,2. Resultado: 0,35 · 4,0 + 0,65 · 2,2 = **2,8**.
- Con 90 días: 0,49 / (0,49 + 0,07) = 88 %. Ya manda la planta.

**Trece plantas con historias muy distintas,** promediando 40 empresas simuladas. El ruido solo ya da un error de 2,5:

| Plantas | Uno para todas | Uno por planta | Intermedio |
|---|---|---|---|
| 5, con 5 a 10 datos | 3,62 | 3,60 | **2,83** |
| 4, con 12 a 30 | 3,69 | 2,80 | **2,72** |
| 4, con 45 a 180 | 3,48 | 2,56 | 2,56 |

El intermedio ayuda justo donde faltan datos, y no estorba donde sobran.

**Una planta que recién entra:**

| Días de datos | Solo los suyos | Intermedio |
|---|---|---|
| 0 | no hay modelo | 3,56 |
| 4 | 5,99 | **2,91** |
| 7 | 3,33 | **2,87** |
| 14 | 2,82 | 2,77 |
| 30 | 2,63 | 2,68 |
| 90 | 2,53 | 2,62 |

- Con cuatro días, el intermedio rinde lo que el propio alcanza recién a las dos semanas.
- Desde los 30 días conviene ya el propio, o volver a estimar la mezcla incluyendo a la planta nueva.

**Vigilar 300 modelos un año.** Con un aviso al 1 % por modelo, 300 · 1 % = 3 falsas alarmas diarias. Hay alguna en 95 % de los días (1 − 0,99³⁰⁰).

| Regla | Avisos falsos por semana | Modelos dañados que halla | Demora |
|---|---|---|---|
| Cada modelo por su cuenta, 1 % | **21,4** | 12 de 12 | 1 día |
| Falsos descubrimientos, 5 % | 0,6 | 12 de 12 | 8 días |
| **Con memoria y falsos descubrimientos** | **2,2** | 12 de 12 | 4 días |

La primera regla los halla antes y nadie le hace caso: 21 avisos falsos por semana para encontrar 12 daños en un año. Con memoria de unos días se avisa diez veces menos y se demora tres días más.

## En Python

```python
import numpy as np
from scipy.stats import norm
rng = np.random.default_rng(20)
# ---------- energía de molienda (kWh/t) según dureza y finura, estandarizadas; cada planta es otra ----------
MU, SD, RUIDO = np.array([32., 3.0, 2.2]), np.array([2.5, .8, .7]), 2.5            # la verdad
planta = lambda: rng.normal(MU, SD); ols = lambda X, y: np.linalg.lstsq(X, y, rcond=None)[0]
def datos(b, n): X = np.c_[np.ones(n), rng.normal(size=(n, 2))]; return X, X@b + rng.normal(0, RUIDO, n)
def una(x, y, mu, S, s2):                                       # coeficientes de una planta, dadas las demás
    iS = np.linalg.inv(S); A = np.linalg.inv(iS + x.T@x/s2); return A@(iS@mu + x.T@y/s2), A
def intermedio(E, vueltas=80):                                  # efectos por planta, estimados con EM
    mu, S, s2 = ols(np.vstack([x for x, _ in E]), np.concatenate([y for _, y in E])), np.eye(3)*2., 6.
    for _ in range(vueltas):
        P = [una(x, y, mu, S, s2) for x, y in E]; mu = np.mean([m for m, _ in P], 0)
        S = np.mean([A + np.outer(m - mu, m - mu) for m, A in P], 0)
        r = sum(((y - x@m)**2).sum() + np.trace(x@A@x.T) for (x, y), (m, A) in zip(E, P))
        s2 = r/sum(len(y) for _, y in E)
    return mu, S, s2
err = lambda b, D: np.sqrt(((D[1] - D[0]@b)**2).mean())
Nd = np.array([5, 6, 7, 8, 10, 12, 15, 20, 30, 45, 70, 110, 180]); R = []
for _ in range(40):                                         # 40 empresas de 13 plantas, para no juzgar por azar
    B = [planta() for _ in Nd]; E = [datos(b, n) for b, n in zip(B, Nd)]; T = [datos(b, 500) for b in B]
    G = intermedio(E); comun = ols(np.vstack([x for x, _ in E]), np.concatenate([y for _, y in E]))
    R.append([[err(comun, t), err(ols(*e), t), err(una(*e, *G)[0], t)] for e, t in zip(E, T)])
R = np.mean(R, 0); print(f"error en datos nuevos, kWh/t (el ruido solo ya da {RUIDO})")
print("                              uno para todas   uno por planta   intermedio")
for n, m in {"5 plantas con 5 a 10 datos": slice(0, 5), "4 plantas con 12 a 30": slice(5, 9),
             "4 plantas con 45 a 180": slice(9, 13)}.items():
    print(f"  {n:28s}" + "".join(f"{v:14.2f}" for v in R[m].mean(0)))
# ---------- planta nueva: ¿cuántos días de datos necesita? ----------
print("\ndías de la planta nueva      solo los suyos   intermedio"); NU = [planta() for _ in range(400)]
for n in (0, 4, 7, 14, 30, 90):
    e = [datos(b, max(n, 1)) for b in NU]; t = [datos(b, 300) for b in NU]
    a = np.mean([err(ols(*x), z) for x, z in zip(e, t)]) if n else np.nan
    print(f"{n:12d}{a:28.2f}{np.mean([err(una(x[0][:n], x[1][:n], *G)[0], z) for x, z in zip(e, t)]):13.2f}")
# ---------- vigilar 300 modelos durante un año; 12 se dañan ----------
Z = rng.normal(size=(300, 365)); malo = rng.choice(300, 12, replace=False); dia = rng.integers(30, 300, 12)
sano = np.ones_like(Z, bool)
for i, d in zip(malo, dia): Z[i, d:] += 2.; sano[i, d:] = False
W = np.zeros_like(Z); w = np.zeros(300)
for k in range(365): w = .8*w + .2*Z[:, k]; W[:, k] = w*3        # promedio con memoria de unos cinco días
def falsos(z, q):                                               # Benjamini-Hochberg: falsos entre los avisos
    p = norm.sf(z); o = np.sort(p, 0); ok = o <= q*np.arange(1, 301)[:, None]/300
    return p <= np.where(ok.any(0), np.where(ok, o, 0).max(0), -1)
print(f"\ncon 1 % por modelo, hay alguna falsa alarma en {1 - .99**300:.0%} de los días")
print("regla                               avisos falsos por semana   dañados que halla   demora, días")
for n, a in {"cada modelo por su cuenta, 1 %": Z > norm.isf(.01), "falsos descubrimientos, 5 %": falsos(Z, .05),
             "con memoria y falsos desc., 5 %": falsos(W, .05)}.items():
    nuevo = a & ~np.c_[np.zeros(300, bool), a[:, :-1]]           # solo cuenta cuando empieza el aviso
    dem = np.array([a[i, d:].argmax() for i, d in zip(malo, dia)])
    ve = np.array([a[i, d:].any() for i, d in zip(malo, dia)])
    print(f"{n:34s}{(nuevo & sano).sum()/52:16.1f}{ve.sum():20d} de 12{np.median(dem[ve]):15.0f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Las plantas vienen de la misma familia.** Un molino vertical y uno de bolas no comparten media. Agrupa primero por tecnología.
- **Una planta rara arrastra a las demás.** Revisa quién se aleja más de la media antes de promediar.
- **Etiquetas bien traducidas.** El error más común al escalar no es del modelo: es una unidad (kW por MW) o un signo.
- **Los avisos no son independientes.** Un apagón daña 40 modelos el mismo día. Agrúpalos por planta.
- **Pocas plantas.** Con tres o cuatro, la diferencia entre plantas casi no se puede estimar. Usa un modelo por planta con regularización.

## Comparación con alternativas

| Enfoque | Cuándo | Límite |
|---|---|---|
| Copiar el cuaderno | nunca, aunque tienta | se separan y nadie sabe cuál es el bueno |
| Uno para todas | equipos idénticos | mal en todas por igual |
| Boosting con la planta como variable | muchos datos en todas | la planta nueva no existe para él |
| **Efectos por planta** | datos desiguales y plantas nuevas | hay que elegir qué varía |
| Transferir una red y ajustar | imágenes y vibración | muchos datos en la planta de origen |

## En minería y cemento

- **Holcim** vigila más de 800 máquinas críticas en más de 80 plantas con 3 100 modelos ([ONUDI, 2026](https://decarbonization.unido.org/wp-content/uploads/2026/05/2026514-ai-in-the-cement-industry.pdf), p. 25). Con un aviso al 1 % por modelo serían 31 falsas alarmas al día.
- **Cementos Argos** informa 38 lazos automáticos en 6 plantas y 5 moliendas, y **TITAN**, optimizadores en más de 80 % de sus hornos y molinos (mismo informe, p. 30 y 26). Son datos de las empresas.
- **Qué piden los anuncios.** Modelos para 13 plantas de procesamiento de minerales, despliegue mundial de control con IA en cemento, métodos repetibles para instalar en plantas nuevas y datos de más de 30 tipos de vehículos.

## En banca

Es el modelo de mora por agencia o por país. Una agencia nueva sin historia usa la media del grupo y se separa a medida que junta clientes. También es rating de segmentos con pocos defaults (tema 7.24).

## Errores comunes

1. **Copiar el piloto y cambiar nombres.**
2. **Validar mezclando filas de todas las plantas.**
3. **Instalar sin lista de preparación.** Las señales que faltan se descubren el día del arranque.
4. **Vigilar cada modelo con su propio umbral** y ahogar al equipo.
5. **No retirar modelos.** Uno que nadie usa sigue costando y confunde.
6. **Medir el éxito en número de modelos** y no en decisiones que cambiaron.

## Práctica guiada

Lleva un modelo de energía de 13 plantas a una nueva y vigila 300.

1. Corre el código. Sube la diferencia entre plantas al doble. ¿Quién pierde más?
2. Haz una planta con el efecto de la dureza al revés. ¿Cómo la detectas?
3. Valida dejando una planta fuera y compáralo con mezclar filas.
4. En la vigilancia, haz que 40 modelos avisen juntos un día por un corte eléctrico. ¿Qué hace cada regla?
5. Escribe la lista de preparación de planta en diez puntos.

Quedó bien si otra persona puede instalar la planta 14 sin llamarte.

## Preguntas de entrevista técnica

**1. ¿Un modelo por planta o uno para todas?** Ninguno de los dos extremos cuando los datos son desiguales. Efectos por planta: comparten lo que se parecen y se separan con sus propios datos.

**2. ¿Cómo validas que funcionará en una planta nueva?** Dejando plantas enteras fuera del entrenamiento y midiendo el error con 0, 7 y 30 días de datos propios.

**3. Tienes 3 000 modelos en producción. ¿Cómo los vigilas?** Con un control de falsos descubrimientos por día, memoria de varios días, agrupación por causa común y prioridad por dinero en riesgo.

**4. ¿Qué falla primero al escalar?** Los datos: nombres, unidades y señales que faltan. Después, la falta de un dueño en planta. El algoritmo casi nunca.

## Dónde profundizar en tu cuaderno

- Las fuentes de este cuaderno no tratan modelos con efectos por planta, según sus títulos.
- Tus temas 3.14 (modelos mixtos), 13.8 (monitoreo), 3.12 (comparaciones múltiples) y 13.9 (gobierno) son la base.
- Conviene agregar a Gelman y Hill, *Data Analysis Using Regression and Multilevel/Hierarchical Models*.

## Comprueba que lo entendiste

1. Ruido de 4, diferencia entre plantas de 1 y 16 días de datos. ¿Cuánto pesa lo propio?
2. Con 500 modelos y un aviso al 0,5 %, ¿cuántas falsas alarmas esperas al día?
3. ¿Por qué el modelo «uno para todas» sale mal incluso en las plantas con muchos datos?
