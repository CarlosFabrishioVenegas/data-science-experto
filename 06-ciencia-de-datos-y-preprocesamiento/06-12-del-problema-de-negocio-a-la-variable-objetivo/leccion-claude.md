# Del problema de negocio a la variable objetivo

> Nota: esta lección no parte de un informe de NotebookLM. Las cifras son ilustrativas y salen del código que está más abajo.

## La idea en una frase

Un modelo solo vale por la decisión que cambia. Antes de elegir un algoritmo hay que escribir qué se decide, cuándo, con qué información y cuánto cuesta equivocarse; de ahí sale la variable objetivo.

## Intuición

El gerente dice «queremos reducir la mora». Eso no es un problema de datos todavía. Pueden ser, por lo menos, tres:

- **A quién aprobar.** Se decide el día de la solicitud. Solo sirve lo que se sabe ese día. El resultado se ve un año después.
- **A quién llamar primero cuando se atrasa.** Se decide en el día 5 de atraso. El resultado se ve en 30 días.
- **A quién ofrecerle una reprogramación.** Se decide antes de que caiga. Lo que importa no es quién va a caer, sino a quién le cambia la vida la reprogramación.

Son tres poblaciones, tres horizontes y tres objetivos distintos. El mismo «modelo de mora» no sirve para los tres.

En planta pasa igual. «Queremos menos paradas» puede significar avisar 7 días antes de una falla, elegir qué repuesto comprar o decidir cada cuánto parar. Cada una pide otros datos.

## Definición formal

Un problema de decisión queda definido por seis piezas:

1. **Decisión** a ∈ A: las acciones posibles (aprobar o rechazar).
2. **Momento** t₀: cuándo se decide.
3. **Información** x(t₀): lo que se conoce en t₀ y no después.
4. **Resultado** y: lo que ocurre entre t₀ y t₀ + h. h es el horizonte.
5. **Utilidad** U(a, y): cuánto se gana o se pierde con cada combinación.
6. **Unidad:** qué es una fila (una solicitud, un cliente-mes, una carga del horno).

La mejor acción es la que hace máxima la utilidad esperada:

a*(x) = argmax_a Σ_y P(y | x) · U(a, y)

De aquí salen dos consecuencias. El modelo solo tiene que estimar P(y | x). Y el punto de corte no lo elige el modelo: lo eligen los costos.

## Desarrollo paso a paso

**Paso 1. Escribir la decisión en una frase.** «Cada vez que llega [unidad], [quién] decide [acción] usando [información], y sabremos si acertó cuando [resultado] en [horizonte].» Si no puedes completar la frase, todavía no hay proyecto.

**Paso 2. Definir el objetivo medible.** Para admisión: y = 1 si el crédito llega a 90 días de atraso dentro de los 12 meses siguientes al desembolso. La definición necesita umbral, ventana, qué hacer con los que cancelan antes y qué hacer con los que quedan a medias.

**Paso 3. Revisar la línea de tiempo.** Dibuja t₀. Todo lo que está a su izquierda puede ser variable. Todo lo que está a su derecha solo puede ser objetivo. Una variable que se actualiza después (el puntaje de buró de hoy en una solicitud de hace un año) está del lado equivocado aunque su nombre suene inocente.

**Paso 4. Poner precio a los errores.** Sea M el margen de un buen crédito y P la pérdida de uno malo. Aprobar a alguien con probabilidad de default p vale:

V(p) = (1 − p)·M − p·P

Conviene aprobar mientras V(p) > 0:

(1 − p)·M > p·P  ⇒  p < M / (M + P)

El corte óptimo es p* = M / (M + P). No depende del algoritmo. Si P crece, el corte baja.

**Paso 5. Fijar la línea base.** ¿Qué se hace hoy? Una regla («ingreso mínimo y sin atraso en buró») ya captura parte del valor. El modelo vale lo que agrega sobre esa regla, no sobre el caos.

**Paso 6. Elegir dos métricas, no una.** La del modelo (Gini, calibración) dice si aprende. La del negocio (mora a igual aprobación, soles por solicitud) dice si sirve. Escríbelas antes de ver resultados.

**Paso 7. Decidir si hace falta ML.** Si la regla es estable, los datos son pocos o nadie va a cambiar su decisión, una regla bien hecha es mejor respuesta.

## Ejemplo resuelto con números

Un banco recibe 20 000 solicitudes al año, aprueba 60 % y presta S/ 8 000 en promedio. La tasa de malos es 8 %. De cada malo se pierde 60 % del monto. Cada bueno deja S/ 900 de margen.

1. Créditos: 20 000 · 0,60 = 12 000. Malos: 960. Buenos: 11 040.
2. Pérdida por malo: 8 000 · 0,60 = S/ 4 800.
3. Resultado de hoy: 11 040 · 900 − 960 · 4 800 = 9 936 000 − 4 608 000 = **S/ 5 328 000**.
4. Un modelo ordena mejor y, con la misma aprobación, baja los malos a 6,5 %: 780 malos y 11 220 buenos. Resultado: **S/ 6 354 000**.
5. Mejora: S/ 1 026 000 al año.
6. Regla rápida: cada punto menos de malos evita 120 malos. Cada uno vale 4 800 de pérdida evitada más 900 de margen ganado. Un punto vale S/ 684 000.
7. Si el proyecto cuesta S/ 250 000, se paga con 250 000 / 684 000 ≈ 0,37 puntos de mejora. Esa es la vara que el modelo debe pasar.

**El corte.** p* = 900 / (900 + 4 800) = 0,158. Conviene aprobar hasta una PD de 15,8 %, aunque suene alta. La simulación del código encuentra el mismo punto: el corte que más gana es 16 %.

## En Python

```python
import numpy as np

# Supuestos del negocio (por año)
solicitudes, aprob = 20_000, 0.60
monto, lgd, margen = 8_000, 0.60, 900       # S/ por crédito
costo_malo, costo_rechazo = monto * lgd, margen

def valor(tasa_malos, aprobacion=aprob):
    n = solicitudes * aprobacion
    malos = n * tasa_malos
    return (n - malos) * margen - malos * costo_malo

base, modelo = valor(0.08), valor(0.065)
print(f"Hoy: {base:,.0f} | Con modelo: {modelo:,.0f} | Mejora: {modelo - base:,.0f}")
por_punto = solicitudes * aprob * 0.01 * (costo_malo + margen)
print(f"Cada punto menos de malos vale {por_punto:,.0f}")

# Corte óptimo: aprobar mientras (1 - p)*margen > p*pérdida
p_corte = margen / (margen + costo_malo)
print(f"PD máxima que conviene aprobar: {p_corte:.4f}")

# Comprobación con una población simulada
rng = np.random.default_rng(7)
pd_real = rng.beta(1.2, 9, 200_000)
malo = rng.random(pd_real.size) < pd_real
cortes = np.linspace(0.02, 0.60, 59)
gan = [np.where(pd_real <= c, np.where(malo, -costo_malo, margen), 0).mean() for c in cortes]
print(f"Corte que gana en la simulación: {cortes[int(np.argmax(gan))]:.2f}")
print(f"S/ por solicitud: corte óptimo {max(gan):.1f}, aprobar a todos {gan[-1]:.1f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **El margen y la pérdida son constantes.** Casi nunca lo son: un crédito grande pierde más. Calcula el corte por segmento o trabaja con el valor esperado por solicitud.
- **La PD está calibrada.** El corte p* solo tiene sentido si 0,158 significa 15,8 de cada 100. Con un modelo que ordena bien pero está mal calibrado, el corte sale corrido.
- **La decisión no cambia a la población.** Si apruebas más, llegan otros solicitantes. Mide después de lanzar.
- **El resultado se observa para todos.** En admisión no es así: de los rechazados no sabes nada. Eso es inferencia de rechazados.
- **Un horizonte sirve para todo.** Con h corto aprendes rápido y pierdes los defaults tardíos. Con h largo la muestra envejece.

Señal de alarma: si dos personas del equipo describen el objetivo con palabras distintas, todavía no está definido.

## Comparación con alternativas

| Planteo | Cuándo conviene | Riesgo |
|---|---|---|
| Clasificación (cae o no en h) | hay una decisión y un horizonte claros | pierde el cuándo |
| Tiempo hasta el evento | importa el momento, hay censura | más difícil de explicar |
| Regresión del valor | el monto cambia mucho entre casos | muy sensible a extremos |
| Uplift (a quién le cambia el resultado) | la acción tiene costo y efecto distinto por persona | necesita datos experimentales |
| Regla experta | pocos datos o decisión simple | no mejora sola |

## En minería y cemento

- **Mantenimiento.** «Predecir fallas» se vuelve: cada turno, el planificador decide si interviene el equipo en la próxima parada programada; objetivo: falla en los siguientes 7 días; costo de una falsa alarma: una inspección; costo de no avisar: horas de parada. Con esos dos costos el umbral sale solo.
- **Calidad.** «Predecir la resistencia a 28 días» solo sirve si el dato llega antes de despachar. Si el modelo usa el ensayo de 7 días, la decisión posible ya no es la dosificación sino la liberación del lote.

## En banca

- **Admisión:** default a 12 meses desde el desembolso, con datos de la solicitud y buró a esa fecha.
- **Comportamiento:** default en los próximos 12 meses para clientes vigentes, una fila por cliente-mes de observación.
- **Cobranza temprana:** pagar en los siguientes 30 días, desde el primer día de atraso.
- **Provisiones:** PD, LGD y EAD con definiciones de la norma contable y regulatoria, que pueden diferir de las que usa el negocio [verificar en tu entidad].
- **Validación.** La primera pregunta de un buen validador no es por el Gini. Es: ¿para qué decisión se usa, y es la misma para la que se construyó?

## Errores comunes

1. **Empezar por el algoritmo sin saber qué decisión cambia.** Se termina con un buen Gini que nadie usa.
2. **Usar un objetivo cómodo en vez del correcto.** «Tuvo una llamada de cobranza» es fácil de medir, pero depende de a quién decidieron llamar.
3. **Mezclar unidades.** Entrenar por cuenta y decidir por cliente hace que el mismo cliente reciba dos respuestas.
4. **Dejar el corte en 0,5.** Ese valor supone que los dos errores cuestan lo mismo.
5. **Comparar contra no hacer nada.** La comparación honesta es contra la regla vigente.
6. **Definir el éxito al final.** Siempre habrá una métrica que quedó bien.

## Práctica guiada

Convierte «queremos reducir la mora» en tres problemas distintos.

1. Para cada uno (admisión, cobranza temprana, reprogramación) completa las seis piezas de la definición formal.
2. Dibuja la línea de tiempo y anota tres variables permitidas y una prohibida que parezca inofensiva.
3. Escribe la línea base actual y cómo la medirías.
4. Pon precio a los dos errores y calcula el corte.
5. Estima cuánto vale un punto de mejora y qué proyecto harías primero.

Quedó bien si alguien ajeno al área puede leer cada ficha y decirte qué fila tendría la base de datos y qué significa un 1.

## Preguntas de entrevista técnica

**1. Te piden un modelo de abandono. ¿Qué preguntas primero?** Qué se hará con la lista, cuánto cuesta esa acción, cuántos casos se pueden atender y qué pasa si no se hace nada. Eso define objetivo, horizonte y métrica.

**2. ¿Por qué el corte óptimo es M/(M+P)?** Porque iguala la ganancia esperada de aprobar con la pérdida esperada. A la derecha de ese punto, cada aprobación resta valor.

**3. El modelo tiene Gini de 0,60 y el negocio no mejoró. ¿Qué pudo pasar?** La decisión no cambió, el corte no se movió, la regla anterior ya ordenaba parecido, la población cambió o el objetivo no era lo que el negocio paga.

**4. ¿Cuándo dirías que no hace falta ML?** Cuando la regla actual está cerca del óptimo, hay muy pocos eventos o nadie puede actuar distinto con la predicción.

## Dónde profundizar en tu cuaderno

- *Data_Science_for_Business_What_You_Need_to_Know_About_Data_Mining*: por su título, el más pertinente para este tema.
- *evaluatingMachineLearningModels*: por su título, para elegir métricas.
- *Primer proyecto de ciencia de datos con Python*: por su título, para el recorrido completo.

## Comprueba que lo entendiste

1. Escribe la ficha de un modelo que decide a qué molino enviar al equipo de mantenimiento cada semana. ¿Cuál es la fila y cuál el objetivo?
2. El margen por crédito sube a S/ 1 200 y la LGD baja a 50 % (monto de S/ 8 000). ¿Cuál es el nuevo corte y qué harías con la aprobación?
3. Un proyecto cuesta S/ 400 000 al año y la mejora estimada está entre 0,3 y 0,9 puntos de malos, a S/ 684 000 cada uno. ¿Lo aprobarías? ¿Qué medirías primero para reducir la duda?
