# Exploración mineral: mapas de prospectividad

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

Un mapa de prospectividad ordena el territorio de más a menos prometedor con las pistas que ya existen. Sirve para decidir dónde perforar primero, y se valida como se usará: en zonas que el modelo no ha visto.

## Intuición

Buscas setas en un bosque enorme. Ya sabes que crecen cerca de pinos, en laderas húmedas y donde hay cierta hierba. Nadie te da un mapa de setas, pero tienes mapas de pinos, de pendiente y de hierba. Los pones uno encima de otro y caminas primero donde coinciden.

Con el cobre es igual: intrusivos, fallas, anomalías químicas en ríos, magnetismo. Cada mapa es una pista débil. Juntas ordenan.

Hay una trampa. Si pruebas tu método en un claro que está a diez pasos de donde ya encontraste setas, acertarás. Eso no dice nada del otro lado del bosque.

## Definición formal

**Modelo de sistema mineral.** Lo que debe existir para que haya un depósito: fuente de metal, camino por donde sube el fluido, trampa donde se queda y preservación. Cada parte se traduce en una variable que se pueda mapear.

**Problema de clasificación.** Para cada celda del territorio, P(depósito | pistas).

**Pesos de evidencia.** Para una pista binaria B y depósito D: W⁺ = ln[P(B|D)/P(B|no D)]. Los pesos se suman si las pistas son independientes dado D.

**Positivos y sin etiqueta.** Se conocen los depósitos hallados. El resto no es «no hay»: es «no se sabe».

**Validación por bloques.** Se dividen las celdas en bloques grandes y se dejan bloques completos fuera.

**Curva de captura.** Porcentaje de depósitos que cae en el x % del área mejor puntuada.

## Desarrollo paso a paso

**Paso 1. Grilla común.** Mapas geológicos, muestras de sedimentos cada 2 km, magnetometría a 200 m e imágenes a 10 m se llevan a la misma celda. Distancia a falla y contacto suelen servir más que el tipo de roca.

**Paso 2. Elegir negativos.** Zonas perforadas sin resultado son los mejores. Si no hay, puntos al azar lejos de depósitos, sabiendo que alguno puede ser positivo.

**Paso 3. Modelar con pocos positivos.** Treinta depósitos no sostienen veinte variables. Pesos de evidencia, logística regularizada o bosques poco profundos.

**Paso 4. Validar por bloques.** Con bloques más grandes que el alcance de la correlación espacial.

**Paso 5. Quitar coordenadas.** Con latitud y longitud el modelo memoriza distritos. Puede ayudar dentro del distrito y engaña fuera de él.

**Paso 6. Elegir sondajes.** Combina probabilidad, incertidumbre, costo de acceso y distancia entre sondajes. Después de cada tanda se actualiza el mapa.

**Paso 7. Sentarse con el geólogo.** Si la zona mejor puntuada no tiene explicación geológica, o el modelo encontró algo o encontró un error de datos. Casi siempre es lo segundo.

## Ejemplo resuelto con números

Territorio de 14 400 celdas con 123 depósitos (0,9 %). Se perforó 19 % del área, sobre todo cerca de caminos y anomalías: 2 787 celdas, 31 con depósito.

**Validar:**

| Variables | Validación | AUC |
|---|---|---|
| Con coordenadas | al azar | 0,83 |
| Con coordenadas | por bloques | 0,72 |
| Sin coordenadas | por bloques | **0,59** |

1. Al azar, el modelo parece bueno. Cada celda de prueba tiene una vecina en el entrenamiento.
2. Por bloques cae 11 puntos.
3. Sin coordenadas, lo que saben las pistas geológicas por sí solas es 0,59. Modesto, y es lo que se puede llevar a otra región.

**¿Sirve igual?** Sí. En lo no perforado:

| Área mejor puntuada | Depósitos que contiene |
|---|---|
| 5 % | 18 % |
| 10 % | 35 % |
| 20 % | 50 % |

Revisar la décima parte del terreno alcanza un tercio de los depósitos.

**Sesenta sondajes en cuatro tandas:** 5 depósitos hallados. Al azar se esperaría 0,5. Elegir por probabilidad o sumar incertidumbre dio lo mismo en esta campaña: una sola no alcanza para distinguirlas.

## En Python

```python
import numpy as np
from scipy.ndimage import gaussian_filter, distance_transform_edt
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import KFold, GroupKFold
rng = np.random.default_rng(12)
L = 120                                                       # grilla de 120 x 120 celdas de 500 m

def campo(s):
    g = gaussian_filter(rng.normal(size=(L, L)), s, mode="reflect")
    return (g - g.mean()) / g.std()
intr, falla = campo(9), np.abs(campo(7)) < .06                # intrusivo y trazas de falla
dist = distance_transform_edt(~falla) * .5                    # km a la falla más cercana
cu = .8 * intr - .25 * dist + .8 * campo(3)                   # anomalía de cobre en sedimentos
mag = .6 * intr + .8 * campo(5)                               # magnetometría
oculto = campo(9)                                             # algo que nadie mapeó
logit = -5.9 + .9 * intr - .30 * dist + .6 * cu + 2.2 * oculto
dep = rng.random((L, L)) < 1 / (1 + np.exp(-logit))           # celdas con depósito
X = np.c_[intr.ravel() + .5 * campo(4).ravel(), dist.ravel(), cu.ravel(), mag.ravel(), campo(8).ravel()]
y = dep.ravel().astype(int); f, c = np.divmod(np.arange(L * L), L)
print(f"depósitos: {y.sum()} en {L * L} celdas ({y.mean():.1%})")

# 1. Solo se perforó una parte, y no al azar: cerca de caminos y de anomalías
visto = rng.random(L * L) < np.clip(.10 + .20 * (cu.ravel() > .5) + .15 * (c < 45), 0, .6)
rf = lambda: RandomForestClassifier(200, min_samples_leaf=5, class_weight="balanced", n_jobs=2, random_state=0)
V = np.flatnonzero(visto); Z = np.c_[X, f, c]                 # las coordenadas delatan al vecino
bloque = (f // 30) * 4 + c // 30                              # 16 bloques de 15 km
def auc(Z, cv):
    p = np.zeros(len(V))
    for a, b in cv: p[b] = rf().fit(Z[V[a]], y[V[a]]).predict_proba(Z[V[b]])[:, 1]
    return roc_auc_score(y[V], p)
azar = list(KFold(8, shuffle=True, random_state=0).split(V))
esp = list(GroupKFold(8).split(V, groups=bloque[V]))
print(f"perforadas {len(V)}, con depósito {y[V].sum()} | AUC con coordenadas: al azar {auc(Z, azar):.2f}, "
      f"por bloques {auc(Z, esp):.2f} | sin coordenadas, por bloques {auc(X, esp):.2f}")

# 2. Curva de captura: cuántos depósitos por descubrir caen en la parte que el mapa prefiere
N = np.flatnonzero(~visto); p = rf().fit(X[V], y[V]).predict_proba(X[N])[:, 1]; o = N[np.argsort(-p)]
print("captura en lo no perforado:", {f"{q:.0%} del área": f"{y[o[:int(q * len(N))]].sum() / y[N].sum():.0%}"
                                      for q in (.05, .10, .20)})

# 3. Campaña de 60 sondajes en tandas de 15: solo probabilidad, o probabilidad más incertidumbre
def campana(k):
    v = visto.copy(); hall = 0
    for _ in range(4):
        m = rf().fit(X[v], y[v]); P = np.stack([a.predict_proba(X)[:, 1] for a in m.estimators_])
        s = P.mean(0) + k * P.std(0); s[v] = -1; sel = []
        for j in np.argsort(-s):                              # separados al menos 2 km
            if all(np.hypot(f[j] - f[i], c[j] - c[i]) >= 4 for i in sel): sel.append(j)
            if len(sel) == 15: break
        v[sel] = True; hall += y[sel].sum()
    return hall
print("depósitos hallados en 60 sondajes: probabilidad", campana(0), "| con incertidumbre", campana(.5),
      f"| al azar {60 * y[N].mean():.1f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Las pistas cubren todo por igual.** Las muestras se concentran donde hay camino. Agrega una variable de densidad de muestreo y comprueba que no mande.
- **Los depósitos conocidos se parecen a los que faltan.** Los que afloraban ya se encontraron. Los que quedan están cubiertos y sus pistas son más débiles.
- **Un solo tipo de depósito.** Pórfidos, skarns y vetas tienen pistas distintas. Un modelo por tipo.
- **La celda tiene el tamaño correcto.** Más chica que el error de ubicación de los datos es falsa precisión.
- **Probabilidades sin calibrar.** Con pesos balanceados el puntaje ordena, pero no es una probabilidad (tema 7.10).

## Comparación con alternativas

| Método | A favor | En contra |
|---|---|---|
| Geólogo experto | integra contexto, propone ideas nuevas | difícil de repetir |
| Pesos de evidencia | transparente, pocos datos | supone independencia |
| Logística o bosque | combina muchas pistas | necesita negativos creíbles |
| Red convolucional | ve formas en los mapas | muchos ejemplos, difícil de validar |
| Agente que planifica sondajes | decide en secuencia con incertidumbre | exige un modelo geológico probabilístico |

## En minería y cemento

- **INGEMMET** armó mapas de prospectividad con aprendizaje automático y datos de más de 40 depósitos ([Gobierno Digital, sobre proEXPLO 2026](https://gobiernodigital.pe/noticias/peru-el-segundo-pais-de-latinoamerica-que-utiliza-inteligencia-artificial-en-area-minera/), nota de prensa). Cuarenta positivos es poco: pregunta siempre cómo validaron.
- **KoBold y Stanford** describen un agente que decide dónde perforar teniendo en cuenta cuánto se ignora del yacimiento, usado en Mingomba, Zambia ([arXiv, 2024](https://arxiv.org/pdf/2410.10610), sin revisión de pares).
- **La otra mitad de la historia.** Mingomba ya se conocía antes de que KoBold entrara, y su producción futura es una proyección ([Discovery Alert, 2026](https://discoveryalert.com/analysis/ai-mineral-exploration-copper-december-2026/)). La IA ayudó a delimitarlo mejor. No es lo mismo que hallarlo desde cero.
- **Caliza y puzolana.** Para una cementera el mapa busca química pareja, espesor y distancia a la planta.

## En banca

Es prospección comercial: ordenar empresas por probabilidad de comprar. El que no ha comprado no es un «no»: quizá nadie lo visitó. Y validar por región o por sector, no al azar, dice si el modelo sirve para abrir una plaza nueva.

## Errores comunes

1. **Tratar las zonas sin perforar como estériles.**
2. **Validar al azar datos con correlación espacial.**
3. **Dejar las coordenadas** y presentar el modelo como transferible.
4. **Reportar la exactitud.** Con 0,9 % de positivos, decir siempre «no» acierta 99 %.
5. **Perforar los quince mejores puntos pegados.** Son una sola pista repetida.
6. **Callar los sondajes fallidos.** Son los negativos más valiosos.

## Práctica guiada

Crea un mapa de prospectividad con datos simulados, valídalo al azar y por bloques, y explica la diferencia.

1. Corre el código con bloques de 10, 20, 30 y 40 celdas. Grafica el AUC contra el tamaño del bloque.
2. Quita el efecto oculto (`oculto`) y mira si la diferencia entre validaciones desaparece.
3. Cambia el bosque por una logística y compara por bloques.
4. Repite la campaña 10 veces con distinta semilla y compara las dos reglas con su intervalo.
5. Presenta el mapa en una página para un geólogo, con tres zonas y el motivo de cada una.

Quedó bien si tu página dice dónde el modelo no sabe.

## Preguntas de entrevista técnica

**1. ¿Por qué el AUC baja al validar por bloques?** Porque al azar el modelo usa celdas vecinas casi iguales a las de prueba. Por bloques tiene que generalizar.

**2. ¿Cómo tratas lo no perforado?** Como sin etiqueta. Uso métodos de positivos y sin etiqueta, o negativos elegidos con criterio geológico, y pruebo cuánto cambia el mapa.

**3. ¿Qué métrica le muestras a un gerente?** La curva de captura: con 10 % del área encuentro 35 % de los depósitos.

**4. ¿Cuándo perforarías donde la probabilidad es media y la incertidumbre alta?** Cuando el resultado, bueno o malo, cambie lo que haré después.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Carranza, *Geochemical Anomaly and Mineral Prospectivity Mapping in GIS*.
- Los bosques están en el tema 7.5 y la estimación espacial en el 5.8 y el 12.6.

## Comprueba que lo entendiste

1. Calcula W⁺ si la pista aparece en 60 % de los depósitos y en 15 % del resto.
2. Tu modelo tiene AUC de 0,95 al azar. ¿Qué dos pruebas pides antes de creerlo?
3. ¿Por qué la captura de 35 % puede ser optimista si los depósitos que faltan están cubiertos?
