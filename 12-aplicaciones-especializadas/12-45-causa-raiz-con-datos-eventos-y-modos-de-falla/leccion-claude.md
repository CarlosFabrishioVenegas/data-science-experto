# Causa raíz con datos: eventos y modos de falla

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Encontrar la causa es comparar los turnos en que falló con los turnos en que **no** falló. Lo que estaba en los dos no la explica, por más que coincida en el tiempo.

## Intuición

Cada vez que te enfermas del estómago habías tomado agua. También la tomaste los días que estuviste bien. El agua no explica nada.

En una reunión de fallas pasa lo mismo: «siempre se atora con la guardia C». Nadie pregunta cuántas veces trabajó la guardia C sin que se atorara nada.

## Definición formal

- **Modo de falla:** la forma en que algo deja de cumplir su función (el chute se atora).
- **Causa:** lo que, si se quita, baja la frecuencia de ese modo.
- **Falla crónica:** muchas veces, cortas. **Falla aguda:** pocas veces, largas.
- **Casos y controles:** turnos con falla frente a turnos sin falla.
- **Razón de posibilidades:** (casos expuestos · controles no expuestos) / (casos no expuestos · controles expuestos). Vale 1 si la exposición no cambia nada.
- **Confusión:** una tercera variable que va con la candidata y con la falla.

**Límites del gráfico de frecuencia contra duración** (Knights, 2001):

- veces = paradas totales / número de modos;
- horas por parada = horas totales / paradas totales.

Lo que pasa los dos límites es crónico y agudo a la vez.

## Desarrollo paso a paso

**Paso 1. Escribir el problema con su pérdida.** «92 horas al año por atoros del chute 3», no «problemas en la faja».

**Paso 2. Elegir por dónde empezar.** Frecuencia contra duración. Lo agudo pide repuesto y respuesta rápida; lo crónico, quitar la causa.

**Paso 3. Armar la línea de tiempo.** Historiador, alarmas, órdenes de trabajo y cambios de turno en un solo reloj. Qué pasó primero.

**Paso 4. Listar candidatas** con quienes operan: espina de pescado y cinco porqués. Sirven para proponer, no para probar.

**Paso 5. Contrastar.** Para cada candidata: ¿qué parte de los turnos con falla la tenía?, ¿y de los turnos sin falla?

**Paso 6. Comparar a igual condición.** Si la candidata va junto con otra cosa, separa en grupos.

**Paso 7. Buscar combinaciones.** Muchas fallas necesitan dos cosas a la vez.

**Paso 8. Corregir y comprobar.** Cuántas fallas se esperaban con las condiciones de los meses siguientes y cuántas hubo.

## Ejemplo resuelto con números

**Por dónde empezar.** Un año, 180 paradas, 238 horas. Límites: 180 / 6 = 30 veces y 238 / 180 = 1,3 h por parada.

| Modo | Veces | Horas cada una | Horas | Tipo |
|---|---|---|---|---|
| **Atoro del chute** | 54 | 1,7 | **92** | crónica y aguda |
| Corte de faja | 3 | 16,1 | 48 | aguda |
| Polines | 38 | 1,0 | 37 | crónica |
| Desalineamiento | 51 | 0,5 | 26 | crónica |
| Reductor | 4 | 6,4 | 25 | aguda |
| Sensores y cables | 30 | 0,3 | 10 | menor |

El desalineamiento pasa casi tantas veces como el atoro y cuesta la cuarta parte.

**Las candidatas de la reunión:**

| Candidata | En turnos con atoro | En turnos sin atoro | Razón | A igual humedad y raspador |
|---|---|---|---|---|
| Tonelaje alto | 52 % | 57 % | 0,8 | 0,8 |
| Guardia C | 37 % | 24 % | **1,8** | **1,0** |
| Mineral húmedo | 87 % | 27 % | 18,5 | |
| Raspador gastado | 93 % | 46 % | 14,8 | |

- «Siempre pasa con tonelaje alto». Sí, la mitad de las veces. Y también en 57 % de los turnos buenos. Descartado.
- La guardia C parecía culpable. A mano: (0,37 · 0,76) / (0,63 · 0,24) = 1,9, igual que la tabla salvo redondeo. Pero trabaja casi siempre de noche, y de noche entra el mineral húmedo. En los 114 turnos húmedos con raspador gastado se atora 42 % con la guardia C y 41 % con las otras. **Descartada.**

**La causa es una combinación.** Atoros por cada 100 turnos:

| | Mineral seco | Mineral húmedo |
|---|---|---|
| Raspador nuevo | 1,6 | 0,0 |
| Raspador gastado | 1,2 | **41,2** |

Ni la humedad ni el desgaste atoran solos. Juntos, sí. La lluvia no se puede quitar; el raspador sí se puede cambiar cada 45 turnos en vez de cada 90.

**¿Funcionó?** El medio año siguiente es más seco:

| Medio año siguiente | Atoros | Regla de tres | Esperado con esa humedad | p |
|---|---|---|---|---|
| Sin corregir nada | 13 | 27 | 14,2 | 0,44 |
| Con el raspador cada 45 turnos | **1** | 27 | 14,2 | 0,00001 |

Sin tocar nada, los atoros habrían bajado de 27 a 13 por el clima. Quien compara con el semestre anterior se felicita por la temporada seca. La comparación honesta es 1 contra 14,2.

## En Python

```python
import numpy as np
from scipy.stats import poisson
rng = np.random.default_rng(3); inv = lambda x: 1/(1 + np.exp(-x))
# ---------- 730 turnos de una faja; el chute se atora con mineral húmedo Y raspador gastado ----------
def turnos(n, cambio, r, lluvia):                           # cambio: cada cuántos turnos se renueva el raspador
    noche = np.arange(n) % 2 == 1; guardia_c = r.random(n) < np.where(noche, .45, .05)
    humedo = r.random(n) < np.where(noche, .50, .10)*lluvia; alto = r.random(n) < .55
    gastado = np.arange(n) % cambio >= 45; p = inv(-4.7 + .5*humedo + .3*gastado + 3.7*(humedo & gastado))
    return dict(humedo=humedo, gastado=gastado, guardia_c=guardia_c, alto=alto), r.random(n) < p
X, atoro = turnos(730, 90, rng, 1.0); k = atoro.sum()
# ---------- 1. frecuencia contra duración, por modo de falla ----------
MODO = {"atoro del chute": (k, 1.6), "desalineamiento": (51, .5), "polines": (38, .9),
        "sensores y cables": (30, .3), "corte de faja": (3, 19.), "reductor": (4, 14.)}
N = {m: a for m, (a, _) in MODO.items()}; D = {m: rng.gamma(4, h/4, a).sum() for m, (a, h) in MODO.items()}
ln, lh = sum(N.values())/len(N), sum(D.values())/sum(N.values())
print(f"{sum(N.values())} paradas, {sum(D.values()):.0f} h; límites: {ln:.0f} veces y {lh:.1f} h por parada")
for m in sorted(D, key=lambda m: -D[m]):
    c, h = N[m] > ln, D[m]/N[m] > lh
    tipo = "crónica y aguda" if c and h else "crónica" if c else "aguda" if h else "menor"
    print(f"  {m:20s}{N[m]:4d} veces{D[m]/N[m]:7.1f} h cada una{D[m]:7.0f} h   {tipo}")
# ---------- 2. casos y controles: ¿la causa también estaba cuando no falló? ----------
def razon(e, caso, estrato):                               # razón de posibilidades, Mantel-Haenszel por estrato
    a = b = 0.
    for s in np.unique(estrato):
        m = estrato == s; a += (e & caso & m).sum()*(~e & ~caso & m).sum()/m.sum()
        b += (e & ~caso & m).sum()*(~e & caso & m).sum()/m.sum()
    return a/b
print("\ncandidata            en atoros   sin atoro    razón   a igual humedad y raspador")
est, uno = X["humedo"] + 2*X["gastado"], np.zeros(730)
for c, n in {"alto": "tonelaje alto", "guardia_c": "guardia C", "humedo": "mineral húmedo",
             "gastado": "raspador gastado"}.items():
    e = X[c]; aj = f"{razon(e, atoro, est):12.1f}" if c in ("alto", "guardia_c") else ""
    print(f"  {n:18s}{e[atoro].mean():8.0%}{e[~atoro].mean():12.0%}{razon(e, atoro, uno):10.1f}{aj}")
m = X["humedo"] & X["gastado"]; c = X["guardia_c"]
print(f"húmedo y gastado, {m.sum()} turnos: con la guardia C se atora {atoro[m & c].mean():.0%}, "
      f"con las otras {atoro[m & ~c].mean():.0%}")
print("\natoros por cada 100 turnos     seco   húmedo"); T = {}
for g, n in ((False, "nuevo"), (True, "gastado")):
    T[g] = [atoro[(X["gastado"] == g) & (X["humedo"] == h)].mean() for h in (False, True)]
    print(f"  raspador {n:14s}{100*T[g][0]:12.1f}{100*T[g][1]:9.1f}")
# ---------- 3. la corrección: cambiarlo cada 45 turnos. ¿Funcionó o fue la temporada seca? ----------
for n, cambio in [("medio año seco, sin corregir", 90), ("medio año seco, corregido", 45)]:
    Z, f = turnos(365, cambio, np.random.default_rng(11), .45); antes = np.arange(365) % 90 >= 45
    esp = sum(T[g][h]*((antes == g) & (Z["humedo"] == h)).sum() for g in (False, True) for h in (0, 1))
    print(f"{n:30s}{f.sum():4d} atoros; por regla de tres {k/2:.0f}; con esta humedad se esperaban {esp:.1f}"
          f"; p = {poisson.cdf(f.sum(), esp):.2g}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **El registro de fallas es confiable.** Si «otros» es el modo más frecuente, primero arregla el registro.
- **Hay turnos sin falla parecidos.** Sin contraste no hay prueba. Si la condición siempre estuvo, esa historia no la puede juzgar.
- **Pocos eventos.** Con tres cortes de faja no hay estadística. Ahí mandan la inspección, la metalurgia de la pieza y el árbol de fallas (tema 12.9).
- **Muchas candidatas.** Con veinte hipótesis, alguna sale significativa por azar (tema 3.12).
- **La hora del registro no es la hora de la falla.** La orden se escribe después. Usa la señal.

## Comparación con alternativas

| Método | Sirve para | Límite |
|---|---|---|
| Cinco porqués | proponer candidatas | sigue un solo camino y suele acabar en una persona |
| Espina de pescado | no olvidar categorías | no dice cuál es |
| Análisis de modos de falla | prevenir antes de que pase | su puntaje multiplica notas: 8 · 3 · 4 y 4 · 6 · 4 dan 96 y no son el mismo riesgo |
| Árbol de fallas | fallas graves y raras | necesita probabilidades |
| **Casos y controles** | fallas repetidas con historia | exige turnos comparables |

## En minería y cemento

- **Mina y planta.** Atoros de chute, cortes de faja, disparos de molino, paradas de pala. Siete de los anuncios revisados piden análisis de causa raíz o de modos de falla.
- **Cemento.** El mismo método sirve para atascos de ciclón (tema 12.43): cloro alto y poca limpieza, cada uno solo, casi no tapan.
- **Accidentes.** No uses una razón de posibilidades para buscar culpables. Un accidente se investiga por condiciones, barreras y supervisión, con el procedimiento de seguridad de la empresa.
- **Norma útil.** IEC 62740 describe las técnicas de análisis de causa raíz y cuándo usar cada una.

## En banca

Es entender por qué subió la mora de una agencia. «Es la agencia nueva» puede ser cierto o puede ser que recibió más clientes sin historial. Se comparan clientes iguales dentro y fuera de la agencia (tema 12.35).

## Errores comunes

1. **Mirar solo los turnos con falla.**
2. **Parar en la primera coincidencia,** sobre todo si es una persona.
3. **Probar causas de a una** cuando el problema es la combinación.
4. **Atacar el modo más frecuente** sin mirar las horas.
5. **Declarar la victoria con el antes y después** sin descontar clima o mineral.
6. **Cerrar la acción cuando se escribe** y no cuando se comprueba.

## Práctica guiada

Investiga 180 paradas de una faja y demuestra la causa.

1. Corre el código. Calcula a mano la razón de la guardia C separando día y noche.
2. Cambia los límites del gráfico: usa pérdida en dólares en lugar de horas. ¿Cambia la prioridad?
3. Agrega una candidata que no tenga efecto y mira cuántas veces sale con razón mayor de 1,5 al cambiar la semilla.
4. Reduce la historia a 180 turnos. ¿Todavía distingues la combinación?
5. Escribe el informe en una página: problema, línea de tiempo, causas descartadas con su dato, causa, acción y cómo se comprobará.

Quedó bien si las causas descartadas ocupan tanto espacio como la verdadera.

## Preguntas de entrevista técnica

**1. ¿Cómo distingues causa de coincidencia?** Comparo la presencia de la candidata en turnos con y sin falla, a igual condición. Después la quito y miro si baja la frecuencia.

**2. ¿Qué es una falla crónica?** La que se repite y dura poco. Se acepta como normal y suele sumar más horas que la grande que todos recuerdan.

**3. ¿Qué le criticas al número de prioridad de riesgo?** Multiplica escalas ordinales. Dos riesgos muy distintos pueden dar el mismo número. Prefiero severidad primero y luego frecuencia con datos.

**4. ¿Cómo pruebas que la corrección funcionó?** Calculo cuántas fallas se esperaban con las condiciones de los meses siguientes y comparo con las que hubo. Si puedo, lo aplico en una faja y en otra no.

## Dónde profundizar en tu cuaderno

- Las fuentes de este cuaderno no tratan análisis de causa raíz, según sus títulos.
- Tus temas 12.9 (confiabilidad), 4.1 (efecto causal), 3.3 (pruebas) y 12.40 (alarmas) son la base.
- Conviene agregar a Moubray, *Reliability-centred Maintenance*, la IEC 62740 y el artículo de Knights sobre Pareto y gráfico de frecuencia contra duración.

## Comprueba que lo entendiste

1. Un defecto aparece con el proveedor A en 60 % de las fallas y en 58 % de los turnos sin falla. ¿Qué concluyes?
2. ¿Por qué estratificar por humedad cambió la razón de la guardia C de 1,8 a 1,0?
3. Tras cambiar un repuesto, las fallas bajaron de 20 a 12. Se esperaban 13 con el nuevo mineral. ¿Qué informas?
