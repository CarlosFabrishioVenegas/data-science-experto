# Etapas NIIF 9: aumento del riesgo, curvas y ajustes

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los puntos de la norma llevan la marca [verificar]. Supone que ya viste la fórmula de la pérdida esperada (tema 10.9).

## La idea en una frase

Un crédito no pasa a la etapa 2 por ser riesgoso, sino por haberse vuelto más riesgoso que el día en que se aprobó. Definir ese «más» es la decisión que más mueve una provisión y la que más preguntas recibe.

## Intuición

Dos camiones entran al taller. Uno se compró usado y siempre hizo ruido; su precio ya lo reflejaba. El otro se compró nuevo y ayer empezó a sonar. Hoy los dos suenan igual. ¿Cuál te preocupa?

El segundo. El ruido del primero ya estaba pagado. El del segundo es una noticia.

La NIIF 9 mira noticias. A un cliente de riesgo alto le cobraste una tasa alta y la pérdida esperada ya venía en el precio. Al que nació muy bueno y se deterioró le cobraste poco, y ahora esa tasa no alcanza. Por eso la etapa 2 compara a cada crédito con su propio origen y no con un nivel fijo.

## Definición formal

**Aumento significativo del riesgo.** Se compara la PD por el resto de la vida del crédito, vista hoy, con la que se esperaba para ese mismo tramo el día del desembolso:

razón = PD restante hoy / PD restante esperada en el origen

Un criterio habitual pide las dos cosas:

- **relativa:** razón mayor que k, por ejemplo 2;
- **absoluta:** diferencia mayor que un mínimo, por ejemplo 1 punto. Sin ella, pasar de 0,1 % a 0,25 % mandaría a etapa 2 a tus mejores clientes.

**Respaldo.** Más de 30 días de atraso indican aumento significativo, salvo que lo refutes con evidencia [verificar]. Es una red de seguridad, no el criterio principal.

**Provisión:** etapa 1, pérdida de 12 meses; etapas 2 y 3, pérdida de toda la vida.

**Ajuste posterior** (*overlay*): monto que se suma fuera del modelo por algo que el modelo no ve. Lleva sustento, cálculo, responsable y fecha de salida.

## Desarrollo paso a paso

**Paso 1. Guardar el origen.** Necesitas la curva de PD con la que nació cada crédito. Si no se guardó, hay que reconstruirla con el modelo y los datos de esa fecha, y decirlo.

**Paso 2. Comparar tramos iguales.** Un crédito de 60 meses en el mes 20 se compara con lo que se esperaba en el origen para los meses 21 a 60, no con la PD de toda la vida.

**Paso 3. Elegir k y el mínimo con evidencia.** Prueba varios umbrales y mira tres cosas:

1. tamaño de la etapa 2;
2. qué parte de los defaults pasó antes por ella;
3. qué parte de la etapa 2 cayó de verdad.

**Paso 4. El regreso.** Al mejorar, el crédito vuelve a etapa 1 después de un periodo de prueba, por ejemplo tres meses seguidos por debajo del umbral. Sin eso, entra y sale cada mes.

**Paso 5. La vida del producto.** En un préstamo es el plazo, acortado por el prepago. En una tarjeta no hay plazo: se usa el tiempo que el banco sigue expuesto, medido en su historia (cierre, bloqueo o default).

**Paso 6. Escenarios.** Se recalcula todo en cada escenario, **incluida la etapa**, y se promedian las provisiones con sus pesos. Si la etapa queda fija, se pierde buena parte del efecto.

**Paso 7. Ajustes.** Solo después de comprobar que el modelo no lo recoge, para no contarlo dos veces.

**Paso 8. Explicar el movimiento.** Cada mes: provisión inicial, traslados entre etapas, cambios de parámetros, créditos nuevos, pagos, castigos y provisión final. Un cuadro que no cierra revela más que cualquier métrica.

## Ejemplo resuelto con números

**Dos clientes a mano,** con razón mayor que 2 y diferencia mayor que 1 punto:

| Cliente | PD en el origen | PD hoy | Razón | Diferencia | Etapa |
|---|---|---|---|---|---|
| A | 1,0 % | 2,6 % | 2,60 | 1,6 puntos | **2** |
| B | 9,0 % | 10,5 % | 1,17 | 1,5 puntos | 1 |

B tiene cuatro veces el riesgo de A y se queda en etapa 1. Suele sorprender a todo el mundo la primera vez.

**Una cartera de 10 000 créditos a 60 meses.** Al 12 % le ocurrió algo que multiplicó su riesgo. Todo en etapa 1 serían S/ 5,40 MM; todo en etapa 2, S/ 8,09 MM.

| Criterio | Etapa 2 | Provisión S/ MM | Avisa antes del default | De la etapa 2, cae en 12 meses |
|---|---|---|---|---|
| Solo 30 días de atraso | 1,7 % | 5,47 | 4 % | 22 % |
| Razón 1,5 y 1 punto | 23,0 % | 6,33 | 42 % | 17 % |
| **Razón 2 y 1 punto** | 13,5 % | 6,01 | 32 % | 23 % |
| Razón 3 y 1 punto | 8,6 % | 5,81 | 22 % | 25 % |
| Nivel fijo de PD, mismo tamaño | 13,5 % | 6,38 | **43 %** | **31 %** |

Lo que enseña:

- **El respaldo solo llega tarde.** Avisa del 4 % de los defaults. Una etapa 2 que sale casi toda de los 30 días es un hallazgo.
- **Bajar k de 3 a 1,5** casi triplica la etapa 2 y sube la provisión 9 %. Se detectan más casos y también más falsas alarmas.
- **El nivel fijo predice mejor.** Es incómodo y es verdad: quien tiene más PD cae más. Pero 21 % de esos créditos no había empeorado nada; ya nacieron así. Con el criterio relativo son 5 %, los que entran por el respaldo de 30 días. La norma no pregunta quién va a caer, sino quién cambió. Si eliges k solo por cuántos defaults captura, terminarás con el criterio equivocado.

**Tres escenarios,** recalculando la etapa en cada uno:

| Escenario | Peso | Etapa 2 | Provisión S/ MM |
|---|---|---|---|
| Favorable | 25 % | 10,4 % | 4,54 |
| Base | 50 % | 13,5 % | 6,01 |
| Adverso | 25 % | 43,9 % | 12,11 |
| **Ponderada** | | | **7,17** |

En el adverso la PD sube 90 % y la provisión se duplica, porque los créditos además cambian de etapa. Usar solo el escenario base dejaría 1,16 millones sin reconocer, 16 % menos.

**Un ajuste posterior.** Sequía en una región con S/ 12 MM en etapa 1. El modelo no conoce el clima. La PD de 12 meses es 4 % y el equipo sustenta, con la sequía anterior, que sube a la mitad más:

12 000 000 · (4 % · 0,5) · 60 % = **S/ 144 000**

Sale cuando los datos de pago de la campaña ya muestren el efecto, y a más tardar en dos trimestres.

## En Python

```python
import numpy as np
rng = np.random.default_rng(3); n, PLAZO, LGD = 10_000, 60, .60
CURVA = np.arange(1, PLAZO + 1)/12; CURVA = CURVA*np.exp(1 - CURVA); CURVA /= CURVA.mean()  # riesgo según edad

def pd_restante(nivel, edad, meses=PLAZO):      # PD de aquí al final o a 12 meses; prepago de 1,2 % al mes
    t = edad[:, None] + np.arange(PLAZO); ok = (t < PLAZO) & (np.arange(PLAZO) < meses)
    h = np.where(ok, nivel[:, None]*CURVA[np.minimum(t, PLAZO - 1)], 0).clip(0, .9)
    vivo = np.cumprod(np.c_[np.ones(len(h)), (1 - h[:, :-1])*0.988], 1); return (vivo*h).sum(1)

# ---------- cartera: riesgo al nacer, deterioro y lo que el banco alcanza a ver ----------
h0 = np.exp(rng.normal(np.log(.0035), .75, n)).clip(.0004, .03); edad = rng.integers(3, 30, n)
golpe = rng.random(n) < .12                                              # a 12 % le cambió la vida
real = h0*np.exp(rng.normal(0, .25, n) + golpe*rng.normal(1.5, .4, n))
vista = real*np.exp(rng.normal(0, .30, n)); atraso30 = rng.random(n) < np.clip(real*2.2, 0, .5)
saldo = np.exp(rng.normal(9.2, .6, n))*(1 - edad/PLAZO)
hoy, origen = pd_restante(vista, edad), pd_restante(h0, edad)
futuro = rng.random(n) < pd_restante(real, edad, 12)                     # quién cae de verdad en 12 meses
pe12, pevida = LGD*pd_restante(vista, edad, 12)*saldo, LGD*hoy*saldo*.90 # 0,90: descuento medio

def mide(nom, e2):
    print(f"{nom:36s} etapa 2 {e2.mean():5.1%}  provisión S/ {np.where(e2, pevida, pe12).sum()/1e6:.2f} MM  "
          f"avisa {e2[futuro].mean():3.0%} de los defaults  caen {futuro[e2].mean():3.0%}")
def relativo(k, h=hoy): return ((h/origen > k) & (h - origen > .01)) | atraso30
print(f"todos en etapa 1: S/ {pe12.sum()/1e6:.2f} MM; todos en etapa 2: S/ {pevida.sum()/1e6:.2f} MM")
mide("solo 30 días de atraso", atraso30)
for k in (1.5, 2.0, 3.0): mide(f"PD × {k:.1f} y +1 punto, o 30 días", relativo(k))
e2 = relativo(2.0); fijo = hoy > np.quantile(hoy, 1 - e2.mean()); mide("nivel fijo de PD, mismo tamaño", fijo)
print(f"en etapa 2 sin haber empeorado: nivel fijo {np.mean((hoy/origen)[fijo] < 1.2):.0%}, "
      f"relativo {np.mean((hoy/origen)[e2] < 1.2):.0%}")

# ---------- tres escenarios: el promedio de las provisiones no es la provisión del promedio ----------
ESC = {"favorable": (.25, .75), "base": (.50, 1.0), "adverso": (.25, 1.9)}
def provision(m):                                       # m multiplica la PD; la LGD también se mueve
    v = vista*m; h = pd_restante(v, edad); s2 = relativo(2.0, h); lgd = LGD*(1 + .12*(m - 1))
    return (np.where(s2, h*.90, pd_restante(v, edad, 12))*lgd*saldo).sum()/1e6, s2.mean()
R = {k: provision(m) for k, (w, m) in ESC.items()}; medio = sum(w*m for w, m in ESC.values())
for k, (p, s) in R.items(): print(f"{k:10s} peso {ESC[k][0]:.0%}  etapa 2 {s:5.1%}  provisión S/ {p:.2f} MM")
print(f"ponderada S/ {sum(ESC[k][0]*R[k][0] for k in ESC):.2f} MM; con el multiplicador medio ({medio:.2f}) "
      f"S/ {provision(medio)[0]:.2f} MM; solo base S/ {R['base'][0]:.2f} MM")
# ---------- a mano: dos clientes ----------
for q, (o, h) in {"A": (.010, .026), "B": (.090, .105)}.items():
    print(f"cliente {q}: origen {o:.1%}, hoy {h:.1%}, razón {h/o:.2f}, sube {100*(h - o):.1f} puntos → etapa "
          f"{2 if h/o > 2 and h - o > .01 else 1}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La PD vista tiene ruido.** Con una PD ruidosa, algunos créditos cruzan el umbral sin haber cambiado. Mide cuántos entran y salen en menos de tres meses.
- **Créditos ya pagados casi del todo.** Con dos cuotas por delante, la razón se dispara con muy poco dinero en juego. La diferencia mínima lo controla.
- **Todos los créditos se deterioran a la vez.** En una recesión, el riesgo sube para toda la cartera sin que un cliente en particular dé señales. La norma permite evaluar por grupos [verificar].
- **Cambio de modelo.** Si estrenas un modelo, la PD de hoy y la del origen dejan de ser comparables. Recalcula el origen con el modelo nuevo.
- **Ajustes eternos.** Un ajuste que lleva seis trimestres ya no es un ajuste: es un modelo que falta.

## Comparación con alternativas

| Criterio para la etapa 2 | A favor | En contra |
|---|---|---|
| **Razón de PD y mínimo absoluto** | responde a lo que pide la norma | exige guardar el origen |
| Caída de grados de calificación | simple de explicar | depende de la escala |
| Nivel fijo de PD | predice bien el default | confunde riesgo alto con deterioro |
| Solo atraso | no requiere modelo | llega tarde |
| Señales cualitativas | recogen lo que el modelo no ve | difíciles de repetir igual |

## En minería y cemento

Un clasificador de vibraciones que compara cada equipo con su propia línea base hace lo mismo que la etapa 2. Un molino viejo que siempre vibró a 6 mm/s está en su normalidad; uno nuevo que pasó de 2 a 5 es la alerta. Y el respaldo también existe: si supera cierto límite absoluto, se detiene sin discutir.

## En banca

- **Validación.** Las tres columnas de la tabla son la prueba de un validador: tamaño, anticipación y precisión, por producto y por cosecha.
- **Comité de provisiones.** El cuadro de movimiento es la conversación. «La provisión subió S/ 3 MM» no sirve; «2,1 por traslados a etapa 2 en consumo, 0,6 por escenarios, 0,3 por créditos nuevos» sí.
- **Sensibilidad.** Publica cuánto cambia la provisión si k baja a 1,5, si el adverso pesa 35 % y si todo pasara a etapa 2.
- **Diferencia con la norma local.** En la tabla de la SBS (tema 10.19) mandan los días de atraso y la categoría en otras entidades. Un cliente puede estar en Normal y en etapa 2 a la vez.

## Errores comunes

1. **Clasificar por el nivel de la PD** y no por cuánto empeoró.
2. **Comparar la PD de vida completa del origen** con la restante de hoy.
3. **Dejar la etapa fija** al cambiar de escenario.
4. **Elegir los pesos de los escenarios** hasta que la provisión salga como se quería.
5. **Sumar un ajuste** que el escenario adverso ya incluye.
6. **Olvidar el regreso** o permitirlo al primer mes bueno.

## Práctica guiada

Clasifica en etapas la cartera simulada con tres umbrales y explica cuánto cambia la provisión y por qué.

1. Corre el código. Agrega k = 2,5 y ubica su fila en la tabla.
2. Quita la diferencia mínima de 1 punto. ¿Quiénes entran a la etapa 2? Mira su PD de origen.
3. Sube el ruido de la PD vista de 0,30 a 0,60. ¿Qué le pasa a la precisión?
4. Deja la etapa fija del escenario base en los tres escenarios y compara la provisión ponderada.
5. Escribe el sustento de un ajuste posterior en cinco líneas: hecho, a quién afecta, cálculo, responsable y condición de salida.

Quedó bien si puedes defender tu k ante alguien que propone uno más alto porque «sale más barato».

## Preguntas de entrevista técnica

**1. ¿Por qué un cliente con PD de 10 % puede estar en etapa 1?** Porque nació con un riesgo parecido y ese riesgo ya estaba en el precio. La etapa 2 mide el cambio desde el origen.

**2. ¿Cómo validas el umbral?** Mido tamaño de la etapa 2, qué parte de los defaults pasó por ella y con cuántos meses de anticipo, qué parte de la etapa 2 cae, y cuántos créditos entran y salen. Lo repito por segmento.

**3. ¿Por qué no basta el escenario base?** Porque la provisión no es lineal: en el adverso suben la PD, la LGD y el número de créditos en etapa 2 al mismo tiempo. El promedio de las provisiones es mayor que la provisión del escenario medio.

**4. ¿Cuándo aceptas un ajuste posterior?** Cuando describe un riesgo concreto que el modelo no recoge, trae un cálculo que se puede repetir y una fecha o condición de salida.

## Dónde profundizar en tu cuaderno

- Los libros de tu cuaderno 10 tratan procesos estocásticos, según sus títulos. Sirven para las curvas, no para la norma.
- Tus temas 10.9 (pérdida esperada), 3.10 (supervivencia) y 9.11 (escenarios) son los insumos de este.
- Conviene agregar la NIIF 9, sección 5.5 y apéndice B, y a Bellini, *IFRS 9 and CECL Credit Risk Modelling and Validation*.

## Comprueba que lo entendiste

1. Un crédito nació con PD restante de 0,4 % y hoy tiene 1,1 %. ¿Pasa a etapa 2 con el criterio de la lección?
2. Tu etapa 2 captura 10 % de los defaults y casi toda viene de los 30 días de atraso. ¿Qué concluyes?
3. ¿Por qué hay que recalcular la etapa dentro de cada escenario?
