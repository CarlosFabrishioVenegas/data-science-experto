# Soft sensors y calidad en línea

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

Un sensor virtual estima ahora lo que el laboratorio dirá dentro de una hora. Su competidor no es otro algoritmo, sino algo más humilde: repetir el último ensayo.

## Intuición

Cocinas arroz en una olla con tapa. No puedes ver adentro, pero sabes cómo va por el vapor, el sonido y los minutos que lleva. De vez en cuando levantas la tapa y pruebas un grano. Lo que pruebas corrige lo que creías.

El sensor virtual hace las dos cosas. Mira señales baratas que hay siempre (temperaturas, corrientes, gases) y estima la que falta. Y cuando llega un ensayo, lo usa para corregirse.

La segunda parte es la que muchos proyectos olvidan. Un modelo sin correcciones es alguien que cocina tapado para siempre.

## Definición formal

**Variable objetivo** y: cara, lenta o de laboratorio (cal libre, ley, finura). **Variables auxiliares** x: rápidas y continuas.

**Modelo con retardos:** ŷ(t) = f(x₁(t − τ₁), x₂(t − τ₂), …). Cada τ es lo que demora esa variable en verse en el producto.

**Actualización por sesgo.** Cuando llega el ensayo k, que corresponde a una muestra tomada antes:

b ← b + λ·(ensayo − ŷ(hora de la muestra) − b), y la estimación final es ŷ(t) + b.

λ entre 0,2 y 0,5 suele ir bien: alto sigue rápido y copia el ruido del laboratorio; bajo es suave y lento.

**PLS.** Regresión sobre combinaciones de x que más se relacionan con y. Aguanta variables muy parecidas entre sí. Ridge hace algo cercano y es más simple.

**Zona de confianza.** T² y Q (temas 1.7 y 12.3) dicen si las entradas de ahora se parecen a las del entrenamiento.

## Desarrollo paso a paso

**Paso 1. Definir la decisión.** ¿Qué hará el operador con la estimación y cada cuánto? Eso fija la precisión necesaria.

**Paso 2. Arreglar las horas.** La hora que importa es la de la **toma de muestra**. La del reporte puede tener 40 minutos más.

**Paso 3. Hallar los retardos.** Para cada variable, prueba desfases y quédate con el que más se relaciona. Contrasta con el tiempo físico de residencia.

**Paso 4. Modelo simple primero.** Ridge o PLS con una o dos transformaciones que la química justifique.

**Paso 5. Actualizar con cada ensayo.** Primero el sesgo. Reajustar todo el modelo, una vez por semana o tras un cambio grande.

**Paso 6. Validar por campañas.** Entrena con semanas anteriores y prueba con las siguientes, imitando qué se sabía en cada momento.

**Paso 7. Plan de respaldo.** Reglas para declarar la estimación no confiable: sensor pegado, valores fuera de rango, entradas nunca vistas. En ese caso se muestra el último ensayo y se dice por qué.

## Ejemplo resuelto con números

**A mano, el sesgo.** El modelo decía 1,40 a la hora de la muestra y el laboratorio reporta 1,62. El sesgo previo era 0,10. Con λ = 0,35:

b = 0,10 + 0,35·(1,62 − 1,40 − 0,10) = 0,10 + 0,042 = **0,142**.

Si ahora el modelo dice 1,30, se muestra 1,44.

**Un horno simulado durante 90 días.** Datos cada 10 minutos, ensayo de cal libre cada 2 horas que llega 40 minutos después. El barrido de desfases encontró 40 minutos para la temperatura y 90 para el crudo: los verdaderos.

| Estimación (30 días de prueba) | Error (RMSE) | Tiempo fuera detectado |
|---|---|---|
| Repetir el último ensayo | 0,237 | 79 % |
| Modelo sin retardos | 0,364 | 51 % |
| Modelo con retardos | 0,328 | 61 % |
| **Con retardos y sesgo** | **0,077** | **91 %** |

Lo más útil de la tabla está en las filas del medio: **el modelo solo pierde contra repetir el último ensayo.** Hay cosas que nadie mide (el carbón, el refractario) y se mueven lento. El ensayo las trae puestas; el modelo, no. Juntos bajan el error a un tercio.

**La trampa de la validación.** Es común rellenar el laboratorio minuto a minuto y partir al azar. Con un bosque aleatorio eso da R² = 0,74. Con campañas de seis días separadas, 0,41. El azar deja vecinos de 10 minutos a ambos lados, y además la temperatura de la coraza deriva lento y funciona como un calendario: el modelo reconoce la fecha, no el proceso.

**Una termocupla pegada.** Durante dos días la temperatura quedó fija. El error pasó de 0,08 a 0,22, lo mismo que repetir el último ensayo. El sensor virtual dejó de servir **sin avisar**. Una regla de una línea (dos horas sin moverse) la detectó siempre y sin falsas alarmas.

## En Python

```python
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import RidgeCV
from sklearn.model_selection import KFold, GroupKFold, cross_val_score
rng = np.random.default_rng(6)
DIAS, PASO = 90, 10; n = DIAS*24*60//PASO        # un dato cada 10 minutos

def ar(phi, sd, n=n):
    e = rng.normal(0, sd*np.sqrt(1 - phi**2), n); y = np.zeros(n); y[0] = rng.normal(0, sd)
    for k in range(1, n): y[k] = phi*y[k - 1] + e[k]
    return y
lag = lambda v, k: np.r_[np.full(k, v[0]), v[:-k]] if k else v
T, LSF = 1450 + ar(0.985, 18), 95 + ar(0.997, 1.3)               # temperatura de quemado y crudo
par, nox = 0.5*(T - 1450) + ar(0.95, 6), 900 + 8*(T - 1450) + ar(0.95, 60)
coraza = 280 + np.cumsum(rng.normal(0, 0.35, n))                 # deriva lenta: huella digital de la fecha
deriva = ar(0.9992, 0.22)                                        # carbón, refractario: nadie la mide
cal = 1.15*np.exp(-0.016*(lag(T, 4) - 1450)) + 0.13*(lag(LSF, 9) - 95) + deriva     # % real, no se ve
# Laboratorio: muestra cada 2 h, resultado 40 min después, con error de 0,08
km = np.arange(12, n - 4, 12); lab = cal[km] + rng.normal(0, 0.08, len(km)); llega = km + 4

# 1. Buscar el retardo de cada variable
def retardo(v): return max(range(0, 19), key=lambda k: abs(np.corrcoef(lag(v, k)[km], lab)[0, 1]))
L = {q: retardo(v) for q, v in [("T", T), ("LSF", LSF), ("par", par), ("nox", nox)]}
print("retardos hallados (min):", {k: v*PASO for k, v in L.items()}, "· reales: T 40, LSF 90")
sin = np.c_[T, LSF, par, nox]
con = np.c_[lag(T, L["T"]), lag(LSF, L["LSF"]), lag(par, L["par"]), lag(nox, L["nox"])]

# 2. Entrenar con 60 días y predecir a cada paso los 30 siguientes
corte = 60*144; tr = km < corte; te = np.arange(corte, n)
f = lambda Z: np.c_[Z, np.exp(-0.016*(Z[:, 0] - 1450))]          # la química dice que el efecto es exponencial
MU, SD = f(con)[km[tr]].mean(0), f(con)[km[tr]].std(0); z = lambda Z: (f(Z) - MU)/SD
ajusta = lambda Z: RidgeCV(np.logspace(-3, 4, 15)).fit(z(Z)[km[tr]], lab[tr])
m = ajusta(con); est_sin, est = ajusta(sin).predict(z(sin)), m.predict(z(con))
def con_sesgo(p, lam=0.35):                      # cada ensayo que llega corrige una parte del error
    out, b, j = np.empty(n), 0.0, 0
    for t in range(n):
        while j < len(km) and llega[j] <= t: b += lam*(lab[j] - p[km[j]] - b); j += 1
        out[t] = p[t] + b
    return out
ult = np.empty(n); j = -1
for t in range(n):
    while j + 1 < len(km) and llega[j + 1] <= t: j += 1
    ult[t] = lab[max(j, 0)]
rmse = lambda p: np.sqrt(np.mean((p[te] - cal[te])**2)); alta = cal[te] > 1.8
print(f"desviación de la cal libre {cal[te].std():.2f}; se pasa de 1,8 % el {alta.mean():.0%} del tiempo")
final = con_sesgo(est)
for q, p in [("último ensayo", ult), ("modelo sin retardos", est_sin), ("modelo con retardos", est),
             ("con retardos y sesgo", final)]:
    print(f"{q:21s} RMSE {rmse(p):.3f} · detecta {(p[te][alta] > 1.8).mean():.0%} del tiempo fuera")

# 3. La trampa: rellenar el laboratorio minuto a minuto y partir al azar
yi = np.interp(np.arange(n), km, lab); Xt = np.c_[sin, coraza]; s = np.arange(0, n, 5)
rf = RandomForestRegressor(60, min_samples_leaf=3, random_state=0, n_jobs=2)
az = cross_val_score(rf, Xt[s], yi[s], cv=KFold(5, shuffle=True, random_state=0), scoring="r2").mean()
ca = cross_val_score(rf, Xt[s], yi[s], cv=GroupKFold(5), groups=s//(144*6), scoring="r2").mean()
print(f"R2 con partición al azar {az:.2f}; por campañas de 6 días {ca:.2f}")

# 4. Termocupla pegada: cuándo no usar la estimación
T2 = T.copy(); i0 = corte + 2000; T2[i0:i0 + 288] = T2[i0]       # dos días con el mismo valor
Z = con.copy(); Z[:, 0] = lag(T2, L["T"]); q = con_sesgo(m.predict(z(Z)))
pegada = np.array([t > 12 and np.ptp(T2[t - 12:t + 1]) == 0 for t in range(n)])   # 2 horas sin moverse
w = slice(i0 + 12, i0 + 288); e = lambda p: np.sqrt(np.mean((p[w] - cal[w])**2))
print(f"esos dos días: RMSE normal {e(final):.2f}, termocupla pegada {e(q):.2f}, último ensayo {e(ult):.2f};\n"
      f"la regla la detecta {pegada[w].mean():.0%} del tiempo y da {pegada[:i0].sum()} falsas alarmas")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Los retardos son constantes.** Cambian con la producción. Si el flujo varía mucho, usa toneladas acumuladas en vez de minutos.
- **El laboratorio es la verdad.** También se equivoca. Un ensayo absurdo no debe mover el sesgo: ponle un límite a la corrección.
- **Lazo cerrado.** Si el operador usa la estimación para corregir, la relación entre variables cambia. Guarda qué se mostró y qué se hizo.
- **Cambio de receta.** Un combustible nuevo abre una zona desconocida. T² alto es la señal.
- **Correlación sin mecanismo.** Si la mejor variable es una temperatura de coraza, sospecha.

## Comparación con alternativas

| Opción | A favor | En contra |
|---|---|---|
| Último ensayo | gratis, honesto | llega tarde |
| Analizador en línea | mide de verdad | caro, mantenimiento |
| PLS o Ridge con sesgo | estable, explicable | pocas curvas |
| Boosting o redes | captan curvas | no salen de lo visto |
| Híbrido con física (8.16) | extrapola mejor | exige conocer el proceso |

## En minería y cemento

- **Finura en Pacasmayo.** La empresa informa una estimación de Blaine que se aproxima en 95 %, con resultado en minutos donde antes tomaba cerca de día y medio ([Revista Economía, 2026](https://www.revistaeconomia.com/cementos-pacasmayo-multiplica-por-cinco-su-capacidad-de-prospeccion-comercial-con-inteligencia-artificial/), dato de la empresa). La pregunta que tú harías: ¿95 % contra qué línea de base?
- **Cal libre con cámara.** Una red temporal sobre imágenes infrarrojas reporta cerca de 3 % de error al clasificar ([ci-tec, Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato del proveedor).
- **Ahorro en horno.** Una revisión recoge hasta 9,3 % menos combustible con un sensor de cal libre ([Advancements in Soft-Sensor Technologies](https://rims.institutims.rs/bitstream/handle/123456789/1032/bitstream_2509.pdf?sequence=1), revisión). Es el mejor caso reportado, no el esperable.
- **Concentradora:** ley de concentrado, P80 y densidad de espesador siguen la misma receta.

## En banca

Es el pronóstico del momento actual: estimar hoy la mora del mes con pagos parciales, o el PBI con consumo eléctrico, y corregir cuando sale el dato oficial. La regla es idéntica: gana quien combina señales rápidas con la última verdad conocida.

## Errores comunes

1. **Validar con particiones aleatorias de datos minuto a minuto.**
2. **No comparar contra repetir el último ensayo.**
3. **Usar la hora del reporte** en lugar de la hora de la muestra.
4. **Entregar el modelo sin actualización** y verlo morir en tres meses.
5. **No decir cuándo no creerle.**
6. **Agregar variables que conocen la fecha** y no el proceso.

## Práctica guiada

Estima la cal libre entre ensayos y compara el modelo con repetir el último valor.

1. Corre el código y prueba λ = 0,1, 0,35 y 0,8. ¿Cuál gana y por qué?
2. Espacia el laboratorio a cada 6 horas. ¿Quién sufre más, el último ensayo o el modelo?
3. Borra la deriva lenta. ¿El sesgo sigue haciendo falta?
4. Mete un ensayo erróneo de 5 % y ponle un tope a la corrección.
5. Diseña la pantalla del operador: valor, rango, último ensayo y estado de confianza.

Quedó bien si la pantalla sabe decir «ahora no me creas».

## Preguntas de entrevista técnica

**1. ¿Contra qué comparas un sensor virtual?** Contra repetir el último ensayo, con los tiempos reales de llegada del laboratorio.

**2. ¿Cómo encuentras los retardos?** Con correlación desfasada, verificada con el tiempo de residencia. Si no coinciden, investigo antes de modelar.

**3. ¿Qué hace la actualización por sesgo?** Suma al modelo una corrección que se ajusta con cada ensayo. Compensa lo que nadie mide y se mueve lento.

**4. Tu R² es 0,97 en validación cruzada y en planta no sirve. ¿Qué pasó?** Casi seguro, partición al azar de datos vecinos en el tiempo o una variable que solo identifica la fecha.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Fortuna, Graziani, Rizzo y Xibilia, *Soft Sensors for Monitoring and Control of Industrial Processes*.
- La unión de historiador y laboratorio está en el tema 6.17 y el uso en control, en el 12.27.

## Comprueba que lo entendiste

1. Sesgo previo de −0,05, modelo 2,10, ensayo 1,85 y λ = 0,3. ¿Cuál es el sesgo nuevo?
2. ¿Por qué el último ensayo puede ganarle a un modelo con buen R²?
3. Nombra dos reglas para declarar no confiable la estimación.
