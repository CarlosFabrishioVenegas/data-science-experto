"""Formato de los notebooks de la plataforma Data Science Experto.

Replica exactamente parseCells, cellsText, withColab, toIpynb y hashStr de
plataforma/index.html, para que el practica.ipynb que se sube a GitHub sea
byte a byte el mismo que exporta la plataforma.
"""
import json
import re

REPO = "CarlosFabrishioVenegas/data-science-experto"


def parse_cells(text):
    """Fuente con marcas %%md / %%html / %%code -> lista de celdas."""
    out, cur = [], None
    for line in str(text or "").replace("\r", "").split("\n"):
        m = re.match(r"^%%(md|html|code)\s*(\[\d+\])?\s*$", line)
        if m:
            if cur:
                out.append(cur)
            cur = {"type": m.group(1), "src": ""}
            continue
        if cur:
            cur["src"] += line + "\n"
    if cur:
        out.append(cur)
    res = []
    for c in out:
        s = re.sub(r"^\s*\n+", "", c["src"])
        s = re.sub(r"\s+$", "", s)
        s = re.sub(r"^```[a-z]*\n?", "", s, flags=re.I)
        s = re.sub(r"\n?```$", "", s)
        if s.strip():
            res.append({"type": c["type"], "src": s})
    return res


def cells_text(cells):
    return "\n\n".join("%%" + c["type"] + "\n" + c["src"] for c in cells)


def is_colab(src):
    return re.match(r"^\s*#\s*colab\b", src, re.I) is not None


def nb_lines(s):
    """Igual que String(s).split(/(?<=\n)/) en JavaScript."""
    s = str(s)
    if s == "":
        return [""]
    parts = re.split(r"(?<=\n)", s)
    if parts and parts[-1] == "":
        parts.pop()
    return parts


def colab_url(folder, branch="main", repo=REPO):
    return "https://colab.research.google.com/github/%s/blob/%s/%s/practica.ipynb" % (repo, branch, folder)


def with_colab(src, url):
    """Enlace «Abrir en Colab» bajo el título de la primera celda Markdown."""
    if not url or url in src:
        return src
    line = "**[Abrir en Colab](" + url + ")** para ejecutarlo completo en Google Colab.\n\n"
    m = re.match(r"^#[^\n]*\n?", src)
    if not m:
        return line + src
    h = m.group(0) if m.group(0).endswith("\n") else m.group(0) + "\n"
    return h + "\n" + line + re.sub(r"^\n+", "", src[len(m.group(0)):])


def to_ipynb(cells, colab=""):
    """Notebook nbformat 4.5 sin salidas, como lo exporta la plataforma."""
    nb = {"nbformat": 4, "nbformat_minor": 5,
          "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                       "language_info": {"name": "python"}, "colab": {"provenance": [], "toc_visible": True}},
          "cells": []}
    first_md = next((i for i, c in enumerate(cells) if c["type"] == "md"), -1)
    for i, c in enumerate(cells):
        cid = "c%03d" % (i + 1)
        if c["type"] != "code":
            s = with_colab(c["src"], colab) if i == first_md else c["src"]
            nb["cells"].append({"cell_type": "markdown", "id": cid, "metadata": {}, "source": nb_lines(s)})
        else:
            nb["cells"].append({"cell_type": "code", "execution_count": None, "id": cid,
                                "metadata": {"tags": ["colab"]} if is_colab(c["src"]) else {},
                                "outputs": [], "source": nb_lines(c["src"])})
    return nb


def dumps(nb):
    """Mismo texto que JSON.stringify(nb, null, 1)."""
    return json.dumps(nb, ensure_ascii=False, indent=1)


def hash_str(s):
    """Igual que hashStr() de la plataforma (djb2 sobre unidades UTF-16)."""
    b = s.encode("utf-16-le")
    x = 5381
    for i in range(0, len(b), 2):
        x = (x * 33 + (b[i] | (b[i + 1] << 8))) & 0xFFFFFFFF
    d = "0123456789abcdefghijklmnopqrstuvwxyz"
    o = ""
    while True:
        x, r = divmod(x, 36)
        o = d[r] + o
        if x == 0:
            break
    return o + "-" + str(len(b) // 2)
