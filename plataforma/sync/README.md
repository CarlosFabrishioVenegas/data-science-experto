# Subida automática del notebook a GitHub

Cuando la plataforma termina de crear el notebook de práctica de un tema, dispara una tarea programada de Claude. La tarea lo ejecuta con Python, corrige las celdas que fallen, lo sube a la carpeta del tema como `practica.ipynb` y deja el resultado en la base de la plataforma, que entonces muestra «En GitHub» y el botón «Abrir en Colab».

## Archivos

| Archivo | Para qué sirve |
|---|---|
| `nbsrc.py` | Mismo formato que la plataforma: celdas `%%md`, `%%html` y `%%code`, exportación a `.ipynb` con el enlace a Colab y la huella `h` del código. |
| `extraer.py` | Saca el texto de un asset leído con `read_asset` y da su tamaño y sha256. |
| `verificar.py` | Ejecuta el notebook completo y lista las celdas que fallan, con su traza. |
| `publicar.py` | Escribe `practica.ipynb` sin salidas en la carpeta del tema y actualiza su README. |
| `juntar.py` | Une las partes de un asset leído con `read_asset`, comprueba su sha256 y lo escribe en la carpeta del tema. |
| `documentos.py` | Deja una fila por archivo subido en el README del tema y quita enlaces de cuadernos de NotebookLM de los `.md` y `.html`. |
| `temas.py` | Crea las carpetas de los temas nuevos (README, `practica.ipynb` de plantilla y `graficos/`), agrega sus filas al README del ámbito, suma las fuentes nuevas a `fuentes.md` y actualiza los conteos del README del ámbito y del principal. |

## Pedido (lo manda la plataforma)

JSON con `id` (del pedido), `tema` (p. ej. `m01-t01`), `nombre`, `carpeta` (ruta del tema en este repo), `nb` y `src` (ids de los assets del notebook y de su fuente en el artefacto), `h` (huella de la fuente) y `ds` (dataset de Kaggle, si hay).

## Resultado (lo lee la plataforma)

Documento `data/users/<usuario>/espacio/gh/<tema>` en la base del artefacto:

```json
{"req": "<id del pedido>", "ok": true, "at": "<fecha ISO>", "sha": "<commit corto>",
 "h": "<huella de la fuente final>", "nb": "<asset .json final>", "src": "<asset fuente final>",
 "code": 0, "ran": 0, "bad": 0, "py": "CPython 3.x", "msg": ""}
```

Con `ok: false`, `msg` explica en una frase por qué no se subió.

## Pedido de documentos (tipo `docs`)

La plataforma lo manda después de armar el documento en APA, o con «Subir todo a GitHub». JSON con `id`, `tipo: "docs"`, `tema`, `nombre`, `carpeta` y `files`: una lista de `{nombre, asset, sha, bytes}` con el informe y la teoría de NotebookLM, las infografías, la lección, el artículo, `linkedin.html`, `documento-apa.pdf` y `documento-apa.md`, y las diapositivas que hace Claude (`diapositivas.pdf` y `diapositivas.md`). Cada asset es una copia binaria temporal: la plataforma la borra cuando ve el resultado.

```bash
python3 -I plataforma/sync/juntar.py <sha> <carpeta> <nombre> <parte1> [<parte2> …]
python3 -I plataforma/sync/documentos.py --carpeta <carpeta> --repo . <nombre1> <nombre2> …
```

Resultado en `data/users/<usuario>/espacio/gh/<tema>-docs`:

```json
{"req": "<id del pedido>", "ok": true, "at": "<fecha ISO>", "sha": "<commit corto>", "files": ["documento-apa.pdf", "…"], "msg": ""}
```

## Pedido de temas nuevos (tipo `temas`)

Cuando Fabrishio agrega libros a un cuaderno de NotebookLM, la plataforma reindexa ese ámbito (Ajustes → «Fuentes nuevas en tus cuadernos»): Claude une el inventario del cuaderno con la malla, agrega al menos 3 temas al final del ámbito, escribe sus lecciones y suma a las lecciones ya escritas una sección «Novedades de las fuentes nuevas». Después manda un solo pedido con las carpetas, las fuentes y las lecciones:

```json
{"id": "<id>", "tipo": "temas", "at": "<fecha ISO>",
 "ambitos": [{"ambito": 14, "nombre": "Agentes de IA", "carpeta": "14-agentes-de-ia",
   "temas": [{"num": "14.9", "nombre": "<nombre>", "carpeta": "14-agentes-de-ia/14-09-<nombre>", "alcance": "<alcance>"}],
   "fuentes": ["<título exacto de la fuente nueva>"]}],
 "archivos": [{"tema": "m14-c…", "carpeta": "14-agentes-de-ia/14-09-<nombre>", "nombre": "14.9 <nombre>",
   "files": [{"nombre": "leccion-claude.md", "asset": "<id>", "sha": "<sha256>", "bytes": 0}, {"nombre": "linkedin.html", "…": "…"}]}]}
```

Las carpetas y las fuentes se crean con `temas.py`; cada archivo de `archivos` se escribe con `juntar.py` y su fila del README con `documentos.py`, igual que en el pedido de documentos.

```bash
python3 -I plataforma/sync/temas.py --repo . pedido.json
```

Es idempotente: no toca las carpetas que ya existen ni repite fuentes. Resultado en `data/users/<usuario>/espacio/gh/temas`:

```json
{"req": "<id del pedido>", "ok": true, "at": "<fecha ISO>", "sha": "<commit corto>", "creados": ["14-agentes-de-ia/14-09-…"], "archivos": 2, "msg": ""}
```

## Carpeta nueva

Si llega un pedido de notebook o de documentos de un tema cuya carpeta todavía no existe, la tarea la crea antes con el mismo script, pasándole ese pedido (toma la carpeta y el nombre, por ejemplo `14.13 Nombre del tema`):

```bash
python3 -I plataforma/sync/temas.py --repo . pedido.json
```

## Ejecutarlo a mano

```bash
pip install -q --break-system-packages nbclient nbformat ipykernel numpy pandas scipy scikit-learn matplotlib statsmodels xgboost lightgbm networkx sympy kagglehub
python3 -m ipykernel install --user --name python3
python3 -I plataforma/sync/extraer.py <resultado de read_asset> /tmp/nb/src.txt
python3 -I plataforma/sync/verificar.py /tmp/nb/src.txt --carpeta <carpeta>
python3 -I plataforma/sync/publicar.py /tmp/nb/src.txt --carpeta <carpeta> --repo . --ds <dataset>
```

Fuera de Colab, Kaggle puede no responder: el notebook usa entonces su respaldo con la misma estructura, y eso basta para comprobar que todo el código corre. En Colab se descargan los datos reales.
