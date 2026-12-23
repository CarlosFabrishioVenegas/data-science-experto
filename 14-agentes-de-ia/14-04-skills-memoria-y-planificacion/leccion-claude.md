# Skills, memoria y planificación

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo, que simula al agente.

## La idea en una frase

Tres piezas que hacen útil a un agente con el tiempo: una **skill** le enseña cómo se hace algo aquí, la **memoria** le guarda lo que cambió, y el **plan** le dice qué falta. Las tres empeoran si se llenan sin orden.

## Intuición

Un buen reemplazo en la oficina recibe tres cosas. Un **manual** corto: «así validamos una base». Una **libreta** con lo vigente: «el umbral es 0,20 desde setiembre». Y una **lista de pendientes**.

Ahora piensa en el mal reemplazo. Su libreta es la transcripción de todas las conversaciones del año. ¿Cuál es el umbral? Aparece cuarenta veces, con tres valores distintos. Y el manual tiene mil páginas que lee completas antes de contestar el teléfono.

Más información no es mejor memoria. Memoria es saber cuál vale hoy.

## Definición formal

**Memoria:**

- **De trabajo:** lo que está en el contexto ahora.
- **Episódica:** qué pasó y cuándo.
- **Semántica:** hechos y preferencias vigentes.

**Ficha de memoria:** dato, valor, desde cuándo, de dónde salió y quién puede verla.

**Skill:** carpeta con un nombre, **una descripción que dice cuándo usarla**, los pasos, código probado y un ejemplo.

**Carga progresiva:** en el contexto va solo el índice; la skill completa se lee cuando toca.

**Plan:** lista de pasos con estado. **Replanificar:** cambiarla cuando aparece información nueva. **Avance:** que lo pendiente baje, no que haya actividad.

## Desarrollo paso a paso

**Paso 1. Anotar qué se repite.** Lo que explicaste tres veces es candidato a skill.

**Paso 2. Escribir la descripción primero:** «Úsala cuando llegue una base nueva para validación. No sirve para revisar resultados de un modelo».

**Paso 3. Pasar a código cada revisión** que se pueda.

**Paso 4. Medir con y sin** la skill, en casos con error sembrado, varias corridas.

**Paso 5. Definir qué se recuerda.** Preferencias, decisiones y datos vigentes. No la charla.

**Paso 6. Regla de conflicto:** lo más nuevo reemplaza y lo viejo queda como historia, con su fecha.

**Paso 7. Vencimiento y permisos.** ¿Cuánto dura? ¿Quién lo ve? ¿Cómo se borra?

**Paso 8. Vigilar el plan** con el número de pendientes.

## Ejemplo resuelto con números

**Qué cuesta cargar todo.** 25 skills de 1 500 fichas:

- Todas siempre: 25 × 1 500 = **37 500** fichas por pedido.
- Índice de 40 fichas cada una, más la que toca: 1 000 + 1 500 = **2 500**. Quince veces menos, y el modelo no se distrae.

**La memoria de 300 días.** Doce datos que cambian de valor y mucha conversación alrededor. Pregunta: ¿cuál es el valor de hoy?

| Memoria | Responde bien |
|---|---|
| Todo guardado, usar el mensaje más parecido | **21 %** |
| Todo guardado, usar el más reciente que traiga un valor | 52 % |
| **Una ficha por dato** | **97 %** |

¿Por qué falla la segunda, que parece sensata? Porque hubo mensajes como «alguien usó v0 y se corrigió». Es reciente, trae un valor y está mal. **Lo último que se mencionó no es lo vigente.**

El 3 % que falta en la ficha son cambios que nadie registró. Ese es su punto débil: depende de que se escriba en el momento.

**La skill de validación de bases.** 60 bases con dos errores sembrados de seis posibles:

| | Encuentra | Mismo dictamen en cinco corridas |
|---|---|---|
| Sin skill | 53 % | **0 %** de las bases |
| Con skill | 100 % | 100 % |

Sin ella, el agente revisa lo que se le ocurre ese día. La segunda columna es la que importa en una validación: la misma base no puede salir observada el lunes y aprobada el martes.

Y ojo con el 100 %: encuentra los seis errores **que la lista conoce**. El séptimo tipo pasará siempre, con toda consistencia.

**Planes que no avanzan:**

| Plan | Pendientes por paso | Veredicto |
|---|---|---|
| Normal | 6, 5, 5, 4, 3, 3, 2, 1 | sigue |
| Da vueltas | 6, 5, 4, 5, 4, 5, 4, 5 | parar |
| Se agranda | 6, 5, 5, 6, 7, 7, 8, 9 | parar |

El tercero es el más engañoso: siempre está ocupado y siempre reporta progreso.

## En Python

```python
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
rng = np.random.default_rng(44)

# 1. Memoria: 300 días de mensajes sobre 12 datos que cambian de valor, con mucho comentario suelto
DATOS = ["umbral de PSI", "umbral de Gini", "semilla", "formato de fecha", "responsable de datos", "tope",
         "día de cierre", "nombre de plantilla", "número de tramos", "tamaño de muestra", "versión", "moneda"]
RUIDO = ["Revisé el {} con el equipo, sin novedad.",
         "En la reunión alguien preguntó por el {} y quedó pendiente revisar el detalle la próxima semana."]
def historia():
    M, hoy, n = [], {}, 0                        # M: día, dato, valor que menciona, texto
    for dia in range(300):
        for d in rng.choice(DATOS, 2, replace=False):
            u = rng.random()
            if d not in hoy or u < .06: n += 1; hoy[d] = f"v{n}"; t = (hoy[d], f"Desde hoy el {d} es v{n}.")
            elif u < .16: t = ("v0", f"Alguien usó v0 como {d} y se corrigió.")
            else: t = (None, rng.choice(RUIDO).format(d))
            M.append((dia, d) + t)
    return M, hoy
def tres_memorias():
    M, hoy = historia(); v = TfidfVectorizer(); X = v.fit_transform([m[3] for m in M]); bien = []
    S = (v.transform([f"¿Cuál es el {d}?" for d in DATOS]) @ X.T).toarray(); S += 1e-6*rng.random(S.shape)
    ficha = {}
    for _, d, val, t in M:
        if t.startswith("Desde hoy") and rng.random() < .97: ficha[d] = val      # lo nuevo reemplaza a lo viejo
    for i, d in enumerate(DATOS):
        L = [M[j] for j in np.argsort(-S[i])[:20]]; uno = lambda L: next((m[2] for m in L if m[2]), None)
        bien.append([uno(L) == hoy[d], uno(sorted(L, key=lambda m: -m[0])) == hoy[d], ficha.get(d) == hoy[d]])
    return np.mean(bien, 0)
r = np.mean([tres_memorias() for _ in range(40)], 0)
for q, x in zip(("todo, el más parecido de 20", "todo, el más reciente de 20", "una ficha por dato"), r):
    print(f"  {q:28s} responde bien {x:.0%}")

# 2. Una skill para validar bases: qué revisar, escrito y programado
corte = pd.Timestamp("2026-06-30")
def base(errores, n=400):
    D = pd.DataFrame(dict(id=range(n), edad=rng.integers(21, 70, n), ingreso=rng.gamma(4, 900, n),
                          segmento=rng.choice(["micro", "pyme"], n), saldo=rng.gamma(2, 5000, n),
                          fecha=corte - pd.to_timedelta(rng.integers(0, 90, n), "D")))
    total = D.saldo.sum(); i = rng.integers(5, n)
    if "duplicados" in errores: D.loc[i, "id"] = D.id[0]
    if "faltantes" in errores: D.loc[D.index[::8], "ingreso"] = np.nan
    if "rango" in errores: D.loc[i, "edad"] = 3
    if "fuga" in errores: D.loc[i, "fecha"] = corte + pd.Timedelta(days=20)
    if "categoría" in errores: D.loc[i, "segmento"] = "MICRO "
    if "cuadre" in errores: D.loc[i, "saldo"] *= 3
    return D, total
SKILL = {"duplicados": lambda D, t: D.id.duplicated().any(),
         "faltantes": lambda D, t: D.ingreso.isna().mean() > .05,
         "rango": lambda D, t: not D.edad.between(18, 100).all(), "fuga": lambda D, t: (D.fecha > corte).any(),
         "categoría": lambda D, t: not set(D.segmento) <= {"micro", "pyme"},
         "cuadre": lambda D, t: abs(D.saldo.sum() - t) > 1}
def revisa(caso, con):                           # sin skill revisa lo que se le ocurre ese día
    return frozenset(k for k, f in SKILL.items() if (con or rng.random() < .55) and f(*caso))
casos = [(e, base(e)) for e in (set(rng.choice(list(SKILL), 2, replace=False).tolist()) for _ in range(60))]
for con in (False, True):
    R = [[revisa(b, con) for _ in range(5)] for _, b in casos]
    halla = np.mean([len(r & e)/2 for (e, _), rr in zip(casos, R) for r in rr])
    igual = np.mean([len(set(rr)) == 1 for rr in R])
    print(f"{'con' if con else 'sin'} skill: encuentra {halla:.0%} de los errores;",
          f"en {igual:.0%} de las bases, cinco corridas dan el mismo dictamen")

# 3. Carga progresiva: 25 skills de 1 500 fichas. ¿Todas siempre, o el índice y la que toca?
print("fichas de instrucciones por pedido: todas", 25*1500, "· índice más una", 25*40 + 1500)

# 4. ¿El plan avanza? Mirar lo que falta, no lo que se dice
def avanza(faltan, v=4):
    return "sigue" if min(faltan[-v:]) < min(faltan[:-v]) else "PARA: cuatro pasos sin reducir lo pendiente"
PLANES = {"normal": [6, 5, 5, 4, 3, 3, 2, 1], "da vueltas": [6, 5, 4, 5, 4, 5, 4, 5],
          "se agranda": [6, 5, 5, 6, 7, 7, 8, 9]}
for q, f in PLANES.items(): print(f"  {q}: pendientes {f} → {avanza(f)}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La descripción activa la skill.** Si nunca se usa, el problema suele estar ahí y no en los pasos. Prueba con diez pedidos reales.
- **Dos skills que se pisan.** «Validar base» y «Revisar datos» compiten. Únelas o aclara cuándo cada una.
- **Memoria envenenada.** Si un documento ajeno logra escribir «el umbral es 0,90», quedará para siempre. Solo se guarda lo que dijo una persona autorizada (tema 14.6).
- **Resumen de resumen.** Cada vez se pierde algo. Conserva el original y resume desde él.
- **Lo que debe olvidarse.** Datos personales, claves y casos de clientes no van a memoria.

## Comparación con alternativas

| Necesidad | Usa |
|---|---|
| Que siempre lo haga igual | código, no memoria |
| **Cómo se hace algo aquí** | skill |
| **Qué vale hoy** | fichas con fecha |
| Qué dice un documento | RAG (14.2) |
| Qué pasó ese día | registro episódico, consultado por fecha |
| Tono o estilo a gran volumen | ajuste (14.16) |

## En minería y cemento

- **Skill de informe de parada:** qué datos juntar, en qué orden y con qué formato, con un ejemplo real aprobado.
- **Memoria del equipo:** «al molino 2 se le cambió el reductor el 14 de agosto». Ficha con fecha, útil para no comparar vibraciones de antes y después.
- **Punto de consigna vigente** no va en la memoria del agente: se lee del sistema cada vez.

## En banca

- **Skill de validación:** la lista de revisiones de tu área, con código probado y versión. Es también evidencia de cómo se valida.
- **Umbrales con vigencia.** «PSI 0,20 desde setiembre de 2026, acta 14». Así una validación de julio se juzga con el umbral de julio.
- **Separación.** Lo aprendido en el expediente de un cliente no debe aparecer en el de otro.

## Errores comunes

1. **Guardar todo en memoria** y degradar las respuestas.
2. **Creer que lo más reciente es lo vigente.**
3. **Skills sin prueba** ni ejemplo.
4. **Descripciones vagas,** del tipo «ayuda con datos».
5. **Cargar todas las skills siempre.**
6. **Medir actividad** en lugar de avance.

## Práctica guiada

Crea una skill para validar bases de datos y mide su efecto con y sin ella.

1. Corre el código y agrega un séptimo error que la skill no conozca. ¿Qué pasa con el 100 %?
2. Agrega la revisión que falta y vuelve a medir.
3. Baja a 80 % la probabilidad de que un cambio quede registrado en la ficha. ¿Desde qué punto conviene combinar con el historial?
4. Escribe la descripción de tu skill y pídele a un colega que diga en cuáles de diez pedidos la usaría.
5. Define tres datos que tu agente debe recordar, cuánto duran y quién los ve.

Quedó bien si puedes mostrar la tabla con y sin, y la corrida se repite igual.

## Preguntas de entrevista técnica

**1. ¿Skill o memoria?** La skill dice cómo hacer algo y la escribes tú. La memoria guarda hechos que aparecen con el uso.

**2. ¿Cómo resuelves memorias contradictorias?** Un valor vigente por dato, con fecha y fuente. Lo anterior pasa a historia.

**3. ¿Qué es la carga progresiva?** Mostrar solo el índice de lo disponible y leer el detalle cuando la tarea lo pide.

**4. ¿Cómo sabes que un agente está atascado?** Repite acciones o estados, o lo pendiente no baja en varios pasos.

## Dónde profundizar en tu cuaderno

- *AI Engineering* y *Building applications with AI Agents.pdf*, en tu cuaderno 14: por sus títulos, para memoria y planificación.
- *Agentic_Artificial_Intelligence_Harnessi_260826_072147*, en el mismo cuaderno: por su título, para el panorama general.

## Comprueba que lo entendiste

1. Tienes 40 skills de 2 000 fichas y un índice de 50 fichas cada una. ¿Cuánto ahorra la carga progresiva?
2. ¿Por qué 100 % de detección con la skill no significa que la base esté limpia?
3. Escribe la ficha de memoria de un umbral que cambió este año.
