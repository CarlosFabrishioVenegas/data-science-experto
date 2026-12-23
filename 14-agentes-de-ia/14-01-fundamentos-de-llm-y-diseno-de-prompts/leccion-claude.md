# Fundamentos de LLM y diseño de prompts

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo, que simula las respuestas del modelo.

## La idea en una frase

Un prompt es una especificación, y se prueba como cualquier programa: con casos de respuesta conocida, versiones registradas y casos que guardaste para el final.

## Intuición

Le pides a un practicante nuevo, muy leído y muy servicial: «sácame el monto de estas glosas». Te devuelve frases largas, a veces el monto total y no la cuota, y cuando no había monto… inventó uno, porque no quiso decepcionarte.

No es tonto. Es que no le dijiste qué forma debía tener la respuesta, qué hacer si no hay dato ni cuál de los dos montos querías. Le muestras un ejemplo y mejora de golpe.

Ahora viene la parte que casi nadie hace. Le vuelves a dar **las mismas** treinta glosas y las hace perfectas. ¿Aprendió? Le das otras treinta, con formatos que no habías pensado, y falla la mitad. Tu instrucción había quedado a la medida de esos casos.

## Definición formal

**LLM:** un modelo que, dado un texto, da la probabilidad de la ficha siguiente (tema 8.13). Generar es sortear de esa distribución una y otra vez.

**Contexto:** todo lo que el modelo ve: instrucciones, documentos, conversación. Tiene tope y cuesta por ficha.

**Partes de un buen prompt:**

1. Tarea, en una frase con verbo.
2. Criterio de éxito: qué hace correcta una respuesta.
3. Casos especiales: qué hacer si falta el dato.
4. Formato exacto de salida.
5. Ejemplos, sobre todo de los casos confusos.
6. Los datos, separados con claridad de las instrucciones.

**Temperatura:** cero o muy baja para extraer; más alta para proponer.

**Alucinación:** respuesta fluida y falsa. **Abstención:** responder «no sé» o null cuando corresponde.

**Autoconsistencia:** preguntar varias veces y ver cuánto coincide.

## Desarrollo paso a paso

**Paso 1. Escribir 30 casos con respuesta** antes del prompt. Mitad normales y mitad raros.

**Paso 2. Guardar otros 30** y no mirarlos.

**Paso 3. Escribir el verificador:** un programa que diga bien o mal.

**Paso 4. Versión 1,** la más simple que se te ocurra. Mídela.

**Paso 5. Agrupar errores por tipo.** El tipo más frecuente dice qué agregar.

**Paso 6. Cambiar una cosa,** volver a correr y contar cuántos arregla y cuántos rompe.

**Paso 7. Al final, los casos reservados,** una sola vez.

**Paso 8. Guardar el prompt con versión,** junto con el modelo y la fecha. Un cambio de prompt es un cambio de programa.

**Paso 9. Elegir modelo por costo total,** no por fama.

## Ejemplo resuelto con números

**El intervalo a mano.** 19 aciertos de 30 son 63 %. Con el método de Wilson, el intervalo va de 46 % a 78 %. Con 30 casos distingues lo malo de lo bueno, y nada más fino.

**Tres versiones para sacar el monto pagado en soles:**

| Versión | Qué se agregó | Aciertos | Errores que quedan |
|---|---|---|---|
| v1 | «Extrae el monto» | 0 de 30 | no se puede leer con un programa |
| v2 | formato JSON y permiso para null | 19 de 30 | dólares 6, coma decimal 3, dos montos 2 |
| v3 | solo soles, coma decimal, un ejemplo | **30 de 30** | ninguno |

Cada versión ataca el error más frecuente de la anterior. Así se trabaja. Y 30 de 30 invita a celebrar.

**Los casos reservados:** 16 de 30, **53 %**. Aparecieron montos sin decimales (los seis mal) y extornos, que van con signo negativo (los seis mal). El prompt era perfecto para el banco con el que lo escribiste. Es sobreajuste, igual que en cualquier modelo.

¿Y ahora? Se agregan esos tipos al banco, se escribe la v4 y se consiguen **otros** casos reservados.

**Cuándo callar.** Se pregunta cinco veces y se responde solo si coinciden bastantes:

| Coincidencias pedidas | Contesta | Acierta |
|---|---|---|
| 3 de 5 | 94 % | 81 % |
| 4 de 5 | 70 % | 90 % |
| 5 de 5 | 41 % | **96 %** |

Pedir más acuerdo cambia cobertura por acierto. Pero ni con cinco de cinco llega a 100 %: hay preguntas que engañan al modelo **siempre igual**. Coincidir consigo mismo no es tener razón. Para eso están las fuentes.

**Elegir modelo por costo total,** en dólares por mil consultas:

| Si un error cuesta | Chico | Mediano | Grande |
|---|---|---|---|
| USD 0,01 | **1,8** | 3,7 | 15,3 |
| USD 0,10 | 14,4 | **10,0** | 18,0 |
| USD 1,00 | 140,4 | 73,0 | **45,0** |

A mano, el mediano con errores de diez centavos: 3 dólares de fichas + 1 000 × 7 % × 0,10 = 10. No hay un «mejor modelo»: hay uno para cada costo de equivocarse.

## En Python

```python
import json, re
import numpy as np
rng = np.random.default_rng(14)

# 1. Banco de casos con respuesta conocida: sacar de una glosa el monto pagado en soles, o decir que no hay
def caso(i, tipos):
    m = round(float(rng.uniform(80, 9000)), 2); n = f"{m:,.2f}"; eu = n.translate(str.maketrans(",.", ".,"))
    t = tipos[i % len(tipos)]
    return {"simple": (f"Pago de factura F001-{200 + i} por S/ {n}", m),
            "coma decimal": (f"Abono, importe {eu} soles", m), "dólares": (f"Transferencia US$ {n}", None),
            "sin monto": (f"Pago de factura F001-{200 + i}, ver correo", None),
            "dos montos": (f"Cuota S/ {n} de un total de S/ {6*m:,.2f}", m),
            "sin decimales": (f"Pago S/ {int(m)}", int(m)), "extorno": (f"Extorno por S/ {n}", -m)}[t] + (t,)
BANCO = [caso(i, ["simple", "coma decimal", "sin monto", "dólares", "dos montos"]) for i in range(30)]
RESERVA = [caso(i, ["simple", "coma decimal", "sin decimales", "dos montos", "extorno"]) for i in range(30)]

# 2. Un modelo de mentira: resuelve lo que el prompt le aclara y falla en lo demás. Cámbialo por tu llamada real
def numero(s): return float(s.replace(".", "").replace(",", ".") if s[-3] == "," else s.replace(",", ""))
def modelo(prompt, glosa):
    N = re.findall(r"\d[\d.,]*[.,]\d\d\b", glosa); azar = rng.random()
    if not N: v = None if "null" in prompt or azar < .3 else 200.0      # si no lo dejan callar, inventa
    elif "US$" in glosa: v = None if "solo soles" in prompt else numero(N[0])
    elif len(N) > 1: v = numero(N[0] if "Ejemplo" in prompt or azar < .5 else N[1])
    elif N[0][-3] == "." or "coma decimal" in prompt or azar < .4: v = numero(N[0])
    else: v = float(N[0][0])                     # lee 1.250,50 como 1
    if azar > .97: v = 1.0                       # y a veces se equivoca sin motivo
    return json.dumps({"monto": v}) if "JSON" in prompt else f"El monto de la glosa es {v}."
P = {"v1": "Extrae el monto de la glosa."}; P["v2"] = P["v1"] + ' Responde solo JSON: {"monto": número o null}.'
P["v3"] = P["v2"] + (" Extrae solo soles; en otra moneda, null. Puede venir con coma decimal. "
                     'Ejemplo: "Cuota S/ 50.00 de un total de S/ 300.00" → {"monto": 50.0}')

# 3. La prueba: un programa decide si está bien y los errores se agrupan por tipo de caso
def prueba(prompt, banco):
    R = []
    for glosa, bien, tipo in banco:
        try: R.append((json.loads(modelo(prompt, glosa))["monto"] == bien, tipo))
        except ValueError: R.append((False, "formato"))
    return R
def wilson(k, n, z=1.96):
    c, h = (k + z*z/2)/(n + z*z), z*np.sqrt(k*(n - k)/n + z*z/4)/(n + z*z)
    return f"[{c - h:.0%} a {c + h:.0%}]"
R = {v: prueba(p, BANCO) for v, p in P.items()}; R["v3 en casos reservados"] = prueba(P["v3"], RESERVA)
for v, r in R.items():
    k = sum(ok for ok, _ in r); mal = [t for ok, t in r if not ok]
    print(f"{v}: {k} de 30 {wilson(k, 30)} · errores: {({t: mal.count(t) for t in dict.fromkeys(mal)})}")

# 4. ¿Cuándo callar? Preguntar cinco veces y ver cuántas coinciden. Un 12 % de preguntas engaña al modelo
n = 8000; p = np.where(rng.random(n) < .12, .05, rng.beta(4, 1, n))
X = np.where(rng.random((n, 5)) < p[:, None], 0, np.where(rng.random((n, 5)) < .7, 1, 2))
C = np.stack([(X == j).sum(1) for j in range(3)], 1); bien = C.argmax(1) == 0    # la respuesta 0 es la correcta
for k in (5, 4, 3):
    s = C.max(1) >= k
    print(f"responder si coinciden {k} o más: contesta {s.mean():.0%}, acierta {bien[s].mean():.0%}")

# 5. Elegir modelo por costo total: fichas más errores (precios de ejemplo, en USD por 1 000 consultas)
precio, acierto = {"chico": .4, "mediano": 3., "grande": 15.}, {"chico": .86, "mediano": .93, "grande": .97}
for e in (.01, .10, 1.):
    T = {m: precio[m] + 1000*(1 - acierto[m])*e for m in precio}
    print(f"si un error cuesta USD {e}:", {m: round(t, 1) for m, t in T.items()}, "→", min(T, key=T.get))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Tu banco se parece al uso real.** Agrega cada mes casos de producción, sobre todo los que alguien corrigió.
- **El modelo no cambia.** Fija la versión. Si el proveedor la retira, corre el banco completo antes de migrar.
- **Orden y contexto largo.** Un dato en medio de cien páginas puede pasarse por alto. Prueba poniéndolo al inicio, al medio y al final.
- **Razonamiento paso a paso.** Ayuda en cuentas y lógica y cuesta más fichas. Mídelo con y sin.
- **Texto de terceros con órdenes adentro.** Es un problema de seguridad y no de redacción (tema 14.6).

## Comparación con alternativas

| Necesitas | Prueba primero |
|---|---|
| Un patrón fijo | expresión regular |
| Clasificar con ejemplos | TF-IDF o codificador (8.13) |
| **Texto variado, pocas reglas** | prompt |
| Datos propios o recientes | RAG (14.2) |
| Tono o formato muy propio, a gran volumen | ajuste (14.16) |

En el ejemplo de los montos, una expresión regular bien hecha resuelve casi todo gratis. El LLM se justifica cuando los formatos no caben en reglas.

## En minería y cemento

- **Bitácora de turno a tabla:** equipo, hora de inicio, hora de fin y causa. Con null permitido, porque los turnos no siempre anotan la hora.
- **Lista cerrada de causas** dentro del prompt. Sin ella, tendrás 200 formas de escribir «atoro».
- **Verificador:** que la hora de fin sea mayor que la de inicio y que el equipo exista en el maestro.

## En banca

- **Extraer de contratos y garantías.** Pide el dato **y** la cláusula textual donde está. Un programa comprueba que esa cláusula exista en el documento.
- **Resúmenes para comité.** Criterio de éxito escrito: qué cifras deben aparecer y de dónde salen.
- **Registro.** Versión del prompt, del modelo y fecha en cada salida. Sin eso no hay cómo reproducir un caso en una revisión.

## Errores comunes

1. **Juzgar un prompt por una sola respuesta** que salió bien.
2. **Mejorar y medir con los mismos casos.**
3. **No dejarle decir «no hay dato».**
4. **Cambiar cinco cosas a la vez** y no saber cuál ayudó.
5. **Elegir el modelo más grande** sin calcular el costo total.
6. **No guardar versiones.**

## Práctica guiada

Construye un banco de 30 casos y mejora un prompt en tres iteraciones registradas.

1. Corre el código y escribe una v4 que resuelva los casos reservados. Tendrás que enseñarle dos reglas a `modelo`.
2. Cambia `modelo` por una llamada real y repite con tus glosas, sin datos sensibles.
3. Lleva la tabla de versiones: qué cambió, cuántos arregla y cuántos rompe.
4. Mide autoconsistencia en los casos que falla.
5. Reserva 30 casos nuevos y repórtalos una sola vez.

Quedó bien si tu número final viene de casos que nunca miraste al escribir.

## Preguntas de entrevista técnica

**1. ¿Cómo mejoras un prompt?** Con un banco de casos, errores agrupados por tipo, un cambio por vez y un conjunto reservado.

**2. ¿Cómo reduces alucinaciones?** Dando la fuente, pidiendo la cita, permitiendo no responder y verificando la cita por programa.

**3. ¿Sirve pedirle al modelo su confianza?** Poco si no la calibras. Se compara contra aciertos reales, igual que una PD.

**4. ¿Cuándo no usarías un LLM?** Cuando una regla o un modelo pequeño resuelve lo mismo, más barato y repetible.

## Dónde profundizar en tu cuaderno

- *279 - Prompt Engineering for LLMs*, en tu cuaderno 08: por su título, es la lectura principal de este tema.
- *AI Engineering*, en tu cuaderno 14: por su título, para evaluación y elección de modelos.

## Comprueba que lo entendiste

1. Con 27 aciertos de 30, ¿puedes afirmar que tu prompt supera 80 %?
2. ¿Por qué la v1 obtuvo cero si el modelo «sabía» muchos montos?
3. Un error te cuesta 5 centavos. Con los precios del ejemplo, ¿qué modelo eliges?
