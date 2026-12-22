# Energía y CO2 en planta: medir, pronosticar y reducir

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

No se puede decir «ahorramos energía» sin descontar que se produjo distinto. Medir bien consiste en comparar contra lo que se habría consumido, y reducir consiste en atacar primero lo que más pesa.

## Intuición

Tu recibo de luz bajó 10 %. ¿Ahorraste? Tal vez estuviste de viaje. Para saberlo hay que preguntar cuánto habrías gastado **viviendo igual**.

En una planta pasa lo mismo con la producción y la dureza de la roca. Además hay un consumo fijo: luces, compresores, ventiladores. Si produces más, ese fijo se reparte y el kWh por tonelada baja solo, sin que nadie haya mejorado nada.

El CO₂ tiene su propia sorpresa. En cemento la mayor parte no sale de quemar carbón. Sale de la piedra: la caliza suelta CO₂ al volverse cal. Puedes tener el horno más eficiente del mundo y esa parte sigue ahí.

## Definición formal

**Alcances.** 1: lo que emite la planta (piedra y combustible). 2: electricidad comprada. 3: cadena (transporte, compras, uso del producto).

**CO₂ por tonelada de cemento** = FC·e_proceso + FC·q·(1 − a)·f + E·r

- FC: factor clínker; e_proceso ≈ 525 kg por t de clínker;
- q: calor específico (MJ/t de clínker); a: parte de combustible alterno neutro; f: factor del combustible (≈ 0,093 kg/MJ para carbón);
- E: kWh/t; r: factor de la red eléctrica (kg/kWh) [verificar el valor oficial del año].

**Línea base ajustada:** E esperado = b₀ + b₁·producción + b₂·producción·(dureza − media). El ahorro es 1 − real/esperado.

**Hora punta y máxima demanda.** La tarifa cobra la energía y, aparte, la mayor potencia registrada en horas de punta. Un solo cuarto de hora puede definir el cobro del mes.

## Desarrollo paso a paso

**Paso 1. Inventario.** Suma por alcance con factores documentados y límites claros. Guarda las hojas: una auditoría las pedirá.

**Paso 2. Ordenar palancas por tamaño.** Calcula cuánto baja el total con un cambio realista en cada variable. Muchas veces el orden sorprende.

**Paso 3. Construir la línea base** con al menos un año anterior al proyecto. Regresión simple, con pocas variables que tengan sentido físico.

**Paso 4. Medir el ahorro.** Aplica la línea base a las condiciones del periodo nuevo y compara con lo real. Reporta su incertidumbre.

**Paso 5. Mover la carga.** Los molinos con silo lleno pueden parar en punta. Se programa con un modelo lineal: costo por hora, capacidad, niveles mínimo y máximo de silo y despacho.

**Paso 6. Pronosticar.** Producción, dureza y precio de los próximos días alimentan el programa. Se recalcula a diario.

**Paso 7. Priorizar inversiones** con una curva de costo de reducción: soles por tonelada de CO₂ evitada, de la más barata a la más cara.

## Ejemplo resuelto con números

**Un cemento con 80 % de clínker:** proceso 420, combustible 228, electricidad 17. **Total 665 kg por tonelada.** El 63 % sale de la piedra.

| Palanca | Cambio |
|---|---|
| Clínker de 80 a 70 % | **−81 kg/t** |
| Combustible alterno de 10 a 30 % | −51 |
| Calor de 3 400 a 3 200 kJ/kg | −13 |
| Electricidad 10 % menos | −2 |

Un proyecto de electricidad puede ahorrar mucho dinero y casi nada de CO₂, porque la red usada en el ejemplo es limpia (0,18 kg/kWh). Son dos conversaciones distintas.

**¿Cuánto ahorró el proyecto del molino?** El segundo año se produjo más y el mineral fue algo más duro:

| Cálculo | Ahorro |
|---|---|
| kWh/t antes (21,8) contra después (20,6) | 5,3 % |
| Contra la línea base ajustada | **3,8 %** |
| Verdadero en la simulación | 4,0 % |

El indicador simple infló el ahorro en un tercio. La diferencia es el consumo fijo, 178 MWh por semana, repartido entre más toneladas. Si la producción hubiera caído, el mismo proyecto habría parecido un fracaso.

**Programar la semana.** Molino de 180 t/h con 38 kWh/t y silo de 3 000 t:

| | Costo semanal |
|---|---|
| Molienda pareja | S/ 304 260 |
| Programada | **S/ 211 630** (−30 %) |

El plan no muele nada en punta: la demanda de esa hora pasa de 4,8 MW a cero. **La energía es la misma, 814 MWh.** El ahorro es de dinero, no de energía ni de CO₂. Decir lo contrario en un reporte de sostenibilidad sería falso.

## En Python

```python
import numpy as np
from scipy.optimize import linprog
rng = np.random.default_rng(3)

# 1. CO2 por tonelada de cemento (valores ilustrativos)
def co2(fc, calor=3400, fe=0.093, kwh=95, red=0.18, alt=0.10):
    proceso = fc * 525                                   # descarbonatación, kg por t de clínker
    combustible = fc * calor * (1 - alt) * fe            # kJ/kg = MJ/t; fe en kg CO2 por MJ
    return proceso, combustible, kwh * red               # electricidad comprada: alcance 2
base = co2(.80)
print("kg CO2/t: proceso %.0f, combustible %.0f, electricidad %.0f" % base, "| total", round(sum(base)))
for n, k in (("clínker de 80 a 70 %", dict(fc=.70)), ("calor de 3400 a 3200", dict(fc=.80, calor=3200)),
             ("combustible alterno de 10 a 30 %", dict(fc=.80, alt=.30)),
             ("electricidad 10 % menos", dict(fc=.80, kwh=85.5))):
    print(f"  {n:34s} {sum(co2(**k)) - sum(base):+6.0f} kg/t")

# 2. Línea base de energía: consumo del molino según producción y dureza
n = 104                                                  # semanas; el proyecto entra en la 53
ton = np.r_[rng.normal(26, 3, 52), rng.normal(31, 3, 52)] * 1000          # el segundo año se produjo más
wi = np.r_[rng.normal(13, .6, 52), rng.normal(13.6, .6, 52)]
E = (180_000 + 1.13 * ton * wi) * np.r_[np.ones(52), np.full(52, .96)]     # ahorro real: 4 %
E += rng.normal(0, 8000, n)
esp = E / ton
print(f"kWh/t: {esp[:52].mean():.1f} antes, {esp[52:].mean():.1f} después: "
      f"parece {esp[52:].mean() / esp[:52].mean() - 1:+.1%}")
A = np.c_[np.ones(n), ton, ton * (wi - 13)]
b, *_ = np.linalg.lstsq(A[:52], E[:52], rcond=None)
ev = 1 - E[52:].sum() / (A[52:] @ b).sum()
print(f"contra la línea base ajustada: ahorro {ev:.1%} (real 4 %) | "
      f"consumo fijo {b[0] / 1000:.0f} MWh por semana")

# 3. Una semana de molienda con hora punta (18 a 23 h) y silo
h = np.arange(168); punta = ((h % 24) >= 18) & ((h % 24) < 23) & (h // 24 < 6)
pe = np.where(punta, .42, .26)                                            # S/ por kWh
dem = np.where((h % 24 >= 6) & (h % 24 < 20), 190, 40.0)                  # t/h de despacho
P, kwh, C0, Cmax, Cmin = 180.0, 38.0, 1500, 3000, 600                     # t/h del molino, kWh/t, t en silo
T = np.tril(np.ones((168, 168)))                    # x: t/h de cada hora; al final, la máxima demanda en punta
c = np.r_[pe * kwh, 62 / 4.33]                                            # S/ por kW-mes, repartido en semanas
Aub = np.vstack([np.c_[T, np.zeros(168)], np.c_[-T, np.zeros(168)],
                 np.c_[np.eye(168) * kwh, -np.ones(168)][punta]])
bub = np.r_[Cmax - C0 + np.cumsum(dem), C0 - Cmin - np.cumsum(dem), np.zeros(punta.sum())]
r = linprog(c, A_ub=Aub, b_ub=bub, A_eq=[np.r_[np.ones(168), 0]], b_eq=[dem.sum()],
            bounds=[(0, P)] * 168 + [(0, None)])
costo = lambda x: (pe * kwh * x).sum() + 62 / 4.33 * (kwh * x[punta]).max()
plano = np.full(168, dem.sum() / 168)
print(f"molienda pareja S/ {costo(plano):,.0f} por semana | programada S/ {r.fun:,.0f} "
      f"({r.fun / costo(plano) - 1:+.0%}) | en punta "
      f"{(kwh * r.x[:168][punta]).max() / 1000:.1f} MW en vez de {plano[0] * kwh / 1000:.1f}")
print(f"energía de la semana: {plano.sum() * kwh / 1000:.0f} MWh en los dos casos")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La línea base era estable.** Si en el año base hubo una parada larga o un cambio de equipo, elige otro periodo o agrega la variable.
- **La relación no cambió por otra causa.** Forros nuevos el mismo mes del proyecto se confunden con él (tema 4.15).
- **Extrapolar la producción.** Si el año nuevo produce 40 % más que cualquier semana del base, la línea base no se ha visto ahí.
- **Biomasa neutra.** Se cuenta como cero por convención, con condiciones de origen. Reporta sus emisiones aparte.
- **Arrancar y parar no es gratis.** Cada arranque de molino desgasta y desestabiliza. Limita el número de cambios en el programa.

## Comparación con alternativas

| Indicador o método | Sirve para | Engaña cuando |
|---|---|---|
| kWh/t | hablar rápido | cambia la producción |
| Línea base por regresión | probar un ahorro | faltan variables |
| Encendido y apagado al azar | probar causa | no se puede apagar |
| Índice contra el mejor equipo | comparar plantas | el mineral es distinto |
| Curva de costo de reducción | ordenar inversiones | las medidas se solapan |

## En minería y cemento

- **Mokrá (Heidelberg Materials):** 4 % menos costo de combustible y 2 % menos emisiones del combustible con IA en el horno ([Trellis, 2026](https://trellis.net/article/how-companies-use-sustainability-goals/), nota de prensa). Fíjate en «del combustible»: sobre el total de la planta, ese 2 % es menos de 1 %.
- **Concreto.** La mezcla hallada por Meta, Amrize y la Universidad de Illinois reporta 35 % menos carbono ([ENR, 2025](https://www.enr.com/articles/61140-amrize-meta-partner-on-low-carbon-concrete-for-minnesota-data-center), nota de prensa). Confirma lo de la tabla: el clínker es la palanca grande.
- **Concentradora.** El molino SAG y los de bolas suelen gastar más de la mitad de la electricidad. La línea base debe incluir dureza y P80.
- **Perú.** La tarifa libre distingue horas de punta. Revisa tu contrato: periodo de medición, penalidades y coincidencia con la máxima demanda del sistema [verificar].

## En banca

La línea base ajustada es lo que falta en muchos reportes de eficiencia: el costo por operación baja cuando crecen las operaciones, aunque nadie haya mejorado. Y las emisiones financiadas (alcance 3 de un banco) heredan los errores de medición de sus clientes.

## Errores comunes

1. **Comparar kWh/t de dos meses con producción distinta.**
2. **Llamar ahorro de energía a un traslado de horario.**
3. **Reportar «2 % menos CO₂» sin decir de qué alcance.**
4. **Poner diez variables en la línea base** con 52 semanas.
5. **Olvidar el factor de la red del año correcto.**
6. **Sumar ahorros que se solapan:** menos clínker también reduce el combustible que ibas a ahorrar.

## Práctica guiada

Programa una semana de molienda con tarifa horaria, silos y demanda, y calcula el ahorro en soles.

1. Corre el código y reduce el silo a 2 000 t. ¿Cuándo empieza a moler en punta?
2. Agrega un costo de S/ 800 por arranque. Cuenta los arranques del plan y vuelve a resolver con bloques de 4 horas.
3. Simula que el despacho real difiere 15 % del pronóstico. ¿Se vacía el silo?
4. Repite la línea base con un segundo año de menor producción.
5. Presenta dos cifras por separado: soles ahorrados y kg de CO₂ evitados.

Quedó bien si nadie que lea tu resumen confunde las dos.

## Preguntas de entrevista técnica

**1. ¿Por qué baja el kWh/t cuando sube la producción?** Porque el consumo fijo se reparte entre más toneladas.

**2. ¿Cuál es la mayor palanca de CO₂ en cemento?** El factor clínker, porque reduce a la vez la descarbonatación y el combustible.

**3. ¿Cómo validas una línea base?** Con un periodo anterior que no se usó para ajustarla. Debe dar un ahorro cercano a cero.

**4. Moviste la molienda a la noche. ¿Cuánto CO₂ ahorraste?** Casi nada, salvo que la red sea más limpia a esa hora. Lo que ahorré fue costo.

## Dónde profundizar en tu cuaderno

- Tu cuaderno 12 todavía no tiene libros de este tema. Conviene agregar dos documentos de acceso libre: la hoja de ruta de la IEA para el cemento (2018) y el protocolo de CO₂ y energía de la GCCA.
- La programación lineal está en el tema 1.15 y la demanda eléctrica en el 12.8.

## Comprueba que lo entendiste

1. Calcula el CO₂ de un cemento con 65 % de clínker, 3 300 kJ/kg, 20 % de combustible alterno, 90 kWh/t y red de 0,18.
2. Con 178 MWh fijos por semana, ¿cuánto baja el kWh/t al pasar de 26 000 a 31 000 toneladas sin mejorar nada?
3. ¿Qué palanca elegirías si el objetivo es dinero este año y cuál si es CO₂ a 2030?
