# Clasificación de mineral con sensores (ore sorting)

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

Si las rocas ricas y las pobres vienen mezcladas pero cada una es distinta, conviene separarlas antes de molerlas. Un sensor mira cada roca, un modelo decide y un soplo de aire la aparta.

## Intuición

Compras un saco de nueces y la mitad son cáscaras vacías. Si pagas por kilo molido, es absurdo moler las vacías. Las sacudes, escuchas y botas las que suenan huecas.

En una veta de estaño pasa eso: unas rocas llevan casi todo el metal y otras son pura caja. Un sensor de rayos X ve la densidad atómica de cada roca mientras cae de una faja, y en milisegundos un chorro de aire empuja las pobres hacia otro lado.

Pero no todo mineral es un saco de nueces. En un pórfido el cobre está repartido como sal en la masa: cada roca tiene un poco. Ahí no hay qué separar roca por roca, y ningún algoritmo lo arregla.

## Definición formal

**Heterogeneidad.** Cuánto varía la ley entre partículas (o entre baldes de pala, o tramos de faja). Es la condición previa.

**Formas de clasificar:**

- por partícula: de 10 a 100 mm, con eyectores de aire;
- a granel: la pala, el camión o un tramo de faja se envía a planta o a desmonte.

**Sensores.** Transmisión de rayos X (densidad atómica), fluorescencia de rayos X (superficie), infrarrojo cercano (arcillas, carbonatos), láser y color, activación neutrónica (toda la faja).

**Medidas.** Tirón de masa m (parte que pasa), recuperación r (metal que pasa) y ley del preconcentrado, l = f·r/m.

**Valor por tonelada alimentada:** r·f·precio·R_planta − m·c_planta − c_clasificación.

## Desarrollo paso a paso

**Paso 1. Medir si se puede.** Analiza 100 a 300 rocas una por una. Ordénalas de rica a pobre y mira cuánto metal lleva el 20 % más rico de la masa.

**Paso 2. Probar sensores.** Pasa las mismas rocas por cada sensor. Pregunta si la señal ordena las rocas igual que la ley.

**Paso 3. Entrenar.** Etiqueta: la roca paga su proceso o no. Pondera por masa: una roca de 1 kg pesa como cuatro de 250 g.

**Paso 4. Recorrer el umbral.** Cada umbral da un punto (masa, recuperación, ley). Esa curva es el producto técnico.

**Paso 5. Elegir por valor.** Calcula el valor en cada punto. El óptimo casi siempre deja pasar rocas dudosas: botar mineral cuesta más que moler un poco de desmonte.

**Paso 6. Contar la planta liberada.** Si el molino es el cuello de botella, cada tonelada de desmonte que no entra deja lugar a mineral.

**Paso 7. Vigilar.** Rocas mojadas, polvo, desgaste del tubo de rayos X y cambio de veta mueven la señal. Muestrea lo rechazado todos los turnos.

## Ejemplo resuelto con números

**¿Se puede?**

| Mineral | El 20 % más rico de la masa lleva |
|---|---|
| En vetas | 85 % del estaño |
| Diseminado | 37 % |

El primero es buen candidato. El segundo no: para guardar el metal habría que pasar casi todo.

**Elegir el umbral**, con 0,57 % de estaño en la alimentación:

| Criterio | Masa que pasa | Ley | Recupera | Gana por t |
|---|---|---|---|---|
| Sin clasificar | 100 % | 0,57 % | 100 % | US$ 117 |
| Mayor exactitud | 15 % | 2,80 % | 75 % | US$ 108 |
| **Mayor valor** | 60 % | 0,90 % | 93 % | **US$ 120** |

1. El umbral más exacto da el preconcentrado más bonito, casi cinco veces la ley inicial, y **gana menos que no hacer nada**. Bota la cuarta parte del estaño.
2. El de mayor valor parece mediocre y es el correcto con estos precios.
3. Tres dólares de diferencia contra no clasificar es poco: con el molino holgado, el proyecto apenas se justifica.

**Con el molino lleno** la cuenta es otra. Por cada 100 t que entran al molino:

- sin clasificar: 0,52 t de estaño fino;
- con clasificador: 0,81 t.

Son 56 % más de metal por hora de molino. El clasificador vale por la capacidad que libera.

## En Python

```python
import numpy as np
from sklearn.linear_model import LogisticRegression
rng = np.random.default_rng(8)

def lote(n, disperso=1.9):
    """Partículas de 30 a 80 mm: ley de estaño muy desigual y dos sensores con ruido."""
    ley = np.minimum(rng.lognormal(np.log(.6) - disperso**2 / 2, disperso, n), 40)     # % Sn
    masa = rng.lognormal(np.log(.25), .5, n)                                           # kg
    tam = (masa / .25) ** (1 / 3)
    rx = np.log1p(ley) * tam**.5 + rng.normal(0, .35, n)           # rayos X: ve densidad atómica
    color = .5 * np.log1p(ley) + rng.normal(0, .6, n)
    return ley, masa, np.c_[rx, color, tam]

# 1. ¿Se puede clasificar? Metal que contiene el 20 % más rico de la masa
for nombre, d in (("vetas (disperso)", 1.9), ("diseminado (parejo)", .5)):
    ley, masa, _ = lote(20000, d); o = np.argsort(-ley); m = np.cumsum(masa[o]) / masa.sum()
    parte = (ley * masa)[o][m <= .2].sum() / (ley * masa).sum()
    print(f"{nombre:20s} el 20 % de la masa más rica lleva {parte:.0%} del estaño")

# 2. Del sensor a la decisión por partícula
ley, masa, X = lote(6000); Le, Ma, Xe = lote(20000)
corte = 0.35                                                       # % Sn que paga la planta
mod = LogisticRegression().fit(X, ley > corte, sample_weight=masa)
p = mod.predict_proba(Xe)[:, 1]; metal = Le * Ma
def curva(q, u):
    s = q > u
    return s, Ma[s].sum() / Ma.sum(), metal[s].sum() / metal.sum(), metal[s].sum() / Ma[s].sum()
precio, r_planta, planta, clasifica = 30000, .90, 38.0, 2.5        # US$/t de estaño y US$/t de mineral
def gana(s):                                                       # US$ por t alimentada al clasificador
    return (metal[s].sum() / 100 * precio * r_planta - Ma[s].sum() * planta) / Ma.sum() - clasifica
U = np.linspace(.02, .98, 97)
g = [gana(curva(p, u)[0]) for u in U]; ac = [(Ma * ((p > u) == (Le > corte))).sum() / Ma.sum() for u in U]
todo = (metal.sum() / 100 * precio * r_planta - Ma.sum() * planta) / Ma.sum()
print(f"sin clasificar: ley {metal.sum() / Ma.sum():.2f} %, gana US$ {todo:.0f} por t")
for n, u in (("mayor exactitud", U[np.argmax(ac)]), ("mayor valor", U[np.argmax(g)])):
    s, m, r, l = curva(p, u)
    print(f"{n:16s} umbral {u:.2f}: pasa {m:.0%} de la masa, ley {l:.2f} %, "
          f"recupera {r:.0%}, gana US$ {gana(s):.0f} por t")

# 3. Una vez liberada la planta: si el molino es el cuello de botella, el valor es por hora de molino
for n, u in (("sin clasificar", None), ("con clasificador", U[np.argmax(g)])):
    if u is None: l, r = metal.sum() / Ma.sum(), 1
    else: _, m, r, l = curva(p, u)
    print(f"{n:17s} estaño fino por 100 t de molino: {100 * l / 100 * r_planta:.2f} t")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Las rocas pasan de una en una.** Si se tocan o se tapan, el sensor ve una mezcla y el aire empuja a la vecina. Limita la carga por metro de faja.
- **El tamaño es parejo.** Clasificar 30 a 80 mm juntos cuesta precisión. Se separa en dos fracciones con relación de tamaño de 3 a 1 como máximo.
- **Los finos no se clasifican.** Lo menor de 10 mm va directo a planta. Si es la mitad del mineral, el beneficio cae a la mitad.
- **La muestra representa la mina.** Doscientas rocas de un solo frente no alcanzan. Muestrea por veta y por nivel.
- **El desmonte rechazado tiene metal.** Guárdalo aparte: con otro precio puede volver a ser mineral.

## Comparación con alternativas

| Opción | A favor | En contra |
|---|---|---|
| Mina más selectiva | sin equipo nuevo | menos tonelaje, más dilución de control |
| Clasificar en la pala o faja | gran tonelaje | pierde el detalle entre rocas |
| Clasificar por partícula | gran mejora de ley | solo gruesos, tonelaje limitado |
| Medios densos | probado, continuo | reactivos, agua |
| Moler todo | simple | paga energía por roca vacía |

## En minería y cemento

- **San Rafael (Minsur, Puno).** Sensores de rayos X subieron la ley de estaño de 0,6 % a 2,76 % con 90,4 % de recuperación y 20 % del peso ([Rumbo Minero, 2018](https://www.rumbominero.com/peru/noticias/mineria/experiencia-del-ore-sorting-en-san-rafael-y-estudio-con-minerales-de-cobre-polimetalicos/), dato de la empresa).
- **Efecto en la planta.** Después de instalarlo, la recuperación de la planta principal pasó de 90,5 % a 92,5 % ([Minerals Engineering, 2019](https://www.academia.edu/99293322/X_ray_transmission_based_ore_sorting_at_the_San_Rafael_tin_mine)).
- **Una planta de cal en Alemania** usa cámaras sobre la faja y acepta 3 % más de material para chancar ([Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato del proveedor).
- **Caliza para cemento.** Clasificar permite rechazar dolomita (por el magnesio) o arcilla pegada, y alargar la vida de una cantera.

## En banca

Es un filtro previo antes de una evaluación cara. Si revisar un expediente a mano cuesta S/ 40, un modelo barato que descarta los casos claros libera analistas para los dudosos. El umbral también se elige por valor: descartar a un buen cliente cuesta más que revisar uno malo.

## Errores comunes

1. **Elegir el umbral por exactitud** y botar mineral valioso.
2. **Presentar la ley del preconcentrado sin la recuperación.**
3. **No ponderar por masa.**
4. **Saltarse la prueba de heterogeneidad** y comprar el equipo.
5. **Probar con rocas lavadas y secas**, y operar con rocas con barro.
6. **No muestrear el rechazo.**

## Práctica guiada

Clasifica partículas simuladas con dos sensores, dibuja la curva de ley y recuperación, y halla el umbral que más gana.

1. Corre el código y grafica recuperación contra masa que pasa, con la línea de «no clasificar».
2. Quita el sensor de color. ¿Cuánto valor aporta?
3. Baja la ley de alimentación a 0,2 %. ¿Cambia la conclusión de «sin clasificar»?
4. Agrega 40 % de finos que van directo a planta y recalcula.
5. Calcula cuánto podría costar el equipo para pagarse en dos años, con molino lleno y con molino holgado.

Quedó bien si tu recomendación cambia según el cuello de botella y lo explicas con números.

## Preguntas de entrevista técnica

**1. ¿Qué pruebas primero?** La heterogeneidad. Si el 20 % más rico no concentra la mayor parte del metal, no sigo.

**2. ¿Por qué el umbral óptimo es tan bajo?** Porque los errores no cuestan igual. Botar una roca rica pierde todo su metal; pasar una pobre cuesta su molienda.

**3. ¿Por qué ponderar por masa?** Porque se paga y se produce por tonelada. Sin ponderar, las rocas chicas mandan en el modelo.

**4. El proveedor promete cinco veces la ley. ¿Qué preguntas?** Con qué recuperación, en qué tamaño, qué parte de mi mineral son finos y qué ley queda en el rechazo.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Robben y Wotruba, *Sensor-Based Ore Sorting Technology in Mining* (Minerals, 2019), de acceso abierto, y Wills y Finch, *Wills' Mineral Processing Technology*.
- La elección de umbral por costos está en el tema 7.9.

## Comprueba que lo entendiste

1. Con f = 0,57 %, r = 93 % y m = 60 %, comprueba que la ley del preconcentrado sale cerca de 0,90 %.
2. ¿Qué umbral elegirías si el precio del estaño cae a la mitad: más alto o más bajo?
3. Diseña la prueba de 200 rocas: de dónde las sacas y qué mides en cada una.
