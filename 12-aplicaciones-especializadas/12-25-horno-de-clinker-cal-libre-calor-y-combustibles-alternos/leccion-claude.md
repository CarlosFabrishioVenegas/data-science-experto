# Horno de clínker: cal libre, calor y combustibles alternos

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

El horno gasta de más cuando el operador no sabe qué tan cocido está el clínker. Un buen estimado de la cal libre permite quemar justo lo necesario, y ese margen que se recorta es el ahorro.

## Intuición

Hornear pan sin poder abrir la puerta. Si lo sacas crudo, se pierde la hornada. Si lo dejas de más, solo gastas gas. Cualquiera, por miedo, lo deja de más.

En el horno, «crudo» es cal libre alta: óxido de calcio que no llegó a combinarse. Un clínker así puede expandirse dentro del concreto. El laboratorio avisa cada dos horas, y una hora tarde. Entonces el operador quema con margen: más carbón, más CO₂, refractario que se gasta y un clínker duro de moler.

Nadie decide desperdiciar. Es el precio de no saber. Por eso, en el horno, reducir la incertidumbre es dinero.

## Definición formal

**La línea.** Precalentador de ciclones (calienta el crudo con los gases), precalcinador (libera el CO₂ de la caliza cerca de 900 °C), horno rotatorio (forma el clínker cerca de 1 450 °C) y enfriador (recupera calor en el aire).

**Calor específico.** kJ por kg de clínker. Una línea moderna con precalcinador trabaja alrededor de 3 000 a 3 500 [verificar para tu planta]. Formar el clínker exige cerca de 1 750 por química; lo demás son pérdidas.

**Cal libre.** % de CaO sin combinar. Sube con el LSF, con crudo grueso y con más carga. Baja con temperatura y con tiempo en la zona de quemado.

**Señales de la zona de quemado.** Temperatura del pirómetro (la ensucia el polvo), torque del horno (material más líquido y pegajoso sube más por la pared), NOx (llama más caliente) y litro-peso del clínker.

**Sensor virtual.** Modelo que estima la cal libre entre ensayos con las señales de proceso y el último laboratorio.

## Desarrollo paso a paso

**Paso 1. Balance de calor.** Suma lo que entra (combustible) y reparte en lo que sale. Los gases del precalentador y el aire del enfriador son las dos pérdidas más grandes que se pueden atacar.

**Paso 2. Alinear.** El clínker que analiza el laboratorio pasó por la zona de quemado una hora antes, aproximadamente. Y el resultado llega otra hora después. El modelo debe usar las señales de su momento (tema 6.17).

**Paso 3. Modelar en logaritmo.** La cal libre es positiva y responde de forma multiplicativa: cada grado la baja un porcentaje. Se modela ln(cal).

**Paso 4. Juntar dos fuentes.** El último ensayo corrige el nivel. Las señales dicen hacia dónde se movió desde entonces. Ninguna alcanza sola.

**Paso 5. Pasar del error al objetivo.** Si el límite es 2,0 % y el error (en logaritmo) es s, para pasarse solo 5 % de las veces el objetivo es 2,0·e^(−1,645·s). Menos s, objetivo más alto, menos temperatura.

**Paso 6. Combustibles alternos.** El poder calorífico útil baja con la humedad por partida doble: hay menos materia seca y se gasta calor en evaporar agua:

PCI recibido = PCI seco·(1 − w) − 2,45·w (MJ/kg)

Además cambian la llama, la ceniza (que entra al clínker y mueve el LSF) y el cloro (que forma pegaduras).

## Ejemplo resuelto con números

**Balance, 3 300 kJ/kg:**

| Destino | kJ/kg | Parte |
|---|---|---|
| Formar el clínker | 1 750 | 53 % |
| Gases del precalentador | 640 | 19 % |
| Aire de exceso del enfriador | 420 | 13 % |
| Casco y paredes | 260 | 8 % |
| Agua del crudo y otros | 150 | 5 % |
| Clínker caliente | 80 | 2 % |

**Sensor virtual.** Sobre los últimos tres meses, repetir el último ensayo se equivoca en 0,27 puntos. El sensor virtual, en 0,14.

**Del error al ahorro.** Hoy el horno trabaja en 1,2 % de cal libre para no pasar de 2,0 %.

1. Con solo el laboratorio, el objetivo seguro es 1,30 %: se pueden bajar 5 °C.
2. Con el sensor, 1,60 %: 17 °C menos.
3. Si cada grado cuesta 0,9 kJ/kg (supuesto), son 4 contra 15 kJ/kg.

En una planta de 1,2 millones de toneladas de clínker, 15 kJ/kg son unas 670 toneladas de carbón al año. Es menos de 0,5 % del calor. Los ahorros grandes vienen de estabilizar todo el sistema (oxígeno, tiro, enfriador), y la cal libre es la llave que permite hacerlo sin miedo.

**Paja de arroz.** Con 15 MJ/kg en seco:

| Humedad | MJ/kg recibido | Carbón que reemplaza 1 t |
|---|---|---|
| 8 % | 13,6 | 0,50 t |
| 15 % | 12,4 | 0,46 t |
| 30 % | 9,8 | 0,36 t |

Pasar de 15 % a 30 % de humedad quita la quinta parte del valor. Un almacén techado puede pagarse solo.

## En Python

```python
import numpy as np
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
rng = np.random.default_rng(2)

# 1. Balance térmico, kJ por kg de clínker (línea con precalcinador, valores ilustrativos)
sal = {"formar el clínker": 1750, "gases del precalentador": 640, "aire de exceso del enfriador": 420,
       "casco y paredes": 260, "clínker caliente": 80, "agua del crudo y otros": 150}
tot = sum(sal.values())
print("calor total", tot, "kJ/kg |", {k: f"{v / tot:.0%}" for k, v in sal.items()})

# 2. Un año de horno: la cal libre depende del crudo y de la temperatura de una hora antes
n = 24 * 330
def ar(phi, sd):
    x, e = np.zeros(n), rng.normal(0, sd * np.sqrt(1 - phi**2), n)
    for i in range(1, n):
        x[i] = phi * x[i - 1] + e[i]
    return x
lsf, temp, finura, carga = 96 + ar(.90, 1.2), 1450 + ar(.80, 14), 14 + ar(.95, 1.0), 230 + ar(.95, 6)
atras = lambda x, h: np.r_[np.repeat(x[0], h), x[:-h]] if h else x
cal = 1.2 * np.exp(0.17 * (atras(lsf, 1) - 96) - 0.017 * (atras(temp, 1) - 1450)
                   + 0.06 * (atras(finura, 1) - 14) + 0.010 * (carga - 230) + ar(.7, .12))
torque = 60 + 0.25 * (temp - 1450) + rng.normal(0, 1.5, n)         # lo que el operador sí ve
piro = temp + rng.normal(0, 8, n)                                   # el pirómetro mide con polvo

# 3. Sensor virtual: cada hora estima la cal libre con el último ensayo (cada 2 h, llega 1 h tarde)
lab = np.where(np.arange(n) % 2 == 0, cal + rng.normal(0, 0.10, n), np.nan)
ult = np.array([lab[i - 2] if i >= 2 and i % 2 == 0 else (lab[i - 1] if i >= 1 else np.nan) for i in range(n)])
ult[:4] = 1.2
X = np.c_[ult, *[atras(v, h) for v in (lsf, piro, torque, finura, carga) for h in (0, 1, 2)]]
y = np.log(np.clip(cal + rng.normal(0, 0.10, n), 0.1, None))
tr, te = slice(4, 5500), slice(5600, n)
m = make_pipeline(StandardScaler(), Ridge(1.0)).fit(X[tr], y[tr])
pred = np.exp(m.predict(X[te])); err = lambda p: np.abs(p - cal[te]).mean()
print(f"error medio de cal libre: último ensayo {err(ult[te]):.2f} | sensor virtual {err(pred):.2f} puntos")

# 4. Con menos incertidumbre se puede operar más cerca del límite de 2,0 %
for nombre, p in (("último ensayo", ult[te]), ("sensor virtual", pred)):
    s = np.std(np.log(np.clip(p, .1, None)) - np.log(cal[te]))
    obj = 2.0 * np.exp(-1.645 * s)                                  # 5 % de riesgo de pasar el límite
    dT = np.log(obj / 1.2) / 0.017                                  # grados que sobran frente a hoy
    print(f"{nombre:15s} objetivo {obj:.2f} % de cal libre: permite bajar {dT:.0f} °C "
          f"y ahorrar {0.9 * dT:.0f} kJ/kg")                         # supuesto: 0,9 kJ/kg por grado

# 5. Paja de arroz como combustible: poder calorífico con humedad y cuánto carbón reemplaza
for w in (0.08, 0.15, 0.30):
    pci = 15.0 * (1 - w) - 2.45 * w                                 # MJ/kg tal como llega
    print(f"humedad {w:.0%}: {pci:.1f} MJ/kg, 1 t de paja reemplaza {pci / 27:.2f} t de carbón de 27 MJ/kg")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **El horno está estable.** Con anillos, caídas de costra o arranques, las relaciones cambian. Marca esos periodos y no uses el sensor.
- **La relación temperatura-cal libre se mantiene.** Cambia con la quemabilidad del crudo. Un sensor virtual se vigila contra cada ensayo y se corrige su sesgo.
- **El pirómetro ve el clínker.** Con mucho polvo ve el polvo. El torque y el NOx sirven de respaldo.
- **El laboratorio acierta.** Un duplicado de cal libre puede diferir 0,1 puntos. Ese es el piso del error.
- **El límite de 2,0 % es el correcto.** Depende del cemento y de la norma. Discútelo con calidad antes de optimizar contra él.

## Comparación con alternativas

| Forma de operar | A favor | En contra |
|---|---|---|
| Operador con laboratorio | criterio, flexible | margen alto, varía por turno |
| Reglas o lógica difusa | imita al mejor operador | hay que mantener las reglas |
| Control predictivo | anticipa y respeta límites | necesita modelo y sensores sanos |
| Sensor virtual más control | recorta el margen | hay que recalibrar |
| Autonomía completa | constante, 24 horas | exige supervisión y salida segura |

## En minería y cemento

- **Mokrá (Heidelberg Materials):** 4 % menos costo de combustible y 2 % menos emisiones del combustible en el primer mes continuo ([Trellis, 2026](https://trellis.net/article/how-companies-use-sustainability-goals/), nota de prensa).
- **Siggenthal (Holcim):** gemelo que combina física y datos, con explicaciones SHAP; 150 a 200 kJ/kg menos ([Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa). Es diez veces lo del ejemplo: ahí se optimiza todo el sistema.
- **Els Monjos (España):** con sensores virtuales, 17 % menos variación de cal libre (misma fuente).
- **Combustible alterno:** con cámaras para estimar el poder calorífico, el material sin quemar bajó de 6 % a 3 % (Ripik.AI, misma fuente, dato del proveedor).
- En esa conferencia varios expositores advirtieron que hay que estabilizar el proceso antes de ponerle IA.

## En banca

El patrón «no sé, entonces dejo margen» es el mismo de las provisiones o los límites de crédito. Un mejor estimado no solo reduce el error: cambia cuánto margen hace falta y libera capital.

## Errores comunes

1. **Quemar de más y llamarlo margen de seguridad.**
2. **Reportar el R² del sensor y no cuánto margen permite recortar.**
3. **Olvidar el retardo doble:** el del material y el del laboratorio.
4. **Perseguir cada ensayo.** Corregir por un solo análisis mete más variación.
5. **Comparar combustibles en base seca.** Se paga y se quema la humedad.
6. **Dejar fuera la ceniza** al dosificar el crudo.

## Práctica guiada

Construye un sensor virtual de cal libre y mide cuánto calor se ahorra al operar más cerca del límite.

1. Corre el código. Quita el último ensayo de las variables y mira cuánto empeora. Luego deja solo el ensayo.
2. Agrega un cambio de crudo en el mes 10: el coeficiente del LSF sube 40 %. ¿Cuándo lo notas?
3. Corrige el sesgo con el promedio móvil de los últimos tres errores y compara.
4. Calcula el ahorro anual en soles y en CO₂ con tus supuestos escritos.
5. Escribe la regla para que el operador deje de confiar en el sensor.

Quedó bien si tu ahorro incluye el riesgo de pasarse del límite y no solo la temperatura media.

## Preguntas de entrevista técnica

**1. ¿Por qué un mejor pronóstico de cal libre ahorra combustible?** Porque permite mover el objetivo hacia el límite con el mismo riesgo. El ahorro viene del margen y no del pronóstico en sí.

**2. ¿Qué señales usarías si el pirómetro falla?** Torque, NOx, temperatura de gases y presión del enfriador, con el último laboratorio para el nivel.

**3. ¿Qué cambia al meter 20 % de paja?** Poder calorífico y humedad, forma de la llama, ceniza que altera el LSF, y volumen de gases que puede limitar el ventilador.

**4. Un proveedor promete 5 % de ahorro. ¿Qué pides?** Una prueba con periodos encendidos y apagados al azar, con métricas de resguardo de calidad y emisiones (tema 4.15).

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Peray, *The Rotary Cement Kiln*, y Alsop, *Cement Plant Operations Handbook*.
- El crudo que entra al horno está en el tema 12.24 y la calidad del clínker en el 12.5.

## Comprueba que lo entendiste

1. Calcula el poder calorífico recibido de un combustible con 18 MJ/kg en seco y 22 % de humedad.
2. Si el error del sensor sube de 0,14 a 0,20 puntos, ¿hacia dónde se mueve el objetivo y por qué?
3. ¿Por qué el horno de Siggenthal ahorra diez veces más que el ejemplo si ambos usan un sensor de cal libre?
