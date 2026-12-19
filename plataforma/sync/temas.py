"""Crea en el repositorio las carpetas de los temas nuevos y registra las fuentes nuevas de los cuadernos.

Uso: python3 -I temas.py --repo <raíz del repo> <pedido.json>

Acepta tres formas de pedido (todas las manda la plataforma):
  1. Pedido de temas (tipo "temas"), con varios ámbitos:
     {"tipo": "temas", "ambitos": [{"ambito": 14, "nombre": "Agentes de IA", "carpeta": "14-agentes-de-ia",
       "temas": [{"num": "14.9", "nombre": "...", "carpeta": "14-agentes-de-ia/14-09-...", "alcance": "..."}],
       "fuentes": ["título de una fuente nueva", ...]}]}
  2. Un solo ámbito: el objeto de adentro de "ambitos".
  3. Pedido de notebook o de documentos de un tema cuya carpeta todavía no existe:
     {"carpeta": "14-agentes-de-ia/14-13-...", "nombre": "14.13 Nombre del tema", ...}

Para cada tema sin carpeta crea README.md (la tabla de archivos de siempre), practica.ipynb (plantilla)
y graficos/.gitkeep, y agrega su fila a la tabla del README del ámbito. Suma las fuentes nuevas a
fuentes.md y actualiza los conteos del README del ámbito y del README principal. Es idempotente:
lo que ya existe no se toca. Nunca escribe enlaces de NotebookLM.
"""
import argparse
import json
import os
import re
import sys

NB = re.compile(r"https?://(?:notebooklm|notebook)\.google\.com/\S*")
SEG = re.compile(r"^[0-9]{2}-[a-z0-9-]+$")
FILA = re.compile(r"^\| \d+\.\d+ ")


def clean(s, n):
    s = NB.sub("", str(s or "")).replace("|", "/").replace("\n", " ").strip()
    return re.sub(r"\s+", " ", s)[:n]


def nombre_ambito(repo, amb):
    try:
        primera = open(os.path.join(repo, amb, "README.md"), encoding="utf-8").readline()
        m = re.match(r"#\s*Ámbito\s+\d+\s*·\s*(.+)", primera.strip())
        return m.group(1).strip() if m else ""
    except OSError:
        return ""


def pedido_ambitos(req, repo):
    """Normaliza el pedido a una lista de ámbitos."""
    if isinstance(req.get("ambitos"), list):
        return req["ambitos"]
    car = str(req.get("carpeta", ""))
    if "/" not in car:
        return [req]
    # forma 3: un tema suelto (pedido de notebook o de documentos)
    amb, seg = (car.split("/") + [""])[:2]
    m = re.match(r"^\s*(\d+\.\d+)\s+(.+)$", str(req.get("nombre", "")))
    k = re.match(r"^\d{2}-(\d{2,3})-", seg)
    num = m.group(1) if m else "%d.%d" % (int(amb[:2]), int(k.group(1)) if k else 0)
    nom = m.group(2) if m else str(req.get("nombre", "")) or seg
    return [{"ambito": int(amb[:2]) if amb[:2].isdigit() else 0, "nombre": nombre_ambito(repo, amb), "carpeta": amb,
             "temas": [{"num": num, "nombre": nom, "carpeta": car, "alcance": req.get("alcance", "")}], "fuentes": []}]


def un_ambito(repo, a, plantilla):
    amb = str(a.get("carpeta", ""))
    if not SEG.match(amb):
        sys.exit("Carpeta de ámbito no válida: " + amb)
    adir = os.path.join(repo, amb)
    if not os.path.isdir(adir):
        sys.exit("No existe la carpeta del ámbito: " + amb)
    n_amb = int(a.get("ambito") or amb[:2])
    nombre_amb = clean(a.get("nombre"), 80) or nombre_ambito(repo, amb)

    creados, filas = [], []
    for t in a.get("temas") or []:
        car = str(t.get("carpeta", ""))
        partes = car.split("/")
        if len(partes) != 2 or partes[0] != amb or not SEG.match(partes[1]):
            sys.exit("Carpeta de tema no válida: " + car)
        seg = partes[1]
        num, nom, alc = clean(t.get("num"), 8), clean(t.get("nombre"), 120), clean(t.get("alcance"), 500)
        if not re.match(r"^\d+\.\d+$", num):
            sys.exit("Número de tema no válido: " + num)
        filas.append((seg, "| %s %s | [`%s`](%s/) | [practica.ipynb](%s/practica.ipynb) |" % (num, nom, seg, seg, seg)))
        tdir = os.path.join(repo, car)
        if os.path.isdir(tdir):
            continue
        os.makedirs(os.path.join(tdir, "graficos"))
        open(os.path.join(tdir, "graficos", ".gitkeep"), "w").close()
        readme = ["# %s %s" % (num, nom), "", "Ámbito %d · %s" % (n_amb, nombre_amb), ""]
        if alc:
            readme += ["Alcance: " + alc, ""]
        readme += ["| Archivo | Estado |", "|---|---|",
                   "| [`practica.ipynb`](practica.ipynb) | Plantilla; se reemplaza por el proyecto resuelto que crea la plataforma (pestaña Repositorio) |",
                   "| `informe-notebooklm.md` | Por subir |",
                   "| `%s.html` | Por subir: teoría interactiva con el título del tema |" % seg,
                   "| `infografia-notebooklm.png` | Por subir |",
                   "| `leccion-claude.md` | Por subir: lección revisada por Claude |",
                   "| `infografia-claude.png` | Por subir |",
                   "| `resumen-claude.md` | Por subir |",
                   "| `linkedin.html` | Por subir: documento completo del post de LinkedIn |",
                   "| `graficos/` | Gráficos exportados desde la plataforma |", ""]
        open(os.path.join(tdir, "README.md"), "w", encoding="utf-8").write("\n".join(readme))
        nb = json.load(open(plantilla, encoding="utf-8"))
        nb["cells"][0]["source"] = "# %s %s\n\n**Ámbito %d:** %s  \n**Fuente:** `informe-notebooklm.md` de esta carpeta\n\n## Objetivo de la práctica\n" % (num, nom, n_amb, nombre_amb)
        open(os.path.join(tdir, "practica.ipynb"), "w", encoding="utf-8").write(json.dumps(nb, ensure_ascii=False, indent=1) + "\n")
        creados.append(car)

    # fuentes.md del ámbito
    fpath = os.path.join(adir, "fuentes.md")
    ftxt = open(fpath, encoding="utf-8").read() if os.path.exists(fpath) else (
        "# Fuentes del ámbito %d · %s\n\n0 fuentes cargadas en el cuaderno de NotebookLM de este ámbito. Los títulos aparecen tal como figuran en el cuaderno; los archivos no están en este repositorio.\n\n" % (n_amb, nombre_amb))
    lineas = ftxt.rstrip("\n").split("\n")
    items = [re.sub(r"^\d+\.\s+", "", l) for l in lineas if re.match(r"^\d+\.\s+", l)]
    nuevas = []
    for f in (clean(x, 200) for x in a.get("fuentes") or []):
        if f and f not in items and f not in nuevas:
            nuevas.append(f)
    ult = max([i for i, l in enumerate(lineas) if re.match(r"^\d+\.\s+", l)] or [len(lineas) - 1])
    for f in nuevas:
        items.append(f)
        ult += 1
        lineas.insert(ult, "%d. %s" % (len(items), f))
    total = len(items)
    ftxt = "\n".join(lineas) + "\n"
    ftxt = re.sub(r"^\d+ fuentes cargadas", "%d fuentes cargadas" % total, ftxt, count=1, flags=re.M)
    open(fpath, "w", encoding="utf-8").write(ftxt)

    # README del ámbito: filas nuevas (después de la última fila de tema) y conteo de fuentes
    rpath = os.path.join(adir, "README.md")
    r = open(rpath, encoding="utf-8").read().rstrip("\n").split("\n")
    for seg, fila in filas:
        if any(("[`%s`]" % seg) in l for l in r):
            continue
        temas = [i for i, l in enumerate(r) if FILA.match(l)]
        tabla = [i for i, l in enumerate(r) if l.startswith("|")]
        pos = temas[-1] + 1 if temas else (tabla[-1] + 1 if tabla else len(r))
        r.insert(pos, fila)
    rtxt = "\n".join(r) + "\n"
    rtxt = re.sub(r"· \d+ fuentes \(\[lista\]\(fuentes\.md\)\)", "· %d fuentes ([lista](fuentes.md))" % total, rtxt, count=1)
    open(rpath, "w", encoding="utf-8").write(rtxt)
    ntemas = sum(1 for l in rtxt.split("\n") if re.match(r"^\| %d\.\d+ " % n_amb, l))

    # README principal: temas y fuentes del ámbito
    mpath = os.path.join(repo, "README.md")
    m = open(mpath, encoding="utf-8").read()
    pat = re.compile(r"^(\| %02d \| \[[^\]]+\]\(%s/\) \| )\d+( \| \[)\d+(\]\(%s/fuentes\.md\) \|)$" % (n_amb, re.escape(amb), re.escape(amb)), re.M)
    m2, k = pat.subn(lambda x: "%s%d%s%d%s" % (x.group(1), ntemas, x.group(2), total, x.group(3)), m, count=1)
    if k and m2 != m:
        open(mpath, "w", encoding="utf-8").write(m2)
    return {"ambito": amb, "creados": creados, "fuentes_nuevas": len(nuevas), "fuentes": total, "temas": ntemas, "readme_principal": bool(k)}


ap = argparse.ArgumentParser()
ap.add_argument("--repo", required=True)
ap.add_argument("pedido")
args = ap.parse_args()
req = json.load(open(args.pedido, encoding="utf-8"))
if not isinstance(req, dict):
    sys.exit("El pedido no es un objeto JSON")
plantilla = os.path.join(args.repo, "plantillas", "practica.ipynb")
res = [un_ambito(args.repo, a, plantilla) for a in pedido_ambitos(req, args.repo)]
print(json.dumps({"creados": [c for x in res for c in x["creados"]], "ambitos": res}, ensure_ascii=False))
