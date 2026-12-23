# Vida útil restante: degradación y cuándo intervenir

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

La pregunta útil no es cuántos días le quedan a la pieza, sino en qué parada conviene cambiarla. Para eso no alcanza un número: hace falta la distribución de los días que quedan y el costo de equivocarse.

## Intuición

Tu carro marca «autonomía 60 km». La siguiente estación está a 40 y la que sigue, a 90. No te sirve discutir si son 58 o 62. Te sirve saber qué tan probable es quedarte botado antes de la segunda.

Quien se queda sin gasolina en la carretera no pierde lo mismo que quien llena el tanque con un cuarto adentro.

## Definición formal

- **Indicador de salud:** magnitud que baja con el uso (espesor, amplitud, holgura).
- **Límite:** valor desde el cual la pieza ya no se puede usar.
- **Vida restante T:** días hasta que el indicador cruza el límite.

**Modelo de desgaste.** El desgaste acumulado a los *t* días es

x(t) = v · t + ruido, con varianza σ² · t

donde *v* es el ritmo **de esa unidad**. Cada unidad tiene el suyo: v ~ Normal(m₀, τ²).

**Actualizar con lo medido.** Después de *t* días y un desgaste *x*:

- precisión = 1/τ² + t/σ²
- ritmo estimado = (m₀/τ² + x/σ²) / precisión

**Vida restante:** tiempo en que un proceso con ese ritmo recorre los milímetros que faltan. Tiene una distribución conocida (Wald, o gaussiana inversa) y se simula en una línea.

## Desarrollo paso a paso

**Paso 1. Elegir el indicador.** Debe empeorar siempre en el mismo sentido y medirse antes de la falla. Si no hay uno, estás en confiabilidad por edad (tema 12.9).

**Paso 2. Definir el límite** con ingeniería, no con el dato. Es donde deja de ser seguro o útil.

**Paso 3. Aprender de los retirados:** ritmo medio, cuánto varía entre unidades y cuánto ruido hay. Incluye los que se cambiaron antes de fallar: su historia también informa el ritmo.

**Paso 4. Actualizar cada pieza** con sus mediciones.

**Paso 5. Dar la distribución:** mediana, intervalo de 80 % y probabilidad de no llegar a cada parada.

**Paso 6. Decidir con costos.** Esperar una parada más ahorra una fracción de pieza. Fallar fuera de parada cuesta la falla completa.

**Paso 7. Evaluar tarde y temprano por separado.** Predecir 20 días de más no cuesta lo mismo que 20 de menos.

## Ejemplo resuelto con números

**Lo aprendido.** Treinta revestimientos retirados: vida media 292 días, entre 192 y 388. Desgaste de 0,736 mm por día, ±0,119 entre unidades, ruido 1,06.

**Una pieza a mano.** A los 180 días mide 165 mm. Nueva medía 300 y se retira en 90.

- Desgaste: 300 − 165 = 135 mm, o 0,750 por día.
- Precisión de lo que se sabía: 1 / 0,119² = 71. De lo medido: 180 / 1,06² = 160.
- Ritmo: (71 · 0,736 + 160 · 0,750) / 231 = **0,746 ± 0,066** mm por día. Los datos propios ya pesan más que la historia ajena.
- Faltan 165 − 90 = 75 mm: 75 / 0,746 = 100 días.
- Con la distribución: mediana 99 días, entre 81 y 125 con 80 % de confianza.

La próxima parada es en 30 días y la siguiente en 120. La probabilidad de fallar antes de 30 es 0,0 %. Antes de 120, **86 %**. Se cambia en la próxima, aunque «le quedan 100 días».

**Tres métodos en 400 unidades nuevas:**

| Medido al | Método | Error medio | Dice de más por más de 15 días |
|---|---|---|---|
| 50 % de la vida | Vida media menos edad | 40 días | 32 % |
| 50 % | Recta con las 3 últimas medidas | 51 días | 39 % |
| 50 % | **Actualizado con su historia** | **22 días** | 28 % |
| 80 % de la vida | Vida media menos edad | 40 días | 32 % |
| 80 % | Recta con las 3 últimas medidas | 23 días | 30 % |
| 80 % | **Actualizado con su historia** | **12 días** | 16 % |

- La recta con tres puntos es peor que no mirar la pieza cuando va a la mitad. Persigue el ruido.
- El intervalo de 80 % acierta 76 % de las veces. Un poco estrecho: se aprendió de solo 30 piezas.

**Decidir.** La pieza cuesta 150 000 US$ y fallar fuera de parada, 1 100 000 más. Esperar 90 días ahorra 150 000 / 292 · 90 = 46 000. Conviene esperar solo si la probabilidad de fallar es menor que 46 / 1 100 = **4,2 %**.

| Regla | US$ por día | Falla en uso | Días aprovechados |
|---|---|---|---|
| Calendario: fuera desde los 200 días | 1 238 | 13,2 % | 239 |
| Un solo número: ¿llega la mediana? | 912 | 7,8 % | 258 |
| **Probabilidad y costo** | **653** | **0 %** | 230 |

La mejor regla **desecha más pieza** que las otras y cuesta casi la mitad que el calendario. Quien presume días aprovechados está mirando la columna equivocada.

## En Python

```python
import numpy as np
rng = np.random.default_rng(44)
# ---------- espesor de revestimientos de molino, en mm, medido cada 15 días ----------
E0, LIM, dt, N = 300., 90., 15., 60                                # nuevo, límite de retiro, días entre medidas
def historia(r, n):                                                      # cada unidad tiene su ritmo y su ruido
    v = r.normal(.72, .11, n); d = r.normal(v[:, None]*dt, 1.1*np.sqrt(dt), (n, N))
    h = E0 - np.c_[np.zeros(n), np.cumsum(np.maximum(d, 0), 1)]; k = (h < LIM).argmax(1)
    j = np.arange(n); vida = dt*(k - 1 + (h[j, k - 1] - LIM)/(h[j, k - 1] - h[j, k])); return h, vida
h, F = historia(rng, 30); k = (F//dt).astype(int)                        # 30 ya retirados: de aquí se aprende
b = np.array([(E0 - a[m])/(m*dt) for a, m in zip(h, k)])
s2 = np.mean([np.var(-np.diff(a[:m + 1]), ddof=1)/dt for a, m in zip(h, k)]); m0 = b.mean()
t2 = b.var(ddof=1) - np.mean(s2/(k*dt))                           # varianza entre unidades, sin contar el ruido
print(f"30 retirados: vida media {F.mean():.0f} días, entre {F.min():.0f} y {F.max():.0f}")
print(f"desgaste {m0:.3f} mm/día, ±{np.sqrt(t2):.3f} entre unidades, ruido {np.sqrt(s2):.2f}")
def quedan(espesor, dia, S=4000, r=np.random.default_rng(1)):            # distribución de los días que quedan
    pv = 1/t2 + dia/s2; mv = (m0/t2 + (E0 - espesor)/s2)/pv; v = np.maximum(r.normal(mv, pv**-.5, S), .05)
    q = espesor - LIM; return r.wald(q/v, q**2/s2), mv, pv**-.5          # primer paso de un proceso de Wiener
# ---------- tres formas de pronosticar, en 400 unidades nuevas ----------
X, G = historia(np.random.default_rng(7), 400)
print("\nmedido al    método                      error medio   tarde más de 15 días   acierta el 80 %")
for parte in (.5, .8):
    E = {n: [] for n in ("vida media menos edad", "recta con las 3 últimas", "actualizado con su historia")}
    dentro = []
    for a, vida in zip(X, G):
        i = int(parte*vida//dt); real = vida - i*dt; T, _, _ = quedan(a[i], i*dt)
        E["vida media menos edad"].append(F.mean() - i*dt - real)
        E["recta con las 3 últimas"].append((a[i] - LIM)/max((a[i - 2] - a[i])/(2*dt), .1) - real)
        E["actualizado con su historia"].append(np.median(T) - real)
        lo, hi = np.quantile(T, [.1, .9]); dentro.append(lo <= real <= hi)
    for n, e in E.items():
        e = np.array(e); c = f"{np.mean(dentro):14.0%}" if n[0] == "a" else ""
        print(f"{parte:6.0%}      {n:28s}{np.abs(e).mean():8.0f} días{(e > 15).mean():16.0%}{c}")
# ---------- decidir: paradas cada 90 días. ¿Se cambia en esta o se espera a la siguiente? ----------
JUEGO, FALLA = 150., 1100.                                               # miles de US$: pieza y falla en uso
ahorra = JUEGO/F.mean()*90; corte = ahorra/FALLA
print(f"\nesperar 90 días ahorra {ahorra:.0f} mil; conviene si la falla tiene menos de {corte:.1%}")
def politica(regla):
    gasto = dias = fallas = 0.
    for u, (a, vida) in enumerate(zip(X, G)):
        dia = float(rng.integers(1, 6)*15)                               # días hasta su primera parada
        while True:
            if vida < dia: gasto += JUEGO + FALLA; dias += vida; fallas += 1; break
            i = int(dia//dt)
            if regla(a[i], i*dt): gasto += JUEGO; dias += dia; break
            dia += 90
    print(f"  {n:36s}{1000*gasto/dias:10.0f}{fallas/400:14.1%}{dias/400:16.0f}")
print("regla                                 US$ por día   falla en uso   días aprovechados")
REGLAS = {"calendario: fuera a los 200 días": lambda e, d: d >= 200,
          "un solo número: ¿llega la mediana?": lambda e, d: np.median(quedan(e, d)[0]) < 90,
          "probabilidad de falla y costo": lambda e, d: (quedan(e, d)[0] < 90).mean() > corte}
for n, regla in REGLAS.items(): politica(regla)
# ---------- una pieza ----------
T, mv, sv = quedan(165., 180.); a, m, c = np.quantile(T, [.1, .5, .9])
print(f"\n165 mm a los 180 días: {mv:.3f} ± {sv:.3f} mm/día; quedan {m:.0f} días, entre {a:.0f} y {c:.0f}")
print(f"falla antes de 30 días {(T < 30).mean():.1%}; antes de 120 días {(T < 120).mean():.0%}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Desgaste parejo en el tiempo.** Muchas fallas se aceleran al final (grietas, rodamientos). Prueba el logaritmo del indicador o una tendencia exponencial.
- **Las condiciones siguen igual.** Un mineral más abrasivo cambia el ritmo. Mide por tonelada molida en vez de por día.
- **El indicador ve la falla.** Un perno roto no aparece en el espesor. La vida restante cubre un solo modo.
- **Pocas fallas.** Si todo se cambia antes, nunca ves el final. Usa datos censurados (tema 3.9) y no finjas que el retiro fue una falla.
- **Intervalo mal calibrado.** Revisa cada seis meses si el de 80 % acierta 80 %.

## Comparación con alternativas

| Método | Cuándo | Límite |
|---|---|---|
| Reemplazo por edad (12.9) | no hay indicador | trata a todas igual |
| Clasificador de falla en 7 días (12.1) | muchas fallas etiquetadas | no dice cuánto queda |
| **Degradación con efecto por unidad** | indicador que baja y pocos casos | exige una forma del desgaste |
| Red neuronal sobre señales | cientos de historias hasta la falla | casi nadie las tiene |

C-MAPSS, de la NASA, son motores simulados hasta la falla: sirve para practicar, no para prometer resultados en un molino.

## En minería y cemento

- **Piezas típicas.** Revestimientos y levantadores de molino, mantos de chancadora, neumáticos de camión, polines y rodamientos de bombas.
- **Quellaveco.** Anglo American cuenta que empezó con cuatro bombas de molienda y avisos con semanas de anticipación ([Anglo American Perú](https://peru.angloamerican.com/es-es/nuestras-historias/mina-digital/como-la-intelengencia-artificial-esta-revolucionando-la-minera-en-quellaveco)). Es dato de la empresa.
- **Cemento.** Ladrillo refractario del horno: el indicador es la temperatura del casco y la parada es una vez al año. La pregunta es si la zona aguanta hasta esa fecha.
- **Repuestos.** La vida restante decide también cuándo pedir. Con plazo de entrega de 16 semanas, un aviso de 30 días llega tarde (tema 12.11).

## En banca

Es supervivencia: cuánto falta para que un crédito caiga (tema 3.10). También ahí una fecha exacta no sirve. Sirve la probabilidad de caer antes de la próxima revisión y el costo de actuar antes o después.

## Errores comunes

1. **Dar un solo número de días.**
2. **Usar los últimos tres puntos** y llamar tendencia al ruido.
3. **Evaluar solo el error promedio,** sin separar tarde de temprano.
4. **Pronosticar sin saber cuándo hay parada.**
5. **Tratar los cambios preventivos como fallas.**
6. **Mezclar modos de falla** en una sola curva.

## Práctica guiada

Pronostica el desgaste de 30 revestimientos y decide en qué parada cambiar cada uno.

1. Corre el código. Baja el costo de falla a 200 000. ¿Desde qué probabilidad conviene esperar?
2. Separa las paradas a 180 días. ¿Qué regla sufre más?
3. Aprende con 8 piezas en vez de 30. ¿Cuánto acierta el intervalo de 80 %?
4. Haz que el desgaste se acelere en el último tercio. ¿Cuánto tarda el modelo en notarlo?
5. Escribe la tarjeta de una pieza para el planificador: qué queda, con qué confianza, en qué parada sale y qué pasa si espera.

Quedó bien si el planificador puede decidir sin preguntarte nada.

## Preguntas de entrevista técnica

**1. ¿En qué se diferencia de un modelo de mantenimiento predictivo?** Aquel responde «¿falla en los próximos siete días?». Este, «¿cuánto le queda y con qué certeza?». El segundo permite planificar paradas y repuestos.

**2. ¿Cómo lo evalúas?** Error a distintos momentos de la vida, porcentaje de veces que dice de más, cobertura del intervalo y costo total de la decisión contra la regla actual.

**3. Tienes solo cuatro fallas en cinco años. ¿Qué haces?** Uso las historias de desgaste de todas las piezas, hayan fallado o no, con un límite de ingeniería. Si no hay desgaste medible, vuelvo a Weibull con censura.

**4. ¿Por qué una pieza con 100 días de vida se cambia hoy?** Porque la siguiente parada es en 120 y fallar cuesta veinte veces lo que se ahorra.

## Dónde profundizar en tu cuaderno

- Las fuentes de este cuaderno no tratan vida útil restante, según sus títulos.
- Tus temas 12.1 (predictivo), 12.9 (Weibull), 5.2 (actualización bayesiana) y 12.46 (paradas) son la base.
- Conviene agregar a Meeker y Escobar, *Statistical Methods for Reliability Data*, y la revisión de Si y otros (2011) sobre vida útil restante.

## Comprueba que lo entendiste

1. Quedan 40 mm hasta el límite y el ritmo es 0,5 mm por día. ¿Cuántos días? ¿Qué te falta para decidir?
2. Esperar ahorra 20 000 y fallar cuesta 500 000. ¿Hasta qué probabilidad de falla esperas?
3. ¿Por qué la regla que aprovecha menos días cuesta menos?
