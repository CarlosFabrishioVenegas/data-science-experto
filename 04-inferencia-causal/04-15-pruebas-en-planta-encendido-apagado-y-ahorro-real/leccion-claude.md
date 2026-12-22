# Pruebas en planta: encendido, apagado y ahorro real

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los casos reales llevan su fuente.

## La idea en una frase

Para saber si una mejora ahorra de verdad hay que alternarla encendida y apagada, en orden al azar, mientras el resto de la planta sigue igual. Comparar este mes con el anterior mide sobre todo cuánto cambió el mineral.

## Intuición

Instalas un nuevo control en el molino y el consumo baja 3 %. Todos celebran. Un mes después alguien nota que en esas semanas entró la fase más blanda del tajo. ¿Cuánto fue el control y cuánto la roca? Ya no hay forma de saberlo.

Una planta nunca está quieta. Cambian el mineral, el desgaste de los forros, el clima, el turno. Si la mejora se prueba una sola vez, todo lo que cambió ese día se le carga a ella.

La salida es prestada de la medicina: que el azar decida. Hoy el turno de mañana va con el control y el de la noche sin él. Mañana, según la moneda. Con sesenta días, el mineral blando cayó por igual en los dos lados.

## Definición formal

**Efecto.** Diferencia entre lo que pasa con la mejora y lo que habría pasado sin ella, en las mismas condiciones.

**Prueba de encendido y apagado.** Diseño en el tiempo con periodos asignados al azar a uno de los dos estados. Un par de periodos vecinos forma un bloque.

**Transición (lavado).** Tiempo tras cada cambio en que la planta todavía refleja el estado anterior. Se descarta.

**Estimador por bloques.** Para el bloque j, dⱼ = (y encendido − y apagado)/y apagado. Efecto = media(dⱼ). Error estándar = s_d/√B, con B bloques.

**Tamaño de la prueba.** Para ver un efecto δ con 80 % de potencia y 95 % de confianza: B ≈ (2,8·s_d/δ)².

**Medición y verificación.** Protocolo escrito antes de empezar: qué se mide, línea base, ajustes, quién calcula y qué decisión se tomará con cada resultado. El protocolo IPMVP es la referencia habitual en energía.

## Desarrollo paso a paso

**Paso 1. Escoger la métrica y su medidor.** kWh/t necesita potencia y toneladas confiables. Si se mide recuperación, usa la reconciliada (tema 12.21).

**Paso 2. Fijar el largo del periodo.** Debe ser varias veces más largo que la transición y más corto que los cambios del mineral. En molienda, turnos de 8 a 12 horas. En un horno, días o semanas.

**Paso 3. Asignar al azar dentro de cada bloque.** Cada día una moneda decide qué turno va encendido. Así la deriva lenta afecta a ambos y el efecto «noche» se cancela.

**Paso 4. Analizar por bloque y no por hora.** Las horas de un turno se parecen. Tratarlas como datos independientes achica el error estándar sin razón. El bloque es la unidad que se sorteó, y por eso es la unidad del análisis.

**Paso 5. Calcular cuántos bloques hacen falta.** Usa datos históricos: simula la asignación sobre meses sin mejora y mide s_d.

**Paso 6. Traducir a dinero.** Ahorro = efecto × consumo × toneladas × tarifa − costo del sistema. Lleva también los extremos del intervalo: la decisión debe sostenerse con el extremo malo.

**Paso 7. Cuidar lo que no se mide.** Que el ahorro no venga de moler más grueso o de gastar más bolas. Define métricas de resguardo.

## Ejemplo resuelto con números

Un molino con 15 kWh/t. El control baja de verdad 1,2 %. En los 60 días el mineral se ablanda 3 % poco a poco. Se repite la prueba 600 veces de tres maneras:

| Diseño y análisis | Efecto medio | Error real | Error que declara | El intervalo acierta |
|---|---|---|---|---|
| 30 días antes, 30 después | −2,73 % | 0,81 % | 0,12 % | 5 % |
| Bloques al azar, análisis por hora | −1,22 % | 0,17 % | 0,12 % | 84 % |
| **Bloques al azar, análisis por día** | **−1,21 %** | 0,18 % | 0,18 % | **95 %** |

1. El antes y después dice más del doble del ahorro real, y lo dice muy seguro. Su intervalo contiene la verdad 5 de cada 100 veces.
2. El azar arregla el promedio. El análisis por hora acierta en el centro, pero promete una precisión que no tiene.
3. Solo la tercera fila cumple lo que dice.

**Una prueba concreta.** Resultado: −1,26 %, intervalo de −1,63 % a −0,89 %. Con 250 t/h, 330 días y una tarifa supuesta de S/ 0,28 por kWh, son unos S/ 104 500 al año. Con el extremo malo, S/ 74 000. Si el sistema cuesta S/ 90 000 anuales, la decisión todavía no está clara.

**¿Cuánto debe durar?** Para ver 2 % bastan 4 días. Para 1,2 %, 11. Para 0,5 %, 59. La mitad del efecto cuesta cuatro veces más tiempo.

## En Python

```python
import numpy as np
rng = np.random.default_rng(0)
D, H, EF = 60, 24, -0.012                        # 60 días; el control baja de verdad 1,2 % los kWh/t

def planta(on):
    """kWh/t por hora: dureza con memoria, mineral que se ablanda 3 % en 60 días y ruido de medición."""
    n = D * H; u = np.zeros(n); e = rng.normal(0, 1, n)
    for i in range(1, n):
        u[i] = 0.97 * u[i - 1] + np.sqrt(1 - 0.97**2) * e[i]
    return 15 * (1 + 0.02 * u - 0.03 * np.arange(n) / n + EF * on + rng.normal(0, 0.01, n))

def compara(y, on):                              # diferencia relativa y error, hora por hora
    a, b = y[on == 1], y[on == 0]
    return (a.mean() - b.mean()) / b.mean(), np.sqrt(a.var() / len(a) + b.var() / len(b)) / b.mean()

def antes_despues():
    on = np.repeat([0, 1], D * H // 2)
    return compara(planta(on), on)

def bloques(largo=12, lava=2):
    """Cada día un turno encendido y uno apagado, en orden al azar; se descartan 2 h de transición."""
    prim = rng.integers(0, 2, D)
    on = np.repeat(np.c_[prim, 1 - prim].ravel(), largo)
    y = planta(on).reshape(D, 2, largo)[:, :, lava:].mean(2)
    enc = np.where(prim == 1, y[:, 0], y[:, 1]); apa = np.where(prim == 1, y[:, 1], y[:, 0])
    d = (enc - apa) / apa
    hora = compara(planta(on), on)
    return (d.mean(), d.std(ddof=1) / np.sqrt(D)), hora

R = {"antes y después": [], "bloques al azar, por día": [], "bloques al azar, por hora": []}
for _ in range(600):
    R["antes y después"].append(antes_despues())
    dia, hora = bloques()
    R["bloques al azar, por día"].append(dia); R["bloques al azar, por hora"].append(hora)
for k, v in R.items():
    b, s = np.array(v).T
    print(f"{k:27s} efecto medio {b.mean():+.2%} | error real {b.std():.2%}, declarado {s.mean():.2%} | "
          f"el IC 95 % acierta {np.mean(np.abs(b - EF) < 1.96 * s):.0%}")

# Una prueba concreta, en dinero
(b, s), _ = bloques()
kwh = -b * 15 * 250 * 24 * 330                   # 250 t/h, 330 días al año
print(f"esta prueba: {b:+.2%} (IC {b - 1.96*s:+.2%} a {b + 1.96*s:+.2%}) -> S/ {kwh * 0.28:,.0f} al año")
sd = np.mean([x[1] for x in R["bloques al azar, por día"]]) * np.sqrt(D)
for ef in (0.005, 0.012, 0.02):
    print(f"días para ver {ef:.1%} con potencia de 80 %: {np.ceil((2.8 * sd / ef) ** 2):.0f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Apagar es posible y seguro.** Si no lo es, usa un equipo gemelo como control o una introducción por etapas (tema 4.5).
- **El efecto no se arrastra.** Si el control deja el molino mejor cargado, el turno apagado siguiente se beneficia. Compara los apagados después de encendido con los apagados después de apagado.
- **Los operadores no compensan.** Si saben que está apagado y se esmeran, el efecto se achica. Registra las intervenciones manuales.
- **La planta tiene un cuello de botella distinto.** Si limita el espesador, el molino no mostrará su ganancia de tonelaje.
- **Mirar antes de tiempo.** Parar la prueba el día que sale bien infla el resultado. Fija la duración o usa un diseño secuencial (tema 4.14).

## Comparación con alternativas

| Diseño | A favor | En contra |
|---|---|---|
| Antes y después | no interrumpe | confunde todo lo que cambió |
| Regresión con mineral y clima | usa la historia | depende de medir lo que importa |
| Encendido y apagado al azar | mide el efecto de verdad | hay que poder apagar |
| Dos líneas en paralelo | simultáneo | las líneas nunca son iguales |
| Control sintético | sirve si no se puede apagar | exige buenas series de comparación |

## En minería y cemento

- **Heidelberg Materials, Mokrá.** El control del horno con IA se comprobó alternando un mes encendido y otro apagado ([AI Agents for Manufacturing](https://aiagentsformanufacturing.com/companies/secil/), nota de prensa). Es de los pocos casos públicos con ese diseño. Aun así es un solo ciclo: con dos periodos no se puede estimar el error.
- **Freeport, Bagdad.** Se reporta 5 % más cobre en los meses siguientes y, en un trimestre, 10 % más tonelaje ([McKinsey Quarterly](https://mckinsey.com/capabilities/mckinsey-digital/our-insights/freeport-mcmoran-turns-data-into-value), dato de la consultora del proyecto). Puede ser cierto. Con lo publicado no se puede separar del mineral de ese trimestre.
- **Aditivos de molienda, forros nuevos, reactivos.** Se prueban igual. Para un forro, que no se puede apagar, compara con el molino gemelo.

## En banca

Es una prueba A/B cuando no se puede dividir a la gente. Un cambio en la central telefónica o en el precio de una agencia afecta a todos a la vez, así que se alterna por días o por agencias. Las empresas de reparto lo llaman *switchback*. El error frecuente es el mismo: analizar por cliente lo que se sorteó por día.

## Errores comunes

1. **Declarar un ahorro que vino de un mineral más blando.**
2. **Analizar por hora lo que se asignó por turno.**
3. **Encender solo en condiciones buenas** «para no arriesgar».
4. **No descartar la transición.**
5. **Definir la métrica después de ver los datos.**
6. **Publicar el porcentaje sin su intervalo ni su costo.**

## Práctica guiada

Evalúa con 60 días simulados si un nuevo control baja el consumo de un molino, y compáralo con lo que diría un antes y después.

1. Corre el código y cambia la deriva del mineral: 0 %, −3 % y +3 %. ¿Cuándo el antes y después engaña a favor y cuándo en contra?
2. Agrega un efecto que se arrastra 4 horas tras apagar. ¿Qué pasa con el estimado si no descartas nada?
3. Prueba bloques de 4, 12 y 48 horas y busca el de menor error real.
4. Escribe el protocolo en una página antes de simular la prueba final.
5. Presenta el resultado con intervalo, soles al año y recomendación.

Quedó bien si tu recomendación sigue en pie con el extremo malo del intervalo, o si dices que falta probar más.

## Preguntas de entrevista técnica

**1. ¿Por qué no basta un antes y después?** Porque la mejora queda mezclada con todo lo demás que cambió. En la simulación infla el ahorro al doble y lo afirma con mucha seguridad.

**2. ¿Cuál es la unidad de análisis?** La que se asignó al azar. Si se sorteó por turno, los datos por minuto no dan más tamaño de muestra.

**3. Gerencia no quiere apagar algo que «ya funciona». ¿Qué propones?** Apagarlo un turno de cada cuatro durante unas semanas. Cuesta poco y convierte una creencia en un número defendible.

**4. El efecto es 1 % y el intervalo va de −0,5 % a 2,5 %. ¿Qué concluyes?** Que no se sabe todavía. Calculo cuántos bloques más hacen falta y comparo ese costo con lo que está en juego.

## Dónde profundizar en tu cuaderno

- *208 - Causal Inference (2023) Paul R. Rosenbaum* y *211 - Causal Inference: The Mixtape (2021) Scott Cunningham*, en tu cuaderno 04: por sus títulos, para la teoría de la asignación al azar.
- Conviene agregar: Kohavi, Tang y Xu, *Trustworthy Online Controlled Experiments*, y el protocolo IPMVP.

## Comprueba que lo entendiste

1. ¿Por qué el error real del antes y después (0,81 %) es casi siete veces el declarado?
2. Diseña la prueba de un aditivo de molienda cuyo efecto tarda 6 horas en aparecer y 6 en irse.
3. Con s_d = 1,4 % por bloque, ¿cuántos días necesitas para ver 0,8 %?
