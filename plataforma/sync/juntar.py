"""Une las partes de un asset leído con read_asset, comprueba su sha256 y lo guarda en la carpeta del tema.

Uso: python3 -I juntar.py <sha256> <carpeta> <nombre> <parte1> [<parte2> ...]

read_asset entrega los archivos que no son texto por partes (byte_offset y
next_byte_offset); cada parte queda guardada en un archivo. Este programa
las une en orden, compara el sha256 con el que dio read_asset y escribe el
resultado en <carpeta>/<nombre>. El nombre no puede tener barras ni «..».
"""
import hashlib
import json
import os
import re
import sys

if len(sys.argv) < 5:
    sys.exit(__doc__)
sha, carpeta, nombre, partes = sys.argv[1].strip().lower(), sys.argv[2], sys.argv[3], sys.argv[4:]
if not re.fullmatch(r"[0-9A-Za-zÁÉÍÓÚÜÑáéíóúüñ._-]+", nombre) or nombre.startswith(".") or ".." in nombre:
    sys.exit("Nombre de archivo no permitido: " + nombre)
if not os.path.isdir(carpeta):
    sys.exit("No existe la carpeta del tema: " + carpeta)
data = b"".join(open(p, "rb").read() for p in partes)
got = hashlib.sha256(data).hexdigest()
if got != sha:
    sys.exit("El sha256 no coincide: esperaba %s y salió %s (%d bytes). Vuelve a leer todas las partes." % (sha, got, len(data)))
dest = os.path.join(carpeta, nombre)
open(dest, "wb").write(data)
print(json.dumps({"archivo": dest, "bytes": len(data), "sha256": got}, ensure_ascii=False))
