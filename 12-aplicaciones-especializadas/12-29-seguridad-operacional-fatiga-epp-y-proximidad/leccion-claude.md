# Seguridad operacional: fatiga, EPP y proximidad

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

Un sistema de alertas de seguridad se juzga por cuántas alarmas puede atender una persona y por si bajaron los accidentes frente a un grupo comparable. La exactitud del modelo es la parte fácil.

## Intuición

La alarma de un auto suena en la calle. Nadie mira. Ya sonó cien veces por un gato. El sistema detecta muy bien, y por eso mismo dejó de servir.

En una mina con sesenta camiones, una cámara que evalúa cada minuto hace 43 200 preguntas por turno. Si se equivoca una vez de cada cien, son 432 falsas alarmas para una sala con dos personas. El conductor que de verdad se durmió está perdido entre ellas.

Lo segundo es saber si sirvió. Los accidentes son pocos y suben y bajan solos. Si actúas en las áreas que tuvieron un mal año, el siguiente será mejor aunque no hayas hecho nada.

## Definición formal

**Jerarquía de controles.** De más a menos eficaz: eliminar el peligro, sustituir, ingeniería (barreras, segregar peatones), administrativos (descansos, permisos) y EPP. La analítica ayuda a ver; no sube de nivel por sí sola.

**Detección.** Modelo que ubica personas, cascos o vehículos en una imagen. En fatiga: apertura de ojos (PERCLOS, porcentaje del tiempo con ojos cerrados), bostezos, cabeceo.

**Valor predictivo:** de cada 100 alertas, cuántas son reales. Depende de lo raro que sea el evento (tema 2.4).

**Tasa de incidentes** = eventos / horas trabajadas × 200 000 (o un millón). Con pocos eventos se usa Poisson.

**Regreso a la media.** Si eliges casos por ser extremos, el siguiente valor será menos extremo aunque nada cambie.

## Desarrollo paso a paso

**Paso 1. Empezar por el control de ingeniería.** Si peatones y equipos comparten vía, separa vías antes de comprar cámaras.

**Paso 2. Contar oportunidades.** Cámaras × frecuencia × horas. De ahí sale cuántas falsas alarmas da cualquier tasa de error.

**Paso 3. Fijar el presupuesto de alertas.** ¿Cuántas por turno puede revisar y responder la sala? El umbral se elige para caber ahí.

**Paso 4. Usar la persistencia.** Un parpadeo no es fatiga. Pedir varios minutos positivos elimina casi todo el ruido que no se repite.

**Paso 5. Revisar por grupo.** Lentes oscuros, tono de piel, barba, turno de noche. Si el sistema falla más con unos, hay que corregirlo antes de usarlo.

**Paso 6. Definir la respuesta.** Una alerta sin acción no protege. Llamada, pausa, relevo. Y nunca usarla para sancionar: el primer día que se use así, taparán la cámara.

**Paso 7. Medir el efecto** con un grupo de control o con una serie larga, y con horas de exposición.

## Ejemplo resuelto con números

**60 camiones, 12 horas, una evaluación por minuto, 9 episodios reales por turno:**

| Umbral | Detecta | Falsas por turno | De cada 100 alertas, reales |
|---|---|---|---|
| 2,5 | 76 % | 268 | 2 |
| 3,0 | 58 % | 58 | 8 |
| 3,5 | 38 % | 10 | 25 |
| 4,0 | 21 % | 1 | 57 |
| **2,5 en 3 de 5 minutos** | **91 %** | **0,02** | casi todas |

La persistencia gana por mucho: detecta más y casi no molesta. Ojo con el supuesto: aquí cada minuto se equivoca por separado. Unos lentes oscuros o el sol de frente equivocan veinte minutos seguidos, y ahí la regla no ayuda. Mide las falsas alarmas reales antes de prometer nada.

**Comparar dos minas.** A: 7 incidentes en 410 000 horas, tasa 3,4 (intervalo 1,4 a 7,0). B: 4 en 150 000, tasa 5,3 (1,5 a 13,7). La B «está 56 % peor», con p = 0,50. No hay evidencia de diferencia.

**Regreso a la media.** De 100 áreas se interviene en 10 de las 20 peores, y la intervención **no hace nada**. Los incidentes bajan **27 %** solos. Con las otras 10 como control, el efecto medido es −1 %, es decir, nada.

**¿Cuánto hay que esperar?** Con 5 incidentes al mes y una reducción real de 30 %:

| Meses antes y después | Probabilidad de notarlo |
|---|---|
| 6 y 6 | 21 % |
| 12 y 12 | 39 % |
| 24 y 24 | 69 % |

## En Python

```python
import numpy as np
from scipy import stats
rng = np.random.default_rng(4)

# 1. Un sistema de fatiga: 60 camiones, 12 h, una evaluación por minuto
P = 60 * 12 * 60; reales = 9                                        # ventanas por turno y episodios reales
sano, fat = rng.normal(0, 1, 2_000_000), rng.normal(3.2, 1, 200_000)
print("umbral  detecta  falsas por turno  de cada 100 alertas son reales")
for u in (2.5, 3.0, 3.5, 4.0):
    s, f = np.mean(fat > u), np.mean(sano > u) * P
    print(f"{u:5.1f} {s:8.0%} {f:12.0f} {100 * s * reales / (s * reales + f):18.0f}")
# exigir 3 de 5 minutos seguidos; un episodio dura al menos 5 minutos
q0, q1 = np.mean(sano > 2.5), np.mean(fat > 2.5)
tres = lambda q: stats.binom.sf(2, 5, q)
f = tres(q0) * P / 5
print(f"umbral 2,5 en 3 de 5 minutos: detecta {tres(q1):.0%}, falsas por turno {f:.2f}, "
      f"reales {100 * tres(q1) * reales / (tres(q1) * reales + f):.0f} de cada 100")

# 2. Comparar tasas con exposición distinta: incidentes por 200 000 horas
A, hA, Bn, hB = 7, 410_000, 4, 150_000
tA, tB = A / hA * 2e5, Bn / hB * 2e5
ic = lambda k, h: [stats.chi2.ppf(q, 2 * k + e) / 2 / h * 2e5 for q, e in ((.025, 0), (.975, 2))]
p = stats.binomtest(A, A + Bn, hA / (hA + hB)).pvalue
print(f"mina A {tA:.1f} (IC {ic(A, hA)[0]:.1f} a {ic(A, hA)[1]:.1f}) | mina B {tB:.1f} "
      f"(IC {ic(Bn, hB)[0]:.1f} a {ic(Bn, hB)[1]:.1f}) | p = {p:.2f}")

# 3. Regreso a la media: se interviene en las 10 peores áreas de 100 y no se hace nada útil
R, D, DD = [], [], []
for _ in range(4000):
    lam = rng.gamma(4, 1.0, 100)                                    # riesgo real de cada área: media 4 al año
    antes, desp = rng.poisson(lam), rng.poisson(lam)
    o = np.argsort(-antes, kind="stable"); trat, ctrl = o[:20:2], o[1:20:2]      # las 20 peores, alternadas
    R.append(1 - desp[trat].sum() / antes[trat].sum())
    DD.append(1 - (desp[trat].sum() / antes[trat].sum()) / (desp[ctrl].sum() / antes[ctrl].sum()))
print(f"«reducción» en las tratadas sin ningún efecto real: {np.mean(R):.0%} | "
      f"con grupo de control: {np.mean(DD):+.0%}")

# 4. ¿Cuántos meses para notar una reducción real de 30 %? 5 incidentes al mes antes
for m in (6, 12, 24):
    x, y = rng.poisson(5 * m, 20000), rng.poisson(3.5 * m, 20000)
    pv = 2 * np.minimum(stats.binom.cdf(y, x + y, .5), stats.binom.sf(y - 1, x + y, .5))
    print(f"{m} meses antes y {m} después: potencia {np.mean((pv < .05) & (y < x)):.0%}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Los errores son independientes.** No lo son. Agrupa falsas alarmas por conductor y por cámara para ver las persistentes.
- **Se conoce la verdad.** ¿Quién dijo que ese minuto era fatiga? Dos revisores independientes y su acuerdo.
- **Se reportan todos los incidentes.** Un programa nuevo suele aumentar el reporte. Una subida puede ser buena señal.
- **La exposición es la misma.** Más horas, más noche o más lluvia cambian la tasa.
- **Eventos independientes.** Un choque múltiple cuenta como uno.

## Comparación con alternativas

| Medida | A favor | En contra |
|---|---|---|
| Separar peatones y equipos | elimina la exposición | obra, tiempo |
| Gestión de turnos y descanso | ataca la causa | cambia la operación |
| Cámara con fatiga | actúa en el momento | alertas falsas, privacidad |
| Reloj o banda | mide sueño antes del turno | se usa si hay confianza |
| Proximidad por radio o radar | funciona con polvo y noche | alarmas en zonas de carguío |

## En minería y cemento

- **Perú.** Un estudio con puntos faciales y redes ligeras detectó más de 72 % de los síntomas de fatiga en conductores de camiones de minas peruanas ([IEEE, 2022](https://ieeexplore.ieee.org/document/9870046/)). Un buen comienzo que obliga a preguntar por el otro número: cuántas falsas por turno.
- **¿Bajan los incidentes?** Una mina comparó 9 meses antes y 9 después de instalar cámaras con IA, revisión humana y descansos ([Zenodo, 2026](https://zenodo.org/records/23061917)). No tuvo grupo de control: no separa la cámara de los descansos ni del regreso a la media.
- **Proveedores.** Es común ver «40 % a 70 % menos eventos». Pide la definición de evento, el grupo de control y las horas.
- **Planta de cemento.** Ingreso a espacios confinados, izajes y trabajo en caliente son los usos de cámara con mejor relación entre riesgo y dificultad.

## En banca

Es el mismo problema que el fraude: eventos raros, millones de oportunidades y un equipo que revisa pocas alertas. También vale lo de elegir las peores agencias: el trimestre siguiente mejoran solas y alguien se lleva el mérito.

## Errores comunes

1. **Celebrar una baja que solo es regreso a la media.**
2. **Reportar la precisión del modelo y callar las falsas por turno.**
3. **Usar las alertas para sancionar.**
4. **Comparar conteos sin horas de exposición.**
5. **Poner cámaras donde hacía falta una barrera.**
6. **Ranking de áreas con 0, 1 y 2 incidentes.** Es ruido.

## Práctica guiada

Evalúa con datos simulados un sistema de fatiga: alertas por turno, eventos perdidos y efecto en incidentes con y sin grupo de control.

1. Corre el código. Agrega 5 % de conductores con lentes, a los que el sistema marca durante 20 minutos seguidos.
2. Busca el umbral y la persistencia que dan como máximo 10 alertas por turno.
3. Simula una reducción real de 25 % en las áreas tratadas y estima el efecto con y sin control.
4. Calcula cuántos meses necesitas con los incidentes de tu operación.
5. Escribe la política de uso en media página: quién ve las imágenes, por cuánto tiempo y para qué no se usarán.

Quedó bien si un representante de los trabajadores podría firmarla.

## Preguntas de entrevista técnica

**1. El modelo tiene 99 % de exactitud. ¿Está listo?** Pregunto cuántas evaluaciones hace por turno. Con 43 200, un 1 % de error son 432 alertas.

**2. ¿Cómo demostrarías que redujo accidentes?** Con entrada por etapas o áreas de control, tasas por horas y un plazo calculado antes de empezar.

**3. ¿Por qué intervenir en las peores áreas engaña al medir?** Porque parte de su mal resultado fue mala suerte, y la suerte no se repite.

**4. ¿Qué harías con las falsas alarmas por lentes oscuros?** Medirlas por separado, entrenar con esos casos y, mientras tanto, usar otra señal para esas personas.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Reason, *Managing the Risks of Organizational Accidents*, y Szeliski, *Computer Vision: Algorithms and Applications*.
- La visión está en los temas 8.5 y 8.11, y las diferencias en diferencias en el 4.5.

## Comprueba que lo entendiste

1. Con 20 cámaras que evalúan cada 10 segundos y 0,1 % de falsos positivos, ¿cuántas falsas alarmas hay en 8 horas?
2. ¿Por qué la mina B no es claramente peor si su tasa es 56 % mayor?
3. Diseña la comparación para un sistema de proximidad que se instalará en 30 cargadores durante 6 meses.
