# Cobranza y mora temprana

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Lo legal va marcado con [verificar].

## La idea en una frase

La mayoría de los que se atrasan pagan solos. Cobrar bien consiste en gastar el esfuerzo donde cambia el resultado, no donde hay más atraso ni donde es más fácil cobrar.

## Intuición

En una planta suenan cien alarmas al día. Setenta se apagan solas. Diez son graves y nada de lo que haga el operador las evita. Las veinte del medio son las que importan: si actúa a tiempo, no hay parada. Un buen operador aprende a reconocer esas veinte.

En cobranza pasa igual. Llamar al que olvidó pagar y lo hará mañana cuesta dinero y molesta. Llamar diez veces al que perdió el trabajo no le consigue otro. El que duda entre pagarte a ti o a otro acreedor es el que responde a una llamada, a un mensaje a la hora correcta o a una alternativa de pago.

El error clásico es medir la gestión por lo cobrado. El que iba a pagar solo aparece como éxito de quien lo llamó.

## Definición formal

- **Tramos:** al día, 1 a 30, 31 a 60, 61 a 90 y más de 90 días de atraso.
- **Tasa de paso (roll rate):** proporción que pasa de un tramo al siguiente en un mes.
- **Matriz de transición P:** Pᵢⱼ es la probabilidad de ir del tramo i al j en un mes. El tramo final se trata como absorbente.
- **Autocura:** clientes que pagan sin gestión.
- **Efecto de la gestión** en un segmento: tasa de paso sin gestión menos tasa de paso con gestión.
- **Valor de una acción** por cliente:

V = efecto · P(llegar a 90+ | pasó) · LGD · saldo − costo

- **Campeón y retador:** la estrategia vigente y una alternativa, asignadas al azar para medir la diferencia.

## Desarrollo paso a paso

**Paso 1. Dibujar el flujo.** Con dos cierres consecutivos se cuenta cuántos pasan de cada tramo a cada otro. Cada fila suma 1. La diagonal superior son las tasas de paso.

**Paso 2. Proyectar.** Si v es el vector de clientes por tramo, el mes siguiente es v·P. En seis meses, v·P⁶. Sirve para dimensionar gestores y provisiones, mientras P no cambie.

**Paso 3. Calcular el destino final.** Separa la matriz en estados de paso (T) y salidas (R: al día o 90+). La probabilidad de terminar en cada salida es:

B = (I − T)⁻¹ · R

(I − T)⁻¹ cuenta cuántos meses se pasa en promedio en cada tramo antes de salir.

**Paso 4. Predecir por cliente.** Un score de cobranza estima la probabilidad de pagar en 30 días. Variables que suelen servir: atrasos previos, veces que se curó solo, saldo contra ingreso, contacto logrado, promesas cumplidas y días desde el pago de sueldo.

**Paso 5. Pasar de quién pagará a quién cambia.** El score ordena por riesgo. La estrategia necesita el efecto. Se obtiene con un grupo de control al azar y, si hay volumen, con un modelo de uplift por segmento.

**Paso 6. Elegir la acción.** Para cada segmento: canal, momento, intensidad y mensaje. Se elige la de mayor V, con la restricción de horas de gestores y los límites de contacto.

**Paso 7. Ofrecer alternativas.** Reprogramar o refinanciar puede aumentar lo recuperado. También puede esconder un problema: el atraso vuelve a cero y el riesgo sigue. Marca esos créditos, sigue su recaída y clasifícalos según la norma [verificar el tratamiento vigente].

**Paso 8. Medir bien.** Asignación al azar, tamaño de muestra calculado antes, una métrica principal (paso a 31–60) y otras de resguardo (reclamos, recaída a 90 días).

## Ejemplo resuelto con números

**La matriz mensual:**

| De \ a | Al día | 1–30 | 31–60 | 61–90 | 90+ |
|---|---|---|---|---|---|
| Al día | 94 % | 6 % | 0 | 0 | 0 |
| 1–30 | 60 % | 15 % | 25 % | 0 | 0 |
| 31–60 | 25 % | 10 % | 15 % | 50 % | 0 |
| 61–90 | 10 % | 5 % | 5 % | 15 % | 65 % |

1. De 1 000 clientes que hoy están en 1–30, en seis meses 764 estarán al día y 147 en 90+.
2. Probabilidad de llegar a 90+ antes de curarse: 14,4 % desde 1–30; **48,9 %** desde 31–60; 80,2 % desde 61–90. Cada escalón multiplica el problema.

**¿A quién llamar?** Saldo de S/ 3 000, LGD de 70 % y S/ 4 por gestión:

| Segmento | Clientes | Pasan | La gestión evita | Valor por cliente | Total |
|---|---|---|---|---|---|
| Bajo riesgo | 6 000 | 6 % | 0,2 puntos | −1,95 | −11 687 |
| Medio | 3 000 | 25 % | 5,0 puntos | 47,30 | 141 913 |
| Alto | 1 000 | 60 % | 2,5 puntos | 21,65 | 21 652 |

Cuenta del segmento medio: 0,05 · 0,489 · 0,70 · 3 000 − 4 = 47,30.

El grupo de bajo riesgo paga casi siempre, así que la gestión parece exitosa, pero destruye valor. El de alto riesgo tiene más atraso y menos efecto que el medio.

**La prueba.** Para detectar una baja de 25 % a 22 % en la tasa de paso, con 80 % de potencia y 5 % de significancia, hacen falta **3 135 clientes por grupo**. Con 3 200 por grupo y ese resultado, la diferencia es de 3 puntos, con intervalo de 0,9 a 5,1. El retador gana, y el beneficio real puede ser desde la tercera parte hasta 1,7 veces lo observado.

## En Python

```python
import numpy as np
from scipy.stats import norm

# Matriz mensual entre tramos: al día, 1-30, 31-60, 61-90, 90+ (absorbente)
P = np.array([[.940, .060, .000, .000, .000],
              [.600, .150, .250, .000, .000],
              [.250, .100, .150, .500, .000],
              [.100, .050, .050, .150, .650],
              [.000, .000, .000, .000, 1.00]])
v = np.array([0, 1000, 0, 0, 0.])                      # mil clientes en 1-30
for mes in range(1, 7):
    v = v @ P
print("Tras 6 meses:", v.round(1))
T, R = P[1:4, 1:4], P[1:4][:, [0, 4]]                  # "al día" y "90+" como salidas
B = np.linalg.inv(np.eye(3) - T) @ R                   # en cuál termina primero cada tramo
print("Llega a 90+ antes de curarse, desde 1-30, 31-60 y 61-90:", B[:, 1].round(3))

# ¿A quién llamar? Efecto de la llamada por segmento (puntos de paso evitados)
seg = {"bajo riesgo": (6000, .06, .002), "medio": (3000, .25, .050), "alto": (1000, .60, .025)}
saldo, paso_a_90, lgd, costo = 3000, B[1, 1], 0.70, 4
for s, (n, paso, efecto) in seg.items():
    valor = efecto * paso_a_90 * lgd * saldo - costo
    print(f"{s:12s} pasan {paso:.0%}, la llamada evita {efecto:.1%}: "
          f"valor por cliente S/ {valor:6.2f}, total {n*valor:,.0f}")

# Campeón y retador: tamaño de muestra para detectar 25 % contra 22 %
def tamano(p1, p2, alfa=0.05, pot=0.80):
    za, zb, p = norm.ppf(1 - alfa / 2), norm.ppf(pot), (p1 + p2) / 2
    return ((za*np.sqrt(2*p*(1-p)) + zb*np.sqrt(p1*(1-p1) + p2*(1-p2))) / (p1 - p2)) ** 2
print("Clientes por grupo:", int(np.ceil(tamano(.25, .22))))
p1, p2, n = .25, .22, 3200                             # resultado de la prueba
ee = np.sqrt(p1*(1-p1)/n + p2*(1-p2)/n)
print(f"diferencia {p1-p2:.3f}, IC 95% ({p1-p2-1.96*ee:.4f}, {p1-p2+1.96*ee:.4f})")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La matriz es estable.** Hay estacionalidad: enero y marzo no son julio. Usa matrices por mes o ajusta. Compara la proyección con lo que ocurrió.
- **Sin memoria.** Quien ya estuvo en 31–60 recae más. Si importa, separa el estado «recién curado».
- **El efecto se mantiene.** La gente se acostumbra al mensaje. Repite la prueba cada cierto tiempo.
- **Los grupos no se contaminan.** Si el gestor habla con dos miembros de la misma familia, los grupos se mezclan. Asigna por hogar.
- **El contacto es parte del tratamiento.** Analiza a todos los asignados, no solo a los contactados: los que contestan son distintos.

## Comparación con alternativas

| Estrategia | Conviene cuando | Riesgo |
|---|---|---|
| Por días de atraso | no hay datos ni modelos | gasta igual en todos |
| Por score de riesgo | hay capacidad limitada y pocos datos de efecto | persigue casos perdidos |
| Por valor esperado (riesgo · saldo) | los saldos varían mucho | supone el mismo efecto para todos |
| Por efecto (uplift) | hay grupos de control | necesita volumen y disciplina |
| Mensajería automática | segmento de bajo riesgo | molestia, canales saturados |

## En minería y cemento

La cobranza a distribuidores tiene pocos clientes y montos grandes. Ahí la matriz sirve menos y el acuerdo caso por caso más, pero la regla de valor es la misma: primero donde la gestión cambia el resultado. El razonamiento de flujo también sirve para órdenes de trabajo que se van atrasando.

## En banca

- **Mora temprana (1 a 30).** Costo bajo, canales digitales, recordatorio antes del vencimiento. El objetivo es no pasar a 31–60.
- **Mora media.** Contacto humano, alternativas de pago, revisión de capacidad.
- **Mora tardía.** Gestión externa, garantías, venta de cartera. Compara el precio de venta con el valor presente de lo que se espera recuperar.
- **Trato al cliente.** Hay límites legales sobre horarios, frecuencia, contacto con terceros y métodos de cobranza [verificar el Código de Protección y Defensa del Consumidor y la norma de conducta de mercado de la SBS vigentes]. Ponlos como restricciones en el sistema, no como una recomendación.
- **Clientes en dificultad.** Un cliente con una emergencia de salud necesita otra ruta. Diseña la señal y la derivación.
- **Conexión con modelos.** La estrategia de cobranza cambia la PD y la LGD que observas. Avisa al equipo de modelos cuando la cambies.

## Errores comunes

1. **Atribuir a la gestión pagos que habrían llegado solos.** Sin grupo de control no hay forma de saberlo.
2. **Premiar a los gestores por monto cobrado.** Elegirán a los que pagan solos.
3. **Medir promesas y no pagos.**
4. **Reprogramar para mejorar el indicador.** El atraso baja hoy y vuelve más grande.
5. **Parar la prueba cuando va ganando.**
6. **Aumentar la intensidad sin mirar reclamos.** El costo aparece en otra área.

## Práctica guiada

Propón una estrategia de mora de 1 a 30 días para tres segmentos y su prueba de campeón y retador.

1. Usa la matriz del código. Calcula la probabilidad de llegar a 90+ desde cada tramo.
2. Define tres segmentos con saldo, tasa de paso y un efecto supuesto. Calcula el valor de tres acciones: mensaje (S/ 0,20), llamada (S/ 4) y visita (S/ 35).
3. Con 2 000 horas de gestores, asigna acciones para el mayor valor total.
4. Diseña la prueba para el segmento medio: hipótesis, métrica, tamaño, duración, resguardos y regla de decisión.
5. Simula el resultado 1 000 veces. ¿En cuántas concluyes bien?

Quedó bien si el paso 5 da cerca de 80 % cuando el efecto existe y cerca de 5 % cuando no.

## Preguntas de entrevista técnica

**1. El equipo A cobró el doble que el B. ¿Es mejor?** No se sabe. Hay que ver qué cartera recibió cada uno y compararlos con un grupo sin gestión. Sin asignación al azar, la diferencia mezcla cartera y desempeño.

**2. ¿Qué diferencia hay entre un score de cobranza y un modelo de uplift?** El score dice quién pagará. El uplift, a quién le cambia la respuesta tu gestión. Para repartir esfuerzo sirve el segundo.

**3. ¿Cómo estimas la pérdida futura de los que hoy están en 1–30?** Probabilidad de absorción en 90+ por LGD y por exposición, y lo contrasto con cosechas anteriores.

**4. ¿Cuándo conviene no gestionar?** Cuando el efecto por la pérdida evitada es menor que el costo, como en el segmento de bajo riesgo del ejemplo. También cuando la norma o la situación del cliente lo piden.

## Dónde profundizar en tu cuaderno

- Tus temas 2.7 (cadenas de Markov), 4.3 (pruebas A/B) y 4.8 (uplift) son la base de este.
- Las fuentes de este cuaderno no tratan cobranza, según sus títulos. Conviene agregar a Thomas, Crook y Edelman, *Credit Scoring and Its Applications*.

## Comprueba que lo entendiste

1. Un segmento tiene efecto de 1 punto, saldo de S/ 8 000 y los demás datos del ejemplo. ¿Conviene una llamada de S/ 4? ¿Y una visita de S/ 35?
2. Si la autocura sube y la tasa de paso baja sola en diciembre, ¿qué le pasa al efecto medido sin grupo de control?
3. Una campaña de reprogramación bajó el paso a 31–60 de 25 % a 15 %. ¿Qué dos números pides antes de felicitar al equipo?
