# Supervivencia en crédito: Cox y riesgos competitivos

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

El análisis de supervivencia no pregunta solo si un crédito cae, sino cuándo. Con eso se construye la PD de por vida, siempre que el prepago se trate como lo que es: otra forma de salir de la cartera.

## Intuición

Tienes una bandeja de focos encendidos. Algunos se queman, otros se los lleva alguien y otros siguen prendidos cuando te vas. Si quieres saber cuántos se queman en un año, los que se llevaron importan: ya no pueden quemarse en tu bandeja.

En créditos, «se queman» es default, «se los lleva alguien» es prepago y «siguen prendidos» es la censura al cierre de los datos. Kaplan-Meier trata a los que se fueron como si pudieran caer igual que los que se quedaron. Eso responde a una pregunta imaginaria: cuántos caerían si nadie pudiera prepagar. Para una provisión necesitas la real.

Cox agrega las variables. No estima cuánto dura cada crédito, sino cuántas veces más rápido cae un tipo de cliente que otro en cada momento.

## Definición formal

Sea T el tiempo hasta la salida y D el motivo: 1 default, 2 prepago.

- **Supervivencia:** S(t) = P(T > t).
- **Riesgo por causa:** hₖ(t) = tasa instantánea de salir por la causa k, dado que sigue vigente en t.
- **Incidencia acumulada:** Fₖ(t) = P(T ≤ t, D = k) = ∫₀ᵗ S(u⁻) hₖ(u) du, donde S es la supervivencia frente a todas las causas.
- **Modelo de Cox:** h(t | x) = h₀(t) · e^(βᵀx). h₀ es un riesgo base sin forma supuesta.
- **Razón de riesgos:** e^βⱼ, cuántas veces se multiplica el riesgo por una unidad más de xⱼ.
- **Censura por la derecha:** el crédito sigue vigente al cierre.
- **Truncamiento por la izquierda:** el crédito entra a la muestra cuando ya tenía antigüedad.

## Desarrollo paso a paso

**Paso 1. La verosimilitud parcial.** En el momento en que cae el crédito i, estaban en riesgo los del conjunto Rᵢ. La probabilidad de que haya sido justo él, sabiendo que cayó uno, es:

e^(βᵀxᵢ) h₀(tᵢ) / Σ_{j ∈ Rᵢ} e^(βᵀxⱼ) h₀(tᵢ) = e^(βᵀxᵢ) / Σ_{j ∈ Rᵢ} e^(βᵀxⱼ)

h₀ se cancela. Se multiplica un término por cada default y se maximiza en β. Los censurados y los prepagados no aportan un término propio, pero cuentan en los denominadores mientras estuvieron vigentes.

**Paso 2. Revisar la proporcionalidad.** Cox supone que la razón de riesgos es constante en el tiempo. Se comprueba con los residuos de Schoenfeld contra el tiempo: una tendencia indica que el efecto cambia. Soluciones: interacción con el tiempo, estratificar o partir en periodos.

**Paso 3. La incidencia con riesgos competitivos.** El estimador de Aalen-Johansen suma, en cada momento, la probabilidad de seguir vigente multiplicada por la fracción que cae:

F₁(t) = Σ_{tⱼ ≤ t} S(tⱼ₋₁) · d₁ⱼ / nⱼ

S baja con defaults y también con prepagos. En 1 − KM solo baja con defaults; por eso 1 − KM siempre es mayor o igual.

**Paso 4. Tiempo discreto.** Las carteras se miden por mes. Se arma una fila por crédito y mes vigente, con y = 1 si cae ese mes, y se ajusta una logística con la antigüedad como variable. Es fácil de explicar, acepta variables que cambian (como el desempleo) y entrega el riesgo mensual directo. Con un modelo multinomial se estiman default y prepago a la vez.

**Paso 5. De riesgos a PD de por vida.** Con riesgos anuales hₜ (default) y pₜ (prepago):

- Vigentes al inicio de t: Vₜ = Π_{s < t} (1 − hₛ − pₛ)
- PD marginal: Vₜ · hₜ
- PD de por vida: la suma de las marginales

## Ejemplo resuelto con números

**Diez créditos.** Default en los meses 3, 6 y 9. Prepago en 5, 7, 8 y 10. Tres vigentes al mes 12.

| Mes | Evento | En riesgo | 1 − KM | Vigentes antes | Aporte | Incidencia de default |
|---|---|---|---|---|---|---|
| 3 | default | 10 | 0,100 | 1,0 | 0,1 | 0,1 |
| 6 | default | 8 | 0,2125 | 0,8 | 0,1 | 0,2 |
| 9 | default | 5 | 0,370 | 0,5 | 0,1 | 0,3 |

- 1 − KM = 1 − 0,9 · 0,875 · 0,8 = **37 %**.
- Incidencia de default = **30 %**. Es exactamente 3 de 10, lo que cualquiera contaría.
- Incidencia de prepago = 40 %. Vigentes = 30 %. Las tres suman 100 %.

Con 1 − KM y 40 % de prepago las cuentas pasan de 100 %.

**Cox a mano.** Cuatro créditos y una variable x (1 = independiente). Default en t = 2 (x = 1), t = 4 (x = 0) y t = 5 (x = 1). Censura en t = 6 (x = 0). Con θ = e^β:

L(θ) = θ/(2θ + 2) · 1/(θ + 2) · θ/(θ + 1)

Derivando el logaritmo e igualando a cero: 2/θ − 2/(θ + 1) − 1/(θ + 2) = 0, que se reduce a θ² − θ − 4 = 0. Entonces θ = (1 + √17)/2 = **2,56** y β = 0,94. Con cuatro casos el intervalo es enorme; sirve para ver el mecanismo.

En la simulación de 600 créditos con razón verdadera de 2, Cox estima 1,81 con intervalo de 1,39 a 2,36.

**PD de por vida.** Riesgos anuales de default: 2 %, 3 % y 2,5 %. De prepago: 10 %, 15 % y 20 %.

| Año | Vigentes | PD marginal con prepago | Sin prepago |
|---|---|---|---|
| 1 | 1,0000 | 2,00 % | 2,00 % |
| 2 | 0,8800 | 2,64 % | 2,94 % |
| 3 | 0,7216 | 1,80 % | 2,38 % |
| Total |  | **6,44 %** | 7,32 % |

Ignorar el prepago infla la PD de por vida en casi 14 %.

## En Python

```python
import numpy as np

# Diez créditos: meses observados y desenlace (1 default, 2 prepago, 0 censura)
t = np.array([3, 5, 6, 7, 8, 9, 10, 12, 12, 12])
d = np.array([1, 2, 1, 2, 2, 1, 2, 0, 0, 0])

km, s_todos, inc = 1.0, 1.0, {1: 0.0, 2: 0.0}
for u in np.unique(t[d > 0]):
    n = (t >= u).sum()
    km *= 1 - ((t == u) & (d == 1)).sum() / n          # trata el prepago como censura
    for k in inc:                                       # Aalen-Johansen
        inc[k] += s_todos * ((t == u) & (d == k)).sum() / n
    s_todos *= 1 - ((t == u) & (d > 0)).sum() / n
print(f"1 - KM: {1 - km:.4f} | incidencia de default: {inc[1]:.4f} | de prepago: {inc[2]:.4f}")

# Cox con una covariable: verosimilitud parcial y Newton-Raphson (sin empates)
def cox(tiempo, evento, x, it=25):
    b = 0.0
    for _ in range(it):
        g = h = 0.0
        for i in np.where(evento)[0]:
            r = tiempo >= tiempo[i]
            w = np.exp(b * x[r]); m = (w * x[r]).sum() / w.sum()
            g += x[i] - m
            h += (w * x[r] ** 2).sum() / w.sum() - m ** 2
        b += g / h
    return b, 1 / np.sqrt(h)

b, ee = cox(np.array([2, 4, 5, 6.]), np.array([1, 1, 1, 0], bool), np.array([1, 0, 1, 0.]))
print(f"Ejemplo a mano: beta {b:.4f}, razón de riesgos {np.exp(b):.4f}")

rng = np.random.default_rng(1)                          # cartera simulada con HR = 2
x = (rng.random(600) < 0.4).astype(float)
T = rng.exponential(1 / (0.012 * np.exp(np.log(2) * x))); C = rng.uniform(12, 48, 600)
b, ee = cox(np.minimum(T, C), T <= C, x)
print(f"Simulación: HR {np.exp(b):.2f}, IC 95% ({np.exp(b - 1.96*ee):.2f}, {np.exp(b + 1.96*ee):.2f})")

# PD de por vida con riesgos anuales de default y prepago
h_def, h_pre = [0.02, 0.03, 0.025], [0.10, 0.15, 0.20]
for nombre, pre in (("con prepago", h_pre), ("sin prepago", [0, 0, 0])):
    s, marg = 1.0, []
    for a, p in zip(h_def, pre):
        marg.append(s * a); s *= 1 - a - p
    print(nombre, "PD marginales:", np.round(marg, 5), "| por vida:", round(sum(marg), 5))
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Censura no informativa.** Que un crédito siga vigente al cierre no dice nada de su riesgo. Se rompe si vendes la cartera mala.
- **Riesgos proporcionales.** Grafica log(−log S) por grupo: las curvas deben ser paralelas.
- **Empates.** Con datos mensuales hay muchos defaults en el mismo mes. Usa la aproximación de Efron, no la de Breslow, o pasa a tiempo discreto.
- **Truncamiento por la izquierda.** Una cartera comprada con 14 meses de antigüedad entra al conjunto en riesgo en el mes 14, no en el 0.
- **Variables que cambian.** El desempleo del mes 10 no se conocía en el mes 0. Para explicar, úsalo; para predecir, necesitas proyectarlo.
- **La cola.** Más allá del plazo observado no hay datos. Declara cómo extrapolas.

## Comparación con alternativas

| Método | Responde | Limitación |
|---|---|---|
| Logística a 12 meses | ¿cae en 12 meses? | no da la curva, desperdicia los incompletos |
| Kaplan-Meier | curva por grupo sin supuestos | sin variables, sin competidores |
| Aalen-Johansen | incidencia real de cada causa | sin variables |
| Cox | efecto de cada variable | necesita estimar h₀ para predecir |
| Tiempo discreto | riesgo por periodo con variables | base de datos grande |
| Fine-Gray | efecto sobre la incidencia | coeficientes menos intuitivos |
| Matrices de transición | PD multiperiodo desde estados | supone Markov |

## En minería y cemento

Un forro de molino puede fallar o ser retirado en una parada programada. El retiro es un riesgo competitivo si depende de la condición del forro. Cox permite medir cuántas veces más rápido fallan los forros con mineral duro sin suponer una forma para la curva de desgaste.

## En banca

- **NIIF 9, etapa 2.** La PD de por vida necesita la curva completa. La incidencia con prepago es la que corresponde a la pérdida del contrato [verificar cómo lo trata la política contable de tu entidad].
- **Rentabilidad.** El prepago también corta intereses. El mismo modelo sirve para el valor del cliente.
- **Curvas por cosecha.** Compara 1 − KM, incidencia y porcentaje observado: el último debe coincidir con la incidencia si la cosecha ya maduró.
- **Validación.** Pedirá la prueba de proporcionalidad, el tratamiento de empates, el backtesting de la curva por antigüedad y la sensibilidad a la extrapolación.

## Errores comunes

1. **Interpretar 1 − KM como probabilidad de default cuando hay prepagos.** Sobrestima.
2. **Leer la razón de riesgos como razón de probabilidades.** Un valor de 2 no significa el doble de PD a 36 meses.
3. **Eliminar los créditos prepagados.** Sesga hacia los que se quedaron, que suelen ser los que no pudieron refinanciar.
4. **Usar variables del futuro** en la fila de un mes: el atraso del cierre, por ejemplo.
5. **Validar por filas en tiempo discreto.** Las filas del mismo crédito deben ir juntas.
6. **Extrapolar la cola con una recta** porque el gráfico «se ve recto».

## Práctica guiada

Estima la PD acumulada a 36 meses con y sin tratar el prepago como riesgo competitivo.

1. Simula 5 000 créditos con riesgo mensual de default que sube hasta el mes 12 y luego baja, y prepago creciente. Censura a los 36 meses.
2. Calcula 1 − KM y la incidencia con las funciones del código.
3. Cuenta directamente qué porcentaje cayó: debe coincidir con la incidencia.
4. Agrega una variable con razón de riesgos de 1,8 y recupérala con Cox.
5. Arma la base crédito-mes, ajusta la logística en tiempo discreto y compara las tres curvas.

Quedó bien si la incidencia y el conteo difieren solo por redondeo y si Cox contiene el 1,8 en su intervalo.

## Preguntas de entrevista técnica

**1. ¿Por qué desaparece h₀ en Cox?** Porque la verosimilitud compara, en cada default, al que cayó con los que estaban en riesgo en ese instante. Todos comparten el mismo h₀, y se cancela.

**2. ¿Cuándo prefieres tiempo discreto?** Con datos mensuales, muchos empates y variables macro. Es una logística: se integra al resto de los modelos y al monitoreo.

**3. ¿El prepago es censura?** Solo si preguntas qué pasaría sin prepago. Para la pérdida real del contrato es un riesgo competitivo.

**4. Los residuos de Schoenfeld del puntaje muestran tendencia. ¿Qué significa?** El puntaje ordena mucho al inicio y menos después. Agrego una interacción con el tiempo y la PD de por vida cambia de forma, no solo de nivel.

## Dónde profundizar en tu cuaderno

- *37 - Theory of Statistics (1995) - Mark J. Schervish*: por su título, para verosimilitud.
- Tu tema 3.9 desarrolla Kaplan-Meier paso a paso y es la base de este.
- Conviene agregar a Baesens, Roesch y Scheule, *Credit Risk Analytics*, y a Bellini, *IFRS 9 and CECL Credit Risk Modelling and Validation*.

## Comprueba que lo entendiste

1. En el ejemplo de diez créditos, cambia el prepago del mes 5 por censura. ¿Qué curva cambia y cuál no?
2. Con riesgos de default de 1 %, 2 % y 3 % y prepago de 20 % anual constante, calcula la PD de por vida a tres años.
3. ¿Por qué eliminar a los prepagados y tratarlos como censura dan respuestas distintas? ¿Cuál se parece más a la pérdida real?
