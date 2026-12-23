# Experimentos aleatorizados y pruebas A/B

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Si una moneda decide quién recibe el cambio, los dos grupos son iguales en todo lo demás, también en lo que no se te ocurrió medir. La diferencia que aparezca después es del cambio.

## Intuición

Quieres saber si un abono nuevo rinde más. Lo pruebas en la chacra de tu primo, que tiene mejor agua, y rinde el doble. ¿Fue el abono o el agua?

Ahora divides cada chacra en surcos y lanzas una moneda por surco. Unos caen en tierra buena y otros en mala, en los dos grupos por igual. Si los surcos con abono rinden más, ya no puedes echarle la culpa al agua.

El sorteo es lo único que reparte por igual lo que no conoces. Un modelo con cien variables controla esas cien. La moneda controla todas.

Pero la moneda solo te protege si la respetas: no mover surcos de grupo después, no contar solo los surcos «que se dejaron abonar» y no terminar la cosecha el primer día que vas ganando.

## Definición formal

- **Unidad de asignación:** qué se sortea. Cliente, agencia, semana. Dos créditos del mismo cliente van al mismo grupo.
- **Métrica principal:** una sola, elegida antes. **De resguardo:** lo que no puede empeorar más de cierto límite.
- **Hipótesis nula:** los dos grupos tienen la misma tasa.
- **Error tipo I (α):** declarar ganador a quien no lo es. Usual, 5 %.
- **Potencia:** probabilidad de detectar el efecto si existe. Usual, 80 %.
- **Efecto mínimo:** el más chico que haría que valga la pena cambiar.
- **Intención de tratar:** se compara a todos los sorteados según su grupo, hayan recibido el cambio o no.

**Tamaño por grupo** para comparar dos proporciones p y q:

n = (z₁₋α/₂ + z_potencia)² · [ p(1 − p) + q(1 − q) ] / (q − p)²

Con 5 % y 80 %, el primer factor es (1,96 + 0,84)² = 7,85.

## Desarrollo paso a paso

**Paso 1. Escribir la pregunta y la decisión.** «Si B sube el pago al menos 2 puntos y las quejas no suben más de 0,30, lo usamos.» Antes de ver datos.

**Paso 2. Elegir la unidad.** Si los clientes se hablan entre sí o comparten analista, sortea agencias (tema 4.14).

**Paso 3. Tamaño y duración.** Semanas completas: los lunes no pagan como los viernes.

**Paso 4. Sortear y guardar** quién quedó en qué grupo, con fecha.

**Paso 5. Revisar el reparto.** Si esperabas 50/50 y salió 10 000 contra 9 450, algo se rompió. Se prueba con ji cuadrado. Si falla, no se analiza nada más.

**Paso 6. Comparar por intención de tratar** con diferencia, intervalo y valor p.

**Paso 7. Mirar los resguardos** con la misma seriedad.

**Paso 8. Decidir:** lanzar, iterar o descartar. Y anotar lo aprendido aunque pierda.

## Ejemplo resuelto con números

**Tamaño a mano.** Hoy paga 42 % y quieres detectar 3 puntos:

- 0,42 · 0,58 + 0,45 · 0,55 = 0,2436 + 0,2475 = 0,4911.
- n = 7,85 · 0,4911 / 0,03² = **4 283** por grupo.

| Efecto que quieres detectar | Personas por grupo |
|---|---|
| 5 puntos | 1 547 |
| 3 puntos | 4 283 |
| 2 puntos | 9 615 |
| 1 punto | **38 358** |

La mitad del efecto pide cuatro veces más gente. Por eso conviene probar ideas grandes.

**La prueba.** Dos mensajes de cobranza a 20 000 clientes con 1 a 15 días de atraso. El reparto fue 9 987 y 10 013, con p = 0,85: sano.

| Métrica | A | B | Diferencia (puntos) | p |
|---|---|---|---|---|
| **Pago, todos los sorteados** | 40,60 % | 43,38 % | **+2,78** [+1,41; +4,15] | 0,0001 |
| Pago, solo quienes lo abrieron | 42,80 % | 43,98 % | +1,17 [−0,81; +3,16] | 0,25 |
| Quejas (máximo +0,30) | 0,56 % | 0,88 % | **+0,32** [+0,08; +0,55] | 0,008 |

**La segunda fila es una trampa.** Suena razonable mirar solo a quienes abrieron el mensaje, y el efecto casi desaparece. El motivo: el mensaje A lo abrían sobre todo los que ya pensaban pagar; el B lo abre cualquiera. Al filtrar por «abrió» comparas dos grupos distintos y rompes el sorteo. **Nunca filtres por algo que pasó después de asignar.**

**La tercera fila obliga a pensar.** B gana en pago y se pasa del límite de quejas. En 10 000 clientes son 278 pagos más, unos S/ 86 180, y 32 quejas más. La regla escrita antes dice que no se lanza: se itera con un tono más amable. Si la regla no hubiera existido, alguien habría dicho «solo se pasó por dos centésimas».

**Mirar todos los días.** Se simularon 4 000 pruebas con dos mensajes **idénticos**:

| Cómo se decide | Falsos ganadores |
|---|---|
| Mirando solo el último día | 5,3 % |
| Parando el primer día significativo | **25,1 %** |

Uno de cada cuatro «ganadores» no existe. Para mirar veinte días sin engañarse, el umbral sube de 1,96 a 2,70.

## En Python

```python
import numpy as np
from scipy.stats import norm, chisquare
rng = np.random.default_rng(23)
def tamano(p, efecto, alfa=.05, potencia=.80):                            # personas por grupo, dos proporciones
    q = p + efecto; z = norm.ppf(1 - alfa/2) + norm.ppf(potencia)
    return int(np.ceil(z**2*(p*(1 - p) + q*(1 - q))/efecto**2))
print("personas por grupo si hoy paga 42 %:", {f"+{e} puntos": tamano(.42, e/100) for e in (1, 2, 3, 5)})

# ---------- la prueba: dos mensajes de cobranza para clientes con 1 a 15 días de atraso ----------
n = 20_000; B = rng.random(n) < .5; base = .58 - .022*rng.integers(1, 16, n)               # sorteo por cliente
llega = rng.random(n) < .82; ef = B*llega                                 # a 18 % no le llegó ningún mensaje
paga = rng.random(n) < base + .035*ef                                     # B suma 3,5 puntos a quien lo recibe
queja = rng.random(n) < .0060 + .0045*ef
abre = llega & (rng.random(n) < np.where(B, .70, .05 + 1.1*base))         # A lo abre más quien ya pensaba pagar
def reparto(q, a, b): print(f"reparto {q}: {a} y {b}, p = {chisquare([a, b]).pvalue:.5f}")
print(); reparto("de esta prueba", (~B).sum(), B.sum()); reparto("con un sistema que falla", 10_000, 9_450)
def linea(q, y, m):                                                    # diferencia, intervalo de 95 % y valor p
    a, b = y[~B & m]*1.0, y[B & m]*1.0; d = b.mean() - a.mean(); ee = np.sqrt(a.var()/len(a) + b.var()/len(b))
    print(f"{q:34s} A {a.mean():6.2%}  B {b.mean():6.2%}  dif. {100*d:+.2f} [{100*(d - 1.96*ee):+.2f}, "
          f"{100*(d + 1.96*ee):+.2f}] puntos, p = {2*norm.sf(abs(d/ee)):.4f}")
todos = np.ones(n, bool); linea("pago, todos los sorteados", paga, todos)
linea("pago, solo quienes lo abrieron", paga, abre); linea("quejas, máximo aceptado +0,30", queja, todos)

# ---------- mirar todos los días: cuántas veces se declara un ganador que no existe ----------
def espia(sims=4000, dias=20, por_dia=500, p=.42):                        # los dos mensajes son iguales
    a, b = (rng.binomial(por_dia, p, (sims, dias)).cumsum(1) for _ in "AB"); m = por_dia*np.arange(1, dias + 1)
    pa, pb = a/m, b/m; return np.abs(pb - pa)/np.sqrt((pa*(1 - pa) + pb*(1 - pb))/m)
z = espia(); u = np.quantile(z.max(1), .95)
print(f"\nmensajes iguales: mirando solo el último día, {np.mean(z[:, -1] > 1.96):.1%} de falsos ganadores")
print(f"parando el primer día que sale significativo, {np.mean((z > 1.96).any(1)):.1%}")
print(f"para mirar 20 días sin engañarse, el umbral sube de 1,96 a {u:.2f}")
# ---------- a mano: el valor de adoptar B en 10 000 clientes ----------
mas = 10_000*.0278; print(f"{mas:.0f} pagos más de S/ 310 = S/ {mas*310:,.0f}; {10_000*.0032:.0f} quejas más")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **El tratamiento de uno no afecta a otro.** Falla si los clientes comparan mensajes o si un gestor atiende a los dos grupos.
- **Efecto novedad.** Lo nuevo llama la atención la primera semana. Mira el efecto semana por semana antes de anualizarlo.
- **Eventos raros.** Con mora de 1 %, detectar un cambio de 0,2 puntos pide más de 40 000 por grupo. Usa una métrica más frecuente como primera señal.
- **Muchas métricas.** Con veinte, una sale significativa por azar (tema 3.12).
- **No siempre se puede sortear.** Precio distinto para clientes iguales, negar una ayuda conocida o tocar un derecho pide revisión legal y ética.

## Comparación con alternativas

| Método | Qué exige | Cuándo |
|---|---|---|
| **Sorteo** | poder decidir quién recibe | siempre que se pueda |
| Diferencias en diferencias (4.5) | grupos con la misma tendencia | cambio ya aplicado en una zona |
| Regresión discontinua (4.7) | un corte claro | políticas por puntaje |
| Emparejamiento (4.4) | medir todo lo que importa | datos históricos |
| Antes y después | que nada más haya cambiado | casi nunca |

## En minería y cemento

Probar un aditivo de molienda encendido y apagado por turnos al azar es una prueba A/B. La unidad no es la tonelada: es el turno. Cien mil toneladas en veinte turnos son veinte datos (tema 4.15).

## En banca

- **Campeón y retador.** Es una prueba A/B donde el retador recibe poco tráfico porque un error cuesta caro (tema 12.33).
- **Líneas de crédito.** Sin sorteo, parece que subir la línea baja la mora. Es que se la subían a los buenos (tema 12.34).
- **Cobranza.** El grupo sin gestión duele, y es el único que dice cuántos habrían pagado solos.
- **Anuncios de empleo.** Ocho de los 33 revisados piden pruebas A/B o campeón y retador. El del BCP pide evaluar el efecto de una intervención.

## Errores comunes

1. **Mirar cada día y parar** cuando sale significativo.
2. **Analizar solo a quienes abrieron, contestaron o aceptaron.**
3. **Seguir adelante con un reparto roto.**
4. **Cambiar la métrica principal** al ver los resultados.
5. **Decir «no hay efecto»** cuando la muestra no alcanzaba para verlo.
6. **Sortear créditos** cuando la misma persona tiene tres.

## Práctica guiada

Planifica y analiza una prueba de dos mensajes de cobranza con métrica de pago y resguardo de reclamos.

1. Corre el código. Baja la muestra a 4 000. ¿Sigue siendo significativo el efecto? ¿Y las quejas?
2. Cambia la probabilidad de abrir de B a 0,50 y mira qué pasa con la fila de quienes abrieron.
3. Agrega un efecto novedad: 6 puntos la primera semana y 1,5 después. ¿Qué anunciarías si la prueba dura una semana?
4. Calcula el tamaño para detectar 0,2 puntos en una mora de 3 %.
5. Escribe el plan en una página, pásaselo a otra persona y pídele que tome la decisión con tu tabla.

Quedó bien si esa persona decide lo mismo que tú sin preguntarte.

## Preguntas de entrevista técnica

**1. ¿Por qué sortear y no usar un modelo con muchas variables?** El modelo controla lo que mediste. El sorteo equilibra también lo que no.

**2. ¿Qué es intención de tratar?** Comparar por el grupo asignado, sin importar quién recibió de verdad el cambio. Conserva el sorteo y mide lo que pasaría al lanzarlo.

**3. El reparto salió 52/48 y esperabas 50/50. ¿Qué haces?** Con muchos casos, eso no es azar. Paro, busco la causa en la asignación o en el registro y no interpreto resultados.

**4. ¿Se puede mirar antes del final?** Sí, si el método lo prevé: umbrales más exigentes o pruebas secuenciales. Mirar con 1,96 cada día sube los falsos positivos de 5 % a cerca de 25 % en este ejemplo.

## Dónde profundizar en tu cuaderno

- *69 - A primer course in Causal Inference* y *208 - Causal Inference (2023) Paul R. Rosenbaum*: por sus títulos, para experimentos y su lógica.
- *211 - Causal Inference: The Mixtape (2021) Scott Cunningham*: por su título, para lo que se hace cuando no hay sorteo.
- Conviene agregar a Kohavi, Tang y Xu, *Trustworthy Online Controlled Experiments*.

## Comprueba que lo entendiste

1. ¿Cuántas personas por grupo hacen falta para detectar 4 puntos si hoy paga 42 %?
2. Un colega compara a quienes contestaron la llamada con quienes no. ¿Qué está midiendo?
3. Tu prueba da +0,8 puntos [−0,5; +2,1]. ¿Qué le dices a tu jefe?
