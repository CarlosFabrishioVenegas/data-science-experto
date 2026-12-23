# Arquitectura de agentes y uso de herramientas

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo, que reemplaza al LLM por reglas para que puedas correrlo.

## La idea en una frase

Un agente es un bucle: el modelo elige una herramienta, tu programa la ejecuta, el modelo lee el resultado y decide otra vez. Lo difícil no es el bucle, son los frenos.

## Intuición

Dos formas de pedirle algo a un ayudante. La primera: «saca la mora de octubre y ponla en esta celda». Pasos fijos, siempre iguales. La segunda: «averigua por qué subió la mora». No sabes qué va a necesitar. Mirará una tabla, verá algo raro, irá a otra, quizá se equivoque de nombre y corrija.

Lo primero es un **flujo**. Lo segundo, un **agente**. El flujo es barato y predecible. El agente es flexible, más caro y a veces se pierde.

Y como el ayudante trabaja solo, le pones límites antes de salir: tanto dinero, tantas horas, no firmes nada sin llamarme y, si vas por el mismo camino dos veces, regresa.

## Definición formal

**Agente:** modelo + herramientas + historial + condición de parada.

**Bucle:** acción aₜ = modelo(historial); observación oₜ = herramienta(aₜ); el historial crece con ambas.

**Herramienta:** nombre, descripción, esquema de entrada, función y errores. La **descripción es parte del prompt**: el modelo elige por ella.

**ReAct:** alterna razonamiento breve y acción. **Planificar y ejecutar:** primero el plan completo, después los pasos.

**Patrones,** de menos a más libertad:

1. **Cadena:** paso 1 → paso 2 → paso 3.
2. **Enrutador:** clasifica y manda al flujo que corresponde.
3. **Paralelo:** varias tareas a la vez y se juntan.
4. **Agente:** el modelo decide los pasos.

**Frenos:** máximo de pasos, presupuesto, acción repetida, permiso humano.

## Desarrollo paso a paso

**Paso 1. Preguntar si hace falta un agente.** ¿Puedes escribir los pasos en una lista? Entonces es un flujo.

**Paso 2. Hacer la versión sin LLM** de lo que se pueda: consultas, sumas, validaciones.

**Paso 3. Diseñar pocas herramientas,** con nombres claros. Cinco buenas rinden más que treinta.

**Paso 4. Errores que enseñen.** No «error 400», sino «no existe la columna X; las columnas son A y B».

**Paso 5. Separar leer de escribir.** Las que leen, libres. Las que cambian algo, con permiso.

**Paso 6. Escribir el bucle** con los cuatro frenos.

**Paso 7. Guardar la traza completa.**

**Paso 8. Medir** contra el flujo fijo (tema 14.7).

## Ejemplo resuelto con números

**Los errores se multiplican.** Diez pasos que aciertan 95 % cada uno terminan bien 0,95¹⁰ = **60 %** de las veces. Por eso los agentes cortos funcionan y los largos decepcionan. Cada paso que conviertes en código fijo sube ese número.

**Un agente mínimo.** Pregunta: ¿cuánto subió la mora de setiembre a octubre? Su traza:

| Paso | Acción | Observación |
|---|---|---|
| 1 | consultar setiembre, «vencido» | error: no existe «vencido»; columnas: saldo_total, saldo_vencido |
| 2 | consultar setiembre, saldo_vencido | 71,8 |
| 3 | consultar setiembre, saldo_total | 1 840 |
| 4 y 5 | lo mismo de octubre | 83,8 y 1 905 |
| 6 | calcular 100·(83,8/1905 − 71,8/1840) | 0,497 |
| 7 | responder | **subió 0,50 puntos** |

El paso 1 falló y el 2 se corrigió solo, porque el error le dijo qué columnas había. Con «error de consulta» habría adivinado tres veces más. **Un buen mensaje de error vale más que un modelo más grande.**

Nota el paso 6: la resta la hizo una calculadora, no el modelo.

**Los frenos en acción:** un modelo terco que pide lo mismo se detiene a la tercera. Uno que quiere enviar un mensaje recibe «una persona rechazó esta acción».

**¿Flujo o agente?** 10 000 pedidos, 80 % conocidos y 20 % raros:

| Diseño | Éxito | En conocidos | En raros | USD por mil |
|---|---|---|---|---|
| Flujo fijo | 78 % | **97 %** | 4 % | **4** |
| Agente para todo | 83 % | 85 % | 74 % | 23 |
| **Clasificar y repartir** | **91 %** | 97 % | 68 % | 12 |

El agente para todo **empeora** lo que ya funcionaba: baja los conocidos de 97 % a 85 % y cuesta seis veces más. La mejor respuesta es usarlo solo donde el flujo no llega.

## En Python

```python
import ast, difflib, json, operator
import numpy as np

# 1. Herramientas que devuelven errores útiles
TABLA = {"2026-09": {"saldo_total": 1840.0, "saldo_vencido": 71.8},
         "2026-10": {"saldo_total": 1905.0, "saldo_vencido": 83.8}}
def consultar(mes, columna):
    """Devuelve un dato de cartera, en millones de soles."""
    if mes not in TABLA: raise ValueError(f"no hay datos de {mes}; hay de {', '.join(TABLA)}")
    if columna not in TABLA[mes]: raise ValueError(f"no existe «{columna}»; columnas: {', '.join(TABLA[mes])}")
    return TABLA[mes][columna]
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}
def calcular(expresion):
    """Aritmética con números. No ejecuta código."""
    def v(n):
        if isinstance(n, ast.Expression): return v(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)): return n.value
        if isinstance(n, ast.BinOp) and type(n.op) in OPS: return OPS[type(n.op)](v(n.left), v(n.right))
        raise ValueError("solo números y + - * /")
    return round(v(ast.parse(expresion, mode="eval")), 6)
def enviar(a, texto): return f"enviado a {a}"
HERR = {"consultar": (consultar, False), "calcular": (calcular, False), "enviar": (enviar, True)}
# el segundo valor dice si necesita permiso de una persona

# 2. El bucle: pedir una acción, ejecutarla, anotar el resultado y repetir, con cuatro frenos
def agente(modelo, tarea, max_pasos=8, max_costo=.05, aprueba=lambda usa, con: False):
    H, costo, vistas = [("tarea", tarea)], 0, []
    for paso in range(1, max_pasos + 1):
        a = modelo(H); costo += .002 + .0004*len(H)                    # el historial se paga en cada vuelta
        if "respuesta" in a: return a["respuesta"], paso, costo, H
        if costo > max_costo: return "PARA: presupuesto agotado", paso, costo, H
        if vistas[-2:] == [a, a]: return "PARA: repite la misma acción", paso, costo, H
        vistas.append(a); f, permiso = HERR.get(a["usa"], (None, False))
        if not f: o = f"error: no existe la herramienta {a['usa']}; hay {', '.join(HERR)}"
        elif permiso and not aprueba(**a): o = "error: una persona rechazó esta acción"
        else:
            try: o = f(**a["con"])
            except (ValueError, TypeError, SyntaxError) as e: o = f"error: {e}"
        H += [("acción", a), ("observación", o)]
    return "PARA: demasiados pasos", max_pasos, costo, H

# 3. Un modelo de mentira que decide leyendo el historial. Reemplázalo por la llamada a tu LLM
def accion(usa, **con): return {"usa": usa, "con": con}
PLAN = [(m, c) for m in ("2026-09", "2026-10") for c in ("saldo_vencido", "saldo_total")]
def modelo(H):
    pares = [(a[1], o[1]) for a, o in zip(H[1::2], H[2::2])]; ult, obs = pares[-1] if pares else (None, "")
    if str(obs).startswith("error: no existe «"):                      # lee el error y corrige el nombre
        cols = obs.split("columnas: ")[1].split(", ")
        return accion("consultar", mes=ult["con"]["mes"],
                      columna=difflib.get_close_matches(ult["con"]["columna"], cols, 1, 0)[0])
    val = [o for a, o in pares if a["usa"] == "consultar" and isinstance(o, float)]
    if len(val) < 4:
        mes, col = PLAN[len(val)]; return accion("consultar", mes=mes, columna=col if val else "vencido")
    if ult["usa"] == "consultar": return accion("calcular", expresion="100*({2}/{3} - {0}/{1})".format(*val))
    return {"respuesta": f"La mora subió {obs:.2f} puntos."}
r, pasos, costo, H = agente(modelo, "¿Cuánto subió la mora de setiembre a octubre de 2026?")
for q, x in H[1:]: print(f"  {q}: {json.dumps(x, ensure_ascii=False)}")
print(r, f"({pasos} llamadas, USD {costo:.3f})")
print("modelo terco →", agente(lambda H: accion("consultar", mes="2027-01", columna="saldo_total"), "x")[0])
intruso = lambda H: accion("enviar", a="todos", texto="hola") if len(H) < 2 else {"respuesta": H[-1][1]}
print("quiere enviar →", agente(intruso, "x")[0])

# 4. ¿Flujo fijo o agente? 10 000 pedidos: 80 % conocidos y 20 % raros
rng = np.random.default_rng(3); n = 10_000; raro = rng.random(n) < .20; u = rng.random((4, n))
ok_f, c_f = np.where(raro, u[0] < .05, u[0] < .97), np.full(n, .004)
k = np.where(raro, rng.integers(5, 12, n), rng.integers(3, 7, n))      # pasos que da el agente
ok_a, c_a = u[1] < .965**k, .002*k + .0004*k**2
al_agente = np.where(raro, u[2] < .90, u[2] < .04)           # el clasificador reconoce 90 % de los raros
ok_m, c_m = np.where(al_agente, ok_a, ok_f), .0005 + np.where(al_agente, c_a, c_f)
print(f"diez pasos que aciertan 95 % cada uno: {.95**10:.0%}")
for q, ok, c in (("flujo fijo", ok_f, c_f), ("agente para todo", ok_a, c_a), ("repartir", ok_m, c_m)):
    print(f"  {q:16s} éxito {ok.mean():.0%} (conocidos {ok[~raro].mean():.0%}, raros {ok[raro].mean():.0%}),",
          f"USD {1000*c.mean():.0f} por mil")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **El historial cabe.** Cada observación se paga en todas las vueltas siguientes. Si una consulta devuelve 5 000 filas, guarda el archivo y pasa un resumen.
- **La herramienta es confiable.** Un dato equivocado se convierte en una conclusión segura. Valida rangos.
- **Reintentos con efectos.** Si «registrar pago» falla y se repite, ¿paga dos veces? Usa un identificador por operación.
- **El modelo llama a algo que no existe.** Responde con la lista de las que hay.
- **Parada silenciosa.** Si se agota el presupuesto, dilo. No entregues lo que haya como si estuviera completo.

## Comparación con alternativas

| Necesitas | Usa |
|---|---|
| Un cálculo conocido | una función |
| Pasos fijos con algún texto libre | cadena |
| Varios tipos de pedido | enrutador |
| **Pasos que dependen de lo que encuentres** | agente |
| Tareas largas con partes distintas | varios agentes (14.12) |

## En minería y cemento

- **Investigar una parada.** Lee alarmas, busca la última orden del equipo, revisa la tendencia y arma un resumen con enlaces. Solo lectura.
- **Nunca sobre el control.** Un agente no escribe consignas en el sistema de control. Propone, y el operador decide.
- **Buen primer caso:** responder «¿qué se hizo la última vez?» con la orden citada.

## En banca

- **Agente de validación.** Herramientas: leer documentación, consultar la norma vigente, calcular PSI y Gini, redactar con plantilla. Los cálculos son código probado (tema 13.2) y el agente solo elige.
- **Permisos por rol.** El agente usa los del usuario que lo llama, no una cuenta con acceso a todo.
- **Expediente.** La traza se guarda con el informe: qué consultó, cuándo y con qué versión.

## Errores comunes

1. **Usar un agente donde bastaba una función.**
2. **Treinta herramientas** con descripciones parecidas.
3. **Errores inútiles** que el modelo no puede corregir.
4. **Sin límite de pasos ni de costo.**
5. **Dejar que el modelo sume.**
6. **Una sola cuenta con todos los permisos.**

## Práctica guiada

Programa un agente mínimo con dos herramientas sin usar un framework.

1. Corre el código y sigue la traza. Cambia el error de `consultar` por «columna inválida» y mira qué pasa.
2. Agrega un quinto freno: tiempo máximo.
3. Reemplaza `modelo` por una llamada real y compara la cantidad de pasos.
4. Convierte en flujo fijo la pregunta de la mora. ¿Cuántas llamadas al modelo quedan?
5. Escribe la descripción de tres herramientas tuyas y pídele a un colega que diga cuándo usaría cada una.

Quedó bien si tu agente nunca termina sin decir por qué terminó.

## Preguntas de entrevista técnica

**1. ¿Cuándo un agente y cuándo un flujo?** Flujo si los pasos se conocen. Agente si dependen de lo que se va encontrando y el valor justifica costo y variabilidad.

**2. ¿Cómo diseñas una herramienta?** Un propósito, nombre y descripción claros, esquema estricto, errores que expliquen cómo corregir, y lectura separada de escritura.

**3. ¿Cómo evitas bucles infinitos?** Límite de pasos y costo, detección de acciones repetidas y salida explícita a una persona.

**4. ¿Por qué falla un agente largo?** Porque la probabilidad de acertar todo es el producto de los pasos. Se acorta, se verifica en puntos intermedios y se pasa a código lo que se pueda.

## Dónde profundizar en tu cuaderno

- *Building applications with AI Agents.pdf* y *AI Engineering*, en tu cuaderno 14: por sus títulos, para patrones y diseño.
- *VIRF Agent_ Arquitectura LLM más RAG con Validación y Ciclo de F.md*, en el mismo cuaderno: tu propio diseño, para contrastarlo con esta lista.

## Comprueba que lo entendiste

1. ¿Qué éxito da un agente de seis pasos con 98 % cada uno?
2. Nombra una tarea tuya que hoy sería un flujo y otra que sería un agente.
3. ¿Qué mensaje de error escribirías si piden un mes que no está cargado?
