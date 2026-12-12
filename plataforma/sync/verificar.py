"""Ejecuta el notebook de un tema con Python y dice qué celdas fallan.

Uso: python3 -I verificar.py <fuente.txt> --carpeta <ruta del tema> [--salida notebook.ipynb]
Construye practica.ipynb desde la fuente (%%md/%%html/%%code), lo ejecuta
completo con nbclient (sigue aunque una celda falle) e imprime un JSON:
{"code", "ran", "bad", "errors": [...], "h", "py", "segundos"}.
Sale con código 0 si no hay errores. Si Kaggle no responde, el notebook
usa su respaldo: es lo esperado fuera de Colab.
"""
import argparse
import json
import os
import platform
import re
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nbformat  # noqa: E402
from nbclient import NotebookClient  # noqa: E402
from nbsrc import colab_url, hash_str, parse_cells, to_ipynb, dumps  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("fuente")
ap.add_argument("--carpeta", required=True)
ap.add_argument("--salida", default="")
ap.add_argument("--kernel", default="python3")
a = ap.parse_args()

src = open(a.fuente, encoding="utf-8").read()
cells = parse_cells(src)
nb = nbformat.reads(dumps(to_ipynb(cells, colab_url(a.carpeta))), as_version=4)
wd = tempfile.mkdtemp(prefix="nbrun-")
t0 = time.time()
NotebookClient(nb, timeout=900, kernel_name=a.kernel, allow_errors=True,
               resources={"metadata": {"path": wd}}).execute()
errors, k, ran = [], 0, 0
for i, c in enumerate(nb.cells):
    if c.cell_type != "code":
        continue
    k += 1
    if c.get("execution_count"):
        ran += 1
    for o in c.get("outputs", []):
        if o.get("output_type") == "error":
            tb = re.sub(r"\x1b\[[0-9;]*m", "", "\n".join(o.get("traceback", [])))
            errors.append({"celda": i + 1, "codigo_n": k, "ename": o.get("ename"),
                           "evalue": str(o.get("evalue"))[:400], "traceback": tb[-1500:]})
            break
if a.salida:
    nbformat.write(nb, a.salida)
rep = {"code": k, "ran": ran, "bad": len(errors), "errors": errors, "h": hash_str(src),
       "py": "CPython " + platform.python_version(), "segundos": round(time.time() - t0, 1)}
print(json.dumps(rep, ensure_ascii=False, indent=1))
sys.exit(1 if errors else 0)
