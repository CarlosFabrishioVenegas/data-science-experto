# Grafos de conocimiento y GraphRAG

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo, con una norma inventada.

## La idea en una frase

La búsqueda por parecido encuentra textos que hablan de lo mismo. Un grafo encuentra textos **conectados**, aunque no se parezcan en nada.

## Intuición

Buscas a una persona en un pueblo. Con fotos puedes hallar a alguien parecido a ella. Pero si preguntas «¿quién es el padrino del hermano de Rosa?», las fotos no sirven. Necesitas saber quién está relacionado con quién.

Una norma es igual. El artículo 37 habla de sanciones y dice «rige el artículo anterior». Ese remite al 23, sobre validación, que remite al 10, sobre calidad de datos. Para cumplir el 37 hay que leer el 10, y sus palabras no tienen nada en común. La búsqueda por vectores nunca lo traerá.

Ahora la advertencia. Hacer el árbol genealógico de todo el pueblo cuesta meses. Si la mayoría te pregunta «¿dónde vive Rosa?», sobraba.

## Definición formal

**Grafo de conocimiento:** entidades (nodos) unidas por relaciones con nombre (aristas), cada una con propiedades.

**Tripleta:** (artículo 37, cita a, artículo 36).

**Ontología o esquema:** qué tipos de nodos y relaciones se permiten. Pocos y claros.

**Cypher,** el lenguaje de consulta más usado:

```
MATCH (a:Articulo {numero: 37})-[:CITA*1..3]->(b:Articulo)
WHERE b.vigente_hasta IS NULL
RETURN DISTINCT b.numero, b.titulo
```

El `*1..3` pide entre uno y tres saltos.

**GraphRAG,** tres usos:

1. **Vecindario:** hallar el nodo de partida con vectores y traer lo conectado.
2. **Camino:** explicar cómo se llega de A a B.
3. **Comunidades:** agrupar nodos muy unidos y resumir cada grupo, para preguntas globales como «¿de qué trata todo esto?».

## Desarrollo paso a paso

**Paso 1. Reunir preguntas reales** y contar cuántas necesitan varios saltos. Si son menos de una de cada diez, detente aquí.

**Paso 2. Medir la búsqueda híbrida** (palabras y vectores) en esas preguntas. Es la vara.

**Paso 3. Diseñar un esquema mínimo:** tres tipos de nodo y tres relaciones.

**Paso 4. Extraer relaciones.** Con reglas donde el texto sea regular, con un LLM donde no.

**Paso 5. Medir la extracción** contra 50 documentos leídos por una persona. Precisión y cobertura.

**Paso 6. Unificar entidades.** «SBS», «Superintendencia» y «la Superintendencia de Banca» son un nodo.

**Paso 7. Cargar, consultar y comparar** con la vara del paso 2.

**Paso 8. Definir cómo se actualiza** cuando cambia un documento.

## Ejemplo resuelto con números

**A mano.** El artículo 5 cita al 2 y al 3; el 3 cita al 1; el 2 no cita a nadie. ¿Qué hay que leer para cumplir el 5?

- Un salto: 2 y 3. Dos saltos: 1. Total: **{1, 2, 3}**.
- ¿Y si cambia el 1? Se recorre al revés: lo cita el 3, y al 3 lo cita el 5. Hay que revisar **3 y 5**.

**Una norma de 40 artículos** con 62 referencias cruzadas entre capítulos.

**Primero, la extracción:**

| Regla | Relaciones | Precisión | Cobertura |
|---|---|---|---|
| Buscar «artículo» y un número | 51 | **22 %** | **18 %** |
| Sin encabezado, con plurales y «el anterior» | 62 | 100 % | 100 % |

La primera regla parece razonable y es un desastre: cuenta el encabezado de cada artículo como si se citara a sí mismo, y de «los artículos 4 y 7» no saca nada. El grafo se habría dibujado igual de bonito.

**Qué encuentra cada uno,** en los 26 artículos con cadenas de tres saltos:

| Distancia | Vectores, 8 resultados | Grafo |
|---|---|---|
| 1 salto | 46 % | 100 % |
| 2 saltos | 24 % | 100 % |
| 3 saltos | **16 %** | 100 % |

Ocho artículos de 40 al azar ya darían 20 %. A tres saltos, la búsqueda por parecido no aporta nada.

**Y la otra cara:** en preguntas directas («¿qué se define sobre validación?») los vectores solos resuelven el **100 %**. Ahí el grafo era puro costo.

**Lo que ningún buscador contesta.** El artículo 8 tiene 4 citas directas. Si cambia, hay que revisar **22**. Esa lista de impacto suele justificar el grafo por sí sola.

## En Python

```python
import re
import networkx as nx
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
rng = np.random.default_rng(17)

# 1. Una norma inventada: 40 artículos en ocho capítulos, con referencias cruzadas
CAP = {"inventario": "modelos registro dueño categoría uso",
       "datos": "fuentes calidad faltantes muestra trazabilidad",
       "desarrollo": "variables supuestos ajuste documentación código",
       "validación": "réplica comparación hallazgos independencia informe",
       "comité": "aprobación acta quórum decisión sesión",
       "seguimiento": "umbrales alertas indicadores frecuencia deterioro",
       "proveedores": "contrato licencia evidencia tercero confidencialidad",
       "sanciones": "incumplimiento medida plazo descargo reincidencia"}
capitulo = [c for c in CAP for _ in range(5)]; T, real = {}, set()     # textos y relaciones verdaderas
CITA = ["", " Se aplica lo dispuesto en el artículo {}.", " Rigen también los artículos {} y {}.",
        " Salvo lo previsto en los artículos {}, {} y {}."]
for k, c in enumerate(capitulo, 1):
    w = rng.permutation(CAP[c].split()); otros = [j for j in range(1, k) if capitulo[j - 1] != c]
    J = sorted(rng.choice(otros, min(len(otros), rng.integers(0, 4)), replace=False).tolist()) if otros else []
    T[k] = f"Artículo {k}. Sobre {c}: {w[0]}, {w[1]}. La entidad define: {w[2]}, {w[3]}, {w[4]}."
    T[k] += CITA[len(J)].format(*J)
    if k > 1 and rng.random() < .25: T[k] += " Esto complementa el artículo anterior."; J.append(k - 1)
    real |= {(k, j) for j in J}

# 2. Sacar relaciones del texto y medir la extracción antes de confiar en el grafo
def v1(k, t): return {(k, int(j)) for j in re.findall(r"[Aa]rtículo (\d+)", t)}
def v2(k, t):                                    # sin el encabezado, con plurales y con «el artículo anterior»
    t = t.split(". ", 1)[1]; grupos = re.findall(r"artículos? ([\d, y]+)", t)
    J = {int(j) for g in grupos for j in re.findall(r"\d+", g)}
    return {(k, j) for j in J | ({k - 1} if "artículo anterior" in t else set())}
for q, f in (("versión 1", v1), ("versión 2", v2)):
    E = set().union(*(f(k, t) for k, t in T.items())); bien = len(E & real)
    print(f"{q}: {len(E)} relaciones, precisión {bien/len(E):.0%}, cobertura {bien/len(real):.0%}")
G = nx.DiGraph(); G.add_nodes_from(T); G.add_edges_from(E)

# 3. «¿Qué debo leer para cumplir el artículo X?»: lo que cita y lo que citan los citados
v = TfidfVectorizer(ngram_range=(1, 2)); M = v.fit_transform(T.values()); S = (M @ M.T).toarray()
np.fill_diagonal(S, -1); R = nx.DiGraph(sorted(real))
saltos = {k: nx.single_source_shortest_path_length(R, k) for k in R}
def vectores(k): return {int(i) + 1 for i in np.argsort(-S[k - 1])[:8]}          # los 8 más parecidos
def grafo(k): return set(nx.single_source_shortest_path_length(G, k, cutoff=3))
casos = [k for k in R if 3 in saltos[k].values()]; print(len(casos), "artículos con cadenas de tres saltos")
for h in (1, 2, 3):
    V = {k: {j for j, x in saltos[k].items() if x == h} for k in casos}
    a, b = (np.mean([len(f(k) & V[k])/len(V[k]) for k in casos]) for f in (vectores, grafo))
    print(f"  a {h} salto(s): vectores encuentra {a:.0%}, grafo {b:.0%}")
k = max(casos, key=lambda k: len(saltos[k])); j = next(j for j, x in saltos[k].items() if x == 3)
print(T[k], "\n  un camino:", " → ".join(map(str, nx.shortest_path(G, k, j))))

# 4. Preguntas de un solo artículo: ¿hacía falta el grafo?
z = (v.transform([f"¿Qué define la entidad sobre {c}?" for c in CAP]) @ M.T).toarray().argmax(1)
print(f"preguntas directas, solo con vectores: {np.mean([capitulo[i] == c for i, c in zip(z, CAP)]):.0%}")

# 5. Lo que solo el grafo contesta: impacto de un cambio
citado = max(G.in_degree, key=lambda x: x[1])[0]
print(f"el artículo {citado} tiene {G.in_degree(citado)} citas directas; si cambia, hay que revisar",
      len(nx.ancestors(G, citado)))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **El grafo es tan bueno como la extracción.** Aquí llegó a 100 % porque el texto es regular. Con contratos reales y un LLM, mide y publica el número.
- **Errores que se multiplican.** Con 90 % de cobertura por relación, un camino de tres saltos sobrevive 0,9³ = 73 % de las veces.
- **Nodos imán.** «El banco» conectado con todo hace que cualquier par esté a dos saltos. Quítalo o limita los saltos.
- **Relaciones sin vigencia.** Igual que en los fragmentos (tema 14.10): fecha de inicio y de fin.
- **Ciclos.** El 3 cita al 7 y el 7 al 3. Limita la profundidad.

## Comparación con alternativas

| Pregunta | Herramienta |
|---|---|
| «¿Qué dice sobre X?» | híbrida (14.2) |
| «¿Cuánto, cuántos, en qué mes?» | SQL |
| **«¿Con qué se conecta? ¿Qué afecta?»** | grafo |
| «¿De qué trata todo?» | resúmenes por comunidad |
| Relación simple y fija | una tabla de referencias |

La última fila importa: para citas entre artículos, una tabla de dos columnas y una consulta recursiva en SQL hacen lo mismo. La base de grafos se justifica con muchos tipos de relación.

## En minería y cemento

- **Árbol de equipos.** Molino → reductor → rodamiento → proveedor → lote. «¿Qué otros equipos usan rodamientos del lote que falló?».
- **Causas de parada.** Falla → causa → acción, sacado de órdenes. Sirve para ver cadenas que se repiten.
- **Permisos y procedimientos:** qué procedimiento depende de cuál, antes de cambiar uno.

## En banca

- **Mapa de modelos.** Un modelo alimenta a otro: la PD entra a provisiones, a precio y a límites. Si cambia, ¿a quién aviso? Es el inventario que pide el regulador, hecho consulta.
- **Norma y evidencia.** Requisito → control → documento. Un requisito sin control se ve como un nodo suelto.
- **Fraude.** Clientes que comparten teléfono, dirección o dispositivo. Es el uso más antiguo y probado.

## Errores comunes

1. **Construir el grafo antes de probar** que la búsqueda híbrida no alcanza.
2. **No medir la extracción.**
3. **Esquemas de cuarenta tipos** que nadie mantiene.
4. **No unificar nombres.**
5. **Mostrar el dibujo del grafo** como resultado. La respuesta es el resultado.

## Práctica guiada

Construye el grafo de una norma con sus artículos, definiciones y referencias cruzadas y consúltalo.

1. Corre el código y escribe la consulta «artículos que nadie cita y que no citan a nadie».
2. Borra al azar 10 % de las relaciones. ¿Cuánto cae la cobertura a tres saltos?
3. Agrega nodos de definición: «dato crítico se define en el artículo 7».
4. Toma una norma pública real, extrae sus referencias y revisa 30 a mano.
5. Compara con la búsqueda híbrida en 20 preguntas: 10 directas y 10 de varios saltos.

Quedó bien si puedes decir en qué porcentaje de tus preguntas el grafo gana.

## Preguntas de entrevista técnica

**1. ¿Cuándo usarías GraphRAG?** Cuando las preguntas necesitan varios saltos o impacto de cambios, y lo comprobé contra una búsqueda híbrida.

**2. ¿Cómo aseguras la calidad de las tripletas?** Muestra revisada por personas, precisión y cobertura, esquema cerrado y unificación de entidades.

**3. ¿Diferencia entre un grafo y una tabla de relaciones?** Ninguna de fondo. El grafo hace cómodo recorrer caminos largos y tipos variados.

**4. ¿Qué riesgo tiene?** Mantenimiento: si la norma cambia y el grafo no, responde con seguridad algo falso.

## Dónde profundizar en tu cuaderno

- *292 - Essential-GraphRAG*, en tu cuaderno 08: por su título, es la lectura principal.
- *arquitectura_agentic_rag.md*, en tu cuaderno 14: tus notas de arquitectura.

## Comprueba que lo entendiste

1. El 9 cita al 4; el 4, al 2 y al 6; el 6, al 1. ¿Qué lees para cumplir el 9? ¿Qué revisas si cambia el 1?
2. Tu extracción cubre 80 %. ¿Qué parte de los caminos de dos saltos sobrevive?
3. ¿Por qué el buscador por vectores no llega a tres saltos aunque le pidas más resultados?
