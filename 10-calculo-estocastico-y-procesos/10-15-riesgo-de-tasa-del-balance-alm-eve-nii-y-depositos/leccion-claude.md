# Riesgo de tasa del balance (ALM): ΔEVE, ΔNII y depósitos

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los parámetros regulatorios van marcados con [verificar].

## La idea en una frase

Un banco presta a plazos largos con dinero que le pueden pedir mañana. Si las tasas suben, sus activos valen menos y sus depósitos cuestan más. El ALM mide ese desajuste de dos formas: cuánto valor pierde el balance (ΔEVE) y cuánto margen pierde en el próximo año (ΔNII).

## Intuición

Alquilas un local por diez años a renta fija y lo financias con un préstamo cuya cuota cambia cada mes. Mientras la tasa está quieta, ganas la diferencia. Si la tasa se duplica, tu ingreso sigue igual y tu cuota no. Sin que nadie deje de pagarte, pierdes dinero.

Un banco es eso en grande. Los préstamos a tasa fija son el alquiler. Los depósitos son el préstamo que cambia. Con un matiz que lo hace interesante: la mayoría de los ahorristas no se mueve cuando sube la tasa. Legalmente pueden irse mañana, pero en la práctica se quedan años, y ese comportamiento protege al banco.

¿Cuánto protege? Nadie lo sabe con exactitud. Es un supuesto, y es el que más pesa en el resultado.

## Definición formal

- **Valor económico del patrimonio:** EVE(r) = Σ flujos de activos descontados − Σ flujos de pasivos descontados.
- **ΔEVE** = EVE(curva con choque) − EVE(curva actual). Mira toda la vida del balance.
- **ΔNII** = cambio del margen financiero en un horizonte corto, por lo general 12 meses.
- **Duración modificada:** Dm = −(1/V) · dV/dr. Un activo con Dm de 2,5 pierde cerca de 2,5 % por cada punto que sube la tasa.
- **Brecha de reprecio:** activos menos pasivos que cambian de tasa en cada plazo.
- **Depósitos sin vencimiento (NMD):** cuentas a la vista y de ahorro. Tres parámetros: parte estable, vida media y beta.
- **Beta:** cuánto de cada punto de subida del mercado se traslada al depositante.

Fuentes del riesgo: reprecio (plazos distintos), base (índices distintos que no se mueven juntos), forma de la curva y opciones (prepago, retiro).

## Desarrollo paso a paso

**Paso 1. Convertir el balance en flujos.** Cada partida se reparte en fechas: cuotas, vencimientos o próxima fecha de reprecio. Un crédito a tasa variable que se ajusta en 3 meses se trata como un flujo a 3 meses.

**Paso 2. Descontar y chocar.** Se calcula el valor con la curva actual y con la curva desplazada. La resta es ΔEVE. Con choques pequeños alcanza la aproximación:

ΔV ≈ −Dm · V · Δr + ½ · C · V · (Δr)²

**Paso 3. Probar varias formas.** Basilea prescribe seis choques: paralelo arriba y abajo, empinamiento, aplanamiento, y tasas cortas arriba y abajo. El tamaño depende de la moneda y se recalibró en 2024, con vigencia desde enero de 2026 [verificar los valores para el sol].

**Paso 4. Calcular ΔNII.** Para cada partida que cambia de tasa dentro del año:

ΔNII = Σ activos: saldo · Δr · (1 − t_rep) − Σ pasivos: saldo · beta · Δr · (1 − t_rep)

t_rep es la fracción del año que falta para el reprecio.

**Paso 5. Modelar los depósitos.**

1. Separa por tipo de cliente: personas, pymes, institucionales.
2. Estima la parte estable con la historia de saldos, quitando el crecimiento por clientes nuevos.
3. Estima la velocidad de salida con cosechas de cuentas, como si fuera supervivencia.
4. Estima la beta con regresión de la tasa pagada contra la de mercado, por separado en subidas y en bajadas: los bancos suben lento y bajan rápido.
5. Pon topes. La experiencia de tasas estables no enseña qué pasará en una subida fuerte.

**Paso 6. Modelar el prepago.** Si las tasas bajan, los clientes con tasa fija alta refinancian. El activo largo se acorta justo cuando te convenía que fuera largo.

**Paso 7. Comparar con límites.** Basilea considera atípico a un banco cuyo ΔEVE en el peor choque supera 15 % del capital de nivel 1. Cada banco fija además límites internos para ΔEVE y ΔNII.

**Paso 8. Cubrir.** Cambiar plazos (captar a más plazo, prestar variable) o usar swaps: pagar fijo y recibir variable acorta la duración del activo.

## Ejemplo resuelto con números

Balance en millones de soles, curva plana de 5 % y alza de 200 puntos:

| Partida | Condición | Valor a 5 % | Valor a 7 % | Cambio |
|---|---|---|---|---|
| Préstamos fijos, 600 | 9 %, 3 años | 665,36 | 631,49 | −33,87 |
| Préstamos variables, 300 | reprecian en 3 meses | 302,29 | 300,87 | −1,42 |
| Bonos, 100 | 5 %, 2 años | 100,00 | 96,38 | −3,62 |
| Depósitos a plazo, 400 | 5 %, 1 año | 400,00 | 392,52 | −7,48 |
| Ahorro, 400 | 60 % estable a 3 años | 382,21 | 374,13 | −8,08 |

- Los activos pierden 38,91. Los pasivos valen 15,56 menos, y eso favorece al banco.
- **ΔEVE = −38,91 + 15,56 = −23,35**, 11,7 % de un capital de 200.

**El supuesto que decide:**

| Tratamiento del ahorro | ΔEVE | % del capital |
|---|---|---|
| Se va mañana | −31,35 | −15,7 % |
| 60 % estable a 3 años | −23,35 | −11,7 % |
| 80 % estable a 5 años | −16,38 | −8,2 % |

El mismo balance queda por encima o por debajo del umbral de 15 % según lo que creas de los ahorristas.

**Margen a 12 meses.** Solo reprecian los préstamos variables (300, a los 3 meses) y el ahorro según su beta:

- Activos: 300 · 2 % · 0,75 = +4,50.
- Ahorro con beta de 30 %: 400 · 0,30 · 2 % = −2,40. **ΔNII = +2,10**.
- Con beta de 70 %: −5,60. **ΔNII = −1,10**.

El banco pierde valor económico y, a la vez, puede ganar margen el primer año. No es una contradicción: ΔNII mira doce meses y ΔEVE mira todo. Hacen falta las dos.

## En Python

```python
import numpy as np

curva, choque = 0.05, 0.02                              # curva plana al 5 % y alza de 200 puntos
vp = lambda flujos, r: sum(f / (1 + r) ** t for t, f in flujos)

def activos_pasivos(vida_nucleo=3, nucleo=0.6):
    fijo = [(1, 54), (2, 54), (3, 654)]                # 600 a tasa fija de 9 %, 3 años
    variable = [(0.25, 306)]                           # 300 a tasa variable, reprecia en 3 meses
    bonos = [(1, 5), (2, 105)]                         # 100 en bonos al 5 %, 2 años
    plazo = [(1, 420)]                                 # 400 en depósitos a plazo al 5 %, 1 año
    est = 400 * nucleo                                 # ahorro sin vencimiento: parte estable
    ahorro = [(0.01, 400 - est)] + [(k, est / vida_nucleo + 0.01 * est * (1 - (k - 1) / vida_nucleo))
                                    for k in range(1, vida_nucleo + 1)]
    return {"fijo": fijo, "variable": variable, "bonos": bonos}, {"plazo": plazo, "ahorro": ahorro}

def eve(r, **k):
    A, L = activos_pasivos(**k)
    return sum(vp(f, r) for f in A.values()) - sum(vp(f, r) for f in L.values())

A, L = activos_pasivos()
for d in (A, L):
    for n, f in d.items():
        antes, despues = vp(f, curva), vp(f, curva + choque)
        print(f"{n:9s} valor {antes:7.2f} -> {despues:7.2f}  cambio {despues - antes:7.2f}")
capital = 200
for nombre, k in (("base", {}), ("ahorro que se va mañana", {"nucleo": 0.0}),
                  ("ahorro estable a 5 años", {"vida_nucleo": 5, "nucleo": 0.8})):
    d = eve(curva + choque, **k) - eve(curva, **k)
    print(f"{nombre:25s} cambio en valor económico {d:7.2f} ({d / capital:.1%} del capital)")

# Margen financiero a 12 meses: solo cambia lo que reprecia
def cambio_nii(beta):
    return 300 * choque * (1 - 0.25) - 400 * beta * choque
for beta in (0.0, 0.3, 0.7):
    print(f"beta del ahorro {beta:.0%}: cambio en margen a 12 meses {cambio_nii(beta):+.2f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Curva plana y choque paralelo.** Son para aprender. Con la curva real, el aplanamiento puede doler más que el paralelo.
- **Balance estático o dinámico.** ΔEVE supone que lo que vence no se renueva. ΔNII suele suponer balance constante. Dilo siempre.
- **La beta es constante.** No lo es: crece con el nivel de tasas y con la competencia digital. Prueba 20 puntos más.
- **Los depósitos se quedan.** La salida puede ser de días si hay desconfianza. Eso ya no es riesgo de tasa sino de liquidez, y se mide aparte, pero los supuestos deben ser coherentes.
- **Tasas de descuento.** Descontar con curva libre de riesgo y dejar los márgenes comerciales en los flujos infla el EVE. Sé consistente entre flujos y tasa.

## Comparación con alternativas

| Medida | Responde | Limitación |
|---|---|---|
| Brecha de reprecio | ¿cuándo cambia de tasa cada cosa? | no ve valor ni opciones |
| Duración | sensibilidad a cambios pequeños | falla con saltos grandes y opciones |
| ΔEVE | pérdida de valor de largo plazo | depende de los NMD |
| ΔNII | efecto en resultados cercanos | no ve lo que pasa después del año |
| Simulación de curvas | distribución de resultados | necesita un modelo de tasas |

## En minería y cemento

Una empresa con deuda a tasa variable y contratos de venta a precio fijo tiene el mismo problema. La tabla de flujos y el choque de 200 puntos se hacen en una hoja y sirven para decidir cuánta deuda pasar a tasa fija.

## En banca

- **Comité ALCO.** Decide plazos, tasas pasivas y coberturas con ΔEVE, ΔNII y liquidez en la misma mesa.
- **Precio de transferencia.** Tesorería cobra y paga internamente una tasa por plazo, para que el riesgo quede en quien puede gestionarlo.
- **Validación.** Los puntos donde estos modelos suelen fallar: parte estable estimada con años de tasas bajas, betas sin separar subidas de bajadas, prepago sin incentivo de tasa, conciliación incompleta con el balance y falta de sensibilidad a los supuestos de comportamiento.
- **Moneda.** En Perú conviven soles y dólares. Cada moneda tiene su curva, su choque y sus depositantes. No los sumes sin mostrar el detalle.
- **Norma local.** La SBS tiene requerimientos propios para el riesgo de tasa del libro bancario [verificar la versión vigente y su relación con el estándar de Basilea].

## Errores comunes

1. **Tratar todos los depósitos a la vista como si vencieran mañana o como si nunca se fueran.** Los dos extremos dan un número cómodo para alguien.
2. **Mirar solo ΔNII.** Un banco puede mostrar buen margen este año y tener un hueco en el valor.
3. **Olvidar las opciones.** El prepago y los topes de tasa cambian la duración cuando la tasa se mueve.
4. **Estimar la beta con cuatro años de tasas quietas.**
5. **Usar el capital contable de otra fecha** para comparar con el límite.
6. **Sumar monedas** y dejar que se compensen en el papel.

## Práctica guiada

Mide ΔEVE y ΔNII de un balance de seis partidas ante un choque paralelo de 200 puntos.

1. Parte del código y agrega hipotecas a 15 años con cuota constante.
2. Reemplaza la curva plana por una creciente de 4 % a 1 año hasta 6,5 % a 15 años.
3. Calcula los dos indicadores con alza y baja de 200 puntos.
4. Agrega prepago: 6 % anual en condiciones normales y 15 % si la tasa baja 200 puntos. ¿Qué pasa con la ganancia que esperabas al bajar las tasas?
5. Haz una tabla de sensibilidad con parte estable (40, 60 y 80 %) y vida media (2, 3 y 5 años).
6. Propón una cobertura con un swap a 3 años y calcula el monto que baja ΔEVE a 5 % del capital.

Quedó bien si puedes explicar por qué el alza y la baja no dan cambios simétricos.

## Preguntas de entrevista técnica

**1. ¿Puede subir el margen y caer el valor económico a la vez?** Sí. Si los activos variables reprecian antes que los depósitos, el primer año mejora. El activo fijo largo pierde valor de inmediato, y eso se ve en ΔEVE.

**2. ¿Cómo validarías la parte estable de los depósitos?** Reproduzco la estimación, la separo por segmento, la pruebo en periodos de subida de tasas, comparo con cosechas de cuentas y muestro cómo cambia ΔEVE con valores alternativos.

**3. ¿Qué es la beta y por qué es asimétrica?** Es el traslado de la tasa de mercado al depositante. Los bancos tardan en subir lo que pagan y bajan rápido. Con una sola beta se mide mal una de las dos direcciones.

**4. ¿Qué swap contratas si te duele el alza de tasas?** Uno en que pagas fijo y recibes variable. Convierte parte del activo fijo en variable y acorta su duración.

## Dónde profundizar en tu cuaderno

- Tu tema 10.7 (Ornstein-Uhlenbeck) y el nuevo 10.13 (modelos de tasas) sirven para simular curvas.
- *163 - Stochastic Processes (2011) - Richard F. Bass*: por su título, para la base matemática.
- Conviene agregar el estándar del Comité de Basilea, *Interest rate risk in the banking book* (BCBS 368, 2016), y su recalibración de choques (BCBS 578, 2024).

## Comprueba que lo entendiste

1. Calcula ΔEVE del ejemplo si la mitad de los préstamos fijos pasara a tasa variable con reprecio a 3 meses. Usa los valores de la tabla.
2. ¿Con qué beta del ahorro el ΔNII del ejemplo es cero?
3. El área comercial dice que el ahorro es 95 % estable porque el saldo total nunca bajó. ¿Qué dato le pides para discutirlo?
