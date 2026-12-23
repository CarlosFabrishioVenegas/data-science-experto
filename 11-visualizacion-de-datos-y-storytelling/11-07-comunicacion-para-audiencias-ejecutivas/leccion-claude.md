# Comunicación para audiencias ejecutivas

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Un comité no necesita saber qué hiciste: necesita saber qué decidir. Empieza por la decisión, sigue con lo que la sostiene y deja el método para quien pregunte.

## Intuición

Vas al médico con dolor de rodilla. No quieres oír primero cómo funciona el resonador. Quieres oír «no es grave, reposo dos semanas, y si no mejora, operamos». Después preguntas lo que te preocupe.

El médico que empieza por el resonador no es más riguroso. Es más difícil de seguir.

Un comité de riesgos tiene ocho temas en dos horas y el tuyo es el sexto. Si tu primera lámina se llama «Metodología», ya perdiste a la mitad. Si se llama «Exigir abono de sueldo en el canal digital: S/ 1,1 millones más al año», todos levantan la vista.

## Definición formal

**Conclusión primero** (la pirámide de Minto): una respuesta arriba, tres razones debajo, la evidencia de cada una más abajo. El lector puede parar en cualquier nivel y llevarse algo completo.

**Una página** tiene seis piezas:

1. **Qué pido:** la decisión, con verbo y fecha.
2. **Qué pasa:** el hecho, con su número.
3. **Por qué:** la causa, y qué tan seguro estás.
4. **Opciones:** al menos dos, además de no hacer nada, en la misma moneda.
5. **Qué puede fallar:** el supuesto que más importa.
6. **Qué sigue:** quién, cuándo y cómo sabremos si funcionó.

**Traducir.** Una métrica técnica se convierte en clientes, soles o riesgo:

| Dices | Escuchan | Mejor |
|---|---|---|
| «El AUC sube de 0,74 a 0,77» | nada | «con la misma aprobación, la mora baja de 3,7 % a 3,2 %» |
| «p = 0,03» | nada | «sería raro ver esta diferencia si no hubiera cambio» |
| «Intervalo de 95 %» | que dudas | «entre 6,6 % y 8,4 %; en ambos casos es más del doble» |

## Desarrollo paso a paso

**Paso 1. Averigua qué decide ese comité.** Uno aprueba políticas, otro capital, otro solo se informa. Pregúntale a la secretaria técnica: sabe más que nadie.

**Paso 2. Escribe la frase de la decisión** antes que cualquier lámina. Si no te sale, todavía no hay presentación.

**Paso 3. Elige tres números.** El tamaño del problema, el de la solución y el del riesgo de equivocarte.

**Paso 4. Pon las opciones en la misma moneda.** «No hacer nada» también cuesta.

**Paso 5. Busca el supuesto que te tumba.** Cambia cada uno a su valor malo. El que da vuelta a la recomendación va en la página.

**Paso 6. Escribe la página.** 150 palabras y una tabla.

**Paso 7. Prepara las tres preguntas difíciles** con respuesta de una frase y un anexo listo.

**Paso 8. Mándala un día antes** a quien más se va a oponer.

## Ejemplo resuelto con números

**Traducir un AUC.** Se reciben 10 000 solicitudes de S/ 6 000, se aprueba 60 % y 8 % del total sería malo:

| Modelo | Mora de los aprobados | Pérdida |
|---|---|---|
| AUC 0,74 | 3,7 % | S/ 832 000 |
| AUC 0,77 | 3,2 % | S/ 711 000 |

Tres centésimas de AUC son **S/ 121 000 por cada 10 000 solicitudes**. Ahora el comité puede compararlo con el costo del proyecto.

**El análisis.** La mora subió 1,7 puntos en el último trimestre:

| Canal | Antes | Últimos 3 meses |
|---|---|---|
| Agencia | 2,8 % | 2,8 % (2,3 a 3,2) |
| **Digital** | 3,2 % | **7,5 %** (6,6 a 8,4) |
| Fuerza de ventas | 4,4 % | 5,3 % (4,3 a 6,2) |

El canal digital explica 90 % de la subida. En fuerza de ventas el intervalo incluye el valor anterior: no se afirma nada.

**Las opciones,** para un año de colocación digital:

| Opción | Mora | Volumen | Pérdida | Resultado |
|---|---|---|---|---|
| No hacer nada | 7,5 % | 100 % | 4,0 | 5,4 |
| Cerrar el canal | | 0 % | 0 | 0 |
| Volver al corte anterior | 3,6 % | 78 % | 1,5 | 5,9 |
| **Exigir abono de sueldo** | 4,2 % | 90 % | 2,0 | **6,5** |

**¿Aguanta?** Si la mora mejora solo la mitad, sigue ganando por S/ 249 000. Si se pierde el doble de volumen, por S/ 321 000. Si la mora **no mejora nada**, conviene no hacer nada. Ese es el supuesto que va en la página.

**La página completa:**

> **Pedimos aprobar que, desde el 15 de enero, el crédito digital exija abono de sueldo.**
>
> La mora del canal digital pasó de 3,2 % a 7,5 % en tres meses y explica 90 % de la subida total. Agencia no cambió.
>
> Exigir el abono daría S/ 6,5 millones al año, contra 5,4 si no hacemos nada y 5,9 si volvemos al corte anterior. Perderíamos 1 de cada 10 clientes nuevos.
>
> La recomendación se mantiene si la mejora es la mitad de lo previsto. Deja de convenir si la mora no baja nada. Por eso proponemos empezar con la mitad de las solicitudes, elegidas al azar, y revisar el primer pago incumplido el 15 de marzo.
>
> No sabemos aún si la causa es la campaña de julio o un cambio en el motor. Lo tendremos el 10 de enero.

Tiene decisión, causa, opciones, riesgo, fecha y un «no sabemos». Ese último da más confianza que cualquier p-valor.

## En Python

```python
import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq
rng = np.random.default_rng(52)
def soles(x):
    return f"S/ {x/1e6:.1f} millones".replace(".", ",") if abs(x) >= 1e6 else f"S/ {round(x, -3):,.0f}"
def pct(x, d=1): return f"{100*x:.{d}f} %".replace(".", ",")
# ---------- traducir un AUC: con la misma aprobación, ¿cuánta mora y cuánto dinero? ----------
def mora_aprobados(auc, aprueba, malos):                              # puntajes normales; auc fija la distancia
    d = np.sqrt(2)*norm.ppf(auc)
    corte = brentq(lambda c: malos*norm.sf(c) + (1 - malos)*norm.sf(c - d) - aprueba, -9, 9)
    return malos*norm.sf(corte)/aprueba
SOL, MONTO, LGD = 10_000, 6_000, .62
print("modelo       mora de los aprobados   pérdida por 10 000 solicitudes")
for q, auc in {"AUC 0,74": .74, "AUC 0,77": .77}.items():
    p = mora_aprobados(auc, .60, .08); print(f"{q:13s}{pct(p):>12s}{soles(SOL*.60*p*MONTO*LGD):>34s}")

# ---------- un análisis: 40 000 créditos de doce meses por tres canales ----------
n = 40_000; canal = rng.choice(["agencia", "digital", "fuerza de ventas"], n, p=[.45, .35, .20])
mes = rng.integers(0, 12, n); sube = (canal == "digital")*np.maximum(mes - 6, 0)*.0085
cae = rng.random(n) < np.select([canal == "agencia", canal == "digital"], [.030, .034], .046) + sube
saldo = np.exp(rng.normal(8.6, .5, n)); ult, ant = mes >= 9, mes < 6; G, PESO = {}, {}
print("\ncanal              antes   últimos 3 meses, con su intervalo")
for q in ("agencia", "digital", "fuerza de ventas"):
    a, b = cae[(canal == q) & ant].mean(), cae[(canal == q) & ult]; h = b.mean()
    e = 1.96*np.sqrt(h*(1 - h)/len(b)); G[q], PESO[q] = (a, h), len(b)/ult.sum()
    print(f"{q:17s}{pct(a):>7s}{pct(h):>8s} ({pct(h - e)} a {pct(h + e)})")
tot = cae[ult].mean() - cae[ant].mean(); base, hoy = G["digital"]
print(f"la mora total sube {100*tot:.1f} puntos; el digital explica {PESO['digital']*(hoy - base)/tot:.0%}")

# ---------- las opciones, en la misma moneda ----------
ANUAL = 4*saldo[(canal == "digital") & ult].sum(); MARGEN = .11           # colocación digital de un año
gana = lambda p, vol: ANUAL*vol*(MARGEN - p*LGD)
OP = {"no hacer nada": (hoy, 1.0), "cerrar el canal": (0, 0.0), "volver al corte anterior": (base + .004, .78),
      "exigir abono de sueldo": (base + .010, .90)}                       # mora esperada y volumen que queda
print("\nopción                       mora   volumen   pérdida al año   resultado al año")
for q, (p, v) in OP.items():
    print(f"{q:27s}{pct(p):>6s}{v:9.0%}{soles(ANUAL*v*p*LGD):>19s}{soles(gana(p, v)):>19s}")
# ---------- ¿aguanta la recomendación si me equivoco? ----------
def prueba(texto, f):
    r = {q: f(q, p, v) for q, (p, v) in OP.items()}; x = sorted(r.values())
    print(f"si {texto}: gana «{max(r, key=r.get)}», por {soles(x[-1] - x[-2])}")
fija = ("no hacer nada", "cerrar el canal")
prueba("la mora mejora la mitad de lo previsto", lambda q, p, v: gana(p if q in fija else (hoy + p)/2, v))
prueba("se pierde el doble de volumen", lambda q, p, v: gana(p, v if q in fija else 1 - 2*(1 - v)))
prueba("la mora no mejora nada", lambda q, p, v: gana(p if q in fija else hoy, v))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La traducción del AUC supone puntajes normales.** Es una aproximación para conversar. Con tus datos, calcula la mora de los aprobados con cada modelo.
- **Puntos y porcentajes.** De 4,0 % a 6,5 % son 2,5 puntos, o 62 % más. Decir «subió 2,5 %» es falso.
- **Redondeo.** 33,4 + 33,4 + 33,2 redondeado suma 99. Alguien lo va a sumar en la sala. Avisa al pie.
- **Mala noticia.** Se dice en la primera línea, con lo que ya se está haciendo. Enterrarla en la lámina 14 destruye la confianza que te tomó un año ganar.
- **Precisión falsa.** «S/ 6 482 317» promete algo que no tienes. «6,5 millones» es más honesto.

## Comparación con alternativas

| Formato | Para quién | Extensión |
|---|---|---|
| **Una página** | quien decide | 150 palabras y una tabla |
| Cinco láminas (11.4) | una reunión con discusión | un mensaje por lámina |
| Informe técnico | validación, auditoría | lo que haga falta |
| Tablero (11.3) | seguimiento de cada semana | una pantalla |

La página no reemplaza al informe: lo encabeza.

## En minería y cemento

Un gerente de planta tiene cuatro minutos entre turnos. «El modelo híbrido redujo el error 18 %» no le dice nada. «Podemos bajar 1,2 kWh por tonelada cambiando el punto de ajuste del separador; pido dos turnos de prueba esta semana» le permite contestar sí o no.

## En banca

- **Comité de modelos.** Qué cambia, a cuántos clientes afecta, hallazgos abiertos y qué se le pide. Los estadísticos van al anexo.
- **Regulador.** Hechos, fechas y responsables. Nada de adjetivos.
- **Validación.** Un hallazgo es una página en pequeño: qué, evidencia, impacto, qué hacer y cuándo.
- **Empleo.** Dos de los anuncios revisados que se leyeron completos piden comunicar hallazgos a equipos de riesgo y negocio o presentar al comité. Es una habilidad que se demuestra en la entrevista, no en el currículum.

## Errores comunes

1. **Abrir con la metodología.**
2. **Presentar un hallazgo sin pedido.** «Interesante» es la peor respuesta posible.
3. **Una sola opción.** Suena a ultimátum y da ganas de decir que no.
4. **Opciones en monedas distintas:** una en mora, otra en clientes y otra en soles.
5. **Esconder el supuesto débil.** Alguien lo encuentra, y siempre en la reunión.
6. **Responder con el modelo** cuando te preguntaron por el cliente.

## Práctica guiada

Prepara una página para el comité de riesgos con recomendación, evidencia y límites.

1. Corre el código y reescribe la página para un comité de **capital** y no de política. ¿Qué cambia?
2. Traduce un KS de 0,38 a 0,41 con el mismo método del AUC.
3. Toma un análisis tuyo y escribe solo la primera línea. Pásala a alguien de otra área: ¿sabe qué le pides?
4. Haz la tabla de opciones con «no hacer nada» incluida.
5. Graba tu respuesta de 30 segundos a: «¿y qué pasa si te equivocas?».

Quedó bien si alguien que leyó solo la primera línea y la tabla puede votar.

## Preguntas de entrevista técnica

**1. Explícame tu último modelo como si fuera el gerente general.** Decisión que mejora, dinero o riesgo que mueve, qué puede fallar. Treinta segundos. El algoritmo, solo si pregunta.

**2. ¿Cómo comunicas incertidumbre a alguien que quiere un número?** Le doy el número, el rango y si la decisión cambia dentro de ese rango. Si no cambia, el rango importa poco.

**3. El comité no te cree. ¿Qué haces?** Pregunto qué dato los convencería, ofrezco una prueba acotada y dejo escrito qué resultado cambiaría mi recomendación.

**4. ¿Cómo das una mala noticia?** En la primera línea, con tamaño, causa conocida, lo que no sé y lo que ya está en marcha.

## Dónde profundizar en tu cuaderno

- *Storytelling con datos - Cole Nussbaumer Knaflic* y *Storytelling con datos. Ejemplos prácticos*: por sus títulos, para el mensaje y el gráfico que lo acompaña.
- Tus temas 11.4 (storytelling) y 11.5 (incertidumbre) son la pareja de este.
- Conviene agregar a Minto, *The Pyramid Principle*.

## Comprueba que lo entendiste

1. Convierte en una primera línea: «se observó un incremento estadísticamente significativo del PSI en la variable ingreso».
2. Tu recomendación gana por S/ 249 000 en un escenario y pierde por S/ 544 000 en otro. ¿Cómo lo escribes?
3. ¿Qué le falta a esta página: «La mora digital subió a 7,5 %. El modelo detecta la causa. Se adjunta análisis»?
