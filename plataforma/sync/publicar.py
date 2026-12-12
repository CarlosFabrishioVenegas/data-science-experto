"""Escribe practica.ipynb (sin salidas) en la carpeta del tema y actualiza su README.

Uso: python3 -I publicar.py <fuente.txt> --carpeta <ruta del tema> --repo <raíz del repo> [--ds dueño/dataset]
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nbsrc import colab_url, dumps, hash_str, parse_cells, to_ipynb  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("fuente")
ap.add_argument("--carpeta", required=True)
ap.add_argument("--repo", required=True)
ap.add_argument("--ds", default="")
a = ap.parse_args()

src = open(a.fuente, encoding="utf-8").read()
cells = parse_cells(src)
url = colab_url(a.carpeta)
dest = os.path.join(a.repo, a.carpeta)
if not os.path.isdir(dest):
    sys.exit("No existe la carpeta del tema: " + dest)
text = dumps(to_ipynb(cells, url))
if "notebooklm.google" in text:
    sys.exit("El notebook tiene un enlace de NotebookLM: no se publica.")
open(os.path.join(dest, "practica.ipynb"), "w", encoding="utf-8").write(text)

n = len(cells)
desc = ("Proyecto resuelto (%d celdas%s); ejecutado de principio a fin con Python sin errores · [Abrir en Colab](%s)"
        % (n, ("; datos de Kaggle «%s» con respaldo" % a.ds) if a.ds else "", url))
readme = os.path.join(dest, "README.md")
row = "README sin fila de practica.ipynb"
if os.path.exists(readme):
    s = open(readme, encoding="utf-8").read()
    pat = re.compile(r"^\| \[`practica\.ipynb`\]\(practica\.ipynb\) \|.*\|[ \t]*$", re.M)
    if pat.search(s):
        s = pat.sub(lambda m: "| [`practica.ipynb`](practica.ipynb) | " + desc + " |", s, count=1)
        open(readme, "w", encoding="utf-8").write(s)
        row = "README actualizado"
print(json.dumps({"archivo": os.path.join(a.carpeta, "practica.ipynb"), "celdas": n, "bytes": len(text.encode("utf-8")),
                  "h": hash_str(src), "colab": url, "readme": row}, ensure_ascii=False))
