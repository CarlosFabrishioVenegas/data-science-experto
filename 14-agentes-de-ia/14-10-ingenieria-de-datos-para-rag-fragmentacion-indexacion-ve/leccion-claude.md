# Ingeniería de datos para RAG: fragmentación, indexación vectorial y CDC

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo, con una norma inventada.

## La idea en una frase

Un RAG falla casi siempre antes de llegar al modelo: porque el texto se partió mal, porque el fragmento perdió su contexto o porque el índice sigue mostrando una versión vieja.

## Intuición

Rompes un manual en papelitos y los metes en una caja. Alguien pregunta: «¿cuál es el plazo para el respaldo en categoría alta?». Buscas y encuentras un papelito que dice: «En la categoría alta, el plazo anterior se reduce a 30 días». ¿El plazo de qué? El título quedó en otro papelito.

Si hubieras escrito el título arriba de cada uno, lo habrías encontrado de inmediato.

Segundo problema. El mes pasado cambió la norma. Metiste los papelitos nuevos y dejaste los viejos. Ahora hay dos respuestas, idénticas salvo por un número, y tu caja no sabe cuál vale. El LLM recibirá la equivocada y la explicará con una redacción impecable.

## Definición formal

**Fragmentar (chunking):** partir documentos en piezas recuperables.

- **Por tamaño,** con o sin repetición entre piezas.
- **Recursiva:** por párrafos; si son largos, por frases.
- **Por frases.**
- **Semántica:** corta donde cambia el tema.
- **Por proposiciones:** cada idea reescrita como frase completa. Es la más cara: usa un LLM.
- **Por estructura:** artículo, inciso, tabla. La mejor para normas.

**Enriquecer:** agregar al fragmento su título, documento y sección antes de calcular el vector.

**Metadatos:** documento, artículo, versión, vigente desde, vigente hasta, permisos.

**Índice vectorial:** estructura para hallar vecinos cercanos rápido. La exacta compara con todos; HNSW recorre un grafo y puede perder alguno.

**CDC (captura de cambios):** en vez de reindexar todo, procesar solo altas, cambios y bajas.

**Arquitectura FTI:** tres procesos separados: *features* (limpiar, partir, indexar), *training* (ajustar) e *inference* (responder). El índice es la entrega del primero.

## Desarrollo paso a paso

**Paso 1. Escribir 60 preguntas con su frase respuesta** antes de partir nada. Incluye excepciones.

**Paso 2. Extraer texto limpio.** Encabezados, tablas y notas al pie. Mira 20 páginas a ojo: aquí se pierde más que en el modelo.

**Paso 3. Probar tres cortes** y medir si la frase respuesta aparece entre los primeros resultados.

**Paso 4. Agregar título y sección** a cada fragmento y volver a medir.

**Paso 5. Definir metadatos** con vigencia y permisos.

**Paso 6. Montar la actualización.** Cada evento lleva identificador, versión y fecha. Repetir un evento no debe cambiar nada.

**Paso 7. Cerrar, no borrar.** Lo derogado queda con fecha de fin, para responder «¿qué decía en 2025?».

**Paso 8. Vigilar:** fragmentos sin título, documentos sin actualizar, preguntas sin resultado.

## Ejemplo resuelto con números

**Cuántas frases rompe un corte.** Una frase de 90 letras y un corte cada 200: se parte cerca de 90/200 = **45 %** de las veces. Con cortes de 400, 22 %. Y con 400 repitiendo 150, la frase siempre cabe entera en alguna pieza, porque 90 es menor que 150.

El precio de repetir: el paso baja de 400 a 250, así que hay 60 % más de vectores.

**Seis cortes de la misma norma** de 30 artículos, con 60 preguntas y tres fragmentos por respuesta:

| Corte | Encuentra la regla | Encuentra la excepción | Letras para el LLM |
|---|---|---|---|
| Cada 200 letras | 63 % | 17 % | 594 |
| Cada 400 | 77 % | 77 % | 1 167 |
| 400, repitiendo 150 | 100 % | 97 % | 1 169 |
| Una frase | 100 % | **23 %** | 253 |
| **Frase con su título** | **100 %** | **100 %** | **357** |
| Artículo completo | 100 % | 100 % | 1 126 |

Tres lecturas:

- La fila «una frase» parece perfecta si solo pruebas reglas. Con excepciones se cae a 23 %: «el plazo anterior» no dice de qué habla.
- **Agregar el título** la lleva a 100 % con apenas 104 letras más.
- El artículo completo acierta igual y cuesta el triple en cada consulta, para siempre.

Aquí la norma es corta y ordenada. En documentos reales los números serán peores; lo que se repite es el orden.

**La norma cambia.** Seis artículos cambian un número y uno se deroga:

| Búsqueda | Da la versión nueva | Muestra el derogado |
|---|---|---|
| Sin filtrar por fecha | **0 de 6** | sí |
| Con vigencia a hoy | 6 de 6 | no |
| Con vigencia al 31 dic 2025 | 0 de 6 (correcto) | sí (correcto) |

¿Por qué cero? Las dos versiones son la misma frase con otro número. Para un vector son casi idénticas, y salió la que estaba primero. **Ningún modelo de vectores arregla eso.** Lo arregla una fecha.

El cambio costó **6 vectores y no 120**. Tres eventos llegaron repetidos y no duplicaron nada, porque el índice compara la versión.

## En Python

```python
import re
import numpy as np
from sklearn.feature_extraction.text import HashingVectorizer, TfidfVectorizer
rng = np.random.default_rng(10)

# 1. Una norma inventada de 30 artículos. La excepción dice «el plazo anterior» y no repite el tema
TEMAS = """inventario de modelos, informe de validación, respaldo de datos, prueba de estrés,
revisión de límites, cambio de parámetros, control de accesos, registro de incidentes,
capacitación del personal, calidad de datos, modelo de proveedor, monitoreo mensual,
revisión del código, documento metodológico, aprobación del comité,
plan de contingencia, prueba de sensibilidad, registro de forzajes, muestra de desarrollo, retiro de modelos,
respuesta a observaciones, revisión de variables, informe de auditoría, segmentos de cartera, ajuste por ciclo,
prueba de recuperación, contrato con terceros, archivo de evidencias, conciliación contable,
tablero de alertas"""
RELLENO = ["El área responsable conserva la evidencia y la entrega a auditoría interna cuando se la pidan.",
           "Las excepciones se comunican por escrito y quedan registradas con fecha, motivo y responsable.",
           "El incumplimiento se reporta al comité, que puede fijar medidas según la gravedad del caso."]
def articulo(k, tema, a=None, b=None):
    a, b = a or 5*rng.integers(12, 36), b or 5*rng.integers(2, 11); x, y = rng.choice(RELLENO, 2, replace=False)
    regla = f"El plazo máximo para {tema} es de {a} días calendario desde el cierre."
    exc = f"En la categoría alta, el plazo anterior se reduce a {b} días hábiles."
    titulo = f"Artículo {k}. {tema.capitalize()}."
    return dict(k=k, tema=tema, a=a, b=b, titulo=titulo, frases=[x, regla, y, exc])
ART = [articulo(k, t) for k, t in enumerate(re.split(r",\s+", TEMAS), 1)]
entero = lambda a: a["titulo"] + " " + " ".join(a["frases"])
con_titulo = lambda a: [a["titulo"] + " " + f for f in a["frases"]]

# 2. Seis formas de partirla, con las mismas 60 preguntas y tres fragmentos por respuesta
texto = "\n".join(map(entero, ART)); fijo = lambda n, paso: [texto[i:i + n] for i in range(0, len(texto), paso)]
CORTES = {"cada 200 letras": fijo(200, 200), "cada 400 letras": fijo(400, 400),
          "400, repitiendo 150": fijo(400, 250), "una frase": [f for a in ART for f in a["frases"]],
          "frase con su título": sum(map(con_titulo, ART), []), "artículo completo": list(map(entero, ART))}
REGLA = [(f"¿Cuál es el plazo máximo para {a['tema']}?", a["frases"][1]) for a in ART]
EXC = [(f"¿Qué plazo tiene {a['tema']} en la categoría alta?", a["frases"][3]) for a in ART]
def encuentra(F, preguntas):
    v = TfidfVectorizer(ngram_range=(1, 2)).fit(F)
    S = (v.transform([p for p, _ in preguntas]) @ v.transform(F).T).toarray()
    return np.mean([any(r in F[i] for i in np.argsort(-s)[:3]) for s, (_, r) in zip(S, preguntas)])
for q, F in CORTES.items():
    print(f"{q:20s} {len(F):3d} fragmentos · regla {encuentra(F, REGLA):4.0%} ·",
          f"excepción {encuentra(F, EXC):4.0%} · {3*np.mean(list(map(len, F))):.0f} letras para el LLM")

# 3. La norma cambia: el índice recibe eventos y solo recalcula lo distinto (CDC)
vec = HashingVectorizer(ngram_range=(1, 2), n_features=2**16, alternate_sign=False)
class Indice:
    def __init__(s): s.F, s.version, s.calculos = [], {}, 0
    def recibe(s, op, k, version, desde, art=None):
        if version <= s.version.get(k, 0): return          # repetido o llegó tarde: no hace nada
        s.version[k] = version; nuevos = con_titulo(art) if op != "baja" else []
        for x in s.F:                                      # lo que ya no está se cierra; no se borra
            if x["k"] == k and x["hasta"] == "9999" and x["t"] not in nuevos: x["hasta"] = desde
        vigentes = {x["t"] for x in s.F if x["k"] == k and x["hasta"] == "9999"}
        for t in nuevos:
            if t not in vigentes:
                s.calculos += 1; s.F.append(dict(k=k, t=t, v=vec.transform([t]), desde=desde, hasta="9999"))
    def busca(s, q, fecha=None):
        C = [x for x in s.F if fecha is None or x["desde"] <= fecha < x["hasta"]]; z = vec.transform([q])
        return max(C, key=lambda x: (x["v"] @ z.T).toarray()[0, 0])["t"]
I = Indice(); [I.recibe("alta", a["k"], 1, "2025-01-01", a) for a in ART]
print("carga inicial:", I.calculos, "vectores"); I.calculos = 0
cambian = ART[:6]; nuevos = [articulo(a["k"], a["tema"], a["a"] - 15, a["b"]) for a in cambian]
for a, m in zip(cambian, nuevos): m["frases"][0], m["frases"][2] = a["frases"][0], a["frases"][2]
eventos = [("cambio", m["k"], 2, "2026-07-01", m) for m in nuevos] + [("baja", 30, 2, "2026-07-01", None)]
for e in eventos + eventos[:3]: I.recibe(*e)               # tres eventos llegan dos veces
print(f"seis artículos cambian y uno se deroga: se recalculan {I.calculos} vectores, no {4*len(ART)}")
for q, fecha in (("sin filtrar por fecha", None), ("hoy", "2026-12-22"), ("al 31 dic 2025", "2025-12-31")):
    r = [I.busca(p, fecha) for p, _ in REGLA[:6]]
    print(f"{q:22s} da la versión nueva en {sum(m['frases'][1] in x for m, x in zip(nuevos, r))} de 6;",
          "¿sale el artículo derogado?", "Tablero" in I.busca(REGLA[29][0], fecha))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La fuente avisa los cambios.** Si no, compara huellas de los archivos cada noche.
- **Eventos desordenados.** La versión 3 puede llegar antes que la 2. Sin comparar versiones, gana la vieja.
- **Cambias de modelo de vectores.** Los viejos y los nuevos no se pueden mezclar. Índice nuevo completo y cambio de una vez.
- **Tablas.** Partidas por letras son basura. Convierte cada fila en una frase con sus encabezados.
- **Permisos.** El filtro va **antes** de buscar. Si filtras después, puedes quedarte sin resultados o mostrar de más.

## Comparación con alternativas

| Decisión | Empieza con | Cambia si |
|---|---|---|
| Corte | estructura y título | el texto no tiene estructura |
| Búsqueda | palabras y vectores juntos | solo hay un tipo de pregunta |
| Base | la que ya tienes, con extensión de vectores | millones de fragmentos o mucha carga |
| Índice | exacto hasta unas decenas de miles | la latencia molesta |
| Actualización | cada noche | un dato viejo de horas hace daño |

## En minería y cemento

- **Procedimientos de seguridad.** Una versión derogada puede costar una vida. Vigencia obligatoria y prueba automática: lo derogado no aparece.
- **Manuales de fabricantes.** Mil páginas con tablas de tolerancias. El modelo exacto del equipo va en los metadatos, porque los valores cambian entre modelos.
- **Historial de fallas.** Cada orden es un fragmento, con equipo, fecha y componente para filtrar.

## En banca

- **Agente de validación.** Resoluciones de la SBS y políticas internas con sus modificatorias. La pregunta siempre lleva fecha: «¿qué exigía cuando se aprobó este modelo?».
- **Trazabilidad.** Cada respuesta guarda el identificador y la versión de los fragmentos usados.
- **Prueba para el comité:** 20 preguntas sobre artículos modificados. Debe salir solo el texto vigente.

## Errores comunes

1. **Elegir el tamaño de fragmento por costumbre.**
2. **Probar solo preguntas fáciles** y no excepciones.
3. **Indexar versiones nuevas sin cerrar las viejas.**
4. **Partir a mitad de una tabla.**
5. **Reindexar todo cada noche** cuando cambian diez documentos.
6. **No guardar qué fragmentos se usaron.**

## Práctica guiada

Indexa un conjunto de normas con versiones y comprueba que una derogada ya no aparece.

1. Corre el código y prueba 400 letras repitiendo 80. ¿Vuelven a romperse frases?
2. Agrega el título a los cortes de tamaño fijo. ¿Cuánto mejora la excepción?
3. Cambia la palabra «plazo» por «tiempo» en las preguntas. ¿Qué corte sufre más y por qué?
4. Simula un evento de versión 3 que llega antes que la 2.
5. Repite con cinco normas públicas reales y 30 preguntas tuyas.

Quedó bien si tienes una prueba automática que falla cuando aparece un artículo derogado.

## Preguntas de entrevista técnica

**1. ¿Cómo eliges el tamaño de fragmento?** Con preguntas de respuesta conocida, midiendo si la frase correcta se recupera y cuánto texto le mando al LLM.

**2. ¿Por qué enriquecer con el título?** Porque muchas frases no nombran su tema. El vector solo sabe lo que está escrito.

**3. ¿Cómo actualizas un índice?** Por eventos con identificador y versión, recalculando solo lo que cambió y cerrando vigencias.

**4. ¿Qué metadatos son indispensables?** Documento, sección, versión, vigencia y permisos.

## Dónde profundizar en tu cuaderno

- *llmengineershandbooks*, en tu cuaderno 14: por su título, para la arquitectura FTI y los procesos de indexación.
- *arquitectura_agentic_rag.md* e *Investigacion gpt Rag*, en el mismo cuaderno: tus propias notas sobre el tema.

## Comprueba que lo entendiste

1. Tus frases miden 120 letras y cortas cada 300. ¿Qué porcentaje se rompe, más o menos?
2. ¿Por qué un mejor modelo de vectores no distingue la versión vigente?
3. ¿Qué pasa si el filtro de permisos se aplica después de traer los tres mejores?
