# Despliegue de modelos: API y batch

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo; los tiempos dependen de la máquina. El caso real lleva su fuente.

## La idea en una frase

Desplegar es firmar un contrato: qué entra, en qué unidades, qué sale, cuánto tarda y qué pasa cuando algo falla. El modelo es la parte fácil.

## Intuición

Tienes una receta que sale perfecta en casa. Ahora abres un restaurante. De pronto importa quién compra los tomates, qué haces si no llegaron, cuánto espera el cliente, cómo cambias la receta sin cerrar el local y cómo vuelves a la anterior si a nadie le gusta.

La receta no cambió. Cambió todo lo que la rodea.

Hay dos maneras de servir. **Por lotes** es el menú del día: cocinas todo en la madrugada y a la hora del almuerzo solo entregas. **En línea** es a la carta: cada pedido se cocina al momento. A la carta suena mejor, cuesta más y se quema más seguido. Si la decisión se toma una vez al día, sirve menú.

## Definición formal

**Modos:**

- **Lote:** se calcula para todos cada cierto tiempo y se guarda;
- **En línea:** una API responde al pedido, en milisegundos;
- **Flujo:** se procesa cada evento apenas llega, sin que nadie pregunte.

**Contrato de una API:** esquema de entrada con tipos, unidades y rangos; esquema de salida; códigos de error; versión en la ruta (`/v1/…`).

**Desfase entre entrenamiento y servicio (training-serving skew):** la misma variable calculada de dos maneras.

**Estrategias de cambio:**

- **Sombra:** la versión nueva recibe los mismos pedidos y nadie usa su respuesta;
- **Canario:** una parte pequeña del tráfico usa la nueva;
- **Azul-verde:** dos entornos completos y un interruptor.

**Respaldo (fallback):** la respuesta digna cuando el modelo no puede: el último ensayo, una regla, «consulta a una persona».

**Percentiles de latencia:** P50 lo típico, P95 y P99 lo que sufren los clientes con mala suerte.

## Desarrollo paso a paso

**Paso 1. Elegir el modo por la decisión.** ¿Cada cuánto se decide? ¿Cuánto cambia la entrada en ese lapso? Diario y estable: lote.

**Paso 2. Una sola función de variables,** en un paquete que usan el entrenamiento y el servicio. Es la regla más rentable de todas.

**Paso 3. Escribir el esquema con rangos** y rechazar campos desconocidos. Un nombre mal escrito debe fallar fuerte.

**Paso 4. Definir el respaldo** y devolver siempre un estado: «modelo» o «respaldo», con el motivo.

**Paso 5. Registrar cada pedido:** entrada, salida, versión, hora. Sin eso no hay monitoreo ni auditoría.

**Paso 6. Probar carga** con tráfico parecido al real y mirar P95.

**Paso 7. Sombra → canario → todo.** Con una regla automática para volver atrás.

**Paso 8. Ensayar la vuelta atrás** un martes tranquilo. Debe ser un cambio de configuración, no una instalación.

## Ejemplo resuelto con números

Un modelo estima el residuo en 45 micras de un molino con la potencia de la última hora.

**El desfase.** En entrenamiento, la variable es el promedio de una hora. En producción, otro equipo la rehízo con el último valor. Se llama igual y se parece bastante:

| Variables | Error |
|---|---|
| Las mismas | 0,25 |
| «Las mismas», recalculadas | **0,52** |

El modelo es idéntico. El error se duplicó y ningún mensaje avisó.

**El contrato en acción:**

| Pedido | Respuesta |
|---|---|
| Normal | 200, residuo 7,97, estado «modelo» |
| Alimentación de 900 t/h | **422**, fuera de rango |
| Campo `alimentacion` en vez de `alimentacion_tph` | **422**, campo desconocido |
| Potencia en W y no en kW | 200, 7,9 del último ensayo, estado «respaldo» |

El último es el más fino. El esquema no podía rechazarlo (los números son válidos), pero una regla de rango físico lo detectó y contestó algo útil diciendo por qué.

**Carga.** Con ocho hilos: unos 200 a 300 pedidos por segundo, mediana cerca de 30 ms y P95 cerca de 50. En lote, los mismos 400 casos toman **menos de 2 ms en total**. El costo no está en el modelo sino en todo lo que rodea a cada pedido. Si la decisión es diaria, el lote es miles de veces más barato.

**Sombra.** La versión 1.1 (más datos) difiere de la 1.0 en 0,02 en promedio. La 1.2 difiere en **6,39**: la entrenaron con dos columnas en otro orden. La sombra la descubre sin que nadie reciba un mal dato.

**Canario,** si alguien se saltó la sombra:

- **1.2:** vuelta atrás automática en el pedido 90, después de solo 20 respuestas malas;
- **1.1:** error de 0,268 en 151 pedidos contra 0,248 en 649. ¿Es peor? La diferencia es 0,020 ± 0,033. **No se sabe.**

Esa es la lectura correcta: un canario detecta desastres, no mejoras de 5 %. Para eso hace falta una prueba con más casos.

## En Python

```python
import hashlib
import time
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from fastapi import FastAPI                      # en Colab: !pip install fastapi httpx
from fastapi.testclient import TestClient
from pydantic import BaseModel, ConfigDict, Field
from sklearn.linear_model import Ridge
rng = np.random.default_rng(2)

# 1. Una sola función de variables, usada al entrenar y al servir. Potencia del molino cada 5 minutos
def rasgos(potencia, alimentacion, separador):
    p = np.asarray(potencia, float); return np.array([p[-12:].mean(), p[-12:].std(), alimentacion, separador])
def casos(n):                                    # residuo en 45 micras según la última hora de operación
    A, S = rng.uniform(130, 170, n), rng.uniform(85, 115, n)
    P = 4200 + np.cumsum(rng.normal(0, 28, (n, 24)), 1) + 6*(A[:, None] - 150)
    X = np.array([rasgos(p, a, s) for p, a, s in zip(P, A, S)])
    y = 8 + 0.07*(A - 150) - 0.06*(S - 100) - 0.006*(X[:, 0] - 4200) + 0.012*X[:, 1] + rng.normal(0, 0.25, n)
    return P, A, S, X, y
_, _, _, X, y = casos(1500); MODELOS = {"1.0": Ridge(1.0).fit(X[:300], y[:300]), "1.1": Ridge(1.0).fit(X, y)}
MODELOS["1.2"] = Ridge(1.0).fit(X[:, [0, 1, 3, 2]], y)           # la entrenaron con dos columnas en otro orden
P, A, S, Xn, yn = casos(800); rm = lambda p: np.sqrt(np.mean((p - yn)**2))
otra = np.array([[p[-1], p[-3:].std(), a, s] for p, a, s in zip(P, A, S)])       # «lo mismo», en otro sistema
print(f"error con las mismas variables {rm(MODELOS['1.1'].predict(Xn)):.2f}; recalculadas de otra forma "
      f"{rm(MODELOS['1.1'].predict(otra)):.2f}")

# 2. El contrato: qué entra, con qué unidades y rangos, y qué sale
class Pedido(BaseModel):
    model_config = ConfigDict(extra="forbid")    # un campo mal escrito es un error, no un silencio
    id: str = Field(min_length=4)
    potencia_kw: list[float] = Field(min_length=12, max_length=48)
    alimentacion_tph: float = Field(ge=80, le=220)
    separador_pct: float = Field(ge=60, le=130)
class Respuesta(BaseModel):
    id: str; residuo_45: float; version: str; estado: str
app, CFG, BITACORA, ultimo_lab = FastAPI(), {"activa": "1.0", "nueva": "1.1", "parte": 0.0}, [], 7.9
def version(i):                                  # el mismo id siempre cae en la misma versión
    n = int(hashlib.sha256(i.encode()).hexdigest(), 16) % 1000
    return CFG["nueva"] if n < 1000*CFG["parte"] else CFG["activa"]
@app.get("/salud")
def salud(): return CFG
@app.post("/v1/residuo", response_model=Respuesta)
def residuo(q: Pedido):
    v, est = version(q.id), "modelo"
    try:
        if not 2500 < np.mean(q.potencia_kw) < 6000: raise ValueError("potencia fuera de rango")
        val = float(MODELOS[v].predict([rasgos(q.potencia_kw, q.alimentacion_tph, q.separador_pct)])[0])
    except Exception as e: val, v, est = ultimo_lab, "respaldo", f"último ensayo: {e}"
    BITACORA.append((q.id, v, val)); return Respuesta(id=q.id, residuo_45=round(val, 2), version=v, estado=est)
api = TestClient(app)
def pide(k, **cambia):
    q = {"id": f"m{k:05d}", "potencia_kw": P[k].tolist(), "alimentacion_tph": A[k], "separador_pct": S[k]}
    return api.post("/v1/residuo", json={**q, **cambia})

# 3. Pruebas del contrato
print("normal:", pide(0).status_code, pide(0).json())
print("alimentación 900 t/h:", pide(1, alimentacion_tph=900).status_code, "· campo mal escrito:",
      pide(1, alimentacion=150).status_code)
print("potencia en W:", pide(1, potencia_kw=(P[1]*1000).tolist()).json())

# 4. Carga: 400 pedidos con 8 hilos contra un solo lote
def cronometra(k): t = time.perf_counter(); pide(k); return 1000*(time.perf_counter() - t)
t0 = time.perf_counter()
with ThreadPoolExecutor(8) as ex: ms = np.array(list(ex.map(cronometra, range(400))))
seg = time.perf_counter() - t0; t0 = time.perf_counter(); MODELOS["1.1"].predict(Xn[:400])
print(f"en línea {400/seg:.0f} por segundo, mediana {np.median(ms):.0f} ms, P95 {np.quantile(ms, .95):.0f} ms; "
      f"en lote, 400 en {1000*(time.perf_counter() - t0):.1f} ms")

# 5. Sombra, canario y vuelta atrás
for v in ("1.1", "1.2"):
    d = np.abs(MODELOS[v].predict(Xn) - MODELOS["1.0"].predict(Xn))
    print(f"sombra: la {v} difiere de la 1.0 en {d.mean():.2f} en promedio, {d.max():.2f} como máximo")
def canario(v, parte=0.2):
    CFG.update(nueva=v, parte=parte); BITACORA.clear(); r = lambda x: np.sqrt(np.mean(np.square(x)))
    for k in range(800):
        pide(k); e = {w: [q - yn[int(i[1:])] for i, u, q in BITACORA if u == w] for w in ("1.0", v)}
        if len(e[v]) >= 20 and r(e[v]) > 1.5*r(e["1.0"]):
            CFG["parte"] = 0.0
            return f"vuelta atrás en el pedido {k + 1}, con error {r(e[v]):.2f} en {len(e[v])}"
    return f"terminó: error {r(e[v]):.3f} en {len(e[v])} pedidos contra {r(e['1.0']):.3f} en {len(e['1.0'])}"
for v in ("1.2", "1.1"): print(f"canario {v}:", canario(v))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La respuesta verdadera llega a tiempo.** En el ejemplo el error se conoce al instante. En crédito tarda un año: el canario deberá mirar estabilidad y no acierto.
- **Un proceso con estado.** Si dos copias del servicio guardan cosas en memoria, se contradicen. Estado afuera, en una base.
- **Reintentos.** Un cliente que no recibe respuesta pregunta de nuevo. Con un `id` por pedido, la misma pregunta da la misma respuesta.
- **Dependencias lentas.** Si la base tarda 10 segundos, tu API también. Pon un tiempo límite y responde con el respaldo.
- **Arranque en frío.** Cargar un modelo grande en el primer pedido lo hace fallar. Cárgalo al iniciar.

## Comparación con alternativas

| | Lote | En línea | Flujo |
|---|---|---|---|
| Frescura | horas | al instante | segundos |
| Costo por predicción | mínimo | alto | medio |
| Si falla | se rehace en una hora | lo ve el usuario | se acumula |
| Ejemplo | alertas de mora | aprobación en ventanilla | vibración de un molino |

También existe un cuarto modo muy usado: exportar el modelo a una tabla de puntajes o a código dentro del sistema de control. Es modesto y casi nunca se cae.

## En minería y cemento

- **Primero los datos.** Antamina cuenta que construyó la arquitectura de datos antes de poner modelos en operación ([Revista Minería, 2024](https://revistamineria.com.pe/actualidad/mineria-del-futuro:-como-la-arquitectura-de-datos-potencia-el-machine-learning-y-la-ia), dato de la empresa).
- **En la red de planta** no siempre hay internet. El modelo corre adentro, con un paquete versionado y actualización planificada.
- **El respaldo es un tema de seguridad.** Si el modelo recomienda puntos de operación, el control debe quedarse en el último valor seguro cuando la respuesta no llega.
- **El operador es un usuario:** muéstrale valor, rango, hora y estado.

## En banca

La consulta de riesgo en ventanilla exige respuesta en décimas de segundo y registro completo para auditoría. El puntaje de comportamiento se calcula por lote cada mes. En validación, pide ver **la función de variables de producción**, no la del cuaderno: el desfase es de los hallazgos más comunes y más caros.

## Errores comunes

1. **Recalcular las variables de otra forma en producción.**
2. **Construir una API** para una decisión semanal.
3. **Aceptar campos desconocidos** en silencio.
4. **Devolver un número cuando el modelo falló** sin decirlo.
5. **No haber probado nunca la vuelta atrás.**
6. **Dar por buena una versión** porque el canario no explotó.

## Práctica guiada

Publica un modelo como API con validación, registro y prueba de carga.

1. Corre el código y agrega un campo opcional `turno` sin romper a los clientes de `/v1`.
2. Haz que el modelo tarde 2 segundos y responde con el respaldo a los 300 ms.
3. Escribe una prueba que compare las variables de entrenamiento y servicio en 100 casos.
4. Lleva la bitácora a un archivo y calcula de ahí el error por versión y por turno.
5. Escribe la hoja de vuelta atrás: quién decide, qué cambia, cuánto tarda.

Quedó bien si otra persona puede volver atrás en menos de cinco minutos con tu hoja.

## Preguntas de entrevista técnica

**1. ¿Lote o en línea?** Depende de cada cuánto se decide y de cuánto cambia la información. Por defecto, lote.

**2. ¿Cómo evitas el desfase entre entrenamiento y servicio?** Una sola implementación de las variables, pruebas que comparan ambas y registro de lo que entró de verdad.

**3. ¿Sombra o canario?** Sombra primero: no expone a nadie y descubre errores gruesos. Canario después, para ver el efecto real con poco riesgo.

**4. La API responde 200 y los valores son malos. ¿Cómo te enteras?** Monitoreo de entradas y salidas: rangos, distribución, porcentaje de respaldo y, cuando llega, el error real (tema 13.8).

## Dónde profundizar en tu cuaderno

- *159 - Designing Machine Learning Systems (2022) - Chip Huyen*, *Practical MLOps* y *282 - Introducing MLOps (2020) - Mark Treveil et al.*, en tu cuaderno 13: por sus títulos, para despliegue y operación.
- Conviene agregar la documentación oficial de FastAPI.

## Comprueba que lo entendiste

1. ¿Qué modo usarías para avisar de fatiga de un conductor? ¿Y para fijar límites de tarjetas?
2. ¿Por qué rechazar un campo desconocido en lugar de ignorarlo?
3. Tu canario lleva 40 casos y va igual que la versión actual. ¿Qué concluyes?
