# Subida automática del notebook a GitHub

Cuando la plataforma termina de crear el notebook de práctica de un tema, dispara una tarea programada de Claude. La tarea lo ejecuta con Python, corrige las celdas que fallen, lo sube a la carpeta del tema como `practica.ipynb` y deja el resultado en la base de la plataforma, que entonces muestra «En GitHub» y el botón «Abrir en Colab».

## Archivos

| Archivo | Para qué sirve |
|---|---|
| `nbsrc.py` | Mismo formato que la plataforma: celdas `%%md`, `%%html` y `%%code`, exportación a `.ipynb` con el enlace a Colab y la huella `h` del código. |
| `extraer.py` | Saca el texto de un asset leído con `read_asset` y da su tamaño y sha256. |
| `verificar.py` | Ejecuta el notebook completo y lista las celdas que fallan, con su traza. |
| `publicar.py` | Escribe `practica.ipynb` sin salidas en la carpeta del tema y actualiza su README. |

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

## Ejecutarlo a mano

```bash
pip install -q --break-system-packages nbclient nbformat ipykernel numpy pandas scipy scikit-learn matplotlib statsmodels xgboost lightgbm networkx sympy kagglehub
python3 -m ipykernel install --user --name python3
python3 -I plataforma/sync/extraer.py <resultado de read_asset> /tmp/nb/src.txt
python3 -I plataforma/sync/verificar.py /tmp/nb/src.txt --carpeta <carpeta>
python3 -I plataforma/sync/publicar.py /tmp/nb/src.txt --carpeta <carpeta> --repo . --ds <dataset>
```

Fuera de Colab, Kaggle puede no responder: el notebook usa entonces su respaldo con la misma estructura, y eso basta para comprobar que todo el código corre. En Colab se descargan los datos reales.
