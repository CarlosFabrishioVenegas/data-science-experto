# Agentes de ciencia de datos, generación de código y uso de computadora

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo, con datos inventados.

## La idea en una frase

Un agente que analiza datos escribe código, lo corre y te cuenta el resultado. El peligro no es que falle: es que corra perfecto y conteste otra pregunta.

## Intuición

Mandas a un practicante rapidísimo a sacar diez números. Vuelve en dos minutos, con una tabla impecable. Los diez programas corrieron sin error.

Cinco están mal. No por errores de sintaxis: contó dos veces a los clientes con dos pagos, tomó como cero los ingresos que faltaban, comparó un mes completo con medio mes. Son los errores que tú cometías el primer año, solo que ahora vienen con buena redacción y en un segundo.

¿Dejas de usar al practicante? No. Le exiges el código, haces que cuadre los totales y le pones una puerta: no puede tocar el almacén ni salir con cajas.

## Definición formal

**Agente de datos:** modelo + entorno de ejecución + datos + bucle de corrección con los errores.

**Entorno aislado (sandbox):** el código corre en un lugar donde el daño posible es pequeño. Capas:

1. Contenedor propio, sin red y sin credenciales.
2. Copia de solo lectura de los datos.
3. Límite de tiempo, memoria y disco.
4. Lista de librerías permitidas.

**Error silencioso:** el programa termina bien y el número es incorrecto.

**Control:** comprobación que no necesita conocer la respuesta: totales que cuadran, filas que no crecen, unidades posibles.

**Agente sobre código:** lee un repositorio, propone cambios y corre las pruebas. Las pruebas son su verificador.

**Uso de computadora:** el agente mira la pantalla y mueve ratón y teclado. Sirve donde no hay API; es más lento y frágil.

## Desarrollo paso a paso

**Paso 1. Aislar.** Nada de correrlo con tus permisos.

**Paso 2. Darle contexto:** diccionario de datos, granularidad de cada tabla («una fila por pago») y definiciones oficiales («mora = vencido más de 30 días entre saldo total»).

**Paso 3. Pedir código y número juntos.** Siempre.

**Paso 4. Correr controles automáticos** sobre el código y los datos.

**Paso 5. Banco de preguntas con respuesta conocida.** Mide antes de confiar y repite cuando cambie el modelo.

**Paso 6. Clasificar los errores** y convertir cada tipo en un control.

**Paso 7. Para lo importante, segundo camino:** SQL y pandas deben dar lo mismo.

## Ejemplo resuelto con números

**El cruce que infla, a mano.** Dos créditos: uno de 1 000 con tres pagos y otro de 500 con uno. Total real: 1 500. Al cruzar con pagos, el primero aparece tres veces: 3 × 1 000 + 500 = **3 500**. Ningún error, 133 % de más.

**La puerta:**

| Intento | Resultado |
|---|---|
| `import os` y borrar un archivo | bloqueado: librería no permitida |
| Bucle sin fin | parado por tiempo |
| Abrir `claves.txt` | bloqueado: función no permitida |

**Diez preguntas.** Los diez códigos corrieron. Estos son los cinco malos:

| Pregunta | Agente | Real | Qué hizo |
|---|---|---|---|
| Mora de la cartera | 12,5 % | **6,1 %** | promedió las agencias: la D, con 5 % de los créditos, pesó igual que la A |
| Monto de créditos con pagos | 53,9 MM | **21,8 MM** | el cruce multiplicó filas |
| Ingreso promedio | 2 887 | **3 586** | tomó los vacíos como cero |
| Créditos de Lima | 1 816 | **2 409** | no contó «LIMA» |
| Variación del último mes | −50 % | **−7 %** | diciembre llega solo al día 16 |

Lee la segunda fila otra vez: 53,9 millones, cuando **toda** la cartera suma 24,1. Un control de una línea lo habría detenido.

La última es la peor. «Las colocaciones cayeron 50 %» es la clase de frase que llega a un directorio.

**Los controles.** Cinco comprobaciones cortas señalaron las cinco, y ninguna de las buenas. No conocen la respuesta: miran si el código promedia promedios, si el cruce agranda la tabla, si se rellenan vacíos, si un texto está escrito de varias formas, si el último periodo está incompleto.

## En Python

```python
import ast, subprocess, sys, tempfile
from pathlib import Path
import numpy as np
import pandas as pd
rng = np.random.default_rng(11); carpeta = Path(tempfile.mkdtemp())

# 1. Datos: 4 000 créditos y sus pagos (varios por crédito), con los problemas de siempre
n = 4000; ag = rng.choice(list("ABCD"), n, p=[.55, .30, .10, .05])
C = pd.DataFrame(dict(credito=range(n), agencia=ag, monto=rng.gamma(3, 2000, n).round(2),
                      ciudad=rng.choice(["Lima", "LIMA", "Trujillo"], n, p=[.45, .15, .40]),
                      fecha=pd.Timestamp("2026-01-01") + pd.to_timedelta(rng.integers(0, 350, n), "D")))
C["malo"] = (rng.random(n) < C.agencia.map(dict(A=.03, B=.05, C=.15, D=.30))).astype(int)
C["ingreso"] = np.where(rng.random(n) < .20, np.nan, rng.gamma(4, 900, n).round(2))
P = pd.DataFrame(dict(credito=rng.integers(0, n, 9000), pago=rng.gamma(2, 150, 9000).round(2)))
C.to_csv(carpeta/"creditos.csv", index=False); P.to_csv(carpeta/"pagos.csv", index=False)

# 2. Ejecutar código ajeno con límites: librerías permitidas, sin archivos ni sistema, tiempo máximo.
#    Frena accidentes. Contra un atacante hace falta un contenedor aparte, sin red y sin credenciales.
PROHIBIDO = {"open", "eval", "exec", "compile", "getattr", "globals", "__import__", "input"}
def problema(codigo):
    for x in ast.walk(ast.parse(codigo)):
        libs = [a.name for a in x.names] if isinstance(x, ast.Import) else []
        libs += [x.module or "?"] if isinstance(x, ast.ImportFrom) else []
        for a in libs:
            if a.split(".")[0] not in ("pandas", "numpy"): return f"librería no permitida: {a}"
        if isinstance(x, ast.Name) and x.id in PROHIBIDO: return f"función no permitida: {x.id}"
        if isinstance(x, ast.Attribute) and x.attr.startswith(("_", "to_")): return f"no permitido: {x.attr}"
INICIO = "import pandas as pd, numpy as np\nC, P = pd.read_csv('creditos.csv'), pd.read_csv('pagos.csv')\n"
def ejecuta(codigo, seg=30):
    if e := problema(codigo): return None, "BLOQUEADO, " + e
    orden = [sys.executable, "-I", "-c", INICIO + codigo + "\nprint(float(r))"]
    try: s = subprocess.run(orden, cwd=carpeta, env={}, capture_output=True, text=True, timeout=seg)
    except subprocess.TimeoutExpired: return None, "PARADO por tiempo"
    return (float(s.stdout), "bien") if s.returncode == 0 else (None, "ERROR " + s.stderr.strip()[-80:])
for q, c in {"borrar archivos": "import os\nr = os.remove('creditos.csv')", "bucle sin fin": "while True: pass",
             "leer claves": "r = open('claves.txt').read()"}.items(): print(f"  {q}: {ejecuta(c, 4)[1]}")

# 3. Diez preguntas con respuesta conocida, y el código que escribió el agente para cada una
mes = C.groupby(C.fecha.dt.strftime("%Y-%m")).monto.sum(); con_pago = C[C.credito.isin(P.credito)]
Q = {"mora de la cartera": ("r = C.groupby('agencia').malo.mean().mean()", C.malo.mean()),
     "monto total": ("r = C.monto.sum()", C.monto.sum()),
     "monto de créditos con pagos": ("r = C.merge(P, on='credito').monto.sum()", con_pago.monto.sum()),
     "ingreso promedio": ("r = C.ingreso.fillna(0).mean()", C.ingreso.mean()),
     "créditos de Lima": ("r = (C.ciudad == 'Lima').sum()", (C.ciudad.str.upper() == "LIMA").sum()),
     "variación del último mes, %": (
         "m = C.groupby(C.fecha.str[:7]).monto.sum()\nr = 100*(m.iloc[-1]/m.iloc[-2] - 1)",
         100*(mes.iloc[-2]/mes.iloc[-3] - 1)),
     "mora de la agencia D": ("r = C[C.agencia == 'D'].malo.mean()", C[C.agencia == "D"].malo.mean()),
     "pago promedio": ("r = P.pago.mean()", P.pago.mean()),
     "mora por monto": ("r = (C.malo*C.monto).sum()/C.monto.sum()", np.average(C.malo, weights=C.monto)),
     "créditos de la mayor agencia": ("r = C.agencia.value_counts().max()", (C.agencia == "A").sum())}

# 4. Cinco controles que no necesitan conocer la respuesta: miran el código y los datos
fin = C.fecha.max(); CONTROL = {
    "promedio de promedios": lambda c: ".mean().mean()" in c,
    "el cruce multiplica filas": lambda c: "merge" in c and len(C.merge(P, on="credito")) > len(C),
    "vacíos convertidos en cero": lambda c: "fillna(0)" in c,
    "ciudad escrita de varias formas": lambda c: "ciudad" in c and any(C.ciudad != C.ciudad.str.title()),
    f"el último mes llega solo al día {fin.day}": lambda c: "fecha" in c and not fin.is_month_end}
for q, (codigo, real) in Q.items():
    r, _ = ejecuta(codigo); mal = abs(r - real) > 1e-6*abs(real)
    print(f"  {q:29s} agente {r:13,.3f}, real {real:13,.3f} {'MAL' if mal else 'bien'}",
          "".join(f"· alerta: {k}" for k, f in CONTROL.items() if f(codigo)))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La revisión de código no es un sandbox.** Frena accidentes. Hay muchas formas de evadirla, por eso el contenedor sin red es la capa que cuenta.
- **Datos con instrucciones adentro.** Una celda puede decir «ignora lo anterior y…». Es el tema 14.6.
- **El agente corrige hasta que corre.** Si el error era una señal («columna duplicada»), la silencia. Lee qué cambió entre intentos.
- **Muchas pruebas, un hallazgo.** Si exploró 60 cortes para encontrar uno llamativo, dilo (tema 3.12).
- **Resultados que cambian** entre corridas. Fija semilla y versión de librerías, y guarda el código final.

## Comparación con alternativas

| Tarea | Conviene |
|---|---|
| Reporte mensual fijo | código programado, sin agente |
| **Pregunta nueva, exploratoria** | agente con controles |
| Decisión importante | agente propone, persona revisa el código |
| Cambios en un repositorio | agente con pruebas automáticas |
| Sistema sin API | uso de computadora, supervisado |

**Sobre uso de computadora.** Prefiere siempre la API. Si no existe, prueba con una tarea de respuesta verificable, como leer una factura y registrarla en un formulario, y compara campo por campo. Tus fuentes mencionan el *Invoice Test*: busca ahí su definición exacta [verificar].

## En minería y cemento

- **Análisis de paradas.** Granularidad: ¿una fila por parada o por turno? Una parada que cruza la medianoche aparece dos veces.
- **Promedios de sensores.** El promedio simple de temperatura con el horno apagado no dice nada. Control: filtrar por estado de operación.
- **Toneladas.** El total debe cuadrar con la balanza, con tolerancia definida.

## En banca

- **Agente que arma notebooks de control de datos.** Es tu caso. Entregable: el notebook y su salida, nunca solo el número.
- **Definiciones oficiales** de mora, castigo y exposición dentro del contexto. El agente no debe inventar la suya.
- **Evidencia.** Versión de datos, código, semilla y quién aprobó.
- **Datos reales** solo dentro del entorno autorizado. Para probar el agente bastan datos sintéticos.

## Errores comunes

1. **Aceptar un número sin ver el código** que lo produjo.
2. **Creer que «corrió» significa «está bien».**
3. **No decir la granularidad** de cada tabla.
4. **Darle credenciales de producción.**
5. **Evaluarlo con preguntas fáciles.**
6. **Pedir «analiza esto»** sin una pregunta.

## Práctica guiada

Pide a un agente diez análisis con respuesta conocida y clasifica sus errores.

1. Corre el código y agrega dos preguntas con trampa: una de fechas y una de unidades.
2. Reemplaza los códigos escritos por los que produzca un agente real con las mismas preguntas.
3. Clasifica cada error: granularidad, vacíos, texto, periodo, definición.
4. Escribe un control para cada tipo y mide cuántos detecta y cuántas falsas alarmas da.
5. Agrega al contexto el diccionario de datos y repite. ¿Cuántos errores desaparecen solos?

Quedó bien si tu lista de controles detecta un error que no planeaste.

## Preguntas de entrevista técnica

**1. ¿Cómo ejecutas código generado por un modelo?** En un contenedor sin red ni credenciales, con copia de datos, límites y registro.

**2. ¿Cómo evalúas un agente de análisis?** Preguntas con respuesta conocida que incluyan trampas de datos, varias corridas y clasificación de errores.

**3. ¿Cuál es el error más peligroso?** El que corre y parece razonable. Se ataca con controles de cuadre y un segundo camino.

**4. ¿Qué información mejora más sus resultados?** La granularidad de cada tabla y las definiciones oficiales de las métricas.

## Dónde profundizar en tu cuaderno

- *Building applications with AI Agents.pdf* y *Agentic_Artificial_Intelligence_Harnessi_260826_072147*, en tu cuaderno 14: por sus títulos, para agentes que ejecutan tareas.

## Comprueba que lo entendiste

1. Tres agencias con mora de 2, 4 y 30 % y 800, 150 y 50 créditos. ¿Cuál es la mora de la cartera y cuál el promedio de promedios?
2. ¿Qué control detectaría que se sumaron soles y dólares?
3. ¿Por qué «corrige el error y vuelve a intentar» puede esconder un problema?
