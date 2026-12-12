"""Extrae el texto de un asset leído con read_asset.

Uso: python3 -I extraer.py <resultado> <salida>
<resultado> es el archivo donde quedó guardado el resultado de read_asset
(arreglo JSON de bloques {type, text}) o un archivo de texto. Quita la
envoltura <untrusted-document-...> e imprime tamaño y sha256 para
compararlos con list_assets.
"""
import hashlib
import json
import re
import sys

raw = open(sys.argv[1], encoding="utf-8").read()
texts = [raw]
try:
    data = json.loads(raw)
    if isinstance(data, list):
        texts = [b.get("text", "") for b in data if isinstance(b, dict)]
except ValueError:
    pass
body = None
for t in texts:
    m = re.match(r"^\s*<untrusted-document-([0-9a-zA-Z]+)>", t)
    if m:
        end = "</untrusted-document-" + m.group(1) + ">"
        body = t[m.end():t.rfind(end)]
        break
if body is None:
    body = max(texts, key=len)
b = body.encode("utf-8")
open(sys.argv[2], "wb").write(b)
print(json.dumps({"bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}))
