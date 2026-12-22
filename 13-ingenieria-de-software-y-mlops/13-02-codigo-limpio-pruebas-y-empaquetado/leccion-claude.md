# Código limpio, pruebas y empaquetado

> Nota: esta lección no parte de un informe de NotebookLM. Los números salen del código que está más abajo.

## La idea en una frase

Una prueba útil no comprueba que el código corre: comprueba que el número es el correcto. Y un código limpio es el que alguien más puede leer, probar y cambiar sin miedo.

## Intuición

Compras una balanza. La prendes, muestra «0,0» y pesa cosas. ¿Funciona? Todavía no lo sabes: solo sabes que prende. Para saberlo pones una pesa de un kilo y miras si dice uno.

La mayoría de pruebas en ciencia de datos se quedan en «prende». Llaman a la función, no explota, listo. Mientras tanto el Gini está con el signo al revés.

La pesa patrón es un caso resuelto a mano. Con lápiz sabes que da 0,5 y se lo exiges al código. Si mañana alguien «optimiza» la función y la rompe, la balanza avisa sola.

El empaquetado es más modesto: en lugar de copiar la función en quince cuadernos, que quince cuadernos la importen de un solo lugar.

## Definición formal

**Código limpio, en cuatro reglas:**

1. El nombre dice qué devuelve: `tasa_mora`, no `calc2`.
2. Una función hace una cosa y cabe en una pantalla.
3. Lo que necesita entra por los argumentos. Nada de variables globales.
4. Falla temprano y con un mensaje que explique qué hacer.

**Tipos de prueba:**

- **Unitaria:** una función, un caso con resultado conocido;
- **De propiedades:** algo que debe cumplirse para **cualquier** entrada (el Gini está entre −1 y 1);
- **De integración:** varias piezas juntas, de la tabla al reporte;
- **De regresión:** el error que ya ocurrió una vez, congelado para que no vuelva;
- **De datos:** rangos, faltantes, llaves únicas, en cada carga.

**Prueba de mutación:** se introduce un error a propósito y se mira si alguna prueba lo nota. Mide la calidad de tus pruebas.

**Paquete:** carpeta `src/`, un `pyproject.toml` con nombre, versión y dependencias, y `pip install -e .` para usarlo mientras lo editas.

## Desarrollo paso a paso

**Paso 1. Sacar funciones del cuaderno.** Cada celda que copiaste dos veces es candidata.

**Paso 2. Separar cálculo de entrada y salida.** Una función que lee el archivo, calcula y dibuja no se puede probar. Tres funciones, sí.

**Paso 3. Escribir la convención** en la primera línea del módulo: «malo = 1; puntaje alto = mejor cliente». La mitad de los errores de signo nacen ahí.

**Paso 4. Resolver un caso a mano** y volverlo prueba.

**Paso 5. Agregar propiedades.** ¿Qué debe pasar si invierto el puntaje? ¿Y si lo elevo al cubo?

**Paso 6. Probar lo que debe fallar:** vacíos, un solo tipo de cliente, tramos sin malos.

**Paso 7. Empaquetar** y fijar versiones.

**Paso 8. Automatizar:** formato y revisión estática (ruff), pruebas en cada subida (tema 13.7).

**Paso 9. Romperlo a propósito** y ver quién avisa.

## Ejemplo resuelto con números

**Gini a mano.** Buenos con puntajes 10 y 30; malos con 20 y 5. Hay 4 pares bueno-malo y se quiere que el bueno tenga más:

- 10 contra 20: falla. 10 contra 5: acierta. 30 contra 20: acierta. 30 contra 5: acierta.
- AUC = 3/4 = 0,75. Gini = 2·0,75 − 1 = **0,50**.

**WoE a mano.** El tramo A tiene 60 % de los buenos y 20 % de los malos: ln(0,60/0,20) = **1,099**. El B: ln(0,40/0,80) = −0,693.

**PSI a mano.** De 50 y 50 a 40 y 60: (−0,1)·ln(0,8) + 0,1·ln(1,2) = 0,0223 + 0,0182 = **0,0405**.

Esos tres números son las pesas patrón. Con ellos se escriben dos juegos de pruebas:

- **«corre»:** llama a las tres funciones y verifica que devuelvan algo;
- **«el número es correcto»:** exige los valores de arriba, prueba entradas malas y verifica propiedades con datos al azar.

Los dos juegos pasan. Los dos se ven verdes en la pantalla. Ahora se introduce un error por vez:

| Error introducido | ¿Lo nota «corre»? | ¿Lo nota «número»? |
|---|---|---|
| Gini con el signo al revés | no | **sí** |
| Los empates cuentan completos | no | **sí** |
| WoE invertido | no | **sí** |
| WoE dividido entre el total | no | **sí** |
| PSI sin normalizar | no | **sí** |
| Acepta puntajes vacíos | no | **sí** |

**Cero de seis contra seis de seis.** El primer juego tenía cobertura de código alta y no protegía de nada. La cobertura dice qué líneas se ejecutaron, no cuáles se comprobaron.

## En Python

El código arma un paquete completo en una carpeta temporal, corre las pruebas con pytest y después lo rompe seis veces.

```python
import pathlib
import subprocess
import sys
import tempfile
D = pathlib.Path(tempfile.mkdtemp())             # en tu proyecto, esta es la raíz del repositorio

ARCHIVOS = {"pyproject.toml": '''
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"
[project]
name = "riesgo"
version = "0.1.0"
requires-python = ">=3.10"
dependencies = ["numpy>=1.24"]
''', "src/riesgo/__init__.py": "from .metricas import gini, psi, woe\n", "src/riesgo/metricas.py": '''
"""Métricas de scorecard. Convención: malo = 1; puntaje alto = mejor cliente."""
import numpy as np

def _valida(malo, puntaje):
    malo, puntaje = np.asarray(malo), np.asarray(puntaje, float)
    if malo.shape != puntaje.shape: raise ValueError("malo y puntaje deben tener el mismo largo")
    if not np.isin(malo, (0, 1)).all(): raise ValueError("malo solo admite 0 y 1")
    if np.isnan(puntaje).any(): raise ValueError("hay puntajes sin valor")
    if malo.sum() in (0, len(malo)): raise ValueError("se necesitan buenos y malos")
    return malo, puntaje

def gini(malo, puntaje):
    """2·AUC − 1. Los empates cuentan la mitad."""
    malo, puntaje = _valida(malo, puntaje)
    b, m = np.sort(puntaje[malo == 0]), puntaje[malo == 1]
    menor, igual = np.searchsorted(b, m, "left"), np.searchsorted(b, m, "right")
    auc = 1 - (menor + 0.5*(igual - menor)).sum()/(len(b)*len(m))
    return 2*auc - 1

def woe(malo, tramo):
    """ln(% de buenos / % de malos) por tramo. Falla si un tramo no tiene de los dos."""
    malo, tramo = np.asarray(malo), np.asarray(tramo); r = {}
    for t in np.unique(tramo):
        b, m = ((tramo == t) & (malo == 0)).sum(), ((tramo == t) & (malo == 1)).sum()
        if b == 0 or m == 0: raise ValueError(f"tramo {t} sin buenos o sin malos: agrúpalo")
        r[t] = float(np.log((b/(malo == 0).sum())/(m/(malo == 1).sum())))
    return r

def psi(esperado, actual):
    """Suma de (a − e)·ln(a/e) sobre proporciones por tramo."""
    e, a = np.asarray(esperado, float), np.asarray(actual, float); e, a = e/e.sum(), a/a.sum()
    if (e == 0).any() or (a == 0).any(): raise ValueError("hay un tramo vacío")
    return float(((a - e)*np.log(a/e)).sum())
''', "tests/test_corre.py": '''
import numpy as np
from riesgo import gini, psi, woe
def test_gini_corre(): assert isinstance(gini([0, 1, 0, 1], [3, 1, 2, 2]), float)
def test_woe_corre(): assert len(woe([0, 1, 0, 1], [0, 0, 1, 1])) == 2
def test_psi_corre(): assert psi([.5, .5], [.4, .6]) is not None
''', "tests/test_numero.py": '''
import numpy as np
import pytest
from hypothesis import given, strategies as st
from riesgo import gini, psi, woe
def test_gini_a_mano():                          # 4 pares: gana 3, empata 0, pierde 1
    assert gini([0, 0, 1, 1], [10, 30, 20, 5]) == pytest.approx(0.5)
def test_gini_perfecto_y_empatado():
    assert gini([0, 0, 1, 1], [4, 3, 2, 1]) == 1 and gini([0, 0, 1, 1], [7, 7, 7, 7]) == 0
def test_woe_a_mano():                           # A: 60 % de buenos y 20 % de malos
    w = woe([0]*6 + [1]*2 + [0]*4 + [1]*8, ["A"]*8 + ["B"]*12)
    assert w["A"] == pytest.approx(np.log(0.6/0.2)) and w["B"] == pytest.approx(np.log(0.4/0.8))
def test_psi_a_mano(): assert psi([50, 50], [40, 60]) == pytest.approx(0.0405, abs=1e-4)
def test_rechaza_lo_que_no_entiende():
    for mal in ([0, 0], [0, 2]):
        with pytest.raises(ValueError): gini(mal, [1, 2])
    with pytest.raises(ValueError): gini([0, 1], [1, float("nan")])
    with pytest.raises(ValueError): psi([1, 0], [1, 1])
@given(st.lists(st.tuples(st.integers(0, 1), st.integers(-50, 50)), min_size=4, max_size=40))
def test_propiedades(z):                         # para cualquier dato: rango, signo y transformación monótona
    m, p = [a for a, _ in z], [b for _, b in z]
    if 0 < sum(m) < len(m):
        g = gini(m, p); assert -1 <= g <= 1
        assert gini(m, [-x for x in p]) == pytest.approx(-g) and gini(m, [x**3 for x in p]) == pytest.approx(g)
'''}
for nom, txt in ARCHIVOS.items():
    (D/nom).parent.mkdir(parents=True, exist_ok=True); (D/nom).write_text(txt.lstrip())
def corre(archivo):                              # True si todas las pruebas pasan
    orden = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", str(D/"tests"/archivo)]
    amb = {"PYTHONPATH": str(D/"src"), "PATH": "/usr/bin:/bin", "HOME": str(D)}
    r = subprocess.run(orden, cwd=D, env=amb, capture_output=True, text=True)
    return r.returncode == 0, r.stdout.strip().split("\n")[-1]
for f in ("test_corre.py", "test_numero.py"): print(f"{f:16s}", corre(f)[1])

# ¿Qué pruebas notan un error de verdad? Se introduce uno por vez
M = D/"src/riesgo/metricas.py"; bien = M.read_text()
ERRORES = {"Gini con el signo al revés": ("auc = 1 - (", "auc = ("),
           "empates cuentan completos": ("0.5*(igual", "1.0*(igual"),
           "WoE invertido": ("float(np.log((b/", "float(-np.log((b/"),
           "WoE sobre el total": ("b/(malo == 0).sum()", "b/len(malo)"),
           "PSI sin normalizar": ("e, a = e/e.sum(), a/a.sum()", "pass"),
           "acepta puntajes vacíos": ("if np.isnan(puntaje).any()", "if False")}
si = lambda v: "sí" if v else "no"
for q, (a, b) in ERRORES.items():
    assert a in bien; M.write_text(bien.replace(a, b))
    r = [not corre(f)[0] for f in ("test_corre.py", "test_numero.py")]
    print(f"{q:27s} ¿lo nota «corre»? {si(r[0])} · ¿lo nota «el número es correcto»? {si(r[1])}")
M.write_text(bien)
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Números con decimales.** Compara con tolerancia (`pytest.approx`), nunca con `==`.
- **Azar en la función.** Pásale el generador como argumento. Así la prueba fija la semilla y producción no.
- **Pruebas que copian la fórmula del código.** Si las dos tienen el mismo error, pasan. El valor esperado viene de lápiz, de otro programa o de un libro.
- **Pruebas lentas.** Si tardan 20 minutos nadie las corre. Separa las rápidas de las pesadas.
- **Diseño difícil de probar.** Si para probar una función necesitas la base de producción, el problema es la función.

## Comparación con alternativas

| Herramienta | Atrapa | No atrapa |
|---|---|---|
| Mirar el resultado | lo escandaloso | un 3 % de diferencia |
| `assert` sueltos en el cuaderno | algo | se borran solos |
| **pytest con casos a mano** | fórmulas mal escritas | combinaciones raras |
| **Propiedades (hypothesis)** | bordes que no imaginaste | que la fórmula sea la adecuada |
| Revisión estática (ruff, mypy) | nombres, tipos | números |
| Réplica independiente (13.17) | supuestos no escritos | lleva tiempo |

## En minería y cemento

- **Fórmulas de planta:** LSF, módulos, Bond, balance de dos productos. Todas tienen casos de libro: conviértelos en pruebas.
- **Unidades.** Una función que recibe temperatura debería decir si es Celsius o Kelvin y rechazar 1 450 000.
- **Pruebas de datos del historiador:** sin saltos de hora, sin sensores fijos por horas, sin valores negativos donde no caben (tema 6.17).

## En banca

- **Una biblioteca de métricas para todo el equipo.** Que el Gini, el KS y el PSI se calculen igual en desarrollo, validación y seguimiento evita la mitad de las discusiones.
- **En una validación,** pide las pruebas del modelo. Si no existen, es un hallazgo. Si existen, introduce un error y mira si lo notan: toma diez minutos y dice mucho.
- **Tu agente de cuadernos.** El código que genera un modelo de lenguaje necesita más pruebas que el tuyo, no menos.

## Errores comunes

1. **Probar solo que el código corre, no que el número es correcto.**
2. **Perseguir 100 % de cobertura** y olvidar los casos que importan.
3. **Funciones que cambian la tabla que reciben.** Trabaja sobre una copia.
4. **`except: pass`.** Convierte un error visible en un número falso.
5. **Dejar la versión de las librerías sin fijar.** El mes que viene el resultado cambia solo.
6. **Comentarios que repiten el código** en vez de decir por qué.

## Práctica guiada

Empaqueta tu cálculo de WoE, Gini y PSI con pruebas y documentación.

1. Corre el código y agrega un séptimo error de tu invención. ¿Lo atrapan?
2. Agrega la función KS con su caso a mano y una propiedad.
3. Copia el paquete a una carpeta tuya, instálalo con `pip install -e .` e impórtalo desde un cuaderno.
4. Escribe una prueba de datos que falle si llega un puntaje fuera de 300 a 850.
5. Sube el paquete a tu repositorio con un README de diez líneas y un ejemplo.

Quedó bien si un compañero lo instala y lo usa sin preguntarte nada.

## Preguntas de entrevista técnica

**1. ¿Qué es una buena prueba unitaria?** Rápida, independiente, con un valor esperado que no salió del mismo código y que falla por una sola razón.

**2. ¿Cómo pruebas una función con azar?** Con semilla fija para el caso exacto y con propiedades estadísticas amplias para el resto.

**3. ¿Qué es una prueba de propiedades?** Una regla que debe valer para cualquier entrada. La herramienta busca contraejemplos y te entrega el más pequeño.

**4. ¿Cómo empezarías a ordenar un cuaderno de 2 000 líneas?** Congelo el resultado actual como prueba, separo lectura, cálculo y gráficos, y muevo funciones de una en una con la prueba en verde.

## Dónde profundizar en tu cuaderno

- *Practical MLOps* y *282 - Introducing MLOps (2020) - Mark Treveil et al.*, en tu cuaderno 13: por sus títulos, para el lugar de las pruebas en el ciclo del modelo.
- Conviene agregar la documentación de pytest y la guía oficial de empaquetado de Python.

## Comprueba que lo entendiste

1. Calcula a mano el Gini con buenos 8 y 6 y malos 6 y 3 (los empates cuentan la mitad).
2. Propón una propiedad que deba cumplir cualquier función de PSI.
3. ¿Por qué una cobertura de 95 % puede no significar nada?
