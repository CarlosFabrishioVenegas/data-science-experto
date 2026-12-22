# Geometalurgia y modelo de bloques

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

Un modelo de bloques convierte unos cientos de sondajes en miles de decisiones. Lo que lo hace bueno no es acertar cada bloque, sino saber cuánto se equivoca y traducir la roca a dólares por hora de planta.

## Intuición

Quieres pintar el mapa de temperatura de tu casa con cinco termómetros. En un punto cercano a uno, confías en ese. A medio camino entre dos, mezclas. En un cuarto sin termómetro, dices «más o menos el promedio de la casa».

Kriging hace eso con reglas claras. Primero aprende **a qué distancia dos puntos dejan de parecerse**. Después reparte pesos: más al cercano, menos al lejano y menos a dos vecinos que dicen lo mismo.

Tiene un efecto que conviene conocer desde el principio: suaviza. Los picos salen más bajos y los valles más altos. El mapa es bonito y la realidad, más áspera.

Y la geometalurgia agrega la pregunta de la planta: ¿qué tan dura es esa roca y cuánto cobre suelta? Un bloque rico y duro puede valer menos que uno mediano y blando.

## Definición formal

**Variograma:** γ(h) = ½·promedio de (z(x) − z(x + h))². Crece con la distancia. Sus partes:

- **pepita:** salto en h = 0, por error de muestreo y variación muy corta;
- **meseta:** nivel donde se aplana;
- **alcance:** distancia desde la que ya no hay relación.

**Kriging ordinario:** ẑ = Σ wᵢ·zᵢ, con Σ wᵢ = 1. Los pesos salen de un sistema lineal con los variogramas entre muestras y hacia el punto. Entrega además la varianza de kriging, que depende de la posición de los datos y no de sus valores.

**Soporte:** el tamaño de lo que se mide. Un testigo de 2 m varía mucho más que un bloque de 10 m.

**Ley de corte marginal** = costo de planta por tonelada/(recuperación · precio neto · factor de unidades).

**Valor por hora** = (ingreso − costo por tonelada) · toneladas por hora. La segunda parte depende de la dureza.

## Desarrollo paso a paso

**Paso 1. Dominios.** Separa zonas geológicas distintas: óxidos, sulfuros, un dique. Un variograma que las mezcla no describe a ninguna.

**Paso 2. Compósitos.** Lleva las muestras a igual longitud. Revisa valores extremos y decide con el geólogo si se recortan.

**Paso 3. Variograma** por dirección. El número de pares manda: ignora los puntos con menos de 30.

**Paso 4. Estimar** con kriging y, al lado, con vecino más cercano. El segundo es feo pero no suaviza: sirve de control.

**Paso 5. Validar.** Validación cruzada por zonas, comparación de medias por franjas y, cuando existe, contra pozos de voladura.

**Paso 6. Simular** cuando importe la variabilidad: veinte o cien versiones posibles del yacimiento, todas con los datos y el variograma correctos.

**Paso 7. Agregar la planta.** Dureza, recuperación y contaminantes por bloque. Esas variables tienen menos ensayos, así que su incertidumbre es mayor.

**Paso 8. Conciliar cada mes:** modelo, control de leyes, planta. La diferencia es la mejor maestra.

## Ejemplo resuelto con números

**A mano.** Tres sondajes: 0,60 % en (0, 0), 0,90 % en (60, 0) y 0,40 % en (0, 80). ¿Ley en (20, 20)? Con pepita 0,02, meseta parcial 0,08 y alcance de 120 m, los pesos son 0,48, 0,30 y 0,22:

0,48·0,60 + 0,30·0,90 + 0,22·0,40 = **0,65 %**, con desviación de 0,25.

Esa desviación es enorme: el valor real podría estar entre 0,2 y 1,1. Tres sondajes dicen poco.

**Un banco simulado** de 600 × 600 m, 144 sondajes y 3 600 bloques:

| Estimador | Error (RMSE) | Dispersión (real 0,44) |
|---|---|---|
| **Kriging** | **0,262** | 0,29 |
| Vecino más cercano | 0,304 | 0,38 |
| Inverso de la distancia | 0,324 | 0,19 |
| Bosque aleatorio con coordenadas | 0,344 | 0,22 |

**La trampa de la validación.** Con cinco muestras por sondaje, casi iguales, el bosque saca **R² = 0,84** si se parte al azar. Por zonas de 150 m saca −0,22. Contra los bloques verdaderos, 0,40. El azar deja hermanas de la misma muestra a los dos lados.

**El suavizado cuesta.**

| Corte | Real | Kriging dice | Lo que sale al minar esos bloques |
|---|---|---|---|
| 0,4 % | 8,0 Mt a 0,78 % | 9,5 Mt a 0,68 % | 0,70 % |
| 0,8 % | 2,5 Mt a 1,30 % | 2,0 Mt a 1,09 % | 1,28 % |

Con corte bajo promete toneladas de más y con corte alto las esconde. El plan que prometa 9,5 millones a 0,78 % no existe.

**Dólares por hora.** Ley de corte marginal: 11/(0,87·3,55·22,046) = 0,16 % de cobre.

| Bloque | US$ por tonelada | Toneladas por hora | US$ por hora |
|---|---|---|---|
| 0,70 % y Wi 17,7 | 37 | 650 | 23 956 |
| **0,59 % y Wi 12,1** | 29 | 955 | **27 921** |

El bloque más pobre rinde 17 % más por hora de molino. Si el molino es el cuello de botella, la dureza es una ley.

## En Python

```python
import numpy as np
from scipy.optimize import curve_fit
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import KFold, GroupKFold, cross_val_predict
rng = np.random.default_rng(21)
esf = lambda h, c0, c, a: np.where(h == 0, 0, c0 + c*np.where(h < a, 1.5*h/a - 0.5*(h/a)**3, 1))  # variograma
dist = lambda A, B: np.sqrt(((A[:, None] - B[None])**2).sum(2))

# 1. Kriging ordinario a mano: tres sondajes y un punto. Pepita 0,02, meseta parcial 0,08, alcance 120 m
P = np.array([[0, 0], [60, 0], [0, 80.]]); z = np.array([0.60, 0.90, 0.40]); p0 = np.array([[20, 20.]])
def pesos(P, p0, v):
    n = len(P); G = np.ones((n + 1, n + 1)); G[:n, :n] = v(dist(P, P)); G[n, n] = 0
    g = np.ones((n + 1, len(p0))); g[:n] = v(dist(P, p0)); w = np.linalg.solve(G, g)
    return w[:n], (w*g).sum(0)                   # pesos y varianza de kriging
w, s2 = pesos(P, p0, lambda h: esf(h, 0.02, 0.08, 120))
print("pesos", w[:, 0].round(2), f"ley {w[:, 0] @ z:.2f} %, desviación {np.sqrt(s2[0]):.2f}")

# 2. Un banco simulado de 600 × 600 m en bloques de 10 m, con ley, dureza y sondajes cada 50 m
xy = np.stack(np.meshgrid(np.arange(5, 600, 10), np.arange(5, 600, 10)), -1).reshape(-1, 2).astype(float)
def campo(a, media, sd):                         # campo gaussiano con covarianza esférica de alcance a
    C = 1 - esf(dist(xy, xy), 0, 1, a); L = np.linalg.cholesky(C + 1e-8*np.eye(len(xy)))
    return media + sd*(L @ rng.normal(size=len(xy)))
ley = np.exp(campo(110, np.log(0.42), 0.55)); duro = campo(220, 14.5, 1.8)       # % Cu y Wi en kWh/t
S = np.array([[i, j] for i in range(25, 600, 50) for j in range(25, 600, 50)]) + rng.uniform(-12, 12, (144, 2))
cerca = dist(S, xy).argmin(1); m = ley[cerca]*np.exp(rng.normal(0, 0.12, 144))   # con error de muestra

# 3. Variograma experimental y ajuste
h = dist(S, S)[np.triu_indices(144, 1)]; g = (0.5*(m[:, None] - m[None])**2)[np.triu_indices(144, 1)]
b = np.arange(25, 326, 25); k = np.digitize(h, b); hh = [h[k == i].mean() for i in range(1, len(b))]
gg, nn = [g[k == i].mean() for i in range(1, len(b))], [(k == i).sum() for i in range(1, len(b))]
par, _ = curve_fit(esf, hh, gg, p0=[0.02, 0.06, 120], sigma=1/np.sqrt(nn), bounds=([0, 0, 40], [0.1, 0.5, 400]))
print("variograma: pepita {:.3f}, meseta parcial {:.3f}, alcance {:.0f} m".format(*par))

# 4. Estimar todos los bloques
W, var = pesos(S, xy, lambda q: esf(q, *par)); ok = W.T @ m; D = dist(S, xy)
vec = m[D.argmin(0)]; idw = ((1/D**2)*m[:, None]).sum(0)/(1/D**2).sum(0)
rf = RandomForestRegressor(300, min_samples_leaf=2, random_state=0); rfp = rf.fit(S, m).predict(xy)
for q, e in [("vecino más cercano", vec), ("inverso de la distancia", idw), ("kriging", ok), ("bosque", rfp)]:
    print(f"{q:23s} RMSE {np.sqrt(np.mean((e - ley)**2)):.3f} · dispersión {e.std():.2f} de {ley.std():.2f}")

# 5. Validación al azar o por zonas: 5 muestras por sondaje, casi iguales entre sí
S5 = np.repeat(S, 5, 0) + rng.normal(0, 2, (720, 2)); m5 = np.repeat(m, 5)*np.exp(rng.normal(0, 0.05, 720))
zona = (S5[:, 0]//150).astype(int)*4 + (S5[:, 1]//150).astype(int)
r2 = lambda p: 1 - ((p - m5)**2).sum()/((m5 - m5.mean())**2).sum()
print("R2 del bosque al azar {:.2f}; por zonas de 150 m {:.2f}; contra los bloques {:.2f}".format(
    r2(cross_val_predict(rf, S5, m5, cv=KFold(5, shuffle=True, random_state=0))),
    r2(cross_val_predict(rf, S5, m5, cv=GroupKFold(8), groups=zona)), 1 - ((rfp - ley)**2).mean()/ley.var()))

# 6. De ley a dinero: precio neto 3,55 US$/lb, recuperación 0,87, planta 11 US$/t
TB = 10*10*15*2.6/1e6; val = lambda z: z*0.87*3.55*22.046 - 11      # millones de t por bloque; US$/t
print(f"ley de corte marginal {11/(0.87*3.55*22.046):.2f} % Cu")
for c in (0.4, 0.8):
    a, s = ley > c, ok > c
    print(f"sobre {c} %: real {a.sum()*TB:.2f} Mt a {ley[a].mean():.2f} %; kriging {s.sum()*TB:.2f} Mt a "
          f"{ok[s].mean():.2f} %; lo que sale al minar esos bloques, {ley[s].mean():.2f} %")
tph = 9000/(10*duro*(1/np.sqrt(150) - 1/np.sqrt(80_000)))        # molienda de 9 MW: roca dura, menos t/h
i, j = np.argmin(abs(ley - .70) + abs(duro - 17.5)/9), np.argmin(abs(ley - .60) + abs(duro - 12)/9)
for q in (i, j):
    v = val(ley[q]); print(f"bloque de {ley[q]:.2f} % y Wi {duro[q]:.1f}: {v:.0f} US$/t × {tph[q]:.0f} t/h = "
                           f"{v*tph[q]:,.0f} US$ por hora")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Estacionariedad.** La media es parecida dentro del dominio. Si hay tendencia, el variograma nunca se aplana.
- **Muestreo sin preferencia.** Se perfora más donde hay ley alta. Usa pesos de desagrupado antes de calcular la media.
- **Lejos de los datos** el kriging devuelve la media. Mira la varianza y no publiques esa zona como mineral.
- **Colas largas.** Con oro, un solo valor puede inflar un sector entero. Limita su influencia.
- **La recuperación no se promedia como la ley.** Usa toneladas de metal recuperado por bloque, no un promedio de porcentajes.

## Comparación con alternativas

| Método | A favor | En contra |
|---|---|---|
| Vecino más cercano | no suaviza | ruidoso |
| Inverso de la distancia | simple | ignora el agrupamiento |
| Kriging | mejor error, da varianza | suaviza |
| Simulación condicional | riesgo y variabilidad | muchas versiones que explicar |
| Aprendizaje automático | usa geoquímica y espectros | validar por zonas |

El aprendizaje automático brilla cuando hay variables extra (imágenes de testigos, geoquímica) y no solo coordenadas.

## En minería y cemento

- **Cerro Verde.** Un estudio asocia modelos de bosque y boosting sobre leyes, dureza, P80 y reactivos con 6,5 % más libras de cobre y 0,8 % más de recuperación ([Bedregal, Torres-Guerra y Soto-Juscamayta, 2025](https://www.iieta.org/download/file/fid/189668), artículo). «Se asocian» no es «causaron».
- **Buenaventura** aparece en un reporte de Mind the Bridge y BHP por usar IA en estimación de recursos ([Actualidad Minera, 2025](https://actualidadminera.com/peru-acelera-adopcion-de-ia-en-mineria-y-gana-presencia-en-el-ecosistema-global-de-innovacion/), prensa).
- **Canteras de caliza.** Lo mismo con CaO, MgO y sílice. El objetivo no es la ley más alta, sino una mezcla que cumpla LSF por décadas.
- **Clasificación de recursos.** Medido, indicado e inferido responden a códigos (JORC, NI 43-101) y los firma una persona competente. Un modelo no reemplaza esa firma.

## En banca

Kriging es la misma matemática que un proceso gaussiano y sirve para interpolar una superficie de volatilidad. Y la validación por zonas es la validación por cosecha: vecinos parecidos a ambos lados dan una seguridad falsa.

## Errores comunes

1. **Validar con partición aleatoria datos espacialmente correlacionados.**
2. **Mezclar dominios** en un solo variograma.
3. **Comparar testigos con bloques** como si tuvieran el mismo soporte.
4. **Aplicar la ley de corte al mapa suavizado** y creer las toneladas.
5. **Ordenar bloques por ley** cuando el cuello de botella es el molino.

## Práctica guiada

Estima un sector con kriging y con aprendizaje automático y compara la validación cruzada espacial.

1. Corre el código y cambia el espaciamiento de sondajes a 80 m. ¿Quién empeora más?
2. Dale al bosque una variable extra correlacionada con la ley (una «geoquímica»). ¿Le gana al kriging?
3. Prueba zonas de 50, 100 y 200 m en la validación. ¿Desde qué tamaño se estabiliza el R²?
4. Haz 50 simulaciones condicionales y calcula las toneladas sobre 0,8 %.
5. Arma el mapa de dólares por hora y compáralo con el de ley.

Quedó bien si puedes decir qué zona necesita el próximo sondaje y por qué.

## Preguntas de entrevista técnica

**1. ¿Qué significa el alcance del variograma?** La distancia desde la que dos muestras ya no se parecen más que dos cualesquiera.

**2. ¿Por qué kriging le gana al bosque con coordenadas?** Porque usa la estructura espacial directamente. El bosque la aproxima con escalones.

**3. ¿Qué es el efecto de suavizado y cómo lo manejas?** La estimación varía menos que la realidad. Para toneladas sobre un corte uso simulación o un cambio de soporte.

**4. ¿Cómo decides qué bloque va primero a la planta?** Por valor por hora del cuello de botella, con sus restricciones de mezcla.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Isaaks y Srivastava, *An Introduction to Applied Geostatistics*, y Rossi y Deutsch, *Mineral Resource Estimation*.
- Los procesos gaussianos están en el tema 5.8 y el plan de mina en el 12.18.

## Comprueba que lo entendiste

1. Con recuperación de 0,80, precio neto de 3,20 US$/lb y costo de 13 US$/t, ¿cuál es la ley de corte marginal?
2. ¿Por qué la varianza de kriging no sube donde la ley es alta?
3. Un proveedor reporta R² de 0,9 prediciendo leyes. ¿Qué le preguntas primero?
