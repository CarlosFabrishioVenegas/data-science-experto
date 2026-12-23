# Caso de negocio en planta: valor, costo y riesgo

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Precios, costos y tasas son supuestos: cámbialos por los de tu operación.

## La idea en una frase

Una mejora técnica vale lo que cambia la caja de la empresa, no lo que dice la lámina. Para saberlo hay que preguntar qué limita la planta, cuánto se usará de verdad y qué tan probable es perder.

## Intuición

Tu hermano te propone una cafetera que ahorra diez minutos al día. «Son sesenta horas al año, a tu sueldo es un dineral». ¿Alguien te va a pagar esas horas? Si las usas para trabajar más, sí. Si te quedas en la cama, no.

En una planta es igual. Diez horas menos de parada en un equipo que no limita la producción son diez horas de tranquilidad, y cero dólares.

## Definición formal

- **Ingreso neto de fundición:** lo que recibe la mina por su concentrado, descontados tratamiento, refinación, castigos y flete.
- **Margen incremental:** ingreso de una tonelada **más** menos su costo variable. No incluye costos fijos.
- **Valor actual neto (VAN):** −inversión + Σ (beneficioₜ − operaciónₜ) / (1 + tasa)ᵗ
- **Periodo de recuperación:** cuándo se devuelve la inversión.
- **Beneficio real del año t:** efecto técnico · parte de las horas en que limita · uso por la gente · lo que queda del modelo tras degradarse.
- **Línea base:** lo que habría pasado sin el proyecto.

## Desarrollo paso a paso

**Paso 1. Traducir la mejora a unidades físicas:** toneladas de cobre, kWh, horas, kJ por kg.

**Paso 2. Preguntar quién limita.** Si es el molino, una hora menos de parada del molino es producción. En la chancadora, con pila llena, es mantenimiento más cómodo.

**Paso 3. Ponerle precio** con el margen incremental, no con el promedio.

**Paso 4. Descontar lo que siempre falta:** arranque lento, operadores que no lo usan, modelo que envejece, licencias y gente que lo mantiene.

**Paso 5. Calcular el VAN** y el periodo de recuperación.

**Paso 6. Poner rangos** a cada supuesto y simular. Informar valor esperado, caso malo y probabilidad de perder.

**Paso 7. Buscar beneficios repetidos** entre proyectos.

**Paso 8. Valorar un piloto.** Pagar poco por saber antes de pagar mucho por instalar.

**Paso 9. Revisar al año.** Lo prometido contra lo medido con encendido y apagado (tema 4.15).

## Ejemplo resuelto con números

**Cuánto vale una tonelada de cobre en concentrado.** Precio 9 000 US$/t, ley de concentrado 26 %, un punto de castigo, tratamiento 60, refinación 0,06 por libra y flete 90.

- Pagable por tonelada de concentrado: 0,25 · (9 000 − 132) = 2 217.
- Menos tratamiento y flete: 2 217 − 150 = 2 067.
- Por tonelada de cobre contenido: 2 067 / 0,26 = **7 950**.

**Cuánto vale cada mejora** en una planta de 2 500 t/h, 8 000 horas y ley de 0,60 %, que recibe 120 000 t de cobre al año:

- Un punto de recuperación: 1 200 t · 7 950 = **9,5 millones** al año.
- 1 % más de tonelaje: 200 000 t · (0,006 · 0,88 · 7 950 − 6,5) = **7,1 millones**, y solo si el molino es el límite.

**El VAN del control de flotación, a mano.** Sube 0,45 puntos: 4,29 millones al año. Con 75 % de uso, 3,22. Inversión 1,4 y operación 0,40.

| Año | Beneficio | Menos operación | Factor al 10 % | Valor hoy |
|---|---|---|---|---|
| 1 (arranque, 50 %) | 1,61 | 1,21 | 0,909 | 1,10 |
| 2 | 3,22 | 2,82 | 0,826 | 2,33 |
| 3 (cae 10 % por año) | 2,90 | 2,50 | 0,751 | 1,88 |
| 4 | 2,61 | 2,21 | 0,683 | 1,51 |
| 5 | 2,35 | 1,95 | 0,621 | 1,21 |

Suma 8,0 − 1,4 = **6,6 millones**.

**Tres propuestas y presupuesto para una:**

| Proyecto | VAN de la propuesta | VAN esperado | Caso malo (P10) | Pierde dinero |
|---|---|---|---|---|
| Recomendador de molienda | 38,1 | **7,4** | −2,5 | 18 % |
| Predictivo de la chancadora | 37,6 | **−0,8** | −2,1 | **78 %** |
| Control de flotación | 26,0 | 6,7 | −0,3 | 11 % |

- La propuesta del predictivo cobra 120 horas de parada al margen del molino. Pero hay pila: solo entre 3 % y 20 % de esas horas llegaban a faltarle mineral al molino.
- Las tres propuestas suponen uso total desde el primer día y ninguna degradación.

**¿Y si primero se paga un piloto de 0,25 millones?**

| Proyecto | VAN esperado con piloto | Pierde dinero |
|---|---|---|
| Recomendador de molienda | **7,6** | 7 % |
| Control de flotación | 6,7 | 6 % |

El piloto se paga solo: baja el riesgo de perder del recomendador de 18 % a 7 % sin costar valor esperado. Recomendación: piloto del recomendador, con la regla de continuar escrita antes de empezar.

**Qué mueve el resultado** del control de flotación (6,6 en el caso base): los puntos de recuperación lo llevan de −0,2 a 13,4; el precio del cobre, de 4,8 a 8,8; el uso por los operadores, de 4,5 a 8,5. Conviene gastar en medir bien el primero.

**Contar dos veces.** Molienda promete 1 584 t más de cobre y flotación 960. Suman 2 544. Juntas dan **1 828**, porque más carga deja menos tiempo en las celdas. Quien suma las láminas infla 39 %.

## En Python

```python
import numpy as np
rng = np.random.default_rng(9); S = 40_000; TASA = .10
# ---------- cuánto vale una tonelada de cobre en el concentrado (supuestos: cambia por los tuyos) ----------
def neto(precio, ley=.26, castigo=.01, tc=60., rc=.06, flete=90.):    # US$ por t de cobre contenido
    pagable = ley - castigo; return (pagable*(precio - rc*2204.6) - tc - flete)/ley
TPH, HORAS, LEY, REC, VAR = 2500, 8000, .006, .88, 6.5                # VAR: minar y moler una tonelada más, US$
cu = TPH*HORAS*LEY; print(f"cobre que entra {cu:,.0f} t/año; neto por t de cobre US$ {neto(9000):,.0f}")
margen = LEY*REC*neto(9000) - VAR; punto = cu*.01*neto(9000)/1e6; ton1 = TPH*HORAS*.01*margen/1e6
print(f"un punto más de recuperación: {punto:.1f} millones al año")
print(f"1 % más de tonelaje, si el molino es el límite: {ton1:.1f} millones al año")
# ---------- tres proyectos. dice: beneficio anual que promete la propuesta, en millones de US$ ----------
f = neto(rng.lognormal(np.log(9000), .15, S))/neto(9000); uso = rng.beta(9, 3, S)    # precio y uso (media 75 %)
P = {"recomendador de molienda": dict(capex=.9, opex=.35, cae=.10, dice=1.5*ton1,      # efecto en % de tonelaje
        e=rng.normal(1.0, .8, S), vale=ton1*rng.uniform(.4, .8, S)),   # el molino limita parte de las horas
     "predictivo de la chancadora": dict(capex=1.6, opex=.30, cae=.05, dice=120*TPH*margen/1e6,
        e=rng.normal(80, 25, S), vale=TPH*margen/1e6*rng.uniform(.03, .20, S)),        # hay pila: casi no para
     "control de flotación": dict(capex=1.4, opex=.40, cae=.10, dice=.8*punto,         # efecto en puntos
        e=rng.normal(.45, .25, S), vale=punto)}
def van(b, p, uso, rampa=.5):                                       # rinde la mitad el primer año y luego decae
    t = np.arange(1, 6); u = np.where(t == 1, rampa, (1 - p["cae"])**(t - 2.))
    return ((np.multiply.outer(b*uso, u) - p["opex"])/(1 + TASA)**t).sum(-1) - p["capex"]
print("\nvalor actual neto a 5 años, en millones                                | con piloto")
print("                                     propuesta  esperado    P10    P90 pierde | esperado  pierde")
for n, p in P.items():
    ideal = sum((p["dice"] - p["opex"])/(1 + TASA)**t for t in range(1, 6)) - p["capex"]
    v = van(p["e"]*p["vale"]*f, p, uso); a, b = np.quantile(v, [.1, .9])
    s = p["e"] + rng.normal(0, .5*p["e"].std(), S); C = np.quantile(s, np.linspace(0, .99, 100))
    c = C[np.argmax([(v*(s > c)).mean() for c in C])]; w = v*(s > c) - .25      # el piloto cuesta 0,25
    print(f"{n:36s}{ideal:10.1f}{v.mean():10.1f}{a:7.1f}{b:7.1f}{(v < 0).mean():7.0%} |"
          f"{w.mean():9.1f}{((s > c) & (v < 0)).mean():8.0%}")
# ---------- qué mueve el resultado del control de flotación ----------
p = P["control de flotación"]; base = dict(e=.45, uso=.75, pr=9000., rampa=.5, cae=.10)
uno = lambda **c: (lambda q: float(van(np.array(q["e"]*cu*.01*neto(q["pr"])/1e6), {**p, "cae": q["cae"]},
                                       q["uso"], q["rampa"])))({**base, **c})
print(f"\ncontrol de flotación, caso base: {uno():.1f} millones")
R = {"puntos de recuperación": ("e", .13, .77), "precio del cobre": ("pr", 7400., 10900.),
     "uso por los operadores": ("uso", .58, .90), "degradación anual": ("cae", .30, 0.),
     "primer año": ("rampa", .2, .8)}
for n, (k, lo, hi) in R.items(): print(f"  {n:26s}{uno(**{k: lo}):6.1f} a {uno(**{k: hi}):5.1f}")
# ---------- contar dos veces: más carga deja menos tiempo en las celdas ----------
Cu = lambda t, r: TPH*HORAS*(1 + t)*LEY*(REC + r) - TPH*HORAS*LEY*REC
a, c, j = Cu(.015, 0), Cu(0, .008), Cu(.015, .008 - .006)
print(f"\ncobre extra: molienda {a:,.0f} t, flotación {c:,.0f} t, suma {a + c:,.0f} t; juntos {j:,.0f} t")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Adelantar no es crear.** Procesar hoy mineral que igual se iba a procesar en 15 años vale 1 − 1/1,10¹⁵ = 76 % de su margen. En una mina a la que le quedan 5 años, 38 %.
- **El mercado compra.** En cemento, más clínker no vale nada si no hay demanda. Vale el ahorro.
- **La tasa y el precio los fija finanzas.** Pregúntalos. No uses un precio que te convenga.
- **Impuestos y regalías.** Aquí no están. El VAN después de impuestos es menor.
- **Horas de personas «ahorradas».** Solo son dinero si baja una planilla, una hora extra o un contrato.

## Comparación con alternativas

| Medida | Responde | Límite |
|---|---|---|
| Ahorro anual | orden de magnitud | ignora inversión y riesgo |
| Periodo de recuperación | cuánto tarda | ignora lo que viene después |
| **VAN con simulación** | cuánto vale y cuánto se puede perder | exige rangos honestos |
| Costo por tonelada | comparar meses | puede bajar porque subió la ley |

## En minería y cemento

- **Cemento, por energía.** Bajar 30 kJ por kg de clínker en un millón de toneladas son 30 000 GJ. A 4 US$/GJ, 120 000 dólares al año. Subir 3 % la producción de un horno que limita, con 35 US$ de margen, son 1,05 millones. Casi siempre pesa más el volumen, si se vende.
- **Factor clínker.** Cementos Molins informa casi 2 % menos clínker por predecir la resistencia ([ONUDI, 2026](https://decarbonization.unido.org/wp-content/uploads/2026/05/2026514-ai-in-the-cement-industry.pdf), p. 22). Ese beneficio se mide con análisis de laboratorio, no con encuestas.
- **Qué piden los anuncios.** Diez de los 37 nombran costos, rentabilidad o caso de negocio, y uno de los peruanos lo pide como indispensable para dirigir una concentradora.

## En banca

Es el caso de un modelo de cobranza: valor de recuperar un sol antes, costo de gestión, uso por los asesores y un piloto con grupo de control. Cambia la unidad y no el método.

## Errores comunes

1. **Valorar horas de un equipo que no limita.**
2. **Usar el margen promedio** con costos fijos repartidos.
3. **Sumar beneficios de proyectos que compiten** por la misma tonelada.
4. **Olvidar la operación:** licencias, sensores y la persona que mantiene el modelo.
5. **Dar un solo número** sin probabilidad de perder.
6. **No volver a mirar.** Sin revisión posterior, la siguiente propuesta promete más.

## Práctica guiada

Evalúa tres proyectos con presupuesto para uno y recomienda.

1. Corre el código. Cambia el precio del cobre a 7 500. ¿Cambia el orden?
2. Quita la pila de la chancadora: que falte mineral entre 50 % y 90 % de las horas. ¿Cuánto vale ahora el predictivo?
3. Encarece el piloto a 1 millón. ¿Desde qué costo deja de convenir?
4. Reemplaza el control de flotación por un ahorro de energía de tu planta y arma su VAN a mano.
5. Escribe una página: recomendación, valor esperado, caso malo, tres supuestos que más pesan y qué se mide al año.

Quedó bien si finanzas puede cambiar tus supuestos y obtener su propio número.

## Preguntas de entrevista técnica

**1. ¿Cuánto vale una hora menos de parada?** Depende de si el equipo limita la producción. Si limita, toneladas por margen incremental. Si no, el ahorro de mantenimiento y nada más.

**2. ¿Qué diferencia hay entre margen promedio e incremental?** El promedio reparte costos fijos que no cambian con una tonelada más. Para decidir uso el incremental.

**3. ¿Cómo tratas un beneficio incierto?** Le pongo un rango con datos de pruebas, simulo y muestro valor esperado, P10 y probabilidad de perder. Si el rango es muy ancho, propongo un piloto.

**4. ¿Qué haces si dos áreas reclaman el mismo ahorro?** Mido el efecto conjunto y lo reparto con una regla acordada antes. Nunca sumo los dos.

## Dónde profundizar en tu cuaderno

- Las fuentes de este cuaderno no tratan evaluación económica de proyectos mineros, según sus títulos.
- Tus temas 2.8 (Monte Carlo), 4.15 (ahorro real), 12.39 (cuello de botella) y 11.7 (audiencias ejecutivas) son la base.
- Conviene agregar a Rudenno, *The Mining Valuation Handbook*, y a Sapag, *Preparación y evaluación de proyectos*.

## Comprueba que lo entendiste

1. Un sensor evita 40 horas al año de parada de una faja con dos días de pila. ¿Cuántas toneladas más produce la planta?
2. Un proyecto cuesta 2 millones y rinde 0,8 por año durante cinco años. Con 10 %, ¿conviene?
3. ¿Por qué un piloto puede valer dinero aunque salga mal?
