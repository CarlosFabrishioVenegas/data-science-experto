"""Actualiza el README del tema con los archivos subidos y quita enlaces de cuadernos de NotebookLM.

Uso: python3 -I documentos.py --carpeta <ruta del tema> --repo <raíz del repo> <nombre> [<nombre> ...]

Para cada archivo ya escrito en la carpeta:
- si es de texto (.md o .html), reemplaza los enlaces a cuadernos de NotebookLM,
  porque el repositorio es público;
- deja en el README del tema una fila «| [`nombre`](nombre) | descripción · subido el AAAA-MM-DD |»,
  reemplazando la fila que ya tuviera ese archivo o agregándola al final de la tabla.
"""
import argparse
import datetime
import json
import os
import re
import sys

DESC = {
    "informe-notebooklm.md": "Informe de NotebookLM",
    "infografia-notebooklm.png": "Infografía de NotebookLM",
    "leccion-claude.md": "Lección revisada por Claude",
    "infografia-claude.png": "Infografía de Claude",
    "resumen-claude.md": "Artículo de Claude",
    "linkedin.html": "Documento del post de LinkedIn",
    "documento-apa.pdf": "Documento del tema en formato APA (PDF)",
    "documento-apa.md": "Texto del documento en formato APA (Markdown)",
    "diapositivas-notebooklm.pdf": "Diapositivas de NotebookLM",
    "diapositivas.pdf": "Diapositivas del tema elaboradas por Claude (PDF)",
    "diapositivas.md": "Diapositivas del tema con la explicación de cada una",
}
NB = re.compile(r"https?://(?:notebooklm|notebook)\.google\.com/notebook/[^\s)\"'<>\]]*")

ap = argparse.ArgumentParser()
ap.add_argument("--carpeta", required=True)
ap.add_argument("--repo", required=True)
ap.add_argument("nombres", nargs="+")
a = ap.parse_args()

dest = os.path.join(a.repo, a.carpeta)
if not os.path.isdir(dest):
    sys.exit("No existe la carpeta del tema: " + dest)
hoy = datetime.date.today().isoformat()
quitados, filas = 0, []
for n in a.nombres:
    if "/" in n or ".." in n:
        sys.exit("Nombre de archivo no permitido: " + n)
    f = os.path.join(dest, n)
    if not os.path.isfile(f):
        continue
    if n.lower().endswith((".md", ".html", ".htm")):
        s = open(f, encoding="utf-8", errors="replace").read()
        s2, k = NB.subn("(enlace al cuaderno omitido)", s)
        if k:
            open(f, "w", encoding="utf-8").write(s2)
            quitados += k
    d = DESC.get(n) or ("Teoría interactiva de NotebookLM" if n.lower().endswith((".html", ".htm")) else n)
    filas.append((n, "| [`%s`](%s) | %s · subido el %s |" % (n, n, d, hoy)))

readme = os.path.join(dest, "README.md")
s = open(readme, encoding="utf-8").read() if os.path.exists(readme) else "# " + os.path.basename(a.carpeta) + "\n"
lines = s.split("\n")
for n, fila in filas:
    pat = re.compile(r"^\|\s*(\[`%s`\]\(%s\)|`%s`)\s*\|" % ((re.escape(n),) * 3))
    idx = next((i for i, l in enumerate(lines) if pat.match(l)), None)
    if idx is not None:
        lines[idx] = fila
        continue
    tabla = [i for i, l in enumerate(lines) if l.startswith("|")]
    if tabla:
        lines.insert(tabla[-1] + 1, fila)
    else:
        lines += ["", "| Archivo | Estado |", "|---|---|", fila]
open(readme, "w", encoding="utf-8").write("\n".join(lines))
print(json.dumps({"readme": readme, "filas": len(filas), "enlaces_quitados": quitados}, ensure_ascii=False))
