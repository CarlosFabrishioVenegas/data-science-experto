# Monitoreo, drift y reentrenamiento

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Un modelo no se gasta: cambia el mundo que lo rodea. Monitorear es detectar qué cambió (la gente, su comportamiento o los datos) para responder con lo que corresponde, que muchas veces no es reentrenar.

## Intuición

Una balanza calibrada en la costa se lleva a 4 500 metros. La balanza es la misma. Lo que cambió es dónde se usa.

Con un modelo hay tres cosas que pueden cambiar. Llega otra gente: antes venían asalariados, ahora vienen independientes. La misma gente se comporta distinto: con la misma ficha, ahora paga peor. O se rompe el instrumento: una variable empezó a llegar en otra unidad.

Las tres se ven como «el modelo anda mal» y piden respuestas opuestas. En la primera, quizá el modelo sigue bien. En la segunda, hay que recalibrar. En la tercera, hay que arreglar una tubería, y reentrenar sería aprender el error.

## Definición formal

Con variables X y resultado Y:

- **Cambio de covariables:** cambia P(X), no P(Y | X).
- **Cambio de concepto:** cambia P(Y | X).
- **Cambio de prevalencia:** cambia P(Y); P(X | Y) se mantiene.
- **Falla de datos:** X ya no mide lo mismo.

**Medidas:**

- **PSI** = Σ (aᵢ − eᵢ)·ln(aᵢ/eᵢ) del puntaje o de una variable.
- **KS** entre la distribución de referencia y la actual.
- **Desempeño:** Gini, calibración (predicho contra observado), costo.
- **CUSUM:** Sₜ = máx(0, Sₜ₋₁ + zₜ − k). Avisa cuando S pasa un umbral h.

**Retraso de la etiqueta:** tiempo entre la decisión y conocer Y. En crédito, 12 meses.

## Desarrollo paso a paso

**Paso 1. Vigilar en capas, de lo rápido a lo lento.**

| Capa | Qué se mira | Cuándo avisa |
|---|---|---|
| Servicio | latencia, errores, volumen | minutos |
| Datos | faltantes, rangos, categorías nuevas | el mismo día |
| Población | PSI del puntaje y de variables | semanas |
| Señales tempranas | mora de 30 días a 3 meses | 3 meses |
| Resultado | Gini, calibración | 12 meses |
| Decisión | aprobación, excepciones, resultado en soles | mensual |

**Paso 2. Fijar la referencia.** Compara contra desarrollo (¿sigue siendo el mundo del modelo?) y contra el mes anterior (¿qué cambió ahora?).

**Paso 3. Umbrales con sentido.** Con 200 casos al mes y 10 tramos, el azar solo ya produce un PSI medio de 0,046. Si vigilas 20 variables durante un año, unas 6 lecturas pasarán de 0,10 sin que nada haya cambiado. Con 1 000 casos, ninguna. Calcula con remuestreo qué valores salen cuando no cambia nada y fija el umbral por encima.

**Paso 4. Acumular evidencia.** Un mes malo puede ser azar. CUSUM suma los excesos pequeños que se repiten. k define qué desvío se tolera; h, cuánta evidencia se pide.

**Paso 5. Diagnosticar.** Árbol simple:

1. ¿Los datos llegan bien? Si no, corrige la fuente.
2. ¿Cambió la población? Mira qué variable y qué canal.
3. ¿Cambió la relación? Compara calibración y Gini por segmento.
4. ¿Cambió la política? Un nuevo corte altera todo lo anterior.

**Paso 6. Responder.**

| Hallazgo | Respuesta |
|---|---|
| falla de datos | corregir, reprocesar, evaluar decisiones afectadas |
| otra población, buen desempeño | vigilar, documentar |
| nivel corrido, buen orden | recalibrar el intercepto |
| orden peor en general | reentrenar |
| cambió el problema | rediseñar |

**Paso 7. Reentrenar bien.** El nuevo modelo compite contra el vigente en la misma muestra reciente. Si no gana con claridad, no entra.

## Ejemplo resuelto con números

Un modelo de PD y cuatro situaciones simuladas:

| Situación | PSI | AUC | PD predicha | Observada |
|---|---|---|---|---|
| Igual que antes | 0,001 | 0,768 | 8,8 % | 8,7 % |
| Llegan clientes más riesgosos | **0,323** | 0,763 | 14,4 % | 14,4 % |
| La misma gente se comporta peor | 0,000 | 0,766 | 8,8 % | **13,9 %** |
| Una variable deja de servir | 0,001 | **0,613** | 8,8 % | 8,3 % |

Lee la tabla por columnas:

1. **El PSI solo ve la segunda fila.** Y ahí el modelo está perfecto: predice 14,4 % y ocurre 14,4 %. Un PSI alto no es un modelo malo.
2. **La tercera fila es la más peligrosa.** PSI cero, AUC igual, y la mora real es 58 % mayor que la predicha. Solo la calibración lo muestra, y tarda meses.
3. **La cuarta fila** engaña a la calibración: el total cuadra. Solo se ve en el orden.

Ningún indicador detecta los cuatro casos. Por eso se miran juntos.

**Cuánto se tarda.** La mora pasa de 5 % a 6,5 %. Con CUSUM:

| Créditos maduros por mes | Meses hasta la alarma |
|---|---|
| 200 | 6,4 |
| 1 000 | 2,5 |
| 5 000 | 1,1 |

A eso súmale la maduración. Con 200 al mes y 12 meses de ventana, te enteras año y medio después. De ahí la importancia de las señales tempranas.

## En Python

```python
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

rng = np.random.default_rng(17)
sig = lambda z: 1 / (1 + np.exp(-z))
def mundo(n, corr=0.0, b=(-2.8, 0.9, 0.6)):
    x = rng.normal(size=(n, 2)); x[:, 0] += corr
    return x, rng.random(n) < sig(b[0] + b[1] * x[:, 0] + b[2] * x[:, 1])

X0, y0 = mundo(60_000)
m = LogisticRegression(C=1e6).fit(X0, y0)
cortes = np.quantile(m.predict_proba(X0)[:, 1], np.linspace(.1, .9, 9))
def psi(p):
    f = np.bincount(np.searchsorted(cortes, p), minlength=10) / len(p)
    return np.sum((f - .1) * np.log(f.clip(1e-4) / .1))
casos = {"igual que antes": {},
         "llegan clientes más riesgosos": {"corr": 0.7},
         "la misma gente se comporta peor": {"b": (-2.2, 0.9, 0.6)},
         "una variable deja de servir": {"b": (-2.55, 0.1, 0.6)}}
for nombre, k in casos.items():
    X, y = mundo(30_000, **k); p = m.predict_proba(X)[:, 1]
    print(f"{nombre:32s} PSI {psi(p):.3f} | AUC {roc_auc_score(y, p):.3f} | "
          f"PD predicha {p.mean():.3f}, observada {y.mean():.3f}")

# Cuántos meses pasan hasta detectar un aumento de la mora de 5 % a 6,5 %
def meses(n, umbral=3.0, sims=2000):
    out = []
    for _ in range(sims):
        s = 0.0
        for mes in range(1, 61):
            s = max(0, s + (rng.binomial(n, .065) / n - .05) / np.sqrt(.05 * .95 / n) - 0.5)   # CUSUM
            if s > umbral: break
        out.append(mes)
    return np.mean(out)
for n in (200, 1000, 5000):
    print(f"con {n} créditos maduros por mes: {meses(n):.1f} meses hasta la alarma")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La referencia era estable.** Si el desarrollo mezcló dos épocas, todo parecerá drift.
- **El modelo influye en lo que ves.** Si rechaza a los riesgosos, el Gini entre aprobados baja. Guarda un grupo pequeño aprobado al azar si el negocio lo permite.
- **Estacionalidad.** Diciembre no es drift. Compara con el mismo mes del año anterior.
- **Muchas pruebas.** Con 50 variables y 12 meses hay 600 comparaciones. Prioriza por importancia y pide persistencia.
- **Señales tempranas válidas.** Comprueba que la mora de 30 días a 3 meses anticipa la de 90 a 12.

## Comparación con alternativas

| Estrategia | A favor | En contra |
|---|---|---|
| Reentrenar por calendario | simple, predecible | gasta de más o llega tarde |
| Reentrenar por alarma | actúa cuando hace falta | depende de buenas alarmas |
| Aprendizaje continuo | se adapta rápido | puede aprender errores, difícil de validar |
| Recalibrar periódicamente | barato, corrige el nivel | no arregla el orden |
| Campeón y retador permanente | siempre hay comparación | cuesta mantener dos |

## En minería y cemento

- **Cambio de mineral o de cantera.** Es cambio de covariables previsible: está en el plan de minado. Prepara el modelo antes.
- **Cambio de instrumento.** Un sensor recalibrado desplaza la lectura. Registra cada calibración como evento.
- **Etiqueta lenta.** La resistencia a 28 días llega tarde. La de 1 y 3 días es la señal temprana.

## En banca

- **Informe mensual de una página:** estado (verde, ámbar, rojo) por capa, qué cambió, causa probable, acción, responsable y fecha.
- **Segmentos.** El total puede estar bien y un canal nuevo muy mal.
- **Eventos externos.** Reprogramaciones masivas o retiros de fondos alteran la mora observada sin cambiar el riesgo. Márcalos.
- **Norma.** El [reglamento de la SBS](https://busquedas.elperuano.pe/dispositivo/NL/2141173-1) (Resolución N.° 00053-2023) pide seguimiento con umbrales y alertas, y un informe al menos anual (art. 21 y 22) [verificar el texto vigente].
- **Trazabilidad.** Cada recalibración es una versión nueva, con aprobación y fecha.

## Errores comunes

1. **Reentrenar en cada alerta sin buscar la causa.**
2. **Usar solo el PSI.** No ve los casos más caros.
3. **Umbrales copiados** (0,10 y 0,25) sin mirar el tamaño de muestra.
4. **Medir el Gini sobre casos sin madurar.**
5. **Un tablero que nadie mira.** Cada alarma necesita un dueño y un plazo.
6. **Olvidar las decisiones.** El modelo puede estar bien y las excepciones ser el 30 % de las aprobaciones.

## Práctica guiada

Simula un cambio de mezcla y uno de comportamiento y muestra qué indicador los detecta.

1. Parte del código y agrega una quinta situación: una variable llega multiplicada por 100.
2. Genera 24 meses, con el cambio en el mes 13.
3. Calcula cada mes PSI, PD media contra observada (con su retraso real) y Gini.
4. Con remuestreo del periodo estable, fija umbrales que den una falsa alarma al año.
5. Escribe el plan de respuesta: quién hace qué ante cada combinación de señales.

Quedó bien si puedes señalar en qué mes te habrías enterado de cada cambio con los datos disponibles en ese momento.

## Preguntas de entrevista técnica

**1. El PSI es 0,35. ¿Qué haces?** Busco qué variables y canales lo explican, confirmo que no sea falla de datos, reviso desempeño y calibración en el segmento nuevo, y decido. No reentreno por el PSI.

**2. ¿Cómo monitoreas si la etiqueta tarda un año?** Con capas: datos, población y señales tempranas validadas. Y con cosechas parciales contra la curva esperada.

**3. ¿Diferencia entre drift de datos y de concepto?** En el primero cambia quién llega. En el segundo cambia qué significa cada perfil. El segundo rompe la calibración sin mover el PSI.

**4. ¿Cada cuánto reentrenas?** Cuando la evidencia lo pide, con una revisión fija al año. Reentrenar tiene costo de validación y riesgo de introducir errores.

## Dónde profundizar en tu cuaderno

- *159 - Designing Machine Learning Systems (2022) - Chip Huyen*: por su título, para cambios de distribución y monitoreo.
- *Practical MLOps* y *282 - Introducing MLOps (2020) - Mark Treveil et al.*: por sus títulos, para la operación.

## Comprueba que lo entendiste

1. Tu tablero muestra PSI de 0,02, Gini estable y mora de 30 días 40 % sobre lo esperado. ¿Qué caso es y qué harías esta semana?
2. ¿Por qué con 200 casos al mes el PSI da más falsas alarmas? ¿Cómo elegirías el umbral?
3. Diseña las seis capas de monitoreo para un modelo de falla de molinos.
