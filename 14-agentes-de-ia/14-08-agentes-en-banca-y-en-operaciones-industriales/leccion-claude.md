# Agentes en banca y en operaciones industriales

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

Un agente vale cuando se elige bien la tarea, se limita por código lo que puede hacer y se mide a la persona y al agente **juntos**. Lo vistoso casi nunca es lo primero que conviene.

## Intuición

Contratas a un practicante brillante, rapidísimo y muy seguro de sí mismo, que a veces inventa. ¿Qué le das el primer mes? No la firma de los cheques. Le das a leer 200 informes y marcar lo raro. Alguien revisa. Si acierta, le das más.

Un agente es ese practicante, con una diferencia: hace lo mismo mil veces por día. Sus aciertos se multiplican y sus errores también.

Falta la trampa humana. Cuando el practicante acierta casi siempre, dejas de revisarlo. Y el día que se equivoca nadie está mirando. El diseño del trabajo tiene que contar con eso desde el principio.

## Definición formal

**Agente:** un modelo de lenguaje que elige pasos y usa herramientas para cumplir un objetivo (tema 14.3).

**Tres niveles de permiso:**

- **libre:** leer, calcular, redactar borradores;
- **con firma:** lo que sale del equipo o cambia un estado, aprobado por **otra** persona;
- **prohibido:** lo irreversible, lo regulado y todo lo que no esté en la lista.

**Control en código y no en el prompt.** Un texto que dice «no apruebes modelos» es un consejo. Una función que rechaza la acción es un control.

**Puntaje para priorizar** = valor · factibilidad · qué tan medible es/riesgo.

**Medidas de un piloto:** errores encontrados (recuperación) por la persona sola, el agente solo y los dos juntos; falsas alarmas por caso; horas por caso; uso real.

**Retorno** = horas liberadas + errores evitados − costo de operar − errores nuevos.

## Desarrollo paso a paso

**Paso 1. Listar tareas, no ideas.** «Revisar la sección de datos de los informes de validación», no «IA para riesgos».

**Paso 2. Puntuarlas** con el dueño del proceso. Descarta las que no sabrías medir.

**Paso 3. Escribir la ficha:** objetivo, entradas, herramientas permitidas, qué firma una persona, qué no hace, cómo se apaga, quién responde.

**Paso 4. Construir los controles primero:** permisos, bitácora, límite de pasos y de gasto, defensa ante instrucciones escondidas en documentos (tema 14.6).

**Paso 5. Armar el conjunto de prueba** con casos reales anonimizados y **errores sembrados** que conoces.

**Paso 6. Medir a la persona sola.** Sin esa base, cualquier resultado parece un éxito.

**Paso 7. Piloto en paralelo,** de cuatro a ocho semanas, con criterio de salida escrito antes de empezar.

**Paso 8. Escalar por escalones** y seguir sembrando errores cada mes para saber si alguien todavía revisa.

## Ejemplo resuelto con números

**Priorizar seis ideas:**

| Tarea | Valor (miles S/) | Riesgo | Puntaje |
|---|---|---|---|
| **Revisar documentos de validación** | 420 | 2 | **210** |
| Redactar informe de parada de planta | 180 | 1 | 144 |
| Responder consultas de normas | 150 | 1 | 120 |
| Aprobar créditos sin analista | 1 500 | 5 | 96 |
| Proponer órdenes de trabajo | 380 | 3 | 61 |
| Mover puntos del horno | 900 | 5 | 43 |

La idea que más vale en papel queda cuarta. No está prohibida para siempre: está fuera del primer año.

**Permisos.** El agente calcula solo. Para cerrar un hallazgo pide firma, y si «firma» él mismo la respuesta es la misma: espera a otra persona. Aprobar un modelo se rechaza **aunque lo firme la supervisora**. Y borrar una tabla, que nadie pensó en listar, también: lo que no está en la lista no se hace.

**El piloto.** 160 informes, seis controles cada uno, errores sembrados. La persona sola encuentra 77 % y tarda 3,2 horas:

| Umbral del agente | Agente solo | **Juntos** | Falsas por informe | Horas |
|---|---|---|---|---|
| 0,20 | 96 % | 93 % | 2,5 | 2,3 |
| **0,35** | 79 % | **92 %** | 0,9 | **1,9** |
| 0,50 | 50 % | **75 %** | 0,1 | 1,6 |
| 0,65 | 23 % | 69 % | 0,0 | 1,6 |

Mira la fila de 0,50. Casi no molesta con falsas alarmas y el equipo queda **peor que la persona sola**. ¿Por qué? Porque ella mira con menos atención lo que el agente no marcó. Un agente callado y confiable a medias hace daño.

**¿Alcanza el piloto?** Ese 92 %, medido con 20 errores, podría ser entre 72 % y 98 %. Con 166, entre 86 % y 95 %. Y no haber visto ninguna falla grave en 60 casos es compatible con una tasa real de hasta **4,9 %**.

**Retorno anual:**

| Situación | S/ al año |
|---|---|
| Como en el piloto | +225 mil |
| Solo lo usa el 40 % | +36 mil |
| La gente deja de revisar | +91 mil |

La última fila es la más peligrosa. **Sigue dando ganancia,** así que nadie se queja, y mientras tanto los errores encontrados bajaron de 92 % a 79 %. Ese dato no aparece en el estado de resultados.

## En Python

```python
import numpy as np
from scipy.stats import beta
rng = np.random.default_rng(1)

# 1. Priorizar: valor anual (miles de soles), riesgo si se equivoca, factibilidad y qué tan medible es (1 a 5)
CASOS = [("revisar documentos de validación", 420, 2, 5, 5), ("responder consultas de normas", 150, 1, 5, 4),
         ("redactar informe de parada de planta", 180, 1, 4, 5), ("proponer órdenes de trabajo", 380, 3, 3, 4),
         ("mover puntos del horno", 900, 5, 2, 3), ("aprobar créditos sin analista", 1500, 5, 2, 4)]
puntaje = lambda c: c[1]*c[3]/5*c[4]/5/c[2]      # valor por factibilidad y medición, entre riesgo
for c in sorted(CASOS, key=puntaje, reverse=True): print(f"{puntaje(c):5.0f}  {c[0]}")

# 2. Qué hace solo, qué pide firma y qué no hace: la regla vive en código, no en el prompt
POLITICA = {"leer_informe": "libre", "calcular_metrica": "libre", "redactar_hallazgo": "libre",
            "cerrar_hallazgo": "firma", "enviar_al_comite": "firma", "aprobar_modelo": "prohibido"}
BITACORA, PASOS = [], [60]
def ejecutar(accion, autor, firma=None):
    regla = POLITICA.get(accion, "prohibido"); PASOS[0] -= 1     # lo que no está en la lista, no se hace
    if PASOS[0] < 0: r = "detenido: agotó sus pasos"
    elif regla == "prohibido": r = "rechazado"
    elif regla == "firma" and firma in (None, autor): r = "espera la firma de otra persona"
    else: r = "hecho"
    BITACORA.append((accion, autor, firma, r)); return r
for a, f in [("calcular_metrica", None), ("cerrar_hallazgo", "agente"), ("cerrar_hallazgo", "supervisora"),
             ("aprobar_modelo", "supervisora"), ("borrar_tabla", "supervisora")]:
    print(f"  {a:17s} firma: {str(f):12s} {ejecutar(a, 'agente', f)}")

# 3. Piloto: 160 informes con errores sembrados y seis controles por informe
N = 160; err = rng.random((N, 6)) < 0.18; dif = rng.beta(2, 5, (N, 6))           # dif: qué tan escondido está
def persona(e, cansa=0.0): return e & (rng.random(e.shape) > 0.10 + 0.45*dif + cansa)
seg = np.clip(rng.normal(np.where(err, 0.72 - 0.75*dif, 0.20), 0.17), 0, 1)      # seguridad con que marca
capta = lambda v: v.sum()/err.sum(); sola, h_sola = capta(persona(err)), 3.2
print(f"persona sola: encuentra {sola:.0%} en {h_sola:.1f} h por informe"); RES = {}
for u in (0.2, 0.35, 0.5, 0.65):
    marca = seg > u; conf = marca & err & (rng.random(err.shape) > 0.04)         # ella confirma lo marcado
    resto = persona(err & ~marca, 0.12)          # y mira el resto con algo menos de atención
    h = 1.5 + 0.22*marca.sum(1).mean(); RES[u] = (h, capta(conf | resto), capta(marca & err))
    print(f"umbral {u:.2f}: agente solo {RES[u][2]:.0%}, con la persona {RES[u][1]:.0%}, "
          f"{(marca & ~err).sum()/N:.1f} falsas por informe, {h:.1f} h")

# 4. ¿Alcanza el piloto para creerle? Intervalo de Wilson
def wilson(p, n, z=1.96):
    c = (p + z*z/2/n)/(1 + z*z/n); a = z*np.sqrt(p*(1 - p)/n + z*z/4/n/n)/(1 + z*z/n); return c - a, c + a
p = RES[0.35][1]
for n in (20, 60, int(err.sum())):
    print("  {:.0%} medido con {} errores: entre {:.0%} y {:.0%}".format(p, n, *wilson(p, n)))
print(f"cero fallas graves en 60 casos: la tasa real podría llegar a {beta.ppf(0.95, 1, 60):.1%}")

# 5. Retorno anual: horas liberadas, errores evitados y costo de operar. 600 informes, hora a S/ 95
def retorno(horas, cap, uso, escape=2_600, fijo=90_000):
    return 600*uso*((h_sola - horas)*95 + 6*0.18*(cap - sola)*escape - 6) - fijo
h, junto, solo = RES[0.35]
for q, a in [("como en el piloto", (h, junto, 1.0)), ("solo lo usa el 40 %", (h, junto, 0.4)),
             ("la gente deja de revisar", (0.5, solo, 1.0))]:
    print(f"{q:25s} S/ {retorno(*a)/1e3:+.0f} mil al año")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Los errores sembrados se parecen a los reales.** Hazlos con quien lleva años revisando.
- **El modelo de base cambia.** Un proveedor lo actualiza y tu 92 % ya no vale. Repite la prueba en cada cambio.
- **Documentos con instrucciones escondidas.** Trata todo texto leído como dato, nunca como orden.
- **Datos personales.** Define qué puede salir de la empresa y a qué proveedor.
- **Responsabilidad.** Siempre hay una persona con nombre que responde por la decisión.

## Comparación con alternativas

| Opción | Cuándo es mejor |
|---|---|
| Regla o consulta SQL | la lógica cabe en una hoja |
| Automatización tradicional | pasos fijos, pantallas estables |
| Modelo clásico | predecir un número con historia |
| Asistente que responde | buscar y resumir |
| **Agente** | varios pasos, documentos variados, revisión posible |

Si una regla de diez líneas resuelve el 80 %, empieza por la regla.

## En minería y cemento

- **Decidir dónde perforar.** KoBold y Stanford describen un agente que elige el próximo sondaje según lo que se ignora del yacimiento, usado en Mingomba, Zambia ([arXiv, 2024](https://arxiv.org/pdf/2410.10610), preprint). El depósito ya se conocía antes.
- **La prudencia del sector.** En Global CementAI 2026 varios expositores advirtieron que un control basado solo en datos puede ser riesgoso y que primero hay que estabilizar el proceso ([crónica](https://www.globalcement.com/conferences/cementai/previous/review-2026)).
- **Buenos primeros casos:** resumir bitácoras de turno, armar el informe de parada, buscar en manuales, proponer (no crear) órdenes de trabajo.
- **Nunca de entrada:** mover consignas, bloqueos de seguridad o permisos de trabajo.

## En banca

- **Validación de modelos.** Revisar que el informe tenga lo que pide el estándar, recalcular métricas y redactar borradores de hallazgos. El juicio y la firma siguen siendo del validador.
- **Fraude y monitoreo.** El modelo puntúa; el agente reúne la evidencia y prepara el caso para el analista.
- **Regulación.** Un agente que influye en decisiones de crédito entra al inventario de modelos, con su validación y su plan de monitoreo (tema 13.9) [verificar la norma vigente].
- **Trading.** Es tentador y difícil de medir: los resultados pasados se ajustan solos a la historia. Exige pruebas hacia adelante con límites de pérdida.

## Errores comunes

1. **Empezar por el caso más vistoso y no por el más medible.**
2. **Medir al agente solo** y no al equipo.
3. **Poner los límites en el prompt.**
4. **Hacer un piloto sin línea base.**
5. **Creer que no ver fallas es no tenerlas.**
6. **No tener un botón de apagado** con responsable.

## Práctica guiada

Escribe la ficha de un agente para validar modelos, con controles y métricas de piloto.

1. Corre el código y cambia la atención de la persona al resto (de 0,12 a 0 y a 0,3). ¿Qué umbral conviene en cada caso?
2. Agrega a la política un límite de gasto y una acción nueva con doble firma.
3. Calcula cuántos errores sembrados necesitas para un intervalo de ±5 puntos.
4. Escribe la ficha en una página: tarea, herramientas, firmas, prohibiciones, métricas, criterio de salida.
5. Diseña la prueba mensual que descubre si la gente dejó de revisar.

Quedó bien si alguien de auditoría lee tu ficha y no tiene preguntas.

## Preguntas de entrevista técnica

**1. ¿Cómo eliges el primer caso de uso?** Valor, riesgo, factibilidad y si se puede medir. Prefiero uno mediano y medible a uno grande y borroso.

**2. ¿Qué significa «humano en el circuito» de verdad?** Que tiene tiempo, información y autoridad para decir no, y que se mide si lo hace.

**3. ¿Qué controles pones antes del piloto?** Lista de acciones permitidas, firma de otra persona, bitácora, límites de pasos y gasto, y apagado.

**4. ¿Cómo demuestras que sirve?** Comparo persona sola contra persona con agente, con errores sembrados, y reporto recuperación, falsas alarmas, horas y uso, con intervalos.

## Dónde profundizar en tu cuaderno

- *AI Engineering*, *Building applications with AI Agents.pdf* y *Agentic-AI-Security-For-Dummies_Cequence-Special-Edition*, en tu cuaderno 14: por sus títulos, para diseño y seguridad.
- Tus fuentes nuevas de ese cuaderno tratan agentes de trading, fraude con AutoML y producción de plantas de energía: sirven para ampliar los casos.

## Comprueba que lo entendiste

1. Puntúa una tarea de tu trabajo con la fórmula del ejemplo.
2. ¿Por qué el equipo puede quedar peor con un agente que con nadie?
3. Tu piloto no tuvo fallas en 30 casos. ¿Qué tasa máxima es compatible con eso?
