# Sistemas multi-agente y patrones de coordinación

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo, que simula a los agentes. Lo que se dice de los frameworks lleva enlace.

## La idea en una frase

Sumar agentes ayuda cuando cada uno **ve algo distinto** o cuando el trabajo se puede repartir de verdad. Si todos son copias mirando lo mismo, pagas cinco veces por el mismo error.

## Intuición

Un informe tiene una cifra mal. Lo haces revisar por cinco amigos que estudiaron contigo, con el mismo profesor. Los cinco asienten: todos aprendieron la fórmula equivocada. Ahora se lo das a una sola persona **con el balance original en la mano**. Lo encuentra en un minuto.

No faltaban ojos. Faltaba información.

Hay otro caso en el que sí conviene gente: leer 48 actas. Una persona tarda un día y ocho terminan en una hora. Pero no traigas cuarenta: pasarán la mañana preguntando quién lee qué.

Y cada vez que una persona le cuenta a otra, algo se pierde. El teléfono malogrado también existe entre agentes.

## Definición formal

**Sistema multi-agente:** varios modelos con instrucciones, herramientas o contexto propios, que intercambian mensajes.

**Cinco patrones:**

1. **Cadena:** la salida de uno es la entrada del siguiente.
2. **Paralelo:** se reparte, se trabaja a la vez y se junta. O varios hacen lo mismo y se vota.
3. **Enrutador:** uno clasifica y deriva al especialista.
4. **Coordinador y trabajadores:** uno divide sobre la marcha, asigna y une.
5. **Redactor y revisor:** uno produce, otro critica, hasta pasar.

**Punto ciego común:** error que todas las copias de un modelo cometen igual. El voto no lo corrige.

**Pase (handoff):** entrega de trabajo con contexto. Conviene que sea una ficha con campos y no un resumen libre.

**Tiempo en paralelo** con p agentes: T = fijo + W/p + c·p. El mejor número es p = √(W/c).

## Desarrollo paso a paso

**Paso 1. Medir un solo agente** con buen prompt y buenas herramientas. Es la vara.

**Paso 2. Clasificar sus errores.** ¿Le falta información? ¿Se satura de contexto? ¿Tarda? Cada causa tiene otro remedio.

**Paso 3. Probar primero lo barato:** mejor herramienta, verificación por código, un reintento.

**Paso 4. Si aún falta,** elegir el patrón que ataca **esa** causa.

**Paso 5. Definir la ficha de pase:** tarea, datos, límites, qué se entrega y fuente.

**Paso 6. Comprobar al juntar** con código: ¿están todas las partes?, ¿cuadran los totales?

**Paso 7. Medir** acierto, llamadas y espera contra la vara.

## Ejemplo resuelto con números

**Cuántos agentes, a mano.** 48 documentos de un minuto y 1,2 minutos por coordinar a cada agente:

- p = √(48/1,2) = √40 = **6,3**.
- Con 1 agente, 51 minutos. Con 6, **17**. Con 16, 24.

Pasado el óptimo, más agentes hacen todo **más lento**.

**Seis diseños para la misma tarea.** El 18 % de los casos engaña siempre al modelo; el resto falla 15 % al azar:

| Diseño | Acierta | Llamadas | Turnos de espera |
|---|---|---|---|
| Un agente | 70 % | 1,0 | 1,0 |
| Cinco copias votan | 80 % | 5,0 | 1,0 |
| Cinco modelos distintos votan | 83 % | 5,0 | 1,0 |
| Coordinador y tres especialistas | **68 %** | 5,0 | 3,0 |
| Redactor y revisor, iguales | 78 % | 2,3 | 2,3 |
| **Redactor y revisor con la fuente** | **92 %** | 2,7 | 2,7 |

- **El voto tiene techo.** Cinco copias nunca pasarán de 82 %: el 18 % restante lo fallan todas juntas.
- **El revisor igual al redactor** encuentra descuidos y no puntos ciegos.
- **Darle la fuente** (el documento, el dato, un cálculo hecho por código) sube a 92 % con la mitad de llamadas que el voto.
- **El coordinador empeoró.** Tres partes, un reparto y una unión son cinco lugares donde fallar. Para una tarea que cabía en un agente, sobraba.

**El teléfono malogrado.** De 20 datos clave:

| Pases | Resumen libre | Ficha con campos |
|---|---|---|
| 1 | 18,0 | 19,8 |
| 3 | 14,6 | 19,4 |
| 5 | **11,8** | 19,0 |

**Un coordinador de verdad:** ocho actas leídas en paralelo, dos ilegibles al primer intento. El programa nota que faltan, las relee y suma S/ 25 000. Lo importante es la línea que **comprueba que estén todas**. Sin ella, el total habría salido menor y con muy buena cara.

## En Python

```python
from concurrent.futures import ThreadPoolExecutor
import numpy as np
rng = np.random.default_rng(12); N = 60_000; azar = lambda *s: rng.random((N, *s))

# 1. De dónde vienen los errores: 18 % de las tareas engaña a toda copia del modelo; el resto falla 15 % al azar
ciego = azar() < .18
def redacta(k): return ~ciego[:, None] & (azar(k) >= .15)              # True: salió bien
def con_revisor(ve_azar, ve_ciego, arregla_ciego, falsa=.06, vueltas=2):
    bien = redacta(1)[:, 0]; llamadas = np.full(N, 2.); activo = np.ones(N, bool)
    for _ in range(vueltas):                                           # el revisor devuelve y se corrige
        activo &= azar() < np.where(bien, falsa, np.where(ciego, ve_ciego, ve_azar)); llamadas += 2*activo
        bien = np.where(activo, np.where(ciego, azar() < arregla_ciego, azar() >= .15), bien)
    return bien, llamadas, llamadas
otros = ((azar(5) >= .18) & (azar(5) >= .15)).sum(1) >= 3              # cinco modelos con puntos ciegos propios
partes = (azar(3) >= .07).all(1) & (azar() >= .10) & (azar() >= .06)   # tres partes, el reparto y la unión
F = {"un agente": (redacta(1)[:, 0], 1, 1), "cinco copias votan": (redacta(5).sum(1) >= 3, 5, 1),
     "cinco modelos distintos votan": (otros, 5, 1), "coordinador y tres especialistas": (partes, 5, 3),
     "redactor y revisor iguales": con_revisor(.70, .05, .10),
     "redactor y revisor con la fuente": con_revisor(.90, .80, .70)}
for q, (ok, llamadas, turnos) in F.items():
    print(f"{q:32s} acierta {np.mean(ok):.0%}, {np.mean(llamadas):.1f} llamadas, {np.mean(turnos):.1f} turnos")

# 2. ¿Cuántos agentes en paralelo? 48 documentos de un minuto; coordinar a cada agente cuesta 1,2 minutos
T = {p: round(2 + 48/p + 1.2*p, 1) for p in (1, 2, 4, 6, 8, 16)}
print("minutos según agentes:", T, f"· mejor número: raíz de 48/1,2 = {np.sqrt(48/1.2):.1f}")

# 3. El teléfono malogrado: datos clave que quedan, de 20, después de varios pases
for q, r in (("resumen libre", .90), ("ficha con campos fijos", .99)):
    print(f"  {q}:", {f"{k} pases": round(20*r**k, 1) for k in (1, 3, 5)})

# 4. Un coordinador de verdad: reparte en paralelo, junta, comprueba por código y reintenta lo que faltó
ACTAS = {f"acta {i}": f"Monto aprobado: S/ {1000*i}." if i % 4 else "Página ilegible." for i in range(1, 9)}
def lector(nombre, intento=1):                                         # aquí iría la llamada a un modelo
    texto = ACTAS[nombre]
    if intento == 2: texto = texto.replace("Página ilegible.", "Monto aprobado: S/ 500.")
    return {"acta": nombre, "monto": int(texto.split("S/ ")[1][:-1]) if "S/" in texto else None}
def coordina(nombres, agentes=4):
    with ThreadPoolExecutor(agentes) as ex:
        R = list(ex.map(lector, nombres)); faltan = [r["acta"] for r in R if r["monto"] is None]
        R = [r for r in R if r["monto"] is not None] + list(ex.map(lambda a: lector(a, 2), faltan))
    if {r["acta"] for r in R} != set(nombres): raise RuntimeError("falta un acta")
    return sum(r["monto"] for r in R), faltan
total, faltan = coordina(ACTAS); print(f"total aprobado S/ {total:,}; se releyeron {faltan}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Los porcentajes son supuestos.** El orden puede cambiar en tu tarea; por eso el paso 1.
- **Conversaciones sin fin** entre dos agentes que se dan la razón o se corrigen para siempre. Máximo de vueltas.
- **Dos agentes que escriben lo mismo.** Cada archivo o registro, un solo dueño.
- **Seguridad.** El mensaje de otro agente es texto ajeno (tema 14.6).
- **Depurar es más difícil.** Una traza por agente y un identificador común de la tarea.

## Comparación con alternativas

| Problema del agente único | Prueba antes | Y si no basta |
|---|---|---|
| Se equivoca en cuentas | código | |
| No tiene el dato | mejor recuperación | |
| Mucho material independiente | | **paralelo** |
| Contexto saturado | resumir, cargar por partes | **trabajadores con contexto propio** |
| No ve sus errores | verificación por código | **revisor con la fuente** |
| Permisos distintos por parte | | **agentes separados** |

**Frameworks.** Los que nombra este tema cambiaron: AutoGen quedó en mantenimiento y su sucesor es Microsoft Agent Framework, y Swarm fue archivado a favor del OpenAI Agents SDK ([resumen a mayo de 2026](https://www.digitalapplied.com/blog/open-source-agent-frameworks-5-compared-2026)). CrewAI y LangGraph siguen activos. Aprende los patrones: duran más que las librerías.

## En minería y cemento

- **Investigación de una falla grande.** Uno lee órdenes, otro tendencias, otro manuales, en paralelo, y un coordinador arma la línea de tiempo. Aquí sí hay material independiente.
- **Informe diario:** un flujo con un solo agente alcanza.

## En banca

- **Redactor y validador** con papeles y permisos separados. El validador recalcula desde los datos: no lee solo el informe.
- **Muchos expedientes:** paralelo por expediente, cada uno con su contexto. Además evita mezclar clientes.
- **Independencia de verdad.** Dos agentes con el mismo modelo y el mismo documento no son dos opiniones. No los presentes así ante un comité.

## Errores comunes

1. **Agregar agentes para resolver un prompt mal escrito.**
2. **Votar con copias** y creer que son independientes.
3. **No comparar con un solo agente.**
4. **Pases en texto libre.**
5. **Juntar sin comprobar** que estén todas las partes.
6. **Elegir el framework primero.**

## Práctica guiada

Construye un par redactor-verificador y demuestra si mejora a un agente único.

1. Corre el código y baja el punto ciego de 18 % a 5 %. ¿Qué diseño gana ahora?
2. Quita la comprobación del coordinador. ¿Qué total entrega?
3. Con tu agente real: 30 tareas, versión única y versión con verificador que recibe la fuente.
4. Reporta diferencia por tarea con intervalo (tema 14.7), llamadas y tiempo.
5. Escribe la ficha de pase entre ambos en menos de diez campos.

Quedó bien si estás dispuesto a quedarte con un solo agente cuando los números lo digan.

## Preguntas de entrevista técnica

**1. ¿Cuándo justificas varios agentes?** Trabajo independiente que se puede hacer a la vez, contextos o permisos distintos, o un revisor con información propia. Y medido contra uno solo.

**2. ¿Por qué el voto de cinco copias tiene límite?** Porque comparten puntos ciegos. Solo corrige errores que ocurren al azar.

**3. ¿Qué se pierde al coordinar?** Tiempo, costo y detalle en cada pase.

**4. ¿Cómo evitas que un sistema así se descontrole?** Límites de vueltas y presupuesto, un dueño por recurso, trazas con identificador común y comprobación al unir.

## Dónde profundizar en tu cuaderno

- *Building applications with AI Agents.pdf* y *Agentic_Artificial_Intelligence_Harnessi_260826_072147*, en tu cuaderno 14: por sus títulos, para patrones y casos.

## Comprueba que lo entendiste

1. Tienes 100 documentos de un minuto y 1 minuto de coordinación por agente. ¿Cuántos agentes?
2. Si 25 % de las tareas engaña a todas las copias, ¿cuál es el techo del voto?
3. ¿Qué le darías al revisor de tu informe que el redactor no tuvo?
