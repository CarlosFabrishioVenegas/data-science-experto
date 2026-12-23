# Horno de cemento: anillos, costras y atascos de ciclones

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Limpiar un ciclón caliente es una tarea de alto riesgo: manda el procedimiento de la planta.

## La idea en una frase

Una costra es química que se acumula y un atasco es el día en que se nota. Avisar con una hora de anticipación vale mucho, y el modelo se juzga por **evento**, no por minuto.

## Intuición

En una cañería de cocina la grasa entra líquida y se pega donde el tubo está más frío. Nadie la ve crecer. Un día el agua tarda en bajar, hace un ruido distinto y al rato rebalsa.

En el precalentador pasa lo mismo con el cloro y el azufre: se evaporan en la zona más caliente del horno, viajan con el gas y se condensan más arriba, sobre el polvo. Dan varias vueltas y cada vuelta deja más pegamento.

## Definición formal

- **Costra:** material pegado en ciclones, tubos y entrada del horno.
- **Anillo:** costra dentro del horno que estrecha el paso.
- **Atasco:** el ciclón deja de descargar. Hay que parar.
- **Ciclo de volátiles:** cloro, azufre y álcalis que se evaporan abajo y se condensan arriba.
- **Purga (bypass):** sacar una parte del gas para romper el ciclo.

**Relación azufre-álcalis,** en moles, sobre lo que entra:

relación = (SO₃ / 80) / (K₂O / 94 + Na₂O / 62 − Cl / 71)

Cerca de 1, el azufre sale del horno pegado a los álcalis, dentro del clínker. Muy por encima, sobra azufre que se queda dando vueltas [rango a verificar con tu tecnólogo].

**Aviso útil:** empieza entre 10 minutos y 4 horas antes del atasco. Más tarde no alcanza; más temprano no dice nada.

## Desarrollo paso a paso

**Paso 1. Mirar la química primero.** Cloro, azufre y álcalis de crudo y combustibles, y de la harina caliente cada turno. Si la relación está mal, ningún modelo de presión lo arregla.

**Paso 2. Elegir señales.** Presión en cada cono, temperatura del tubo de descarga, torque del horno, temperatura del casco, CO y tiro.

**Paso 3. Comparar con la propia historia reciente,** no con un límite fijo. La presión normal cambia con la carga.

**Paso 4. Buscar la combinación.** En un cambio de carga, presión y temperatura se mueven juntas. En una costra, se separan: baja el tiro y se enfría la descarga.

**Paso 5. Etiquetar por evento:** la hora del atasco, y fuera las horas de horno parado.

**Paso 6. Evaluar por evento:** cuántos se avisaron, con cuánta anticipación y cuántos avisos falsos por semana.

**Paso 7. Elegir el umbral con dinero:** costo de parar contra costo de limpiar en vano.

**Paso 8. Atar el aviso a una acción:** cañones de aire, inspección, bajar combustible alterno.

## Ejemplo resuelto con números

**La química a mano.** Entradas en % sobre clínker: SO₃ 0,90, K₂O 0,80, Na₂O 0,20 y cloro 0,03.

- Azufre: 0,90 / 80,06 = 0,01124 moles.
- Álcalis: 0,80 / 94,2 + 0,20 / 61,98 = 0,00849 + 0,00323 = 0,01172.
- Menos cloro: 0,03 / 70,9 = 0,00042. Quedan 0,01130.
- Relación: 0,01124 / 0,01130 = **1,00**.

Con más combustible alterno, SO₃ sube a 1,25 y cloro a 0,08. La relación pasa a **1,47** y entra casi tres veces más cloro. La costra empieza ahí, semanas antes de la primera señal en presión.

**Un año de un ciclón,** con 28 atascos simulados. El horno está a menos de una hora de un atasco el 0,32 % del tiempo. Un sistema que **nunca** avisa acierta **99,7 %** de los minutos.

Cada atasco para el horno 14 horas: 73 500 US$. Cada limpieza por un aviso, 4 000.

| Aviso | Atascos avisados | Anticipación | Falsos por semana | Costo al año, miles de US$ |
|---|---|---|---|---|
| Nunca | 0 de 28 | | 0 | 2 058 |
| Presión con límite fijo | 14 de 28 | 50 min | 4,4 | 1 993 |
| Modelo, 10 % del tiempo | 17 de 28 | 139 min | 12,9 | 3 536 |
| Modelo, 3 % del tiempo | 22 de 28 | 136 min | 5,3 | 1 621 |
| Modelo, 1 % del tiempo | 21 de 28 | 83 min | 2,3 | 1 062 |
| **Modelo, 0,3 % del tiempo** | **20 de 28** | 52 min | 1,3 | **932** |
| Modelo, 0,05 % del tiempo | 16 de 28 | 33 min | 0,2 | 986 |

- El límite fijo de presión avisa la mitad de los atascos y casi no ahorra: se dispara cada vez que para el molino de crudo.
- El umbral más sensible **sale peor que no tener nada**: 12,9 limpiezas en vano por semana, y avisa tan temprano que ya no dice cuándo.
- La cuenta del mejor: 8 atascos sin avisar · 73,5 = 588, más 86 avisos · 4 = 344. Suma 932.
- Ocho atascos se escapan. Varios se forman en 25 minutos y ninguna señal los adelanta a tiempo. Para esos está la prevención química.

## En Python

```python
import numpy as np
rng = np.random.default_rng(43)
# ---------- lo que entra al horno, en % sobre clínker: azufre contra álcalis, en moles ----------
def relacion(so3, k2o, na2o, cl): return (so3/80.06)/(k2o/94.2 + na2o/61.98 - cl/70.9)
for n, v in {"mezcla normal": (.90, .80, .20, .03), "más combustible alterno": (1.25, .80, .20, .08)}.items():
    print(f"{n:26s}SO3 {v[0]:.2f} %, cloro {v[3]:.2f} %: relación azufre-álcalis {relacion(*v):.2f}")
# ---------- un año de presión y temperatura en el cono de un ciclón, un dato por minuto; 28 atascos ----------
D = 360; n = D*1440; lenta = np.convolve(rng.normal(size=n + 719), np.ones(720), "valid")/np.sqrt(720)
p = lenta + rng.normal(0, .8, n); T = lenta + rng.normal(0, 1., n)         # con la carga suben y bajan juntas
ini = np.sort(rng.choice(np.arange(3, D - 1), 28, replace=False))*1440 + rng.integers(0, 1200, 28)
for k in ini:                                                # antes de tapar: menos tiro, menos pulso, más frío
    a = int(rng.choice([25, 60, 120, 200])); r = np.linspace(0, 1, a)
    p[k - a:k] = p[k - a:k]*(1 - .5*r) + 2.6*r; T[k - a:k] -= 3.0*r
for k in rng.integers(1500, n - 1500, 170): p[k:k + 90] += rng.uniform(1.5, 3)  # para el molino de crudo
# ---------- tres indicadores cada 5 minutos, contra las 12 horas anteriores ----------
t = np.arange(720, n, 5); suma = lambda x: np.cumsum(np.r_[0., x])
def media(x, m): c = suma(x); return (c[t] - c[t - m])/m
dp, dT = media(p, 15) - media(p, 720), media(T, 15) - media(T, 720)
var = lambda m: media(p**2, m) - media(p, m)**2
X = np.c_[np.ones(t.size), dp, dT, np.sqrt(np.maximum(var(30), 0)/var(720))]
falta = np.full(t.size, 1e9); parado = np.zeros(t.size, bool)
for k in ini:                                           # minutos hasta el atasco; después, 13 h de horno parado
    m = t < k; falta[m] = np.minimum(falta[m], k - t[m]); parado |= (t >= k) & (t < k + 780)
pre = falta <= 60
def ajusta(m):                                                   # regresión logística con el caso raro repesado
    w, y, Z = np.zeros(4), pre[m], X[m]; c = np.where(y, (~y).sum()/y.sum(), 1.)
    for _ in range(25):
        q = 1/(1 + np.exp(-np.clip(Z@w, -30, 30))); h = c*q*(1 - q) + 1e-9
        w += np.linalg.solve(Z.T@(h[:, None]*Z) + np.eye(4)*1e-3, Z.T@(c*(y - q)))
    return X@w
uno = t < n//2                                                   # aprende en un semestre y avisa en el otro
s = np.where(uno, ajusta(~uno & ~parado), ajusta(uno & ~parado))
print(f"\na menos de una hora de un atasco: {pre.mean():.2%} del tiempo")
print(f"no avisar nunca acierta {1 - pre.mean():.1%} de los minutos")
def evalua(nombre, avisa):
    a = avisa & ~parado; h = t[np.flatnonzero(a[1:] & ~a[:-1]) + 1]
    if h.size: h = h[np.r_[True, np.diff(h) > 120]]              # un aviso por episodio
    util = [(k - h[(h < k - 10) & (h >= k - 240)]) for k in ini]; ok = [x.max() for x in util if x.size]
    mal = h.size - sum(x.size for x in util); costo = 73.5*(28 - len(ok)) + 4*h.size       # miles de US$
    antes = np.median(ok) if ok else 0
    print(f"{nombre:28s}{len(ok):8d} de 28{antes:12.0f} min{mal/(D/7):14.1f}{costo:14,.0f}")
print("\naviso                      atascos avisados   anticipación   falsos por semana   costo, miles")
evalua("nunca", np.zeros(t.size, bool)); evalua("presión, límite fijo", dp > 1.8)
for q in (.90, .97, .99, .997, .9995): evalua(f"modelo, {1 - q:.2%} del tiempo", s > np.quantile(s[~pre], q))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Todos los atascos se parecen.** En planta, unos nacen por costra y otros por un pedazo de ladrillo o una compuerta trabada. Clasifícalos antes de entrenar.
- **Sensores limpios.** La toma de presión también se tapa, y una toma tapada se ve igual que un ciclón tranquilo. Vigila el pulso de la señal.
- **28 eventos son pocos.** Deja fuera eventos completos, o semestres enteros como aquí, y no minutos sueltos.
- **La acción cambia el futuro.** Si el aviso funciona, ya no hay atasco, y el modelo se vuelve a entrenar con menos casos. Guarda los avisos atendidos como eventos evitados.
- **Costos propios.** Con otra pérdida por hora, el umbral se mueve.

## Comparación con alternativas

| Medida | Actúa sobre | Límite |
|---|---|---|
| Control químico de entradas | la causa | lento y depende del combustible |
| Purga de gases | el ciclo de cloro | inversión, calor perdido y polvo que tratar |
| Cañones de aire por tiempo | la costra | dispara cuando no hace falta |
| **Aviso con modelo** | el atasco inminente | no evita la costra |
| Cámara o escáner de casco | anillos dentro del horno | no ve los ciclones |

## En minería y cemento

- **Qué piden los anuncios.** Holcim busca a alguien que prediga anillos, atascos de ciclones y picos de presión en el horno, y que explique cada aviso al operador.
- **Combustibles alternos.** Traen cloro, humedad y tamaño variable. Subir la sustitución sin mirar el cloro cambia ahorro de combustible por paradas.
- **Señales reales.** En Wuhu (China), Conch informa 18,5 % menos variación de la cal libre con control de la calcinación ([ONUDI, 2026](https://decarbonization.unido.org/wp-content/uploads/2026/05/2026514-ai-in-the-cement-industry.pdf), p. 32). Un horno más estable también forma menos costra, aunque ese informe no lo mide.
- **Minería.** Es el mismo problema en un chute que se atora, un ciclón de molienda que se tapa o una faja con carga pegada (tema 12.45).

## En banca

Es fraude. Un evento de cada mil, una exactitud de 99,9 % que no dice nada y un costo distinto para cada error. Se evalúa por caso detectado, con avisos por analista y por día (tema 12.12).

## Errores comunes

1. **Presumir exactitud por minuto.**
2. **Usar un límite fijo** cuando la carga cambia.
3. **Contar como acierto un aviso que llegó dos minutos antes.**
4. **Dejar en el entrenamiento las horas de horno parado.** El modelo aprende la parada y no el aviso.
5. **Avisar sin decir qué hacer.**
6. **Tratar el síntoma** y no pedir el análisis de cloro.

## Práctica guiada

Avisa atascos de un ciclón con un año de datos y elige el umbral que cuesta menos.

1. Corre el código. Duplica el costo de limpiar. ¿Qué umbral gana ahora?
2. Quita la temperatura del modelo. ¿Cuántos avisos falsos más aparecen?
3. Exige 30 minutos de anticipación mínima en vez de 10. ¿Cuántos atascos quedan?
4. Calcula la relación azufre-álcalis de una mezcla con 10 % de llantas, con datos de tu laboratorio.
5. Escribe la tarjeta del aviso: qué ciclón, por qué, qué hacer y en cuánto tiempo.

Quedó bien si puedes decir cuántos atascos no vas a poder avisar y qué haces con esos.

## Preguntas de entrevista técnica

**1. ¿Por qué el cloro tapa ciclones?** Se evapora en la zona caliente, viaja con el gas y se condensa arriba con los álcalis. Forma una película pegajosa que atrapa polvo, y cada vuelta suma.

**2. Tu modelo tiene 99,7 % de exactitud. ¿Es bueno?** No dice nada. No avisar nunca da lo mismo. Muestro eventos avisados, anticipación y falsos por semana.

**3. ¿Cómo fijas el umbral?** Minimizo costo: atascos perdidos por el costo de parar, más avisos por el costo de limpiar. Y reviso que operación aguante esa cantidad de avisos.

**4. ¿Qué harías antes de poner un modelo?** Balance de cloro, azufre y álcalis, y revisar las tomas de presión. Puede que ahí esté buena parte de la solución.

## Dónde profundizar en tu cuaderno

- Las fuentes de este cuaderno no tratan costras ni atascos, según sus títulos.
- Tus temas 12.25 (horno), 12.24 (crudo), 6.8 (desbalance de clases) y 9.10 (anomalías en series) son la base.
- Conviene agregar a Chatterjee, *Cement Production Technology*, y a Peray, *The Rotary Cement Kiln*.

## Comprueba que lo entendiste

1. SO₃ 1,1 %, K₂O 0,9 %, Na₂O 0,1 %, cloro 0,05 %. ¿Cuál es la relación azufre-álcalis?
2. Un aviso acierta 25 de 28 atascos y da 20 falsos por semana. ¿Lo instalas? ¿Con qué cuenta decides?
3. ¿Por qué la temperatura ayuda a distinguir una costra de una parada del molino de crudo?
