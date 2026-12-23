# Seguimiento de cartera, alertas y pronóstico de pérdidas

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

El ratio de mora mezcla tres cosas: qué tan buenos son los clientes, qué edad tienen sus créditos y cuánto está creciendo la cartera. Seguir una cartera es separarlas antes de que el promedio te dé una buena noticia falsa.

## Intuición

Un colegio presume de que solo 2 % de sus alumnos repite. Este año abrió cuatro secciones de primer grado, donde nadie repite todavía. El porcentaje bajó y la enseñanza no cambió.

Para saber la verdad sigues a una promoción completa: los que entraron en 2022, ¿cuántos repitieron al tercer año? ¿Y los de 2023 al mismo punto?

Eso es una cosecha. Compara créditos con la misma edad. Y cuando cada promoción sale un poco peor que la anterior, el problema existe aunque el promedio del colegio siga bonito.

## Definición formal

- **Ratio de mora:** saldo con atraso / saldo total, en una fecha.
- **Cosecha:** los créditos desembolsados en el mismo mes. Su **pérdida acumulada** a la edad k es lo que cayó hasta entonces sobre lo desembolsado.
- **Tasa de paso (roll rate):** parte del saldo de un tramo de atraso que al mes siguiente pasa al tramo peor.
- **Primer pago incumplido:** parte de los créditos que no paga ni la primera cuota. Señala fraude o errores de aprobación.
- **Alerta temprana:** aviso sobre un cliente **que aún está al día**. Se mide por acierto (cuántos avisados caen), captura (cuántos de los que caen fueron avisados) y anticipo.

**Descomposición** de la tasa de caída de una cosecha c con edad k en el mes t:

tasa(c, k) = curva de edad(k) × nivel de la cosecha(c) × momento(t)

Los tres efectos no se pueden separar del todo, porque t = c + k. Hay que fijar uno con criterio, por ejemplo atar el momento a la macro.

## Desarrollo paso a paso

**Paso 1. Tablero mínimo.** Saldo, mora por tramo, primer pago incumplido, tasas de paso y cosechas. Una página.

**Paso 2. Cosechas** en filas y edad en columnas. Se lee hacia abajo: a la misma edad, ¿la nueva es peor?

**Paso 3. Tasas de paso** mes a mes. Muestran primero un cambio de momento: si 1-30 → 31-60 salta en marzo en **todas** las cosechas, algo pasó en marzo.

**Paso 4. Pronosticar con tasas de paso.** Aplica la matriz promedio de los últimos meses al saldo de hoy, mes tras mes.

**Paso 5. Pronosticar con cosechas.** Estima la curva de edad y el nivel de cada cosecha, y completa lo que falta de cada una.

**Paso 6. Contrastar.** Los dos métodos deberían parecerse. Si se separan, esa diferencia es información.

**Paso 7. Alertas.** Elige señales que aparezcan antes del atraso. Combínalas y corta por la capacidad del equipo.

**Paso 8. Cerrar el círculo.** Cada mes, pronóstico contra real y qué se hizo con las alertas.

## Ejemplo resuelto con números

**Tasas de paso a mano.** De 100 millones al día:

| Paso | Tasa | Saldo |
|---|---|---|
| al día → 1-30 | 1,6 % | 1,60 |
| 1-30 → 31-60 | 36 % | 0,58 |
| 31-60 → 61-90 | 56 % | 0,32 |
| 61-90 → más de 90 | 65 % | **0,21** |

Bajar el segundo paso de 36 % a 30 % ahorra 17 % de la pérdida. Por eso la cobranza temprana paga tanto.

**Una cartera que crece 40 % al año** mientras cada cosecha mensual entra 1,5 % peor que la anterior:

| Mes | Saldo | Mora de 31 a 90 | Pérdida a 9 meses de la cosecha |
|---|---|---|---|
| 18 | 77 | 1,06 % | 1,17 % |
| 24 | 96 | **1,08 %** | **1,36 %** |
| 30 | 113 | 1,22 % | 1,36 % |
| 36 | 134 | 1,35 % | 1,58 % |

Entre el mes 18 y el 24 la mora no se mueve y las cosechas empeoraron 16 %. Quien mira solo el ratio no tiene nada que reportar.

¿Y si el banco frena? Con 70 % menos de colocaciones, la mora del mes 48 sería **1,83 %** en lugar de 1,60 %. Mismos clientes y mismas pérdidas: solo dejó de entrar saldo nuevo. Es lo que suele descubrirse el año en que se corta el crecimiento.

**Pronosticar las pérdidas de la cartera actual** (millones):

| | 3 meses | 12 meses |
|---|---|---|
| Lo que ocurrió | 1,31 | 4,86 |
| Tasas de paso | 1,32 | 4,28 (−12 %) |
| Cosechas | 1,31 | 4,91 (+1 %) |

A tres meses empatan. A doce, las tasas de paso se quedan cortas: usan un promedio de los últimos seis meses y no saben que buena parte de la cartera es joven y todavía no llega a su edad más riesgosa. Las cosechas sí. Regla práctica: tasas de paso para el próximo trimestre, cosechas para el año.

**Alertas.** 30 000 clientes al día; 2,0 % caerá en atraso serio en seis meses. El equipo puede llamar a 500.

| Señal | Avisa | Acierta | Captura |
|---|---|---|---|
| Usa más de 90 % de la línea | 2 800 | 5,5 % | 25 % |
| Sin abono de sueldo | 1 584 | 9,3 % | 24 % |
| Tres consultas al buró | 1 959 | 4,7 % | 15 % |
| **Las tres juntas, 500 mejores** | 500 | **14,0 %** | 11 % |

La lista de 500 acierta siete veces lo que acertaría una lista al azar, y aun así 86 de cada 100 llamadas van a quien no iba a caer. La conversación tiene que servirle también a ese cliente.

## En Python

```python
import numpy as np
rng = np.random.default_rng(6); PLAZO, H, F = 24, 36, 12      # plazo, meses de historia y meses por pronosticar
# ---------- una cartera que crece 40 % al año mientras cada cosecha entra un poco peor ----------
ALTA = 5.0*1.40**(np.arange(H + F)/12); CALIDAD = 1.015**np.arange(H + F)  # millones por mes; 1,5 % peor
RUIDO = np.exp(rng.normal(0, .06, H + F)); deuda = lambda k: np.clip(1 - k/PLAZO, 0, 1)  # capital por pagar
entra = lambda k: .016*np.interp(k, [1, 4, 9, 24], [.35, 1.0, 1.25, .60])  # de al día a 1-30, según la edad
PASO = np.array([[0, 0, 0, 0, 0], [.52, .12, .36, 0, 0], [.22, .10, .12, .56, 0], [.10, .05, .05, .15, .65]])
def corre(alta):                                               # estados: al día, 1-30, 31-60, 61-90 y más de 90
    N = H + F; X, foto = np.zeros((N, 4)), np.zeros((N, 4)); perd, flujo = np.zeros((N, N)), np.zeros((N, 5, 5))
    for t in range(H + F):
        for c in range(max(0, t - PLAZO), t):
            k = t - c; M = PASO.copy(); r = entra(k)*CALIDAD[c]*RUIDO[t]; M[0, :2] = 1 - r, r
            flujo[t, :4] += X[c, :, None]*M; y = X[c]@M; perd[t, c] = y[4]; X[c] = y[:4]*deuda(k)/deuda(k - 1)
        X[t, 0] = alta[t]; foto[t] = X[:t + 1].sum(0)
    return foto, perd, flujo
foto, perd, flujo = corre(ALTA); mora = lambda f, t: f[t, 2:].sum()/f[t].sum()
print("mes  saldo  mora de 31 a 90  pérdida acumulada a 9 meses de la última cosecha que los cumplió")
for t in (17, 23, 29, 35):
    c = t - 9; v = perd[:t + 1, c].sum()/ALTA[c]
    print(f"{t + 1:3d}{foto[t].sum():7.0f}{mora(foto, t):14.2%}{v:22.2%}")
frena = corre(np.where(np.arange(H + F) < H, ALTA, .3*ALTA))[0]
print(f"mora en el mes 48: {mora(foto, 47):.2%} si sigue creciendo, {mora(frena, 47):.2%} si coloca 70 % menos")

# ---------- pronóstico 1: tasas de paso de los últimos seis meses ----------
real = perd[H:, :H].sum(1); R = flujo[H-6:H, :4].sum(0); R = R/R.sum(1, keepdims=True); x = foto[H-1].copy()
vivo = lambda j: (ALTA[:H]*deuda(H - 1 + j - np.arange(H))).sum(); m1 = np.zeros(F)          # saldo contractual
for j in range(F): y = x@R; m1[j] = y[4]; x = y[:4]*vivo(j + 1)/vivo(j)
# ---------- pronóstico 2: cosechas, curva por edad × nivel de cada cosecha ----------
G = np.array([[perd[c + k, c]/ALTA[c] if c + k < H else np.nan for k in range(PLAZO + 1)] for c in range(H)])
hay = ~np.isnan(G); nivel = np.ones(H); m = np.arange(H)
for _ in range(30):
    curva = np.nansum(G, 0)/(hay*nivel[:, None]).sum(0); esp = (hay*curva).sum(1); bien = esp > .004
    nivel[bien] = np.nansum(G, 1)[bien]/esp[bien]; b = np.polyfit(m[bien], np.log(nivel[bien]), 1)
    nivel[~bien] = np.exp(np.polyval(b, m[~bien]))                # las muy jóvenes siguen la tendencia
m2 = np.array([sum(ALTA[c]*nivel[c]*curva[H + j - c] for c in m if H + j - c <= PLAZO) for j in range(F)])
print("\npérdida de la cartera actual   3 meses   12 meses")
for q, v in [("lo que ocurrió", real), ("tasas de paso", m1), ("cosechas", m2)]:
    print(f"{q:28s}{v[:3].sum():10.2f}{v.sum():11.2f}  ({v.sum()/real.sum() - 1:+.0%})")
print("nivel de las cosechas 7, 19 y 31:", nivel[[6, 18, 30]].round(2))

# ---------- alerta temprana: 500 llamadas al mes para 30 000 clientes al día ----------
n = 30_000; s = rng.normal(size=n); cae = rng.random(n) < 1/(1 + np.exp(4.6 - 1.25*s))
ve = lambda f, u: f*s + rng.normal(size=n) > u                   # cada señal ve algo de la situación, con ruido
SE = {"usa más de 90 % de la línea": ve(.7, 1.6), "sin abono de sueldo": ve(1.1, 2.4),
      "tres consultas": ve(.5, 1.7)}
print(f"\n{cae.mean():.1%} caerá en atraso serio en 6 meses"); puntos = 1e-6*rng.random(n)
for q, a in SE.items():
    print(f"{q:28s} avisa {a.sum():5d}, acierta {cae[a].mean():5.1%}, captura {a[cae].mean():4.0%}")
    puntos += np.log(cae[a].mean()/cae[~a].mean())*a              # más peso a la señal que más separa
top = np.argsort(-puntos)[:500]
print(f"las tres juntas, 500 mejores: acierta {cae[top].mean():.1%}, captura {cae[top].sum()/cae.sum():.0%}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Curva de edad estable.** Si cambió el plazo o el producto, no mezcles cosechas viejas y nuevas en una sola curva.
- **Cosechas muy jóvenes.** Con dos meses de historia, su nivel se toma de la tendencia. Es una suposición y pesa mucho en el pronóstico: muéstrala.
- **Reprogramaciones masivas.** Ponen al día por decreto. Marca esos créditos y síguelos aparte.
- **Castigos y ventas de cartera.** Bajan la mora sin que nadie pague. Reporta la mora con y sin ellos.
- **Alertas que se cumplen solas al revés.** Si llamas y el cliente no cae, parece que la alerta falló. Deja un grupo sin contactar (tema 4.3).

## Comparación con alternativas

| Pregunta | Herramienta |
|---|---|
| ¿Cómo estoy hoy? | mora por tramo |
| ¿Los clientes nuevos son peores? | **cosechas** |
| ¿Pasó algo este mes? | tasas de paso |
| ¿Cuánto pierdo en 12 meses? | cosechas o supervivencia (3.10) |
| ¿Cuánto en un escenario adverso? | modelo satélite y estrés (10.22) |
| ¿A quién llamo mañana? | alerta temprana |

## En minería y cemento

El mantenimiento usa la misma tabla. «Fallas por mil horas» de una flota baja cuando llegan camiones nuevos, aunque los viejos fallen más. Se separa por lote de compra y por horas acumuladas: es una cosecha. Y la alerta temprana es la vibración que sube antes de la falla, con el mismo límite: cuántos equipos puede revisar el taller por turno.

## En banca

- **Comité mensual.** Tres láminas: cosechas por canal, tasas de paso por tramo, pronóstico contra real. El ratio va al final.
- **Empresas.** Las señales cambian: entrega tardía de estados financieros, uso de la línea en el tope, proveedores que reclaman, salida del gerente financiero, noticias del sector. Pocas y revisadas por una persona.
- **Provisión.** El pronóstico de cosechas y la pérdida esperada a 12 meses deberían conciliar. Si no, uno de los dos tiene un supuesto que nadie ha dicho en voz alta.

## Errores comunes

1. **Decir que la cartera mejora** porque el ratio baja, cuando solo creció el saldo.
2. **Comparar cosechas de distinta edad.**
3. **Usar tasas de paso promedio** para proyectar un año de una cartera joven.
4. **Contar alertas emitidas** en lugar de aciertos y acciones.
5. **Poner el umbral** sin preguntar cuántos casos se pueden atender.
6. **Celebrar una mora baja** el mes en que se castigó o se vendió cartera.

## Práctica guiada

Proyecta con tasas de paso y con cosechas las pérdidas de 12 meses de una cartera que crece 40 % al año.

1. Corre el código. Pon el crecimiento en 0 %. ¿Se acercan los dos métodos?
2. Agrega un choque: en los meses 31 a 33, el paso de 1-30 a 31-60 sube 30 %. ¿Dónde lo ves primero, en la tabla de cosechas o en las tasas de paso?
3. Cambia la calidad a 0,985 (cada cosecha mejor). ¿Hacia dónde se equivoca el ratio de mora?
4. Repite las alertas con capacidad para 200 y para 1 500 llamadas y dibuja acierto contra captura.
5. Escribe el correo de cinco líneas que enviarías en el mes 24.

Quedó bien si tu correo advierte el problema seis meses antes de que se note en el ratio.

## Preguntas de entrevista técnica

**1. La mora bajó de 3,2 % a 2,8 %. ¿Es buena noticia?** Depende. Miro cosechas a la misma edad, crecimiento, castigos, ventas y reprogramaciones. Si creció mucho el saldo, el ratio baja solo.

**2. ¿Cosechas o tasas de paso para pronosticar?** Tasas de paso para uno a tres meses. Cosechas para un año, sobre todo si la cartera es joven o crece.

**3. ¿Cómo eliges el umbral de una alerta?** Por la capacidad de atención y el valor de actuar a tiempo. Ordeno por riesgo y corto donde se acaba el equipo.

**4. ¿Por qué no se pueden separar del todo edad, cosecha y momento?** Porque dados dos, el tercero queda fijo: mes = cosecha + edad. Hace falta un supuesto adicional.

## Dónde profundizar en tu cuaderno

- Las fuentes de este cuaderno no tratan seguimiento de cartera, según sus títulos.
- Tus temas 6.10 (cosechas), 2.7 (Markov), 12.14 (cobranza) y 13.8 (monitoreo) son la base.
- Conviene agregar a Breeden, *Reinventing Retail Lending Analytics*, y a Siddiqi, *Intelligent Credit Scoring*.

## Comprueba que lo entendiste

1. Con las tasas de la primera tabla, ¿cuánto cae de 100 millones si el paso de 61-90 a más de 90 sube a 75 %?
2. Una cosecha tiene 1,2 % a los 6 meses y otra 1,5 % a los 9. ¿Puedes decir cuál es peor?
3. Tu alerta acierta 14 %. ¿Con qué número la comparas para saber si sirve?
