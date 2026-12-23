# Estrategia de admisión: reglas, campeón y retador

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Un modelo da un número; una estrategia da una respuesta. Entre los dos hay reglas, cortes, excepciones y pruebas, y ahí suele perderse o ganarse más dinero que en dos puntos de Gini.

## Intuición

Un guardia de discoteca tiene una lista de reglas que fue creciendo. No entran sin documento. No entran con mochila. No entran los de zapatillas blancas, porque una vez hubo una pelea y uno las llevaba.

Cada regla nació por algo. Nadie las volvió a revisar. La de las zapatillas deja afuera a veinte clientes buenos por noche y no evitó ninguna pelea más.

Las políticas de crédito envejecen igual. La forma de saber qué regla sirve no es discutirla: es mirar a quiénes rechaza **ella sola** y qué habría pasado con ellos.

## Definición formal

- **Regla dura:** rechaza sin mirar el puntaje. Puede ser legal (lista de sanciones), de política (carga máxima) o de costumbre.
- **Corte:** puntaje mínimo para aprobar.
- **Rechazo exclusivo de una regla:** solicitudes que pasan todo lo demás y solo caen por ella. Mide su aporte real.
- **Mora de equilibrio:** la que deja el resultado en cero.

mora de equilibrio = G / (G + P)

G es lo que deja un buen cliente y P lo que se pierde con uno malo. Una regla aporta si la mora de sus rechazos exclusivos está **por encima** de ese valor.

- **Campeón:** la estrategia vigente. **Retador:** la alternativa que recibe una parte pequeña y elegida al azar.
- **Excepción:** aprobación o rechazo contra la estrategia, decidida por una persona.
- **Motivo principal de rechazo:** la razón que más pesó, dicha al cliente en palabras simples.

## Desarrollo paso a paso

**Paso 1. Dibujar el flujo real.** Datos, reglas legales, reglas de política, puntaje, capacidad de pago, precio y monto. Mira el código del motor, no el manual.

**Paso 2. Contar.** Cuántos caen en cada paso y cuántos cae cada regla ella sola.

**Paso 3. Valorar.** Mora de esos rechazos exclusivos contra la mora de equilibrio.

**Paso 4. ¿De dónde sale esa mora?** Este es el nudo. A los rechazados nunca les prestaste, así que no tienes su historia. Hay tres fuentes, de peor a mejor:

1. el modelo, que no aprendió de ellos;
2. cómo pagaron en otras entidades, según el buró;
3. **una prueba:** aprobar al azar una muestra pequeña.

**Paso 5. Diseñar el retador.** Una sola idea por prueba: qué cambia, en quiénes, con qué tamaño, cuánto dura y cuánto se puede perder como máximo.

**Paso 6. Sortear.** El sistema asigna al azar y guarda el grupo. Si un analista elige a quién mandar al retador, ya no hay prueba.

**Paso 7. Leer temprano con cuidado.** Primer pago incumplido y mora de 30 días a los 3 meses son señales; la decisión espera la ventana completa o un criterio fijado antes.

**Paso 8. Desplegar** por etapas, con una forma de volver atrás en minutos.

**Matriz de dos puntajes.** Con un puntaje propio y uno del buró se arma una cuadrícula. Las esquinas son fáciles. El valor está en las casillas donde no coinciden.

## Ejemplo resuelto con números

**A mano.** Un buen cliente deja S/ 700 y uno malo cuesta S/ 5 200:

700 / (700 + 5 200) = **11,9 %**. Un grupo con mora de 5 % conviene. Uno con 20 % no.

**20 000 solicitudes.** La política actual tiene corte de 560 y seis reglas. Aprueba 50,2 %, con mora de 3,72 % y resultado de S/ 4,83 millones.

| Regla | Rechaza | Ella sola | Mora de esos | Veredicto |
|---|---|---|---|---|
| Atraso vigente en el buró | 8,8 % | 661 | **20,9 %** | aporta |
| Carga mayor de 50 % | 16,6 % | 1 958 | **14,3 %** | aporta |
| Menos de 3 meses en el trabajo | 2,8 % | 282 | 5,3 % | sobra |
| Más de 5 consultas | 0,6 % | 26 | 3,8 % | sobra, con pocos casos |
| Menor de 23 años | 8,6 % | 903 | 3,1 % | sobra |
| Vive en zona «roja» | 11,9 % | 1 365 | 4,0 % | sobra |

Las dos últimas rechazan a 2 268 personas que pagan como cualquiera. Además, son las que un regulador miraría primero: edad y barrio (tema 7.22).

**La estrategia sin las cuatro que sobran:**

| Estrategia | Aprueba | Mora | Resultado |
|---|---|---|---|
| Campeón: 560 y seis reglas | 50,2 % | 3,72 % | 4,83 |
| **Retador: 560 y dos reglas** | **64,1 %** | **3,73 %** | **6,16** |
| Dos reglas, corte 540 | 70,7 % | 4,28 % | 6,33 |
| Dos reglas, corte 580 | 53,9 % | 3,01 % | 5,63 |

Aprueba 14 puntos más con la misma mora. El modelo no cambió ni un coeficiente.

**La prueba que lo confirma.** En la simulación conocemos la verdad. En la vida real, no: hay que comprobarla con los que solo el retador aprobaría.

- Pregunta: ¿su mora es menor de 8 %, el máximo que acepta el comité?
- Esperas 5,5 %. Con 95 % de confianza y 80 % de potencia hacen falta **652** clientes.
- Si todo saliera mal y cayeran 30 %, la pérdida sería de S/ 697 640. Ese número se aprueba **antes** de empezar.
- Resultado simulado: caen 27 de 652, 4,1 %, con un tope de 5,4 %. Se adopta.

**Motivo de rechazo.** La solicitud 291 tiene puntaje 600, suficiente. Cae por atraso vigente y por carga de 63 %. Al cliente se le dice eso, no «su perfil no cumple».

## En Python

```python
import numpy as np
from scipy.stats import norm
rng = np.random.default_rng(12); n = 20_000; inv = lambda x: 1/(1 + np.exp(-x))
# ---------- 20 000 solicitudes: en la simulación sabemos cómo pagaría cada una ----------
z = rng.normal(size=n); puntaje = np.round(600 + 45*z); edad = rng.integers(18, 76, n)     # más puntaje = mejor
atraso = rng.random(n) < inv(-2.6 - .9*z); carga = rng.beta(2.2, 4.5, n); antig = rng.gamma(1.6, 22, n)
consultas = rng.poisson(np.exp(.35 - .25*z)); roja = rng.random(n) < .12
x = -3.2 - .85*z + 1.6*atraso + 9*np.clip(carga - .45, 0, 1) + .15*np.maximum(consultas - 3, 0) + .3*(antig < 3)
cae = rng.random(n) < inv(x); GANA, PIERDE = 700, 5200                    # soles por buen y por mal cliente
REGLAS = {"atraso vigente en el buró": atraso, "carga mayor de 50 %": carga > .50,
          "menos de 3 meses en el trabajo": antig < 3, "más de 5 consultas": consultas > 5,
          "menor de 23 años": edad < 23, "vive en zona «roja»": roja}
CORTE = 560; bajo = puntaje < CORTE; alguna = lambda R: np.any([REGLAS[q] for q in R], 0)
def dice(q, ap):
    v = (ap & ~cae).sum()*GANA - (ap & cae).sum()*PIERDE
    print(f"{q:38s} aprueba {ap.mean():5.1%}  mora {cae[ap].mean():5.2%}  resultado S/ {v/1e6:5.2f} MM")
actual = ~bajo & ~alguna(REGLAS); dice("campeón: corte 560 y seis reglas", actual)

# ---------- qué aporta cada regla: a quiénes rechaza ELLA SOLA ----------
cero = GANA/(GANA + PIERDE); print(f"\nmora que deja el resultado en cero: {cero:.1%}"); sirve = []
print("regla                            rechaza  ella sola  mora de esos")
for q, r in REGLAS.items():
    solo = r & ~bajo & ~alguna([k for k in REGLAS if k != q]); m = cae[solo].mean(); sirve += [q]*int(m > cero)
    print(f"{q:32s}{r.mean():8.1%}{solo.sum():11d}{m:14.1%}   {'aporta' if m > cero else 'sobra'}")
reta = ~bajo & ~alguna(sirve); print(); dice("retador: corte 560 y dos reglas", reta)
for c in (540, 580): dice(f"dos reglas con corte {c}", (puntaje >= c) & ~alguna(sirve))

# ---------- campeón y retador: tamaño, pérdida máxima y resultado ----------
nuevos = reta & ~actual; TOPE, p1 = .08, .055                             # mora aceptable y la que se espera
m = int(np.ceil(((norm.ppf(.95)*np.sqrt(TOPE*(1 - TOPE)) + norm.ppf(.80)*np.sqrt(p1*(1 - p1)))/(TOPE - p1))**2))
print(f"\nel retador agrega {nuevos.mean():.1%} de las solicitudes; para probar una mora menor de {TOPE:.0%} "
      f"hacen falta {m}")
print(f"lo que se arriesga si su mora fuera 30 %: S/ {m*(.30*PIERDE - .70*GANA):,.0f}")
t = rng.choice(np.where(nuevos)[0], m, replace=False); d = cae[t].mean(); sup = d + 1.645*np.sqrt(d*(1 - d)/m)
print(f"resultado: caen {cae[t].sum()} de {m}, {d:.1%}; tope al 95 % {sup:.1%} → "
      f"{'adoptar' if sup < TOPE else 'seguir probando'}")
# ---------- motivo de rechazo: lo que más aleja a este cliente de la aprobación ----------
i = np.where(~bajo & atraso & (carga > .55))[0][0]
print(f"solicitud {i}: puntaje {puntaje[i]:.0f}, carga {carga[i]:.0%} →", [q for q in sirve if REGLAS[q][i]])
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Aquí se conoce la mora de los rechazados.** En tu banco no. Si alguien te muestra la tabla de reglas con datos propios, pregunta de dónde sacó la última columna.
- **Reglas que se superponen.** Dos reglas que siempre rechazan juntas tienen cero rechazos exclusivos cada una. No significa que sobren las dos: quita una y vuelve a medir.
- **Pocos casos.** 26 rechazos exclusivos no permiten afirmar nada. El tope de confianza lo diría.
- **Reglas legales.** No se prueban ni se quitan.
- **Cambia quién llega.** Si se corre la voz de que ahora apruebas a menores de 23, llegarán otros. Mira la mezcla de solicitudes después del cambio.

## Comparación con alternativas

| Forma de cambiar la política | Rapidez | ¿Se sabe qué funcionó? | Riesgo |
|---|---|---|---|
| Para todos a la vez | alta | no | alto |
| Simulación histórica | alta | en parte: ignora a los rechazados | bajo |
| **Campeón y retador** | media | sí | acotado de antemano |
| Antes y después (4.5) | media | con supuestos | medio |
| Asignación que aprende (5.14) | alta | sí, si se diseña bien | medio |

## En minería y cemento

Una planta tiene interruptores de seguridad que paran el molino. Algunos se instalaron tras una falla de hace 15 años y hoy paran la línea sin motivo. Se revisa igual: cuántas paradas causó **solo** ese interruptor y cuántas evitaron un daño. Los de seguridad personal no se tocan, como las reglas legales.

## En banca

- **Dueño.** Cada regla necesita responsable, fecha y motivo. Sin eso, no entra.
- **Excepciones.** Si pasan de 5 % de las aprobaciones, la política real es otra. Compara la mora de las excepciones con la del corte.
- **Validación.** Revisa que el motor haga lo que dice el documento, con 100 solicitudes recalculadas a mano, y que el sorteo del retador sea al azar.
- **Fintech y banco.** Los anuncios de empleo de crédito al consumo piden justo esto: diseñar reglas, cortes y pruebas, además de modelos.

## Errores comunes

1. **Cambiar la política para todos a la vez** y no poder decir qué funcionó.
2. **Juzgar una regla por la mora de todos sus rechazados,** incluidos los que otra regla ya frenaba.
3. **Evaluar solo con aprobados** y concluir que las reglas no hacen falta.
4. **Un retador con cinco cambios juntos.**
5. **Empezar la prueba sin pérdida máxima** aprobada.
6. **Dar motivos de rechazo que el cliente no puede corregir ni entender.**

## Práctica guiada

Evalúa en 20 000 solicitudes simuladas seis reglas y un puntaje, quita las que sobran y diseña la prueba que lo confirme.

1. Corre el código. Agrega una regla que rechace a quien tiene atraso o carga mayor de 60 %. ¿Cuántos rechazos exclusivos le quedan a cada una?
2. Repite la tabla usando solo la mora que predice un modelo entrenado con aprobados. ¿En qué regla te equivocas?
3. Cambia el resultado por buen cliente a S/ 400. ¿Qué reglas pasan a servir?
4. Calcula el tamaño de la prueba si el máximo aceptable es 7 % y esperas 6 %.
5. Escribe el plan en una página: cambio, población, tamaño, duración, pérdida máxima, criterio de decisión y cómo se revierte.

Quedó bien si otra persona puede ejecutar la prueba sin preguntarte y llegar a la misma decisión.

## Preguntas de entrevista técnica

**1. ¿Cómo sabes si una regla sirve?** Miro a quiénes rechaza ella sola y comparo su mora con la de equilibrio. Si es menor, la regla cuesta dinero.

**2. ¿De dónde sacas la mora de los rechazados?** De su comportamiento en otras entidades o de una prueba con aprobaciones al azar. El modelo propio no los conoce.

**3. ¿Qué tiene que decir un plan de campeón y retador?** Un cambio, asignación al azar, tamaño, duración, pérdida máxima, métrica y criterio fijado antes.

**4. ¿Qué prefieres mejorar primero, el modelo o la estrategia?** Mido las dos cosas. Aquí, quitar reglas dio 1,3 millones sin tocar el modelo. Suele ser más rápido y más barato.

## Dónde profundizar en tu cuaderno

- Las fuentes de este cuaderno no tratan estrategia de crédito, según sus títulos.
- Tus temas 4.3 (pruebas A/B), 7.13 (scorecard), 4.10 (rechazados) y 12.15 (precio y corte) son la base.
- Conviene agregar a Siddiqi, *Intelligent Credit Scoring*, y a Thomas, Crook y Edelman, *Credit Scoring and Its Applications*.

## Comprueba que lo entendiste

1. Un buen cliente deja S/ 300 y uno malo cuesta S/ 4 700. ¿Cuál es la mora de equilibrio?
2. Una regla rechaza a 3 000 personas con mora de 25 %, pero solo 12 son rechazos exclusivos. ¿La quitas?
3. Tu jefe quiere lanzar el retador en la mejor agencia «para que salga bien». ¿Qué le respondes?
