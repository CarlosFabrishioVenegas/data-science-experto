# Recomendador de consignas: del modelo al operador

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Predecir el tonelaje no dice qué perilla mover. Un recomendador necesita el **efecto** de moverla, y la historia de una planta operada por personas suele mostrar ese efecto al revés.

## Intuición

Miras los registros de un hospital y ves que quien toma más medicinas está peor. ¿Las medicinas enferman? No: se las dan a quien ya estaba mal.

En el molino pasa igual. Cuando llega mineral duro, el operador sube la velocidad. En los datos, velocidad alta y tonelaje bajo aparecen juntos. Un modelo sin cuidado aprende que subir la velocidad baja el tonelaje, y recomienda lo contrario de lo que conviene.

El modelo aprendió al operador, no al molino.

## Definición formal

- **Consigna:** valor objetivo que se le pide a un lazo de control (velocidad, agua, aire).
- **Perturbación:** lo que mueve al proceso y nadie controla (dureza, ley, humedad).
- **Lazo cerrado:** alguien ya corrige según lo que ve. Los datos históricos nacen así.

El recomendador busca el cambio *c* que cumple:

**máximo** de valor(c) = Δ t/h · margen − Δ costo

sujeto a

- límites del equipo, con margen por el error del modelo;
- cambio máximo por hora;
- **zona conocida:** solo valores que se probaron.

**Efecto de una consigna:** lo que cambia el resultado si se mueve **solo** esa consigna, con el mismo mineral.

## Desarrollo paso a paso

**Paso 1. Lazos básicos sanos.** Si la válvula se pega o la balanza miente, no hay recomendación que valga (tema 12.27).

**Paso 2. Preguntar por qué se movió cada variable.** Si la respuesta es «porque el mineral estaba duro», la historia está confundida.

**Paso 3. Medir la perturbación** y agregarla al modelo. Ayuda, pero medida con error corrige solo una parte.

**Paso 4. Hacer pruebas.** Sumar cambios pequeños al azar sobre la consigna del operador, por bloques de varias horas. Es la forma limpia de conocer el efecto.

**Paso 5. Aprender el efecto del cambio,** no el nivel. «Sube 1,5 puntos» se entiende y se prueba mejor que «pon 74,2».

**Paso 6. Optimizar dentro de límites** y de la zona probada.

**Paso 7. Explicar.** Cada recomendación sale con su motivo («mineral 12 % más duro, queda margen de potencia») y con lo que se espera ganar.

**Paso 8. Avanzar por etapas.** Primero en sombra (nadie la ve), luego como consejo que el operador acepta o rechaza con motivo, y al final escribiendo la consigna, con límites en el sistema de control.

**Paso 9. Medir con encendido y apagado al azar** (tema 4.15).

## Ejemplo resuelto con números

**Qué efecto tiene subir un punto la velocidad:**

| De dónde sale | t/h por punto |
|---|---|
| Historia, sin mirar el mineral | **−110** |
| Historia, con dureza de laboratorio | −39 |
| Pruebas con cambios al azar | 46 |
| Verdadero, en ese rango | 55 |

Agregar la dureza no bastó para corregir el signo: el laboratorio la mide con error y el operador reacciona a lo que él ve. Tres semanas de pruebas valieron más que un año de historia.

**La cuenta a mano.** De las pruebas, con mineral normal, un cambio de *c* puntos suma 51,8·c − 11,1·c² t/h.

- Sin límites, el mejor cambio es 51,8 / (2 · 11,1) = **2,3 puntos** y suma 60 t/h.
- La potencia es −5 849 + 275 · velocidad, con un margen de 287 kW. Límite: 15 200.
- Velocidad máxima: (15 200 − 287 + 5 849) / 275 = 75,5 %.
- Si el operador está en 74 %, solo puede subir 1,5 puntos: 51,8 · 1,5 − 11,1 · 2,25 = **53 t/h**.

**Tres recomendadores en la planta verdadera:**

| Recomendador | Velocidad media | t/h contra el operador | Horas sobre el límite |
|---|---|---|---|
| Aprendido de la historia | 68,3 % | **−303** | 0 % |
| De las pruebas, sin límites | 73,9 % | 65 | 10,7 % |
| **De las pruebas, con límites** | 73,7 % | **83** | 4,0 % |

- El primero predice bien el tonelaje y opera mal. Un buen error de pronóstico no garantiza una buena recomendación.
- Respetar los límites gana más que ignorarlos: pasarse de potencia corta la carga.

**¿Cuánto ganó la planta?** Cuarenta bloques de 12 h, encendido o apagado al azar. El operador aceptó 78 %.

- Horas aceptadas menos rechazadas: 183 t/h. **Está inflado:** rechaza más cuando el mineral es duro.
- Encendido menos apagado: **70 ± 19 t/h**. Es lo que recibe la planta.
- Por recomendación aceptada: 70 / 0,78 = 91 t/h.

Con 8 000 h al año y US$ 6 de margen por tonelada adicional (supuesto), 70 t/h son US$ 3,4 millones, entre 2,4 y 4,3.

## En Python

```python
import numpy as np
rng = np.random.default_rng(4); TOPE = 15_200                       # límite de potencia del molino, kW
# ---------- la planta verdadera, que nadie ve ----------
def planta(v, d, r):                                                # v: velocidad %, d: dureza (0 = normal)
    tph = 2600 - 130*d - 9*(v - 75 - 1.2*d)**2 + r.normal(0, 60, np.shape(v))
    kw = 14_000 + 260*(v - 72) + 350*d + r.normal(0, 90, np.shape(v))
    return np.where(kw > TOPE, tph - 350, tph), kw                  # sobre el límite, se corta la carga
def dureza(n, r):
    d = np.zeros(n); e = r.normal(0, np.sqrt(1 - .97**2), n)
    for k in range(1, n): d[k] = .97*d[k - 1] + e[k]
    return d
def operador(d, r):                                                 # ve el mineral duro y sube la velocidad
    return 71.5 + 1.1*(d + r.normal(0, .3, d.size)) + r.normal(0, .4, d.size)
lab = lambda d, r: d + r.normal(0, .5, d.size)                      # el laboratorio mide la dureza con error
ols = lambda X, y: np.linalg.lstsq(X, y, rcond=None)[0]; uno = np.ones_like
# ---------- un año operado por personas ----------
d = dureza(8000, rng); v = operador(d, rng); y, kw = planta(v, d, rng); l = lab(d, rng)
print("efecto de subir un punto la velocidad, en t/h")
print(f"  historia, sin mirar el mineral      {ols(np.c_[uno(v), v], y)[1]:7.0f}")
print(f"  historia, con dureza de laboratorio {ols(np.c_[uno(v), v, l], y)[1]:7.0f}")
# ---------- tres semanas de pruebas: a la consigna del operador se le suma un cambio al azar ----------
dp = dureza(504, rng); cam = np.repeat(rng.choice([-1.5, 0, 1.5, 3], 126), 4); lp = lab(dp, rng)
vp = operador(dp, rng) + cam; yp, kp = planta(vp, dp, rng)
print(f"  pruebas con cambios al azar         {ols(np.c_[uno(cam), cam], yp)[1]:7.0f}")
real = 2600 - 130*dp - 9*(vp - 75 - 1.2*dp)**2                      # sin ruido ni cortes
print(f"  verdadero, en ese mismo rango       {ols(np.c_[uno(cam), cam], real)[1]:7.0f}")
# ---------- tres recomendadores ----------
H = ols(np.c_[uno(v), v, v**2], y)                                  # curva aprendida de la historia
B = ols(np.c_[uno(cam), cam, cam**2, cam*lp, lp], yp)              # efecto del cambio, aprendido de las pruebas
P = ols(np.c_[uno(vp), vp, lp], kp); sP = (kp - np.c_[uno(vp), vp, lp]@P).std()   # potencia
print(f"\ncambio c con mineral normal: {B[1]:.1f}·c {B[2]:+.1f}·c²")
print(f"potencia = {P[0]:.0f} + {P[1]:.0f}·v ± {1.64*sP:.0f}")
def recomienda(v, l, modo):
    if modo == "historia":
        G = np.linspace(d0, d1, 141); return np.full(v.size, G[(H[1]*G + H[2]*G**2).argmax()])
    G = np.linspace(-1.5, 8, 96) if modo == "pruebas, sin límites" else np.linspace(-1.5, 3, 46)
    gana = B[1]*G + B[2]*G**2 + B[3]*G*l[:, None]
    if modo == "pruebas, con límites":
        gana[P[0] + P[1]*(v[:, None] + G) + P[2]*l[:, None] + 1.64*sP > TOPE] = -1e9
    return v + np.where(gana.max(1) > 0, G[gana.argmax(1)], 0)
d0, d1 = np.quantile(v, [.005, .995]); dn = dureza(20_000, rng); vn = operador(dn, rng); ln = lab(dn, rng)
y0 = planta(vn, dn, rng)[0].mean()
print("\nrecomendador            velocidad   t/h contra el operador   horas sobre el límite")
for modo in ["historia", "pruebas, sin límites", "pruebas, con límites"]:
    vr = recomienda(vn, ln, modo); yr, kr = planta(vr, dn, rng)
    print(f"{modo:22s}{vr.mean():10.1f}{yr.mean() - y0:18.0f}{(kr > TOPE).mean():24.1%}")
# ---------- medir el beneficio: 40 bloques de 12 h, encendido o apagado al azar ----------
db = dureza(480, rng); vb = operador(db, rng); lb = lab(db, rng)
on = np.repeat(rng.permutation([0, 1]*20), 12) > 0
acepta = on & (rng.random(480) < 1/(1 + np.exp(-1.2 + .9*db)))      # con mineral duro el operador rechaza más
yb = planta(np.where(acepta, recomienda(vb, lb, "pruebas, con límites"), vb), db, rng)[0]
bl = lambda x: x.reshape(40, 12).mean(1)                            # un dato por bloque
X = np.c_[np.ones(40), bl(on), bl(lb)]; b = ols(X, bl(yb)); r = bl(yb) - X@b
ee = np.sqrt(r@r/37*np.linalg.inv(X.T@X)[1, 1]); p = acepta.sum()/on.sum(); no = on & ~acepta
print(f"\naceptadas {p:.0%}; aceptadas menos rechazadas {yb[acepta].mean() - yb[no].mean():.0f} t/h")
print(f"encendido menos apagado {b[1]:.0f} ± {1.96*ee:.0f} t/h; por recomendación aceptada {b[1]/p:.0f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **El efecto no cambia con el tiempo.** Cambia con revestimientos nuevos o con otro mineral. Deja 5 % de los bloques con cambios al azar para siempre y vuelve a estimar cada mes.
- **La consigna se cumple.** Revisa la diferencia entre lo pedido y lo medido. Si es grande, el problema es el lazo.
- **Una variable a la vez.** Con agua, velocidad y carga hacen falta pruebas con diseño factorial (tema 3.6), no una perilla por semana.
- **El efecto tarda.** Descarta la primera hora después de cada cambio.
- **Zona nueva.** Si llega un mineral que nunca se vio, el recomendador debe callar y decirlo.

## Comparación con alternativas

| Enfoque | Ventaja | Límite |
|---|---|---|
| Sistema experto con reglas | se entiende y arranca rápido | reglas viejas que nadie revisa |
| Modelo de historia y optimizador | barato | puede tener el signo al revés |
| **Pruebas, modelo y límites** | efecto medido | hay que convencer para probar |
| Control predictivo (12.27) | actúa solo cada minuto | necesita modelo dinámico y mantenimiento |
| Aprendizaje por refuerzo | aprende políticas largas | casi siempre validado en simulación |

## En minería y cemento

- **Molienda.** En Bagdad (Arizona), Freeport ajustó el molino con recomendaciones de un modelo e informó 5 % más cobre. [Lo cuenta la consultora que hizo el proyecto](https://mckinsey.com/capabilities/mckinsey-digital/our-insights/freeport-mcmoran-turns-data-into-value).
- **Cemento.** TITAN informa optimizadores en tiempo real en más de 80 % de sus hornos y molinos, y Conch, 18,5 % menos variación de cal libre en Wuhu. Son datos de las empresas, reunidos por [ONUDI, 2026](https://decarbonization.unido.org/wp-content/uploads/2026/05/2026514-ai-in-the-cement-industry.pdf).
- **Horno.** Las consignas típicas son combustible, tiro y velocidad. El límite no es la potencia: son la cal libre, el CO y la temperatura del casco.
- **Qué piden los anuncios.** Recomendadores para los lazos del horno, sistemas recomendadores en concentradoras, explicaciones con motivo para el operador y pruebas de concepto con proveedores.

## En banca

Es el mismo error de subir la línea de crédito a los buenos clientes y concluir que subir la línea baja la mora (tema 12.34). La cura también es la misma: un cambio al azar, pequeño y controlado.

## Errores comunes

1. **Optimizar un modelo de historia** sin preguntar por qué se movió cada variable.
2. **Creer que agregar la dureza lo arregla** cuando está medida con error.
3. **Recomendar fuera de la zona probada.**
4. **Comparar horas aceptadas con rechazadas** para calcular el beneficio.
5. **No dar el motivo.** El operador rechaza y tiene razón.
6. **Medir solo la aceptación.** Un consejo que coincide siempre con lo que él ya hacía se acepta siempre y no suma nada.

## Práctica guiada

Convierte un año de operación y tres semanas de pruebas en un recomendador que gane de verdad.

1. Corre el código. Baja el error del laboratorio de 0,5 a 0,1. ¿El signo de la historia se corrige?
2. Reduce las pruebas a una semana. ¿Cuánto se abre la incertidumbre del efecto?
3. Agrega el agua como segunda consigna y diseña la prueba de las dos juntas.
4. Cambia la planta: a mitad del mes, el mineral se vuelve más duro. ¿Cuándo debería callar el recomendador?
5. Escribe la pantalla del operador: recomendación, motivo, ganancia esperada y botón para rechazar con causa.

Quedó bien si puedes explicarle a un jefe de planta por qué hay que mover el molino al azar tres semanas.

## Preguntas de entrevista técnica

**1. Tu modelo predice el tonelaje con R² de 0,9. ¿Ya puedes recomendar?** No. Predecir usa cualquier correlación. Recomendar exige el efecto de mover la consigna, y para eso hacen falta pruebas o un ajuste causal que se pueda defender.

**2. ¿Por qué el modelo dice que subir la velocidad baja la producción?** Porque el operador la sube cuando el mineral es duro. Es confusión por indicación. Lo compruebo con cambios al azar.

**3. ¿Cómo evitas que recomiende algo peligroso?** Límites del equipo con margen, cambio máximo por hora, zona probada y topes propios en el sistema de control que el modelo no puede tocar.

**4. ¿Cómo mides el beneficio si el operador rechaza parte?** Comparo encendido contra apagado, elegidos al azar, con todas las horas. Lo aceptado contra lo rechazado está sesgado.

## Dónde profundizar en tu cuaderno

- Las fuentes de este cuaderno no tratan recomendadores de planta, según sus títulos.
- Tus temas 12.27 (control avanzado), 4.15 (pruebas en planta), 4.2 (confusión) y 3.6 (diseño de experimentos) son la base.
- Conviene agregar a Seborg y otros, *Process Dynamics and Control*, y a Ljung, *System Identification*, por la parte de datos en lazo cerrado.

## Comprueba que lo entendiste

1. Un cambio de *c* puntos suma 40·c − 8·c². ¿Cuál es el mejor cambio y cuánto gana? ¿Y si solo puedes subir uno?
2. En los datos, más reactivo aparece con menos recuperación. Da una explicación que no sea «el reactivo hace daño».
3. El proveedor muestra que las horas aceptadas rinden 6 % más. ¿Qué le pides antes de firmar?
