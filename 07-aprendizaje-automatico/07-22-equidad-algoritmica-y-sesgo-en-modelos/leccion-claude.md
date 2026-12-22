# Equidad algorítmica y sesgo en modelos

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Lo legal va marcado con [verificar].

## La idea en una frase

Un modelo aprende del pasado, incluidas sus injusticias. Medir equidad obliga a decir qué significa tratar bien a cada grupo, porque hay varias definiciones razonables y casi nunca se pueden cumplir todas a la vez.

## Intuición

Un supervisor evalúa a sus operarios por las fallas registradas. En el turno de noche se registra todo; en el de día, casi nada. El reporte dirá que los de noche fallan más. No fallan más: los miran más.

Si entrenas un modelo con ese reporte, preferirá a los de día. Y si le quitas la columna «turno», seguirá haciéndolo: le basta la hora de ingreso, el bus que toman o el casillero que usan. La información del turno está repartida en otras variables. Eso es un proxy.

En créditos, el registro es la historia de mora, el turno es el grupo de personas y el casillero puede ser el distrito, el tipo de celular o el centro de estudios.

## Definición formal

Sea G el grupo, Y = 1 si el cliente es malo y D = 1 si se aprueba.

- **Paridad demográfica:** P(D = 1 | G = a) = P(D = 1 | G = b). Se aprueba en la misma proporción.
- **Razón de aprobación:** cociente entre la tasa del grupo menos favorecido y la del más favorecido. En Estados Unidos se usa 0,80 como señal de alerta en empleo; no es una ley universal.
- **Igualdad de oportunidades:** P(D = 1 | Y = 0, G = a) = P(D = 1 | Y = 0, G = b). Entre los que pagarían, ambos grupos tienen la misma probabilidad de ser aprobados.
- **Calibración por grupo:** a igual PD predicha, igual tasa real de mora en cada grupo.
- **Variable proxy:** una variable permitida que predice el grupo.

## Desarrollo paso a paso

**Paso 1. Por qué chocan.** Mira a los aprobados de un grupo. Sea m la tasa de malos del grupo, fa la fracción de malos que se aprueba, fb la fracción de buenos que se aprueba y q la mora entre aprobados. Contando:

q = m·fa / (m·fa + (1 − m)·fb)

Despeja fa:

fa = fb · (1 − m)/m · q/(1 − q)

Si dos grupos tienen distinta m y quieres igual q (que «aprobado» signifique lo mismo) e igual fb (que los buenos tengan la misma oportunidad), entonces fa tiene que ser distinta. No hay modelo que lo evite, salvo que las tasas de base sean iguales o que el modelo sea perfecto. Chouldechova (2017) y Kleinberg, Mullainathan y Raghavan (2016) lo demostraron en versiones cercanas.

**Paso 2. Encontrar la fuente del problema.**

1. **La etiqueta:** a un grupo se le marcó mora que a otro se le reprogramó.
2. **La muestra:** pocos casos de un grupo, o solo los que pasaron un filtro.
3. **Las variables:** proxies, o variables que miden peor a un grupo.
4. **El uso:** el modelo es correcto y la regla que lo rodea no lo es.

**Paso 3. Medir.** Por grupo: aprobación, buenos aprobados, malos aprobados, mora entre aprobados, PD media contra observada y tamaño de muestra con intervalos.

**Paso 4. Buscar proxies.** Entrena un modelo que prediga el grupo con las variables del modelo de crédito. Un AUC cercano a 0,5 indica poca información del grupo; uno de 0,9, que el grupo está escrito en tus datos aunque no uses la columna.

**Paso 5. Actuar, de lo más limpio a lo más delicado.**

1. Corregir la etiqueta o la muestra.
2. Quitar o reemplazar el proxy, si su aporte real al riesgo es pequeño.
3. Agregar información que mida mejor al grupo perjudicado.
4. Entrenar con una restricción de equidad.
5. Usar cortes distintos por grupo. Puede estar prohibido o ser discutible: requiere revisión legal [verificar].

**Paso 6. Documentar la elección.** Qué definición se eligió, por qué, cuánto costó en discriminación y en soles, quién lo aprobó y cada cuánto se revisa.

## Ejemplo resuelto con números

**Dos grupos, las mismas reglas:**

| | Grupo A | Grupo B |
|---|---|---|
| Solicitudes | 600 | 400 |
| Buenos / malos | 480 / 120 | 280 / 120 |
| Aprobados buenos / malos | 408 / 48 | 196 / 36 |
| Aprobación | 456/600 = 76 % | 232/400 = 58 % |
| Buenos aprobados | 408/480 = 85 % | 196/280 = 70 % |
| Mora entre aprobados | 48/456 = 10,5 % | 36/232 = 15,5 % |

- Razón de aprobación: 58/76 = **0,76**. Debajo de 0,80.
- Oportunidad: de cada 100 buenos pagadores del grupo B se rechaza a 30; del A, a 15. Este es el hallazgo más serio, porque no depende de que B tenga más malos.
- La mora entre aprobados de B es mayor. Si alguien propone igualarla, tendrá que ser más estricto con B y empeorará la oportunidad. Es el choque del paso 1 en números.

**Quitar la columna no basta.** 60 000 casos simulados. Los dos grupos tienen el mismo riesgo real, pero la etiqueta histórica castigó de más a B:

| Modelo | Aprobación A | Aprobación B | Buenos aprobados A | Buenos aprobados B | AUC contra la mora real |
|---|---|---|---|---|---|
| Usa el grupo | 76,1 % | 58,7 % | 81,0 % | 63,6 % | 0,771 |
| Sin grupo, con distrito | 72,7 % | 65,1 % | 77,8 % | 69,9 % | 0,775 |
| Sin grupo ni distrito | 69,8 % | 70,3 % | 75,1 % | 75,1 % | 0,779 |

1. Al quitar el grupo, la brecha baja a menos de la mitad, pero no desaparece: el distrito lo delata (AUC de 0,89 para adivinar el grupo).
2. Al quitar también el distrito, la brecha se cierra y el modelo **mejora** contra la mora real. El distrito solo aportaba el sesgo de la etiqueta.
3. Contra la etiqueta histórica habría parecido peor. Por eso medir solo con la etiqueta esconde el problema.

No siempre sale gratis. Si el distrito midiera algo real, quitarlo costaría discriminación, y habría que decidir cuánto se acepta.

## En Python

```python
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

def medir(nombre, buenos, malos, ap_buenos, ap_malos):
    n = buenos + malos
    ap = ap_buenos + ap_malos
    print(f"{nombre}: aprobación {ap/n:.3f} | buenos aprobados {ap_buenos/buenos:.3f} | "
          f"malos aprobados {ap_malos/malos:.3f} | mora de aprobados {ap_malos/ap:.3f}")
    return ap / n
a = medir("grupo A", 480, 120, 408, 48)
b = medir("grupo B", 280, 120, 196, 36)
print(f"razón de aprobación B/A: {b/a:.3f}")

# Datos simulados: la etiqueta histórica castigó de más al grupo B
rng = np.random.default_rng(6)
n = 60_000
g = rng.random(n) < 0.35                                # grupo B
ingreso = rng.normal(0, 1, n); atraso = rng.normal(0, 1, n)
distrito = rng.normal(np.where(g, 1.0, -0.4), 0.8)      # variable proxy: delata al grupo
real = rng.random(n) < 1 / (1 + np.exp(2.4 + 0.7 * ingreso - 0.9 * atraso))
hist = real | (g & (rng.random(n) < 0.07))              # a B se le marcó mora que a otros se les reprogramó

def evaluar(cols, etiqueta):
    X = np.column_stack(cols)
    p = LogisticRegression(C=1e6).fit(X, hist).predict_proba(X)[:, 1]
    ap = p <= np.quantile(p, 0.70)
    tpr = [ap[(g == k) & ~real].mean() for k in (False, True)]
    print(f"{etiqueta:24s} aprobación A {ap[~g].mean():.3f}, B {ap[g].mean():.3f} | buenos aprobados "
          f"A {tpr[0]:.3f}, B {tpr[1]:.3f} | AUC contra la mora real {roc_auc_score(real, p):.3f}")
evaluar([ingreso, atraso, g], "con el grupo")
evaluar([ingreso, atraso, distrito], "sin grupo, con distrito")
evaluar([ingreso, atraso], "sin grupo ni distrito")
Xg = np.column_stack([ingreso, atraso, distrito])
adivina = LogisticRegression().fit(Xg, g).predict_proba(Xg)[:, 1]
print(f"AUC para adivinar el grupo con esas variables: {roc_auc_score(g, adivina):.3f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Tienes el dato del grupo.** Muchas veces no, o no se puede usar para decidir. Consulta si puedes usarlo solo para auditar, con acceso separado [verificar la base legal según la Ley 29733 y su reglamento].
- **Los grupos tienen tamaño suficiente.** Con 40 casos, cualquier brecha puede ser ruido. Reporta intervalos.
- **Los cruces importan.** Puede no haber brecha por sexo ni por edad, y sí en mujeres jóvenes.
- **La etiqueta es confiable.** Compara con otra medida: mora en buró, casos revisados a mano.
- **El efecto se mide después de la política.** El modelo puede ser parejo y las excepciones del analista no.

## Comparación con alternativas

| Definición | Protege | Costo |
|---|---|---|
| Paridad demográfica | el acceso | ignora diferencias reales de riesgo |
| Igualdad de oportunidades | a quien pagaría | necesita saber quién pagaría |
| Calibración por grupo | que la PD signifique lo mismo | permite brechas de aprobación |
| Contrafactual | a la persona («¿y si fuera del otro grupo?») | exige un modelo causal |
| No usar el atributo | la forma | no evita proxies |

En crédito suele empezarse por calibración por grupo (para que el precio y la provisión sean correctos) y vigilar igualdad de oportunidades. La elección es del negocio y de su marco legal, no del algoritmo.

## En minería y cemento

Un modelo que prioriza a qué contratista inspeccionar aprende de inspecciones pasadas. Si siempre se inspeccionó a los mismos, los mismos tendrán más hallazgos. Aparta un porcentaje de inspecciones al azar para romper el círculo.

## En banca

- **Admisión.** Mide aprobación y buenos aprobados por sexo, edad y zona. Revisa también monto y tasa: el trato desigual puede estar en el precio.
- **Cobranza.** Revisa si la intensidad cambia por grupo con el mismo riesgo.
- **Variables sensibles.** Centro de estudios, tipo de teléfono, distrito y horario de uso merecen un sustento escrito: qué miden del riesgo y qué delatan.
- **Explicación al cliente.** El reglamento de la Ley 29733 (D.S. 016-2024-JUS) reconoce el derecho a no ser objeto de decisiones basadas solo en tratamiento automatizado cuando afectan de forma significativa [verificar alcance y excepciones]. Prevé una revisión humana real.
- **Validación.** La prueba de equidad es un apartado del informe, con hallazgos y severidad, igual que la calibración.

## Errores comunes

1. **Quitar el atributo protegido y dar el problema por resuelto.** Los proxies siguen ahí.
2. **Reportar una sola métrica** y elegir la que salió bien.
3. **Decir «el modelo es objetivo, solo usa datos».** Los datos son decisiones pasadas.
4. **Igualar tasas moviendo cortes en silencio.** Es una decisión con efectos legales; debe ser explícita.
5. **Medir solo al construir.** La población cambia y las brechas también.
6. **Confundir sesgo estadístico con injusticia.** Un estimador insesgado puede producir decisiones injustas.

## Práctica guiada

Audita un modelo de crédito por sexo y edad y redacta un hallazgo con recomendación.

1. Simula 30 000 solicitudes con sexo, tres grupos de edad, ingreso, atraso previo y una variable proxy.
2. Introduce un sesgo a propósito: menos ingreso reportado en un grupo por trabajo informal.
3. Entrena sin los atributos y calcula las métricas del paso 3 por grupo y por cruce, con intervalos.
4. Mide cuánto delatan al grupo las variables del modelo.
5. Prueba dos mitigaciones y arma una tabla con equidad, Gini y resultado en soles.
6. Escribe el hallazgo: qué pasa, a quién afecta, cuánto, causa probable, recomendación y responsable.

Quedó bien si alguien de legal entiende el hallazgo sin preguntarte qué es el AUC.

## Preguntas de entrevista técnica

**1. ¿Se pueden cumplir paridad, igualdad de oportunidades y calibración a la vez?** En general no, si las tasas de base difieren y el modelo no es perfecto. Se elige según el daño que se quiere evitar.

**2. Quitaste el sexo y la brecha sigue. ¿Por qué?** Por variables correlacionadas, por la etiqueta o porque hay diferencias reales en las variables de riesgo. Se separan con el modelo que predice el grupo y con otra medida del resultado.

**3. ¿Qué harías si corregir la brecha cuesta 2 puntos de Gini?** Traduzco los 2 puntos a soles y el beneficio a personas bien tratadas y riesgo legal, y lo llevo a quien debe decidir. No lo decido solo ni lo escondo.

**4. ¿Cómo auditas si no puedes guardar el atributo?** Con una muestra voluntaria y separada, con datos agregados por zona o con un tercero que calcule las métricas.

## Dónde profundizar en tu cuaderno

- *Building Machine Learning Powered Applications* y *Practical MLOps*: por sus títulos, para llevar las métricas a producción.
- En tu cuaderno 13 tienes *217 - Weapons of Math Destruction (2016) - Cathy O'Neil*, que por su título es la lectura directa del tema.
- Conviene agregar a Barocas, Hardt y Narayanan, *Fairness and Machine Learning*, disponible en línea de forma gratuita.

## Comprueba que lo entendiste

1. Con el ejemplo de los dos grupos, ¿cuántos buenos del grupo B habría que aprobar para igualar la oportunidad? ¿Qué pasaría con la razón de aprobación?
2. Usa la ecuación del paso 1 con m de 20 % y 30 %, fb de 85 % y q de 10 % en ambos. ¿Qué fracción de malos se aprueba en cada grupo?
3. El área comercial propone usar el modelo de celular porque sube el Gini 1 punto. ¿Qué dos análisis pides antes de opinar?
