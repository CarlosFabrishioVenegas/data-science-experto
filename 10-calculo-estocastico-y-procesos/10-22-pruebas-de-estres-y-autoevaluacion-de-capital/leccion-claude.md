# Pruebas de estrés y autoevaluación de capital

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Lo normativo lleva enlace o la marca [verificar].

## La idea en una frase

Una prueba de estrés responde una sola pregunta: si vienen tres años malos, ¿el banco sigue en pie sin pedir ayuda? Todo lo demás, modelos, tablas y láminas, existe para que esa respuesta sea creíble.

## Intuición

Antes de un viaje largo por la sierra revisas el tanque. No lo haces pensando en el camino normal. Piensas en el desvío, en la lluvia y en el grifo cerrado de noche.

Y haces la pregunta al revés: con lo que tengo, ¿hasta dónde llego? Si la respuesta es «quedo botado con un desvío de 40 km», ya sabes cuánta gasolina extra llevar.

Un banco hace lo mismo con su capital. El camino normal es el escenario base. El desvío es el estrés. La pregunta al revés se llama prueba inversa y suele enseñar más que las otras dos.

## Definición formal

- **Escenario:** trayectoria de variables macro, año por año. No es un pronóstico: es algo adverso y posible.
- **Modelos satélite:** traducen la macro en PD y LGD (tema 9.11).
- **Ratio de capital:** capital / activos ponderados por riesgo (tema 10.21).
- **Balance estático:** el banco mantiene tamaño y mezcla. **Dinámico:** el crédito crece o se encoge con la economía.
- **Prueba inversa:** se fija el resultado, por ejemplo llegar al mínimo de capital, y se busca el escenario que lo produce.
- **Objetivo interno:** el nivel que el directorio quiere conservar aun en estrés, por encima del mínimo.

**Qué pide la SBS.** La [Resolución N.° 02387-2026](https://www.infobae.com/peru/2026/09/30/sbs-exigira-a-bancos-cajas-y-financieras-demostrar-desde-2027-si-tienen-capital-suficiente-para-resistir-tres-anos-de-crisis/), vigente desde el 1 de diciembre de 2026, exige una autoevaluación de patrimonio al menos anual. Mira tres años y usa un escenario base, uno de estrés y uno de estrés severo. La SBS publica cada diciembre sus proyecciones de referencia, y el informe aprobado por el directorio se envía en abril. El primero toca en abril de 2027 [verificar el texto oficial].

## Desarrollo paso a paso

**Paso 1. Escenarios.** Tres trayectorias coherentes: si cae el PBI, sube el desempleo y la política monetaria reacciona. Un escenario que mueve una sola variable no existe en la vida real.

**Paso 2. De la macro a la PD.** Por cartera, en logit:

logit(PDₜ) = logit(PD₀) + b₁·(PBIₜ − 3 %) + b₂·(desempleoₜ − 6,5 %)

**Paso 3. LGD.** En crisis se recupera menos: hay más remates y menos compradores.

**Paso 4. Provisiones.** Gasto del año = pérdida de los que caen + cambio en lo provisionado para los que siguen vigentes.

**Paso 5. Margen.** Los que caen dejan de pagar interés, el fondeo se encarece y se originan menos créditos.

**Paso 6. Capital.** Capital del año anterior + resultado − impuestos y dividendos si hubo ganancia.

**Paso 7. Activos ponderados.** Bajan si la cartera se encoge y suben si la calidad empeora.

**Paso 8. Comparar** el punto más bajo de los tres años con el mínimo y con el objetivo.

**Paso 9. Prueba inversa y medidas.** ¿Qué choque agota la holgura? ¿Qué haría el banco, cuánto capital da cada medida y en cuántos meses?

## Ejemplo resuelto con números

**Una cartera a mano.** Consumo, 350 millones, PD de 6 % y LGD de 60 %. Primer año severo: PBI de −4,5 % y desempleo de 9,8 %.

- logit(6 %) = −2,752. Se suma 0,055 · 7,5 = 0,413 y 0,08 · 3,3 = 0,264. Da −2,075.
- PD = **11,15 %**. LGD = 60 % · (1 + 0,03 · 7,5) = 73,5 %.
- Pérdida: 350 · 11,15 % · 73,5 % = **28,7 millones**. En un año normal serían 12,6.

**El banco completo.** 1 000 millones de cartera, 95 de capital, ratio inicial de 12,7 %:

| Escenario | Año | PD media | Provisiones | Resultado | Capital | Ratio |
|---|---|---|---|---|---|---|
| Base | 1 | 3,2 % | 17,2 | 30,0 | 105,5 | 13,2 % |
| Base | 3 | 3,1 % | 17,6 | 35,4 | 129,3 | 14,7 % |
| Estrés | 1 | 4,0 % | 27,3 | 15,4 | 100,4 | 13,2 % |
| Severo | 1 | 6,1 % | **55,3** | **−22,0** | 73,0 | **10,8 %** |
| Severo | 2 | 4,8 % | 11,5 | 17,0 | 79,0 | 12,0 % |
| Severo | 3 | 3,9 % | 11,8 | 16,7 | 84,8 | 12,6 % |

Dos detalles que confunden:

- El segundo año severo provisiona **menos** que el base. No es que mejore: gran parte de la pérdida ya se reconoció el año anterior.
- El capital baja de 95 a 73 (−23 %) y el ratio, de 12,7 % a 10,8 %. El ratio cae menos porque la cartera también se encogió.

**El error típico, en números.** El mismo escenario severo, moviendo cada vez más cosas:

| Qué se mueve | Ratio mínimo | Resultado de tres años |
|---|---|---|
| Solo la PD | 11,8 % | 54,3 |
| PD y LGD | 10,1 % | 44,6 |
| PD, LGD y margen | **8,7 %** | 28,8 |
| Todo, y además se presta menos | 10,8 % | **11,7** |

Quien mueve solo la mora informa 11,8 % y duerme tranquilo. Con LGD y margen, el banco rompe el mínimo de 10 %.

La última fila merece una pausa. El ratio **mejora** de 8,7 % a 10,8 % porque el banco dejó de prestar, y el resultado es el peor de todos. Encogerse salva el ratio y daña el negocio. Muchos supervisores piden balance estático justo para que nadie se apoye en eso [verificar qué pide tu norma].

**Prueba inversa.** El ratio toca 10 % con 110 % del choque severo: PBI de −5,3 %, desempleo de 10,8 % y PD media de 6,5 %. La pregunta para el directorio es si eso les parece imposible. En 2020 el PBI peruano cayó más que eso.

**¿Cuánto capital hace falta?** Cada 5 millones suben el mínimo del severo unos 0,7 puntos. Si el objetivo interno en estrés es 11,5 %, faltan 5 millones.

**Un choque por sector.** 60 millones en agro del norte. Con un Niño fuerte la PD pasa de 3 % a 12 % y la LGD de 45 % a 55 %:

60 · (12 % · 55 % − 3 % · 45 %) = **3,2 millones** adicionales, unos 0,5 puntos de ratio. El promedio nacional no lo habría mostrado.

## En Python

```python
import numpy as np
from scipy.optimize import brentq
# ---------- un banco con 1 000 millones de cartera: empresas, consumo e hipotecas ----------
S0, PD0, LGD0 = np.array([400., 350., 250.]), np.array([.020, .060, .012]), np.array([.45, .60, .20])
PESO, TASA = np.array([1.0, .75, .35]), np.array([.090, .240, .085])      # ponderador de capital y tasa activa
FONDEO, GASTOS, COMISIONES, CAPITAL0, MINIMO = .045, 52., 6., 95., .10
B_PBI, B_DES = np.array([-.08, -.055, -.05]), np.array([.04, .08, .09])   # del modelo satélite, sobre el logit
ESC = {"base":          ([3.0, 3.1, 3.2],  [6.5, 6.4, 6.3]),              # PBI y desempleo de tres años, en %
       "estrés":        ([0.5, 1.0, 2.5],  [7.6, 8.0, 7.4]),
       "estrés severo": ([-4.5, 0.5, 2.5], [9.8, 10.4, 9.0])}
def proyecta(pbi, des, lgd=True, margen=True, volumen=True, k=1.0):       # k agranda o achica el choque
    S, C, prov0, R = S0.copy(), CAPITAL0, (S0*PD0*LGD0).sum(), []
    for g, u in zip(3 + k*(np.array(pbi) - 3), 6.5 + k*(np.array(des) - 6.5)):
        z = np.log(PD0/(1 - PD0)) + B_PBI*(g - 3) + B_DES*(u - 6.5); PD = 1/(1 + np.exp(-z))
        golpe = max(3 - g, 0); L = LGD0*(1 + .03*golpe*lgd); cae = S*PD; pierde = (cae*L).sum()
        ingreso = (S*(TASA - FONDEO - .0015*golpe*margen) - .5*cae*TASA).sum()   # lo que cae no paga interés
        S = (S - cae)*(1 + (.02 + .02*g if volumen else .08)); prov = (S*PD*L).sum()
        gasto_prov = pierde + prov - prov0; prov0 = prov; util = ingreso + COMISIONES - GASTOS - gasto_prov
        C += .5*.70*util if util > 0 else util                       # si gana, paga impuesto y reparte la mitad
        rwa = (S*PESO).sum() + (cae*(1 - L)).sum(); R.append([PD@S0/S0.sum(), gasto_prov, util, C, rwa, C/rwa])
    return np.array(R)
print(f"ratio inicial {CAPITAL0/(S0@PESO):.1%}; mínimo {MINIMO:.0%}")
print(f"{'escenario':15s}año  PD media  provisiones  resultado  capital  ponderados  ratio")
for q, e in ESC.items():
    for a, r in enumerate(proyecta(*e), 1):
        print(f"{q:15s}{a:3d}{r[0]:10.1%}{r[1]:13.1f}{r[2]:11.1f}{r[3]:9.1f}{r[4]:12.1f}{r[5]:7.1%}")

# ---------- ¿y si solo se mueve la mora? ----------
sev = ESC["estrés severo"]; ini = CAPITAL0/(S0@PESO)
for q, o in [("solo la PD", dict(lgd=False, margen=False, volumen=False)),
             ("PD y LGD", dict(margen=False, volumen=False)), ("PD, LGD y margen", dict(volumen=False)),
             ("todo, con menos crédito nuevo", {})]:
    r = proyecta(*sev, **o)
    print(f"{q:30s} ratio mínimo {r[:, 5].min():.1%}, resultado de 3 años {r[:, 2].sum():.1f}")
# ---------- prueba inversa: qué tamaño de choque lleva el ratio al mínimo ----------
k = brentq(lambda k: proyecta(*sev, k=k)[:, 5].min() - MINIMO, .1, 1.5); r = proyecta(*sev, k=k)
print(f"\nel ratio toca {MINIMO:.0%} con {k:.0%} del choque severo: PBI de {3 + k*(sev[0][0] - 3):.1f} %, "
      f"desempleo de {6.5 + k*(sev[1][1] - 6.5):.1f} % y PD media de {r[0, 0]:.1%}")
for m in (5, 10, 15):
    CAPITAL0 = 95. + m; print(f"con {m} millones más, el mínimo del severo es {proyecta(*sev)[:, 5].min():.1%}")
# ---------- a mano: consumo en el primer año severo ----------
z = np.log(.06/.94) - .055*(-7.5) + .08*3.3; pd1, l1 = 1/(1 + np.exp(-z)), .60*(1 + .03*7.5)
print(f"consumo: logit {z:.3f}, PD {pd1:.2%}, LGD {l1:.1%}, pérdida {350*pd1*l1:.1f} millones")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Sensibilidades estimadas con pocos trimestres.** Con 40 datos, el coeficiente del PBI trae un intervalo ancho. Corre la prueba con el extremo desfavorable.
- **Extrapolar.** Un modelo que nunca vio un PBI de −4,5 % está adivinando. Compara con lo que ocurrió en 2020 en tu propia cartera y en la del sistema.
- **2020 tampoco es un año limpio.** Hubo reprogramaciones y créditos con garantía del Estado. La mora observada quedó por debajo de la real.
- **Resultados que se mueven con retraso.** Si la mora máxima llega en el año 2, un horizonte de un año no la ve.
- **Todo en verde.** Si el severo no consume capital, el escenario no era severo o falta un canal.

## Comparación con alternativas

| Ejercicio | Pregunta | Resultado |
|---|---|---|
| Sensibilidad | ¿y si la PD sube 50 %? | un número rápido |
| **Escenarios** | ¿y si pasa esto durante tres años? | trayectoria de capital |
| Prueba inversa | ¿qué me lleva al mínimo? | un escenario |
| Capital económico (10.23) | ¿cuánto pierdo 1 de cada 1 000 años? | un cuantil, sin historia detrás |

## En minería y cemento

Un plan de mina se prueba con precio del cobre a la mitad, ley 10 % menor y 60 días sin agua. Las mismas reglas valen aquí: mover varias cosas a la vez, mirar la caja año por año y preguntar qué precio agota el efectivo. Esa última cifra es la que el directorio recuerda.

## En banca

- **Quién usa el resultado.** Dividendos, apetito de riesgo, metas de crecimiento y plan de capital. Una prueba que no cambia ninguna decisión fue un trámite.
- **Validación.** Revisa la coherencia del escenario, el rango de los datos con que se estimó cada modelo y la conciliación del año cero con los estados financieros. Si el año cero no cuadra, no sigas.
- **Informe.** Una página: ratio mínimo por escenario, qué lo explica, choque que agota la holgura, medidas con monto y plazo.

## Errores comunes

1. **Mover solo la mora** y dejar igual la LGD, el margen y el crecimiento.
2. **Contar como fortaleza** un ratio que mejora porque el banco se encoge.
3. **Suavizar el escenario** hasta que el resultado pase.
4. **Mostrar solo el año 3,** cuando el punto más bajo fue el año 1.
5. **Medidas imposibles:** «se emitirán acciones» en plena crisis.
6. **Usar una PD de largo plazo** (tema 10.20) que por definición no reacciona al escenario.

## Práctica guiada

Proyecta tres años el ratio de capital de un banco pequeño en tres escenarios y halla la mora que lo lleva al mínimo.

1. Corre el código. Duplica la participación de consumo y repite. ¿Qué pasa con el ratio mínimo?
2. Haz que el desempleo máximo llegue en el año 2 y no en el 1. ¿Cambia el punto más bajo?
3. Agrega el choque del agro del norte al escenario de estrés.
4. Calcula cuánto capital aporta suspender dividendos en el escenario base.
5. Escribe la página para el directorio con cuatro números y una recomendación.

Quedó bien si un director puede decir qué haría distinto después de leerla.

## Preguntas de entrevista técnica

**1. ¿Qué diferencia hay entre un escenario adverso y un pronóstico?** El pronóstico dice lo más probable. El adverso es algo malo y posible, elegido para probar resistencia.

**2. ¿Qué es una prueba inversa?** Partir del resultado que no quieres y buscar el choque que lo causa. Sirve para juzgar si ese choque es creíble.

**3. El ratio sube durante el estrés. ¿Es buena noticia?** Reviso si subió el capital o si bajaron los activos ponderados. Si es lo segundo, el banco encogió.

**4. ¿Cómo validas un modelo satélite usado fuera de su rango?** Comparo con episodios reales, propios o de otros países, uso el extremo del intervalo y documento un ajuste si el modelo se queda corto.

## Dónde profundizar en tu cuaderno

- Los libros de tu cuaderno 10 no tratan pruebas de estrés bancarias, según sus títulos.
- Tus temas 9.11 (escenarios), 9.5 (variables exógenas), 10.10 (capital) y 10.21 (activos ponderados) son la base.
- Conviene agregar la Resolución SBS N.° 02387-2026, el documento *Stress testing principles* del Comité de Basilea y a Siddique y Hasan, *Stress Testing: Approaches, Methods and Applications*.

## Comprueba que lo entendiste

1. Hipotecas: 250 millones, PD de 1,2 % que sube a 2,3 % y LGD de 20 % que sube a 24,5 %. ¿Cuánta pérdida adicional hay en el año?
2. ¿Por qué el segundo año del severo tiene menos provisiones que el base?
3. Un banco presenta 11,8 % como ratio mínimo. ¿Qué tres preguntas le haces antes de creerle?
