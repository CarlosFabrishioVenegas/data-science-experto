# Pronóstico de demanda eléctrica y despacho hidrotérmico

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo.

## La idea en una frase

El agua de un embalse parece gratis y no lo es: usarla hoy significa quemar algo caro mañana si no llueve. Despachar bien es ponerle precio a ese mañana incierto, y para eso el promedio no sirve.

## Intuición

Tienes un tanque de agua en casa y no sabes cuándo volverá el servicio. El primer día podrías lavar el auto. ¿Lo haces? Depende. Si el tanque está lleno y mañana hay servicio seguro, claro. Si está a un cuarto y el corte puede durar una semana, ni hablar.

Nadie te cobra por esa agua. Pero tú sabes que un balde vale mucho cuando queda poco. Ese valor, que nadie factura, es el **valor del agua**.

Un sistema eléctrico con represas decide lo mismo cada hora. Turbinar es barato hoy. Si viene un año seco y el embalse está vacío, toca encender diésel o racionar.

La otra mitad es saber cuánta energía se necesitará. Eso depende de la hora, del día de la semana y del calor.

## Definición formal

**Despacho económico:** cubrir la demanda D al menor costo, usando primero lo más barato. El **costo marginal** es el de la última central que entra. Todas las centrales encendidas reciben una señal basada en él.

**Pronóstico probabilístico:** en vez de un número, cuantiles. Un intervalo de 80 % bien hecho contiene lo real 80 de cada 100 veces.

**Programación dinámica estocástica.** Con s = agua almacenada al empezar la etapa t:

V_t(s) = E[ mín_g { costo térmico(D − g) + V_{t+1}(s + a − g) } ],

donde a es el caudal al azar y g lo turbinado. Se calcula de la última etapa hacia la primera.

**Valor del agua** = −dV_t/ds: cuánto baja el costo futuro esperado por una unidad más guardada.

**Regla óptima:** turbinar hasta que el costo de la térmica que reemplazas iguale al valor del agua.

**SDDP** hace esto con decenas de embalses. Aproxima V con planos en vez de una rejilla, que con muchos embalses sería inmanejable.

## Desarrollo paso a paso

**Paso 1. Limpiar la demanda.** Feriados, apagones y cambios de hora se marcan. Un feriado sin marcar arruina dos semanas de referencia.

**Paso 2. Poner un rival.** La misma hora de la semana pasada. Es difícil de vencer por mucho.

**Paso 3. Modelar** con hora, día, temperatura y rezagos **que existan al momento de pronosticar**. Si pronosticas mañana, el dato de hace 24 horas todavía no está completo.

**Paso 4. Calibrar el intervalo.** Mide cuánto se salió en un periodo reservado y ensánchalo en eso (ajuste conforme).

**Paso 5. Construir escenarios de caudal** que conserven la relación entre meses: un trimestre seco suele venir tras otro seco.

**Paso 6. Resolver hacia atrás** la política: qué turbinar con cada nivel de embalse y cada caudal.

**Paso 7. Simular la política** en muchas secuencias y mirar el costo medio **y** la cola mala.

**Paso 8. Recalcular** cada semana con el nivel real y el último pronóstico.

## Ejemplo resuelto con números

**Tres centrales, a mano.** Hidráulica 400 MW a 5 US$/MWh, gas 450 a 32 y diésel 300 a 190.

| Demanda | Hidráulica | Gas | Diésel | Costo marginal |
|---|---|---|---|---|
| 840 MW | 400 | 440 | 0 | **32** |
| 860 MW | 400 | 450 | 10 | **190** |

Veinte megavatios más y el precio se multiplica por seis. Una planta que puede bajar 20 MW en esa hora vale mucho más que su consumo.

**Pronóstico.** Con dos años simulados, el error medio pasa de 4,1 % (semana pasada) a 3,2 % (modelo). El intervalo de 80 % recién salido del modelo contenía solo **65 %** de los casos. Después de ensancharlo 11 MW por lado, medidos en 60 días reservados, contiene 78 %. El modelo estaba demasiado seguro de sí mismo, como casi siempre.

**Un embalse, cuatro trimestres, tres caudales posibles.** Dos operadores con los mismos datos. Uno decide pensando en los tres escenarios; el otro, con el caudal promedio:

| Decide con | Costo medio | Peor 10 % | Racionamiento medio |
|---|---|---|---|
| **Tres escenarios** | **US$ 68,4 M** | 159,7 | 5,3 GWh |
| Caudal promedio | 75,7 M | 193,6 | **15,5 GWh** |

El que usa el promedio gasta 11 % más y raciona el triple. ¿Por qué? Porque la falta de agua cuesta mucho más de lo que ahorra el exceso. El promedio borra justo esa diferencia.

**El valor del agua al empezar:**

| Embalse | US$ por MWh |
|---|---|
| 100 GWh | 854 |
| 300 | 363 |
| 500 | 135 |
| 650 | 75 |

Con 500 GWh conviene quemar gas (32) antes que gastar agua que vale 135, pero no diésel (190). Con el embalse casi vacío, cada gota vale más que cualquier térmica.

## En Python

```python
import numpy as np
from itertools import product
from sklearn.ensemble import HistGradientBoostingRegressor
rng = np.random.default_rng(5)

# 1. Demanda horaria de dos años y pronóstico con intervalo de 80 %
n = 730*24; h = np.arange(n) % 24; d = np.arange(n)//24; dow = d % 7
e = np.zeros(n); w = rng.normal(0, 1, n)
for k in range(1, n): e[k] = 0.9*e[k - 1] + 14*w[k]
temp = 19 + 4*np.cos(2*np.pi*(d - 40)/365) + 3*np.sin(2*np.pi*(h - 9)/24)
temp = temp + np.repeat(rng.normal(0, 1.2, 730), 24)
dem = (900 + 0.05*d + 95*np.sin(2*np.pi*(h - 8)/24) + 120*np.exp(-0.5*((h - 19.5)/1.6)**2)
       - 95*(dow == 6) - 35*(dow == 5) + 9*np.maximum(temp - 20, 0) + e)
atras = lambda k: np.r_[np.full(k, dem[0]), dem[:-k]]
X = np.c_[h, dow, temp, atras(48), atras(168)]   # el dato más nuevo que usa tiene 48 horas
tr, ca, te = np.arange(200, 540*24), np.arange(540*24, 600*24), np.arange(600*24, n)
def cuantil(a):
    m = HistGradientBoostingRegressor(loss="quantile", quantile=a, max_iter=200, random_state=0)
    m.fit(X[tr], dem[tr]); return m.predict(X)
lo, me, hi = (cuantil(a) for a in (0.1, 0.5, 0.9))
aj = np.quantile(np.maximum(lo - dem, dem - hi)[ca], 0.8)        # ajuste conforme con los 60 días siguientes
cob = lambda a: np.mean((dem[te] > lo[te] - a) & (dem[te] < hi[te] + a))
mape = lambda p: np.mean(np.abs(p[te]/dem[te] - 1))
print(f"MAPE: misma hora de la semana pasada {mape(atras(168)):.1%}; modelo {mape(me):.1%}")
print(f"intervalo de 80 %: contiene {cob(0):.0%}; tras el ajuste de {aj:.0f} MW por lado, {cob(aj):.0%}")

# 2. Despacho de tres centrales por orden de costo: capacidad (MW) y costo variable (US$/MWh)
CEN = [("hidráulica", 400, 5), ("gas", 450, 32), ("diésel", 300, 190)]
def despacho(D):
    sal, cmg = {}, 0
    for nom, cap, c in CEN:
        g = min(cap, D); D -= g; sal[nom] = g; cmg = c if g > 0 else cmg
    return sal, cmg
for D in (840, 860): print(D, "MW:", *despacho(D), "US$/MWh")

# 3. Embalse en cuatro etapas (trimestres), con agua en GWh equivalentes
VMAX, DEM, TOPE, FIN = 700, 500, 420, 0.032      # embalse, demanda, máximo turbinable, valor del agua final
AF = np.array([[420, 230, 90], [150, 90, 50], [100, 70, 40], [380, 200, 60.]]); PR = np.array([0.3, 0.4, 0.3])
def termica(g):                                  # millones de US$ por cubrir g GWh: gas, diésel y racionamiento
    return (32*np.minimum(g, 230) + 190*np.clip(g - 230, 0, 90) + 1200*np.maximum(g - 320, 0))/1e3
S = np.arange(0, VMAX + 1, 10.0); G = np.arange(0, TOPE + 1, 10.0)
def paso(s, a, Vn):                              # mejor turbinado hoy, dado lo que valdrá el agua mañana
    g = G[G <= s + a]; fin = np.minimum(s + a - g, VMAX); c = termica(DEM - g) + np.interp(fin, S, Vn)
    k = int(np.argmin(c)); return c[k], g[k], fin[k]
def resuelve(af, pr):                            # programación dinámica, de la última etapa a la primera
    V = [None]*4 + [-FIN*S]
    for t in range(3, -1, -1):
        V[t] = np.array([sum(p*paso(s, a, V[t + 1])[0] for a, p in zip(af[t], pr)) for s in S])
    return V
def opera(V, s0=350.0):                          # costo en las 81 secuencias posibles de caudales
    c, p, rac = [], [], []
    for r in product(range(3), repeat=4):
        s, x, q = s0, 0.0, 0.0
        for t, k in enumerate(r):
            _, g, s = paso(s, AF[t, k], V[t + 1]); x += termica(DEM - g); q += max(0, DEM - g - 320)
        c.append(x - FIN*s); p.append(np.prod(PR[list(r)])); rac.append(q)
    c, p, rac = map(np.array, (c, p, rac)); o = np.argsort(c); cola = c[o][np.cumsum(p[o]) >= 0.9]
    return p @ c, cola.mean(), p @ rac
V, Vm = resuelve(AF, PR), resuelve((AF @ PR)[:, None], np.array([1.0]))
for nom, v in [("tres escenarios", V), ("caudal promedio", Vm)]:
    c, cola, rac = opera(v); print(f"decidir con {nom:15s}: costo medio {c:.1f} M US$, peor 10 % {cola:.1f}, "
                                   f"racionamiento medio {rac:.1f} GWh")
val = lambda s: -(np.interp(s + 10, S, V[0]) - np.interp(s - 10, S, V[0]))/20*1e3
print("valor del agua al empezar, US$/MWh:", {s: round(float(val(s))) for s in (100, 300, 500, 650)})
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Caudales independientes entre trimestres.** En la realidad persisten. Si lo ignoras, subestimas la sequía larga. Agrega el caudal anterior como estado.
- **Se conoce el caudal del trimestre antes de decidir.** Es una simplificación. Decidir antes de verlo cuesta un poco más.
- **Sin red eléctrica.** Con líneas congestionadas hay un precio por nodo.
- **Agua para otros usos.** Riego, consumo humano y caudal ecológico son restricciones, no preferencias.
- **Clima que cambia.** Las series de 50 años pueden no representar la próxima década.

## Comparación con alternativas

| Método | A favor | En contra |
|---|---|---|
| Despacho por orden de costo | inmediato | ignora el futuro |
| Decidir con el promedio | simple | caro en años secos |
| Programación dinámica | óptima | pocos embalses |
| SDDP | muchos embalses | teoría y cómputo |
| Aprendizaje por refuerzo | reglas flexibles | exige un buen simulador |

## En minería y cemento

- **Una mina o una cementera es un gran cliente.** Le importa la hora punta, la potencia contratada y si puede bajar carga. El pronóstico propio de demanda evita penalidades.
- **Mover la molienda** a las horas baratas es este problema en pequeño: el silo es el embalse y las toneladas almacenadas, el agua (tema 12.30).
- **Autogeneración y recuperación de calor.** El valor de un proyecto depende de las horas en que desplaza diésel y no de su producción media.
- **En Perú** la operación la coordina el COES y la tarifa la regula Osinergmin [verificar las reglas vigentes de tu contrato].

## En banca

Es la gestión de liquidez. El embalse es la caja, el caudal son los depósitos que entran o salen y el diésel, el fondeo de emergencia. Una tesorería que decide con el flujo promedio está tan expuesta como el segundo operador. El tema 10.16 lo desarrolla.

## Errores comunes

1. **Decidir con el caudal promedio.**
2. **Usar datos que no existen a la hora de pronosticar.**
3. **Reportar el error medio y callar la cobertura del intervalo.**
4. **Olvidar el valor del agua que queda al final.** Sin él, el modelo vacía el embalse en la última etapa.
5. **Tratar los feriados como días normales.**

## Práctica guiada

Optimiza un embalse en cuatro etapas con tres escenarios de caudal.

1. Corre el código y pon el valor final del agua en cero. ¿Qué pasa en el cuarto trimestre?
2. Duplica el costo del racionamiento. ¿Cuánto más guarda la política?
3. Dibuja la regla: turbinado contra nivel del embalse para cada caudal.
4. Agrega persistencia: que tras un trimestre seco sea más probable otro seco.
5. Explica en una página, a un gerente, por qué hoy conviene quemar gas con el embalse medio lleno.

Quedó bien si tu página no usa la palabra «estocástica».

## Preguntas de entrevista técnica

**1. ¿Qué es el valor del agua?** Lo que ahorra en el futuro guardar una unidad hoy. Es un costo de oportunidad y cambia con el nivel del embalse.

**2. ¿Por qué se resuelve hacia atrás?** Porque para decidir hoy necesito saber cuánto vale lo que dejo para mañana, y eso solo se sabe empezando por el final.

**3. ¿Cómo verificas un intervalo de pronóstico?** Con su cobertura en datos nuevos y su ancho. Un intervalo enorme siempre acierta y no sirve.

**4. ¿Qué hace SDDP que la rejilla no puede?** Evita recorrer todas las combinaciones de niveles: aproxima el costo futuro con planos que va agregando donde hacen falta.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar: Wood, Wollenberg y Sheblé, *Power Generation, Operation, and Control*.
- El pronóstico probabilístico está en el tema 9.9 y la tarifa horaria de una planta en el 12.30.

## Comprueba que lo entendiste

1. ¿Cuál es el costo marginal con una demanda de 390 MW? ¿Y con 410?
2. Si el agua vale 250 US$/MWh, ¿qué centrales prendes antes de turbinar?
3. Un intervalo de 90 % contiene 97 % de los casos. ¿Es bueno?
