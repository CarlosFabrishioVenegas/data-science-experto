# Potencia, tamaño de muestra y comparaciones múltiples

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

Antes de medir hay que saber si la muestra alcanza para ver lo que importa. Y cuando se miran muchas cosas a la vez, hay que cobrar por cada mirada.

## Intuición

Buscas un arete en la alfombra. Con la luz del celular quizá no lo ves aunque esté ahí. Decir «no hay arete» sería apresurado: con esa luz no podías verlo. La **potencia** es la calidad de tu luz.

Con una luz potente ves aretes, y también pelusas. Por eso hay que decidir antes qué tamaño de cosa te interesa: un arete, no una miga.

El segundo problema es el contrario. Revisas cuarenta alfombras y en dos te parece ver algo que brilla. ¿Encontraste dos aretes? Con cuarenta intentos, un par de brillos falsos es lo normal.

## Definición formal

**Potencia** = probabilidad de detectar un efecto de tamaño δ si existe. Lo usual es 80 % o 90 %.

**Tamaño por grupo, dos tasas:** n = (z_{1−α/2} + z_{1−β})²·[p₁(1 − p₁) + p₂(1 − p₂)]/(p₁ − p₂)².

Con α = 5 % y potencia 80 %, (1,96 + 0,84)² = 7,85.

**Efecto mínimo detectable:** lo mismo despejado al revés. Útil cuando la muestra ya está dada.

**No inferioridad:** H₀ es «el nuevo es peor en más de un margen M». Se acepta el nuevo si el límite superior del intervalo queda debajo de M.

**Muchas pruebas a la vez:**

- **Error familiar:** probabilidad de al menos una falsa. **Bonferroni:** usar α/m. **Holm:** lo mismo, por pasos, y nunca es peor;
- **Tasa de falsos descubrimientos (FDR):** qué parte de lo hallado es falso. **Benjamini-Hochberg** la controla y encuentra más.

## Desarrollo paso a paso

**Paso 1. Preguntar por el efecto que importa.** «¿Desde cuánta mora extra dejarías de usar este corte?». Esa respuesta es δ, y la da el negocio.

**Paso 2. Conseguir la línea base** y su variación.

**Paso 3. Calcular n** con la fórmula o, si el diseño es raro, simulando.

**Paso 4. Ver si se puede.** Si pide cuatro años de solicitudes: aumenta δ, usa una medida que madure antes (mora a 30 días) o reduce el ruido (tema 4.14).

**Paso 5. Corregir por grupos.** Si la unidad es la agencia y no el cliente, multiplica n por 1 + (m − 1)·ρ, donde m es el tamaño del grupo y ρ el parecido interno.

**Paso 6. Decidir qué comparaciones son principales** (una o dos) y cuáles exploratorias. Las segundas, con FDR.

**Paso 7. Escribir el plan** con fecha y no moverlo.

**Paso 8. Al final, intervalo.** La potencia ya cumplió su trabajo antes de empezar.

## Ejemplo resuelto con números

**Un corte de aprobación nuevo.** Se quiere detectar que la mora suba de 4,0 % a 4,5 %.

n = 7,85·(0,0384 + 0,0430)/0,005² = 7,85·0,0814/0,000025 = **25 549 por grupo**.

La simulación lo confirma: con ese tamaño se detecta en 80,3 % de los casos. Con 5 000 por grupo, solo en **24 %**.

| Por grupo | Lo mínimo que puedes ver |
|---|---|
| 5 000 | 1,10 puntos |
| 10 000 | 0,78 |
| 25 000 | 0,49 |
| 50 000 | 0,35 |

La muestra crece con el **cuadrado** de la finura: ver la mitad cuesta cuatro veces más.

**No inferioridad.** Un proceso más barato se acepta si la mora no sube más de 0,5 puntos. El actual tiene 600 malos de 15 000:

- Con 610 malos: diferencia de +0,07, límite superior de 0,44. **Sirve.**
- Con 660: +0,40, límite superior 0,78. **No se demostró.** Aunque la diferencia sea menor que el margen.

**Cuarenta comparaciones,** de las que 8 tienen efecto real:

| Ajuste | Alguna falsa | Encuentra de las reales | Falso entre lo hallado |
|---|---|---|---|
| Ninguno | **80 %** | 89 % | 17 % |
| Bonferroni | 4 % | 49 % | 1 % |
| Holm | 4 % | 50 % | 1 % |
| **Benjamini-Hochberg** | 23 % | **70 %** | 4 % |

¿Cuál usar? Si cada error cuesta caro (cerrar una agencia), Holm. Si vas a investigar lo que salga (qué segmentos mirar), Benjamini-Hochberg: aceptas que 1 de cada 20 pistas sea falsa a cambio de encontrar muchas más.

**La trampa de la potencia calculada después.** Muchos reportan «no salió significativo, pero la potencia observada era de 25 %». Ese número es el p-valor disfrazado:

| p | Potencia «observada» |
|---|---|
| 0,01 | 73 % |
| 0,05 | 50 % |
| 0,20 | 25 % |
| 0,50 | 10 % |

Siempre la misma correspondencia. No agrega nada.

**Lo que hace una muestra chica.** Con 2 000 por grupo se detecta 12 % de las veces, y cuando se detecta el efecto reportado es de **1,56 puntos**: tres veces el real. En 2 % de los casos sale con el signo al revés. Un estudio pequeño que «funciona» promete de más.

## En Python

```python
import numpy as np
from scipy.stats import norm
rng = np.random.default_rng(6); Z = norm.ppf

# 1. Tamaño de muestra para detectar que la mora sube de 4,0 % a 4,5 %
def tamano(p1, p2, alfa=.05, pot=.8, colas=2):
    return (Z(1 - alfa/colas) + Z(pot))**2*(p1*(1 - p1) + p2*(1 - p2))/(p1 - p2)**2
def potencia(p1, p2, n, alfa=.05):
    return norm.cdf(abs(p1 - p2)/np.sqrt((p1*(1 - p1) + p2*(1 - p2))/n) - Z(1 - alfa/2))
n = int(np.ceil(tamano(.040, .045)))
print(f"por grupo: {n:,}; con 5 000 por grupo la potencia es {potencia(.04, .045, 5000):.0%}")
a, b = rng.binomial(n, .040, 40_000)/n, rng.binomial(n, .045, 40_000)/n; q = (a + b)/2
print(f"comprobación simulada: {np.mean(np.abs(a - b)/np.sqrt(2*q*(1 - q)/n) > 1.96):.1%} de detecciones")
mde = lambda n, p=.04: (Z(.975) + Z(.8))*np.sqrt(2*p*(1 - p)/n)
print("efecto mínimo detectable:", {k: f"{mde(k):.2%}" for k in (5_000, 10_000, 25_000, 50_000)})

# 2. No inferioridad: el proceso nuevo es más barato; se acepta si la mora no sube más de 0,5 puntos
def no_inferior(m1, n1, m2, n2, margen=.005):
    p1, p2 = m1/n1, m2/n2; ee = np.sqrt(p1*(1 - p1)/n1 + p2*(1 - p2)/n2); return p2 - p1, p2 - p1 + 1.645*ee
for m2 in (610, 660):
    d, sup = no_inferior(600, 15_000, m2, 15_000)
    print(f"nuevo con {m2} malos: diferencia {d:+.2%}, límite superior {sup:.2%} →",
          "sirve" if sup < .005 else "no se demostró")

# 3. Cuarenta comparaciones a la vez: 8 tienen efecto y 32 no
def ajustes(p, alfa=.05):
    m = len(p); o = np.argsort(p); r = {}; r["sin ajuste"] = p < alfa; r["Bonferroni"] = p < alfa/m
    paso = p[o] <= alfa/(m - np.arange(m)); k = m if paso.all() else np.argmin(paso)
    h = np.zeros(m, bool); h[o[:k]] = True
    c = np.flatnonzero(p[o] <= alfa*np.arange(1, m + 1)/m); f = np.zeros(m, bool)
    if len(c): f[o[:c[-1] + 1]] = True
    r["Holm"], r["Benjamini-Hochberg"] = h, f; return r
S = {}
for _ in range(6000):
    ef = np.r_[np.full(8, 3.2), np.zeros(32)]; p = 2*norm.sf(np.abs(rng.normal(ef, 1)))
    for q, r in ajustes(p).items():
        malas, buenas = r[8:].sum(), r[:8].sum()
        S.setdefault(q, []).append((malas > 0, buenas/8, malas/max(1, r.sum())))
for q, v in S.items():
    f, pw, fdr = np.mean(v, 0)
    print(f"{q:19s} alguna falsa {f:4.0%}; encuentra {pw:4.0%} de las reales; falso de lo hallado {fdr:3.0%}")

# 4. La potencia «observada» no dice nada nuevo: es el p-valor con otro disfraz
print("p → potencia calculada después:", {p: f"{norm.cdf(Z(1 - p/2) - 1.96):.0%}" for p in (.01, .05, .2, .5)})

# 5. Estudios chicos que salen significativos exageran el efecto
for n in (2_000, 25_000):
    a, b = rng.binomial(n, .040, 60_000)/n, rng.binomial(n, .045, 60_000)/n; d = b - a
    s = np.abs(d)/np.sqrt((a + b)/2*(1 - (a + b)/2)*2/n) > 1.96
    print(f"n = {n:6,d}: detecta {s.mean():.0%}; cuando detecta dice {np.abs(d[s]).mean():.2%} (real 0,50 %); "
          f"signo al revés, {(d[s] < 0).mean():.0%}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Línea base equivocada.** Si la mora real es 2 % y no 4 %, el n cambia. Haz la cuenta para tres valores.
- **Abandono y contaminación.** Si 10 % del grupo de prueba recibe el trato anterior, el efecto se diluye. Divide n entre 0,9².
- **Comparaciones correlacionadas.** Bonferroni se vuelve demasiado estricto. Usa permutaciones.
- **Supervivencia.** Lo que cuenta es el número de **eventos** y no el de clientes. Con 50 defaults no hay milagro.
- **Miradas intermedias.** Planéalas y paga por ellas con un diseño secuencial (tema 4.14).

## Comparación con alternativas

| Situación | Herramienta |
|---|---|
| dos tasas o dos medias | fórmula |
| diseño con grupos, abandono, curvas | simulación |
| la muestra ya está dada | efecto mínimo detectable |
| «que no sea peor» | no inferioridad |
| «que sean iguales» | equivalencia (dos pruebas de un lado) |
| pocas pruebas críticas | Holm |
| cientos de pistas | Benjamini-Hochberg |

## En minería y cemento

- **Prueba en planta con turnos.** ¿Cuántos turnos para ver 1,5 % de ahorro de energía con 3 % de variación? n = 2·7,85·(3/1,5)² = 63 por grupo: dos meses alternando.
- **Aditivos en laboratorio.** Con tres moliendas por aditivo solo verás diferencias enormes. Calcula antes.
- **Doscientas señales contra una falla.** Benjamini-Hochberg y después confirmar en otro equipo.

## En banca

- **Validación por tramos.** Diez tramos por cuatro trimestres son 40 pruebas. Sin ajuste, un modelo perfecto muestra algún «rechazo» casi siempre: 1 − 0,95⁴⁰ = 87 %. Que un tramo falle no es un hallazgo por sí solo.
- **Carteras con pocos defaults.** Di qué diferencia de Gini o de PD habrías podido detectar. Es más honesto que «no se encontraron desviaciones».
- **Pruebas de precio y política.** La muestra que cabe en el presupuesto define qué pregunta puedes hacer.

## Errores comunes

1. **Calcular la potencia después del experimento con el efecto observado.**
2. **Elegir δ para que el n salga cómodo.**
3. **Concluir que no hay efecto** con una prueba que no podía verlo.
4. **Ajustar por las pruebas publicadas** y callar las otras.
5. **Contar cuotas o días** como si fueran clientes independientes.

## Práctica guiada

Diseña una prueba de un nuevo corte de aprobación que detecte 0,5 puntos de mora con 80 % de potencia.

1. Rehaz a mano el n del ejemplo y repítelo con potencia de 90 %.
2. Con 1 200 solicitudes por mes en la franja del corte, ¿cuántos meses necesitas? ¿Es viable?
3. Propón una medida que madure antes y calcula su n.
4. Cambia en el código a 20 efectos reales de 40. ¿Quién gana más, Holm o Benjamini-Hochberg?
5. Escribe el plan de una página: pregunta, medida, n, duración, quién puede parar la prueba.

Quedó bien si el plan dice qué harás con cada resultado posible.

## Preguntas de entrevista técnica

**1. ¿De qué depende la potencia?** Del tamaño del efecto, de la variación, de la muestra y del α.

**2. ¿Por qué no usar potencia observada?** Porque es función del p-valor. No aporta información nueva sobre el experimento.

**3. ¿Diferencia entre controlar el error familiar y la FDR?** El primero cuida que no haya **ninguna** falsa. La FDR cuida la **proporción** de falsas entre lo que anuncias.

**4. ¿Qué es la no inferioridad?** Demostrar que lo nuevo no es peor en más de un margen acordado antes. No es lo mismo que «no hubo diferencia significativa».

## Dónde profundizar en tu cuaderno

- *37 - Theory of Statistics (1995) - Mark J. Schervish*, en tu cuaderno 03: por su título, para la teoría de pruebas.
- Conviene agregar: Cohen, *Statistical Power Analysis for the Behavioral Sciences*.

## Comprueba que lo entendiste

1. ¿Cuánto crece n si quieres ver 0,25 puntos en vez de 0,5?
2. De 60 pruebas, 6 salieron con p < 0,05. ¿Cuántas esperarías por azar?
3. ¿Por qué un estudio pequeño y significativo suele exagerar?
