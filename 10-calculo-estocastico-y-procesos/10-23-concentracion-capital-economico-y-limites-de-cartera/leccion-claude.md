# Concentración, capital económico y límites de cartera

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los límites legales llevan la marca [verificar].

## La idea en una frase

Dos carteras pueden perder lo mismo en promedio y tener peores días muy distintos. La diferencia la hace cuánto pesa un solo deudor, un grupo o un sector, y casi ninguna medida de promedio la muestra.

## Intuición

Dos restaurantes venden S/ 100 000 al mes. Uno atiende a mil personas. El otro atiende a treinta, y una empresa vecina le compra la tercera parte.

El promedio es igual. El día que la empresa se muda, el primero ni se entera y el segundo cierra.

Un banco con tres constructoras enormes está en el segundo restaurante. Y si las tres dependen de las mismas obras públicas, no son tres clientes: se parecen bastante a uno.

## Definición formal

- **Herfindahl:** H = Σ wᵢ², con wᵢ la parte del saldo que tiene cada deudor. Va de 1/n (todos iguales) a 1 (uno solo).
- **Número equivalente de deudores:** 1/H. Es la lectura útil: «150 deudores que se comportan como 36».
- **Capital económico:** pérdida promedio en los años peores, por ejemplo 1 de cada 1 000, menos la pérdida esperada.
- **Contribución de un deudor:** cuánto pone, en promedio, en esos años peores. Las contribuciones suman el total, así que se puede repartir.
- **Varios factores:** cada deudor depende de la economía y de su sector:

Xᵢ = √ρ · ( √a · Z + √(1 − a) · S_sector ) + √(1 − ρ) · εᵢ

Cae si Xᵢ queda por debajo de Φ⁻¹(PDᵢ). Z es la economía, S el sector, ε lo propio de la empresa.

La fórmula de Basilea (tema 10.10) supone un solo factor y muchísimos deudores pequeños. Por construcción **no puede ver la concentración**.

## Desarrollo paso a paso

**Paso 1. Juntar por grupo económico.** Matriz, filiales y empresas del mismo dueño cuentan como uno. Sin este paso, todo lo que sigue sale optimista.

**Paso 2. Medir por nombre.** Los 20 mayores, su peso y 1/H.

**Paso 3. Medir por sector y región.** Agrupa por lo que los haría caer juntos: agro del norte, proveedores de una sola mina, construcción pública.

**Paso 4. Correlaciones.** La parte común sale de la historia de defaults por sector o de precios de acciones comparables. Hay pocos datos: usa dos valores y muestra el rango.

**Paso 5. Simular.** Doscientos mil años de defaults, guardando qué deudor cayó en cuál.

**Paso 6. Repartir.** Toma los años peores y promedia la pérdida de cada deudor en ellos.

**Paso 7. Convertirlo en límites.** Por deudor, por grupo y por sector, según cuánto capital estás dispuesto a perder con uno solo.

**Paso 8. Decidir qué hacer con lo que ya excede:** no renovar, vender una parte, pedir garantía o un aval de mejor calidad, o cobrar el capital que consume.

## Ejemplo resuelto con números

**Herfindahl a mano.** Cinco deudores con 50, 20, 15, 10 y 5 % del saldo:

H = 0,25 + 0,04 + 0,0225 + 0,01 + 0,0025 = **0,325**. Equivale a 1/0,325 = **3,1 deudores**.

**Dos carteras de 1 000 millones y 150 empresas:**

| Cartera | Pérdida esperada | Equivale a | Capital económico | Fórmula de Basilea |
|---|---|---|---|---|
| Todos iguales | 6,7 | 150 deudores | 82 | 66 |
| Tres grandes de 110, 80 y 60 | 6,5 | 36 deudores | **112** | 66 |

La pérdida esperada es casi la misma y la fórmula da exactamente lo mismo. El capital necesario sube 37 %. Si solo miras las dos medidas habituales, las carteras parecen gemelas.

**¿Quién pone la pérdida de los años peores?**

| Deudor | Saldo | PD | Parte de la pérdida esperada | Parte del capital | Capital por sol prestado |
|---|---|---|---|---|---|
| Grande 1 | 110 | 1,2 % | 9 % | **32 %** | 32,5 % |
| Grande 2 | 80 | 1,5 % | 8 % | 18 % | 25,0 % |
| Grande 3 | 60 | 1,8 % | 7 % | 11 % | 20,1 % |
| Otros 147 | 750 | 1,4 % | 75 % | 40 % | 5,9 % |

- El grande 1 tiene la **mejor PD** de los tres y consume más capital que nadie. Un sol prestado a él pide cinco veces y media lo que pide un sol prestado al resto.
- Si repartes el capital por pérdida esperada, le cargas 9 % en vez de 32 %. Sale barato, gana el concurso de precio y su línea crece otra vez.
- Construcción tiene 61 % del saldo y 82 % del capital, porque las tres grandes son del sector y se mueven juntas.

**Poner un tope por deudor.** Lo recortado se reparte entre los demás:

| Tope | Deudores equivalentes | Capital |
|---|---|---|
| 110 (como está) | 36 | 112 |
| 60 | 56 | 100 |
| 40 | 77 | 92 |
| 20 | 95 | 87 |

El primer recorte ahorra 12 millones; el último, 5. Desde cierto punto, bajar el límite cuesta más clientes que el capital que libera. Ahí está la discusión sobre el apetito de riesgo.

## En Python

```python
import numpy as np
from scipy.stats import norm
rng = np.random.default_rng(8); LGD, Q, RHO, ECON = .45, .999, .20, .75   # correlación y parte que es economía
# ---------- 150 empresas en tres sectores; tres nombres muy grandes, todos constructoras ----------
n = 150; sector = np.r_[np.zeros(3, int), rng.choice(3, n - 3, p=[.40, .35, .25])]; ch = np.arange(3, n)
E = np.r_[[110., 80., 60.], np.exp(rng.normal(1.4, .7, n - 3))]; E[ch] *= 750/E[ch].sum()       # 1 000 millones
PD = np.r_[[.012, .015, .018], np.exp(rng.normal(np.log(.013), .5, n - 3)).clip(.002, .08)]
NOM = ["construcción", "agro", "comercio"]
hhi = lambda x: ((x/x.sum())**2).sum(); el = lambda x: (x*PD*LGD).sum()  # Herfindahl y pérdida esperada
def simula(m=200_000, sector=sector):                                 # defaults: factor de economía y de sector
    g = np.random.default_rng(1); u = norm.ppf(PD); D = np.empty((m, n), bool)
    for a in range(0, m, 20_000):
        Z, S, e = g.normal(size=(20_000, 1)), g.normal(size=(20_000, 3)), g.normal(size=(20_000, n))
        comun = np.sqrt(ECON)*Z + np.sqrt(1 - ECON)*S[:, sector]
        D[a:a+20_000] = np.sqrt(RHO)*comun + np.sqrt(1 - RHO)*e < u
    return D
D = simula()
def capital(x):                                                  # promedio de los años peores menos lo esperado
    T = D@(x*LGD); c = D[T >= np.quantile(T, Q)].mean(0)*x*LGD - x*PD*LGD; return c.sum(), c
def basilea(x):                                                       # la fórmula, que supone cartera repartida
    w = (1 - np.exp(-50*PD))/(1 - np.exp(-50)); r = .12*w + .24*(1 - w)
    return (x*LGD*(norm.cdf((norm.ppf(PD) + np.sqrt(r)*norm.ppf(Q))/np.sqrt(1 - r)) - PD)).sum()
igual = np.full(n, 1000/n)                                               # misma suma, todos del mismo tamaño
print("cartera                 pérdida esperada  equivale a  capital  fórmula")
for q, x in [("todos iguales", igual), ("con tres grandes", E)]:
    print(f"{q:24s}{el(x):12.1f}{1/hhi(x):11.0f} deud.{capital(x)[0]:9.0f}{basilea(x):9.0f}")

# ---------- ¿quién pone la pérdida de los años peores? ----------
tot, cap = capital(E)
print("\ndeudor         saldo    PD   parte de la esperada   parte del capital   capital/saldo")
def fila(q, i):
    s, p = E[i].sum(), (E*PD)[i].sum()
    print(f"{q:14s}{s:6.0f}{p/s:7.1%}{p*LGD/el(E):16.0%}{cap[i].sum()/tot:20.0%}{cap[i].sum()/s:17.1%}")
for i in range(3): fila(f"grande {i+1}", np.array([i]))
fila("otros 147", ch)
for k in range(3): fila(NOM[k], np.where(sector == k)[0])

# ---------- límites: lo que se recorta se reparte entre los demás ----------
print()
for tope in (110, 60, 40, 20):
    x = np.minimum(E, tope); x[ch] += (1000 - x.sum())*x[ch]/x[ch].sum()
    print(f"tope de {tope:3d} por deudor: pérdida esperada {el(x):.1f}, deudores equivalentes {1/hhi(x):3.0f}, "
          f"capital {capital(x)[0]:.0f}")
x = np.array([50, 20, 15, 10, 5.])
print(f"a mano: Herfindahl {hhi(x):.3f}, equivale a {1/hhi(x):.1f} deudores")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La correlación manda.** Repite con 0,12 y 0,30. Si tu conclusión sobre el tope cambia, dilo.
- **LGD fija.** En la realidad sube en los años malos y con ella la cola. Este cálculo se queda corto.
- **Dependencia normal.** Las caídas extremas suelen ser más conjuntas de lo que dice una normal (tema 2.11).
- **Pocos casos en la cola.** Con 200 000 años quedan unos 200 peores. Cambia la semilla y mira cuánto se mueve la parte de cada deudor.
- **Contagio.** Si la grande 1 cae, sus proveedores, que también son tus clientes, dejan de cobrar. El modelo no lo sabe.

## Comparación con alternativas

| Medida | ¿Ve nombres grandes? | ¿Ve sectores? | Costo |
|---|---|---|---|
| Pérdida esperada | no | no | nulo |
| Lista de los 20 mayores | sí | a ojo | nulo |
| Herfindahl | sí | si lo calculas por sector | bajo |
| Fórmula de Basilea | no | no | bajo |
| Ajuste por granularidad | sí | no | medio |
| **Simulación con sectores** | sí | sí | medio |

## En minería y cemento

Una cementera con 40 % de sus ventas en un solo distribuidor tiene el mismo problema del lado de las cuentas por cobrar. También una mina que depende de un único camión de mayor capacidad o de una sola fuente de agua. La pregunta es la misma: ¿cuánto pierdo si falla **ese**, y no el promedio?

## En banca

- **Límite legal y límite interno.** La ley fija máximos por deudor y grupo como parte del patrimonio [verificar]. El interno debería ser más bajo y salir de un cálculo como este.
- **Precio.** El capital por sol prestado entra en el RAROC (tema 12.15). Con costo de capital de 12 %, el grande 1 debería pagar 32,5 % · 12 % = 3,9 puntos por ese concepto; el resto, 0,7.
- **Minería como cliente.** Contratistas de una misma unidad minera están en sectores distintos en la base y caen el mismo día si se detiene la operación. Crea esa etiqueta.
- **Validación.** Pide la lista de grupos económicos, prueba dos correlaciones y revisa quién aprueba las excepciones al límite.

## Errores comunes

1. **Repartir el capital por pérdida esperada** y dejar barato al deudor más grande.
2. **Contar empresas y no grupos.**
3. **Decir «estamos diversificados»** porque hay 150 clientes.
4. **Confiar en la fórmula de Basilea** para una cartera con tres nombres enormes.
5. **Un límite igual para todos los sectores,** sin mirar cuánto se mueven juntos.
6. **Aprobar excepciones** una por una, sin ver la suma.

## Práctica guiada

Simula una cartera con tres sectores, mide cuánto aporta cada deudor a la cola y propón un límite.

1. Corre el código. Pasa las tres grandes a sectores distintos. ¿Cuánto baja el capital?
2. Dale al grande 1 un aval que baje su LGD a 20 %. Compara con recortarle el saldo.
3. Cambia la correlación a 0,12 y 0,30 y repite la tabla de topes.
4. Agrega el contagio: si cae el grande 1, la PD de 20 proveedores se multiplica por cinco.
5. Redacta el límite propuesto: monto, base del cálculo, quién aprueba excepciones y cada cuánto se revisa.

Quedó bien si puedes decir cuánto capital libera cada millón que le recortas al más grande.

## Preguntas de entrevista técnica

**1. ¿Qué te dice el índice de Herfindahl?** Qué tan repartida está la cartera. Su inverso es el número de deudores iguales que tendrían la misma concentración.

**2. ¿Por qué la fórmula IRB no captura la concentración?** Porque supone infinitos deudores pequeños y un solo factor. Así el aporte de cada crédito no depende de los demás.

**3. ¿Cómo repartes el capital económico?** Por la contribución de cada deudor a la pérdida de los años peores. Suma el total y refleja tamaño y correlación.

**4. El cliente más grande es también el de mejor rating. ¿Le subes la línea?** Miro el capital que agrega ese millón adicional y no su PD. Si el precio no lo paga, busco garantía, sindicación o digo que no.

## Dónde profundizar en tu cuaderno

- Los libros de tu cuaderno 10 tratan procesos estocásticos, según sus títulos.
- Tus temas 10.10 (Vasicek), 10.8 (VaR y CVaR), 2.8 (Monte Carlo) y 2.11 (cópulas) son la base.
- Conviene agregar a Bluhm, Overbeck y Wagner, *Introduction to Credit Risk Modeling*, y a McNeil, Frey y Embrechts, *Quantitative Risk Management*.

## Comprueba que lo entendiste

1. Diez deudores: uno con 55 % y nueve con 5 % cada uno. ¿A cuántos deudores iguales equivale la cartera?
2. ¿Por qué el grande 1 consume más capital que el grande 3 si tiene mejor PD?
3. Dos bancos muestran la misma pérdida esperada y los mismos activos ponderados. ¿Qué les pides para saber cuál es más frágil?
