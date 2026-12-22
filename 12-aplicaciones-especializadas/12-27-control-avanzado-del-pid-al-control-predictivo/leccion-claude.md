# Control avanzado: del PID al control predictivo

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

Controlar bien no da dinero por sí mismo. Lo da poder trabajar más cerca del límite sin pasarlo, y para eso primero hay que reducir la variación.

## Intuición

Manejas por una carretera con un precipicio a la derecha. Si el timón responde tarde y te mueves de lado a lado, dejas dos metros de margen. Si el auto va firme, puedes ir a medio metro. La carretera es la misma. Lo que ganaste fue el derecho a acercarte.

Un PID es un conductor que mira solo por la ventana lateral: corrige cuando ya se desvió. El control predictivo mira hacia adelante: sabe que el auto tarda en responder, imagina los próximos treinta segundos, elige el mejor giro y vuelve a pensar un instante después.

En una planta el precipicio es la potencia máxima del motor, la presión de un ciclón o la finura mínima.

## Definición formal

**Proceso de primer orden con retardo.** Ante un cambio en la entrada, la salida espera θ minutos y luego se acerca a su nuevo valor: ganancia K, constante de tiempo τ. Al pasar τ ha recorrido 63 %.

**PI (PID sin derivada), forma incremental:**

Δu = Kc·[(e − e anterior) + e/Ti], con e = consigna − medición

**Control predictivo (MPC).** En cada instante resuelve

mín Σ (consigna − y pronosticada)² + peso·Σ Δu², sujeto a límites en u, Δu e y

sobre un horizonte P con M movimientos. Aplica solo el primero y repite.

**Perturbación estimada.** d = medición − lo que dice el modelo. Se supone que sigue igual en el horizonte. Es lo que quita el error permanente.

**Capas.** Seguridad (nunca se toca), regulatorio (PID), avanzado (MPC o experto) y optimización económica. Cada capa le da consignas a la de abajo.

## Desarrollo paso a paso

**Paso 1. Arreglar lo básico.** Válvulas pegadas, sensores descalibrados y lazos en manual arruinan cualquier control avanzado. Mide qué porcentaje del tiempo está cada lazo en automático.

**Paso 2. Identificar.** Mueve la entrada un escalón pequeño y registra. Ajusta K, τ y θ. Repite hacia arriba y hacia abajo, en dos minerales.

**Paso 3. Sintonizar el PI.** Regla útil: Kc = τ/[K·(λ + θ)] y Ti = τ, donde λ es la rapidez que pides. Con θ grande frente a τ, el PI debe ir lento.

**Paso 4. Construir la predicción.** Respuesta al escalón S(j). La salida futura es la respuesta libre (si no mueves nada) más G·Δu, con G armada con los S(j).

**Paso 5. Resolver.** Son mínimos cuadrados con límites. Con pocos movimientos toma milisegundos.

**Paso 6. Mover la consigna.** Con la nueva desviación s, la consigna puede subir hasta límite − z·s, con z según el riesgo aceptado. **Este paso es el que paga el proyecto** y es el que más se olvida.

**Paso 7. Mantener.** El modelo envejece con los forros, las bolas y el mineral. Sin dueño, en un año está apagado.

## Ejemplo resuelto con números

Un molino. Cada t/h de más sube la potencia 12 kW, con τ = 14 min y θ = 5 min. El motor no debe pasar 3 900 kW. La dureza cambia sola.

**Identificación** con un escalón de 10 t/h y ruido: ganancia 12,0; constante 13,9 min; retardo 5 min.

| Control | Consigna | Desviación | Sobre el límite | t/h |
|---|---|---|---|---|
| PI lento | 3 780 kW | 47,9 | 0,1 % | 258,6 |
| PI rápido | 3 780 | 15,1 | 0,0 % | 258,3 |
| Predictivo | 3 780 | 14,0 | 0,0 % | 258,3 |
| **Predictivo** | **3 830** | 14,1 | 0,7 % | **262,4** |

1. Las tres primeras filas procesan lo mismo. Bajar la desviación de 48 a 14 kW no dio ni una tonelada.
2. La cuarta sí: con la consigna 50 kW más arriba, 4 t/h más (1,6 %). En un año de 8 000 horas son 33 000 toneladas.
3. **El PI rápido casi iguala al predictivo.** Con una entrada y una salida, un PI bien sintonizado basta. Desconfía de quien compara su MPC contra un PI mal ajustado.

**Si el retardo real pasa de 5 a 12 minutos:**

| Control | Desviación |
|---|---|
| PI rápido | 24,1 |
| Predictivo con el modelo viejo | 25,9 |
| Predictivo con el modelo nuevo | 19,1 |

El predictivo con un modelo viejo es peor que el PI. Su ventaja es exactamente la calidad del modelo.

## En Python

```python
import numpy as np
from scipy.optimize import lsq_linear, curve_fit
rng = np.random.default_rng(2)

# Molino: la alimentación (t/h) mueve la potencia (kW) con ganancia, constante de tiempo y retardo
KP, TAU, RET = 12.0, 14.0, 5                              # kW por t/h, minutos, minutos
a, b = np.exp(-1 / TAU), KP * (1 - np.exp(-1 / TAU))

# 1. Prueba de escalón: +10 t/h y ajuste de los tres números
t = np.arange(90)
y = np.where(t < RET, 0, KP * 10 * (1 - np.exp(-(t - RET) / TAU))) + rng.normal(0, 4, 90)
f = lambda t, k, tau, d: np.where(t < d, 0, 10 * k * (1 - np.exp(-(t - d) / tau)))
r = min((curve_fit(lambda t, k, u: f(t, k, u, d), t, y, p0=(10, 10)) + (d,) for d in range(12)),
        key=lambda q: ((y - f(t, *q[0], q[2])) ** 2).sum())
print(f"identificado: ganancia {r[0][0]:.1f} kW por t/h, constante {r[0][1]:.1f} min, retardo {r[2]} min")

N = 3000                                                  # minutos
dur = np.zeros(N); e = rng.normal(0, 1, N)
for i in range(1, N):                                     # la dureza del mineral cambia despacio y a saltos
    dur[i] = .995 * dur[i - 1] + 9 * e[i] * .1
dur = 60 * dur / dur.std() * .55 + np.where((np.arange(N) // 500) % 2, 45, -45)
LIM, U0, Y0 = 3900.0, 250.0, 3700.0                       # potencia máxima del motor, punto base

def corre(control, consigna, ret=RET):
    x, u, hist, Y, U = 0.0, U0, [U0] * 20, [], []
    for i in range(N):
        x = a * x + b * (hist[-ret] - U0)
        y = Y0 + x + dur[i]
        u = float(np.clip(control(y + rng.normal(0, 5), u, hist, consigna), 180, 320))
        hist.append(u); Y.append(y); U.append(u)
    return np.array(Y), np.array(U)

def pid(kc, ti):
    st = {"e": 0.0}
    def c(y, u, hist, sp):                                # forma incremental: solo proporcional e integral
        e = sp - y; du = kc * (e - st["e"] + e / ti); st["e"] = e
        return u + du
    return c

def mpc(P=30, M=4, peso=60.0, ret=RET):
    S = np.array([0 if j < ret else KP * (1 - a ** (j - ret + 1)) for j in range(P)])  # escalón
    G = np.array([[S[j - m] if j >= m else 0 for m in range(M)] for j in range(P)])
    st = {"x": 0.0}
    def c(y, u, hist, sp):
        st["x"] = a * st["x"] + b * (hist[-ret] - U0)     # modelo interno
        d = y - Y0 - st["x"]                              # lo que el modelo no explica: dureza de ahora
        x, libre = st["x"], []
        for j in range(P):                                # qué pasaría si no se mueve nada
            v = hist[-ret + j + 1] if j + 1 < ret else u
            x = a * x + b * (v - U0); libre.append(Y0 + x + d)
        A = np.vstack([G, np.sqrt(peso) * np.eye(M)]); z = np.r_[sp - np.array(libre), np.zeros(M)]
        return u + lsq_linear(A, z, bounds=(-4, 4)).x[0]  # nunca más de 4 t/h por minuto
    return c

print("control          consigna  desviación  sobre el límite  t/h medias  movimiento")
def fila(nombre, ctl, sp, ret=RET):
    Y, U = corre(ctl, sp, ret); Y, U = Y[200:], U[200:]
    print(f"{nombre:16s} {sp:8d} {Y.std():10.1f} {np.mean(Y > LIM):14.1%} {U.mean():14.1f} "
          f"{np.abs(np.diff(U)).mean():10.2f}")
fila("PI lento", pid(.010, 25), 3780); fila("PI rápido", pid(.075, 9), 3780)
fila("predictivo", mpc(), 3780); fila("predictivo", mpc(), 3830)
print("ahora el retardo real pasa de 5 a 12 minutos")
fila("PI rápido", pid(.075, 9), 3780, 12); fila("predictivo viejo", mpc(), 3780, 12)
fila("predictivo nuevo", mpc(ret=12), 3780, 12)
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Proceso lineal cerca del punto de operación.** Un molino SAG tiene un máximo de potencia: pasado cierto llenado, más mineral baja la potencia. Ahí el signo de la ganancia se invierte y cualquier control lineal empuja al revés. Vigila presión o peso además de potencia.
- **La perturbación no se mide.** Si mides dureza o tamaño en la faja, dásela al controlador: podrá adelantarse.
- **Los límites son reales.** Los operadores suelen poner límites más estrechos «por si acaso». Revísalos con ellos.
- **El ruido es ruido.** Con mucho filtro agregas retardo.
- **Señales de alarma:** salida que oscila con periodo de 2 a 4 veces el retardo (ganancia alta), entrada pegada en su límite (falta capacidad), más de 20 % del tiempo en manual (nadie confía).

## Comparación con alternativas

| Control | Conviene cuando |
|---|---|
| PI o PID | una entrada, una salida, retardo corto |
| Razón, cascada, adelanto | se mide la perturbación |
| Lógica difusa o experto | sin buen modelo, con buen operador |
| Predictivo lineal | varias variables, límites y retardos |
| Predictivo con modelo aprendido | relación no lineal y muchos datos |
| Aprendizaje por refuerzo | hay simulador fiel; hoy, más de laboratorio que de planta |

## En minería y cemento

- **Els Monjos (España).** Controladores adaptativos del horno y del molino a los que se sumaron sensores virtuales: 17 % menos variación de cal libre ([Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa).
- **Molino de bolas de cemento.** Un estudio diseñó un controlador predictivo con un modelo obtenido de pruebas de escalón ([Scientific Reports, 2024](https://www.nature.com/articles/s41598-024-82708-w)). Se hizo sobre un simulador industrial.
- **Advertencias del sector.** En la misma conferencia, varios expositores dijeron que un control basado solo en datos puede ser riesgoso y que primero hay que estabilizar el proceso.
- **Dónde da más:** molienda (tonelaje contra finura), horno (cal libre contra calor), espesador (sólidos contra torque), flotación (ley contra recuperación).

## En banca

La idea de margen y variación es la de los límites de riesgo. Un banco que mide mejor su VaR diario puede usar más de su límite con el mismo riesgo. Y el horizonte deslizante (planear a 30 días, ejecutar hoy, replanear mañana) es como se maneja la tesorería.

## Errores comunes

1. **Montar control avanzado sobre lazos básicos que no funcionan.**
2. **Celebrar la menor variación y no mover la consigna.**
3. **Comparar contra un PI mal sintonizado.**
4. **No reidentificar** tras un cambio de forros.
5. **Quitarle al operador la salida a manual.**
6. **Medir el éxito por horas instaladas** y no por horas en uso.

## Práctica guiada

Controla un molino simulado con PI y con control predictivo, y compara variación, tonelaje y violaciones de límite.

1. Corre el código. Baja la consigna del PI rápido y del predictivo hasta igualar las violaciones en 0,5 % y compara toneladas.
2. Calcula Kc y Ti con la regla del paso 3 y λ = 10 min. ¿Mejora al PI rápido?
3. Dale al predictivo la dureza medida 10 minutos antes. ¿Cuánto baja la desviación?
4. Pon un límite de finura que empeora con el tonelaje.
5. Escribe cuánto vale el proyecto al año y qué haría que ese valor desaparezca.

Quedó bien si tu comparación usa el mejor PI que pudiste sintonizar.

## Preguntas de entrevista técnica

**1. ¿Cuándo no usarías MPC?** Con un lazo simple y retardo corto, o si los instrumentos no son confiables.

**2. ¿De dónde sale el beneficio económico?** De trabajar más cerca de una restricción gracias a la menor variación.

**3. ¿Cómo elimina el MPC el error permanente?** Estima la diferencia entre medición y modelo y la suma a la predicción. Es su parte integral.

**4. El MPC lleva dos meses apagado. ¿Qué investigas?** Por qué lo apagaron: consignas que incomodan, modelo viejo, un sensor malo. Suele ser confianza y no matemática.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Seborg y otros, *Process Dynamics and Control*, y Camacho y Bordons, *Model Predictive Control*.
- La optimización con restricciones está en el tema 1.10.

## Comprueba que lo entendiste

1. Con desviación de 14 kW y límite de 3 900, ¿qué consigna acepta 1 % de violaciones? Usa z = 2,33.
2. ¿Por qué un PI con ganancia alta oscila cuando crece el retardo?
3. ¿Qué cambiarías en la función objetivo si mover la alimentación desgastara el equipo?
