# Gobierno y riesgo de modelos

> Nota: esta lección no parte de un informe de NotebookLM. Los ejemplos son ilustrativos y salen del código que está más abajo. Las normas van marcadas con [verificar]: confirma siempre el texto vigente.

## La idea en una frase

Todo modelo es una simplificación que alguien usará para decidir. El gobierno de modelos responde quién lo hizo, quién lo revisó, quién responde y qué pasa si está mal, antes de que esté mal.

## Intuición

Nadie opera un horno sin plano, sin registro de mantenimiento ni responsable de turno. Si falla, se sabe qué pieza era, cuándo se revisó y quién autorizó el arranque.

Durante años los modelos se manejaron distinto: una hoja de cálculo en la computadora de alguien que ya se fue, usada para provisionar millones. El error más caro casi nunca es de matemáticas. Es usar un modelo para algo que no se diseñó, con datos que cambiaron, sin que nadie se dé cuenta.

El gobierno parece papeleo hasta el día en que alguien pregunta por qué se rechazó a un cliente hace dos años. Ese día es lo único que importa.

## Definición formal

**Modelo:** método que transforma datos en estimaciones usando supuestos y que apoya decisiones. Incluye desde una scorecard hasta un modelo de lenguaje, y muchas hojas de cálculo.

**Riesgo de modelo:** pérdida posible por decisiones basadas en modelos incorrectos o mal usados. Dos fuentes: el modelo tiene errores, o es correcto y se usa fuera de su propósito.

**Tres líneas:**

1. **Dueños y desarrolladores:** construyen, documentan, vigilan.
2. **Riesgo de modelo o validación:** revisa con independencia y puede frenar.
3. **Auditoría interna:** comprueba que lo anterior funciona.

**Criticidad:** nivel de exigencia según impacto y complejidad.

**La norma peruana:** el [Reglamento de Gestión de Riesgos de Modelo](https://busquedas.elperuano.pe/dispositivo/NL/2141173-1) de la SBS, Resolución N.° 00053-2023. En corto:

- Inventario actualizado (art. 5) y categorías por materialidad, uso y complejidad (art. 6).
- Quien valida es independiente de quien desarrolla, usa e implementa (art. 12.3).
- Cambiar variables, supuestos o parámetros es una modificación y vuelve a aprobación (art. 17).
- Validación al inicio y periódica, con réplica completa en las categorías más altas (art. 20).
- Seguimiento con umbrales y alertas, e informe al menos anual (art. 21 y 22).

Los plazos se ajustaron con la [Resolución N.° 03884-2024](https://intranet2.sbs.gob.pe/dv_int_cn/2452/v1.0/Adjuntos/3884-2024.R.pdf): crédito rige desde el 30 de junio de 2024 en los niveles más altos y desde el 31 de mayo de 2025 en los demás [verificar el texto vigente].

**Afuera:** en Estados Unidos, la guía [SR 26-2](https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm) de abril de 2026 reemplazó a la conocida SR 11-7 de 2011. Mantiene el enfoque por riesgo y deja fuera de su alcance a la IA generativa y a los agentes. A eso se suman los principios del Comité de Basilea.

## Desarrollo paso a paso

**Paso 1. Inventario.** Una fila por modelo: nombre, propósito, dueño, usuario, versión, datos, estado, criticidad, última validación, hallazgos, dependencias. Si no está en el inventario, no se usa. Empieza por preguntar en cada área qué hojas de cálculo deciden algo.

**Paso 2. Clasificar.** Criterios que se puedan contar: monto que decide, si actúa sin intervención humana, si alimenta un reporte regulatorio, complejidad, a cuánta gente afecta. La criticidad fija profundidad y frecuencia.

**Paso 3. Desarrollo documentado.** Se escribe mientras se hace:

- propósito y usos no permitidos;
- datos, exclusiones, definición del objetivo;
- alternativas consideradas y por qué se descartaron;
- supuestos y límites conocidos;
- resultados, con lo que salió mal también;
- plan de monitoreo y criterio de retiro.

**Paso 4. Validación independiente.** Quien valida no construyó el modelo ni depende de que se apruebe. Revisa concepto, datos, código, resultados, uso y monitoreo (tema 13.10).

**Paso 5. Aprobar con condiciones.** El comité decide con el dictamen: aprobar, aprobar con límites (monto, segmento, plazo) o rechazar. Las condiciones tienen fecha.

**Paso 6. Escribir hallazgos que sirvan.** Cuatro partes: qué se encontró (evidencia), qué puede pasar (impacto en soles o personas), por qué (causa) y qué hacer (acción, responsable, fecha).

**Paso 7. Vigilar y revisar.** Seguimiento periódico, validación completa según criticidad y revisión ante cambios grandes.

**Paso 8. Retirar.** Un modelo que ya no se usa se apaga, se archiva con sus datos y se marca. Los modelos zombis alimentan procesos sin que nadie lo sepa.

## Ejemplo resuelto con números

**Clasificar cinco modelos.** Puntaje = 2 · impacto + 2 si es regulatorio + 1 si decide solo + complejidad. Impacto: 3 desde S/ 1 000 millones, 2 desde 100, 1 por debajo.

| Modelo | Cuenta | Puntaje | Criticidad | Estado al 21 de diciembre de 2026 |
|---|---|---|---|---|
| Pérdida esperada NIIF 9 | 6 + 2 + 0 + 3 | 11 | alta | vencida hace 123 días |
| Depósitos sin vencimiento | 6 + 2 + 0 + 2 | 10 | alta | vencida hace 411 días |
| PD consumo admisión | 6 + 0 + 1 + 2 | 9 | alta | vence en 51 días, con restricción |
| Propensión tarjeta | 2 + 0 + 1 + 2 | 5 | baja | vence en 436 días |
| Asistente de consultas internas | 2 + 0 + 0 + 3 | 5 | baja | sin validar: no usar en decisiones |

1. El modelo de depósitos es el más urgente: criticidad alta, más de un año vencido y dos hallazgos altos abiertos.
2. El asistente de lenguaje tiene criticidad baja hoy. Si empieza a responder a clientes o a sugerir decisiones, cambia de categoría. La clasificación se revisa cuando cambia el uso, no solo cada año.

**Un hallazgo bien escrito** (caso ficticio, con las cifras del tema 10.15):

> **Evidencia.** La parte estable del ahorro (60 %) se estimó con 2021 a 2024. En los 8 meses de alza de tasas de la muestra, la salida fue 1,7 veces la supuesta.
> **Impacto.** Con 40 %, ΔEVE pasa de −11,7 % a −13,0 % del capital, cerca del límite de 15 %.
> **Causa.** El modelo no separa periodos por nivel de tasas.
> **Acción.** Reestimar por régimen y agregar sensibilidad al reporte mensual. Responsable: dueño del modelo. Plazo: 60 días. Mientras tanto, reportar también el resultado con 40 %.

Compáralo con «se recomienda mejorar la estimación de depósitos»: no dice qué, cuánto ni quién.

## En Python

```python
from datetime import date
import pandas as pd

inv = pd.DataFrame([
    # modelo, monto que decide (millones), decide solo, uso regulatorio, complejidad 1-3,
    # última validación, hallazgos altos abiertos
    ("PD consumo admisión", 1800, True, False, 2, date(2026, 2, 10), 1),
    ("Pérdida esperada NIIF 9", 5200, False, True, 3, date(2025, 8, 20), 0),
    ("Depósitos sin vencimiento", 3900, False, True, 2, date(2024, 11, 5), 2),
    ("Propensión tarjeta", 90, True, False, 2, date(2025, 3, 1), 0),
    ("Asistente de consultas internas", 0, False, False, 3, None, 0)],
    columns=["modelo", "monto", "automatica", "regulatorio", "complejidad", "ultima", "altos"])

def puntaje(r):
    impacto = 3 if r.monto >= 1000 else 2 if r.monto >= 100 else 1
    return 2 * impacto + 2 * r.regulatorio + r.automatica + r.complejidad
inv["puntaje"] = inv.apply(puntaje, axis=1)
inv["criticidad"] = pd.cut(inv.puntaje, [0, 5, 8, 99], labels=["baja", "media", "alta"])
plazo = {"alta": 12, "media": 24, "baja": 36}            # meses entre validaciones completas
hoy = date(2026, 12, 21)

def estado(r):
    if r.ultima is None: return "sin validar: no usar en decisiones"
    vence = pd.Timestamp(r.ultima) + pd.DateOffset(months=plazo[r.criticidad])
    atraso = (pd.Timestamp(hoy) - vence).days
    if atraso > 0: return f"vencida hace {atraso} días"
    return f"vence en {-atraso} días" + (", con restricción por hallazgo" if r.altos else "")
inv["estado"] = inv.apply(estado, axis=1)
columnas = ["modelo", "puntaje", "criticidad", "estado"]
print(inv.sort_values("puntaje", ascending=False)[columnas].to_string(index=False))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **El inventario está completo.** Cruza con los reportes que recibe la gerencia: cada número calculado viene de algún modelo.
- **La independencia es real.** Si el validador reporta al jefe del desarrollador, o si lo premian por aprobar rápido, no lo es.
- **Modelos encadenados.** La PD alimenta la provisión, que alimenta el precio. Un error se multiplica. Mapea dependencias.
- **Modelos de terceros.** «Es una caja negra del proveedor» no exime. Pide documentación, prueba con tus datos, vigila resultados y ten un plan si el proveedor desaparece.
- **Modelos de lenguaje y agentes.** Cambian de versión, responden distinto a la misma pregunta y pueden actuar. Requieren pruebas repetidas, límites de permisos y registro.
- **Ajustes manuales.** Un ajuste experto encima del modelo es parte del modelo. Regístralo.

## Comparación con alternativas

| Enfoque | A favor | En contra |
|---|---|---|
| Mismo rigor para todos | uniforme | gasta en lo trivial, tapa lo importante |
| Por criticidad | concentra esfuerzo | hay que clasificar bien |
| Validación solo al inicio | barata | no ve el deterioro |
| Automatizar pruebas | frecuente, repetible | no juzga el propósito |
| Comité para todo | control | lento, se diluye la responsabilidad |

Lo que funciona es combinar: criticidad para decidir cuánto, automatización para lo repetible y criterio humano para el uso y las conclusiones.

## En minería y cemento

Los modelos que mueven setpoints, estiman reservas o deciden mantenimiento también necesitan inventario, dueño y límites. En seguridad de procesos ya existe la cultura: gestión del cambio, permisos, lecciones aprendidas. Aplica la misma a los modelos.

## En banca

- **Validaciones periódicas.** Arranca por qué cambió desde la última: datos, uso, desempeño, hallazgos cerrados y supuestos que ya no valen. No repitas el informe anterior con otra fecha.
- **Automatización.** Controles de datos, réplica de métricas y cuadros se pueden generar con código o agentes. El juicio, la severidad y la firma son de una persona. Registra qué hizo cada uno.
- **Modelos de IA.** El reglamento les pide, además, atender su interpretabilidad, sus hiperparámetros y la validación cruzada (art. 16.2).
- **Datos personales.** La Ley 29733 y su reglamento (D.S. 016-2024-JUS) alcanzan a los modelos que usan datos de personas [verificar obligaciones].
- **Relación con el negocio.** Un validador que solo dice «no» termina siendo evitado. Uno que dice «sí, hasta aquí y con esto» cambia las decisiones.

## Errores comunes

1. **Documentar el modelo al final, cuando ya nadie recuerda los supuestos.**
2. **Confundir validar con repetir métricas.** Falta preguntar por el uso.
3. **Hallazgos sin dueño ni fecha.**
4. **Aprobar «con observaciones» y no volver a mirarlas.**
5. **Tratar un cambio de datos como un detalle técnico.** Puede ser un modelo nuevo.
6. **Dejar fuera las hojas de cálculo** porque «no son modelos».

## Práctica guiada

Escribe la ficha de inventario y el informe de validación de dos páginas de un modelo propio.

1. Elige uno de tus proyectos (la scorecard del tema 7.13 o el agente de ventas).
2. Completa la ficha: propósito, usos no permitidos, dueño, datos, versión, criticidad con su cuenta.
3. Valídalo como si no fuera tuyo: tres pruebas que intenten romperlo.
4. Escribe tres hallazgos con las cuatro partes y un dictamen con condiciones.
5. Agrega una declaración de uso de IA: qué hizo, qué verificaste.

Quedó bien si alguien que no te conoce puede decidir si usarlo, y si al menos un hallazgo te incomoda.

## Preguntas de entrevista técnica

**1. ¿Qué es riesgo de modelo?** La posibilidad de perder por decisiones basadas en un modelo equivocado o usado fuera de su propósito. El segundo caso es el más frecuente.

**2. ¿Cómo decides la profundidad de una validación?** Por criticidad: impacto, autonomía, uso regulatorio y complejidad. Y por lo que cambió desde la última.

**3. El negocio presiona para salir mañana sin validar. ¿Qué haces?** Ofrezco una salida limitada: monto y segmento acotados, vigilancia diaria, fecha límite y aprobación escrita de quien asume el riesgo. Si es de criticidad alta, no sale.

**4. ¿Cómo validarías un asistente con un modelo de lenguaje?** Defino usos permitidos, armo casos con respuesta conocida, mido aciertos en varias corridas, pruebo ataques e inyección, reviso permisos y registro, y dejo a una persona en las decisiones con efecto.

## Dónde profundizar en tu cuaderno

- *282 - Introducing MLOps (2020) - Mark Treveil et al.*: por su título, para gobierno y ciclo de vida.
- *217 - Weapons of Math Destruction (2016) - Cathy O'Neil*: por su título, para el daño que causan modelos sin control.
- Conviene agregar: el [reglamento de la SBS](https://busquedas.elperuano.pe/dispositivo/NL/2141173-1) y la guía [SR 26-2](https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm) con su anexo.

## Comprueba que lo entendiste

1. Clasifica con el puntaje del ejemplo un modelo de fraude que bloquea tarjetas solo, mueve S/ 300 millones y tiene complejidad 3.
2. Reescribe como hallazgo completo: «la muestra es antigua».
3. ¿Qué tres datos pondrías en el inventario para un agente de lenguaje que no pondrías para una scorecard?
