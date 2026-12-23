# Optimización de inferencia de LLM: memoria, latencia y costo

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los precios son de ejemplo: usa los vigentes de tu proveedor.

## La idea en una frase

Un LLM en producción se decide con tres cuentas: si cabe en la memoria, cuánto espera la gente cuando hay cola y cuánto cuesta cada respuesta. Ninguna se ve probando con un solo usuario.

## Intuición

Pruebas un restaurante nuevo un martes a las tres de la tarde. Estás solo, te atienden en un minuto y concluyes que es rapidísimo. El sábado hay cuarenta personas.

Un servidor de LLM se parece a una cocina. Los **pesos** del modelo son el local: ocupan lo mismo haya uno o cien clientes. La **caché** es la mesa de cada uno: cuanto más conversa, más espacio usa. Y el **cocinero** saca un bocado por vuelta para todas las mesas a la vez.

La diferencia grande está en cómo se sientan. ¿Entran todos juntos y nadie más hasta que termine el último? ¿O cada mesa que se libera la toma el siguiente? Con la misma cocina, el segundo local casi no tiene cola.

## Definición formal

**Memoria de los pesos:** parámetros × bits/8.

**Caché KV:** para no recalcular, se guardan claves y valores de cada ficha: 2 × capas × cabezas KV × dimensión por cabeza × bytes × fichas.

**Dos fases:** leer la entrada (**prefill**, usa cómputo) y generar ficha por ficha (**decode**, limitada por la velocidad de la memoria).

**Medidas:**

- **Tiempo a la primera ficha (TTFT).**
- **Fichas por segundo,** por persona y en total.
- **Percentil 95** bajo carga real.

**Técnicas:**

- **Cuantizar:** 16 → 8 → 4 bits.
- **Lotes continuos:** entra un pedido apenas se libera un cupo.
- **Caché de prefijo:** no releer instrucciones repetidas.
- **Decodificación especulativa:** un modelo chico propone k fichas y el grande las revisa juntas. Fichas esperadas por vuelta: (1 − aᵏ⁺¹)/(1 − a), con a la tasa de aceptación.

## Desarrollo paso a paso

**Paso 1. Medir tu carga:** pedidos por segundo en hora punta, fichas de entrada y de salida.

**Paso 2. Fijar la meta:** primera ficha en menos de 1 s para el 95 %, por ejemplo.

**Paso 3. Calcular memoria:** pesos más caché por las sesiones simultáneas.

**Paso 4. Bajar el costo sin tocar el modelo:** contexto más corto, prefijo en caché, respuestas más breves, y un modelo pequeño para lo fácil.

**Paso 5. Prueba de carga** con llegadas al azar, no con pedidos uno tras otro.

**Paso 6. Medir calidad** después de cuantizar, con tu banco de casos.

**Paso 7. Autoescalar** según la cola, no según el uso de la GPU.

**Paso 8. Vigilar costo por traza:** una tarea de agente puede ser quince llamadas.

## Ejemplo resuelto con números

**Memoria a mano.** Modelo de 8 mil millones de parámetros, 32 capas, 8 cabezas KV de 128:

- Pesos a 16 bits: 8 × 2 = **16 GB**. A 4 bits: **4 GB**.
- Caché por ficha: 2 × 32 × 8 × 128 × 2 bytes = 131 072 bytes.
- Una sesión de 8 192 fichas: **1,07 GB**.

En una GPU de 24 GB caben 3 de esas sesiones a 16 bits, 11 a 8 bits y **16 a 4 bits**. Cuantizar no solo achica el modelo: quintuplica a cuántos atiendes.

**La cola.** El mismo servidor, 1 500 fichas de entrada y 200 de salida:

| Pedidos por segundo | Forma | Primera ficha, mitad de la gente | Percentil 95 |
|---|---|---|---|
| 0,05 | por lotes | 0,2 s | 3,5 s |
| 0,05 | continuo | 0,2 s | 0,3 s |
| 1 | por lotes | **6,8 s** | **18,0 s** |
| 1 | continuo | **0,3 s** | **0,5 s** |
| 1,3 | por lotes | 58 s | 135 s |
| 1,3 | continuo | 0,5 s | **8,7 s** |

Quien probó solo (primera fila) reportó 0,2 segundos. Con un pedido por segundo, el mismo sistema hace esperar 18.

Y mira el salto entre 1 y 1,3 pedidos: 30 % más carga y el percentil 95 pasa de 0,5 a 8,7 segundos. Cerca del límite, la cola explota. Es la misma ley de los volquetes frente al chancador (tema 12.7).

**Especulativa:** si se acepta 80 % de lo propuesto, k = 4 rinde 2,4 veces más rápido. Con 60 %, proponer 8 es **peor** que proponer 2.

**Costo por consulta,** con 6 000 fichas de entrada y 400 de salida:

| Cambio | USD por consulta | 50 000 al mes |
|---|---|---|
| Tal cual | 0,0240 | 1 200 |
| **Prefijo de 5 000 en caché** | 0,0105 | **525** |
| Contexto recortado a 2 000 | 0,0120 | 600 |
| Modelo diez veces más barato | 0,0024 | 120 |

A mano, la primera: 6 000 × 3/10⁶ + 400 × 15/10⁶ = 0,018 + 0,006. Tres cuartos del costo son **entrada**. Por eso recortar el contexto rinde tanto.

**¿GPU propia?** A USD 2 la hora son 1 460 al mes. Empata con unas 61 mil consultas al precio caro y con **608 mil** al barato. Casi siempre se compara con el precio equivocado.

## En Python

```python
import numpy as np
rng = np.random.default_rng(13)

# 1. Memoria de un modelo de 8 mil millones de parámetros, con 32 capas y 8 cabezas de clave y valor de 128
def pesos(bits): return 8e9*bits/8/1e9                                 # en GB
def cache(fichas): return 2*32*8*128*2*fichas/1e9                      # clave y valor, a 2 bytes por número
print("GB de pesos, por bits:", {b: pesos(b) for b in (16, 8, 4)}, f"· 8 192 fichas: {cache(8192):.2f}")
for b in (16, 8, 4):
    print(f"  a {b} bits, en 24 GB caben {int((24*.9 - 1.1*pesos(b))//cache(8192))} sesiones de 8 192 fichas")

# 2. Servir a varios: cada vuelta genera una ficha para todos los que están adentro
def sirve(por_seg, continuo, cupo=16, n=600, entrada=1500, salida=200):
    """Una vuelta tarda 18 ms más 1,2 ms por persona. Leer la entrada va a 6 000 fichas por segundo."""
    llega = np.cumsum(rng.exponential(1/por_seg, n))
    largo = np.maximum(20, rng.gamma(4, salida/4, n)).astype(int)
    t, i, dentro, primera, fin = 0., 0, {}, np.zeros(n), np.zeros(n)
    while i < n or dentro:
        if not dentro: t = max(t, llega[i])
        if continuo or not dentro:                                     # por lotes: se entra cuando salen todos
            while i < n and llega[i] <= t and len(dentro) < cupo:
                t += entrada/6000; dentro[i] = largo[i]; primera[i] = t - llega[i]; i += 1
        t += .018 + .0012*len(dentro)
        for k in list(dentro):
            dentro[k] -= 1
            if not dentro[k]: fin[k] = t; del dentro[k]
    return *np.quantile(primera, [.5, .95]), largo.sum()/fin.max(), np.median(largo/(fin - llega - primera))
print("pedidos por segundo · segundos a la primera ficha, P50 y P95 · fichas por segundo, total y por persona")
for c in (.05, .5, 1, 1.3):
    for q, continuo in (("por lotes", False), ("continuo", True)):
        a, b, total, uno = sirve(c, continuo)
        print(f"  {c:4} {q:9s} {a:5.1f} {b:6.1f} · {total:4.0f} {uno:3.0f}")

# 3. Decodificación especulativa: un modelo chico propone k fichas y el grande las revisa de una vez
def acelera(a, k): return (1 - a**(k + 1))/(1 - a)/(1 + .1*k)          # cada propuesta cuesta 10 % de vuelta
for a in (.6, .8, .9):
    print(f"  si acepta {a:.0%}, velocidad:", {k: f"{acelera(a, k):.1f}×" for k in (2, 4, 8)})

# 4. Costo por consulta: 6 000 fichas de entrada y 400 de salida (precios de ejemplo, en USD por millón)
E, S = 3e-6, 15e-6; caro = 6000*E + 400*S
C = {"tal cual": caro, "5 000 fichas repetidas en caché, al 10 %": 5000*E*.1 + 1000*E + 400*S,
     "contexto recortado a 2 000": 2000*E + 400*S, "modelo diez veces más barato": caro/10}
for q, c in C.items(): print(f"  {q:42s} USD {c:.4f}, USD {50_000*c:,.0f} por 50 000 consultas")
gpu = 2.0*730; print(f"GPU propia a USD 2 la hora: USD {gpu:,.0f} al mes. Empata con {gpu/caro:,.0f} consultas",
                     f"al precio caro y con {10*gpu/caro:,.0f} al barato")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Los tiempos por vuelta son supuestos.** Mídelos en tu GPU con uno, ocho y dieciséis pedidos.
- **Entradas muy largas** frenan a los demás mientras se leen. Límite de tamaño o lectura por partes.
- **Cuantizar puede dañar** lo raro: idiomas, código, números largos. Prueba justo eso.
- **Promedios.** Un promedio de 2 segundos puede ocultar un 5 % de personas que esperaron 20.
- **Reintentos** que duplican la carga cuando el sistema ya está lento. Espera creciente y tope.

## Comparación con alternativas

| Meta | Primero |
|---|---|
| Que quepa | cuantizar, modelo menor |
| Primera ficha más rápida | prefijo en caché, menos entrada |
| Más personas a la vez | lotes continuos, 4 bits |
| Respuestas más rápidas | especulativa, salida breve |
| Menos gasto | contexto, caché, enrutar a un modelo pequeño |

## En minería y cemento

- **Sitios con mala conexión.** Un modelo pequeño a 4 bits en un equipo local responde aunque se caiga el enlace.
- **Cambio de turno.** Todos preguntan a las 7:00. Dimensiona para ese cuarto de hora, no para el promedio del día.

## En banca

- **Datos que no pueden salir.** Es la razón más común para un modelo propio. Entonces la cuenta no es contra el precio de la API, sino contra no hacerlo.
- **Costo por expediente.** Un agente de validación con quince llamadas de 6 000 fichas cuesta quince veces la fila «tal cual». Mídelo por expediente terminado.
- **Continuidad.** ¿Qué pasa si el proveedor cae? Define el modo degradado.

## Errores comunes

1. **Medir la latencia con un solo usuario.**
2. **Olvidar la caché** al calcular memoria.
3. **Comparar GPU propia** con el precio más caro.
4. **Reportar solo promedios.**
5. **Cuantizar sin volver a medir calidad.**
6. **Mandar el manual entero** en cada pedido.

## Práctica guiada

Compara tres configuraciones de servicio en tiempo a la primera ficha, fichas por segundo y costo.

1. Corre el código y encuentra la carga máxima que mantiene el percentil 95 bajo 1 segundo.
2. Baja el cupo de 16 a 3, como en 16 bits. ¿Qué carga aguanta ahora?
3. Duplica las fichas de entrada y mira a quién perjudica.
4. Calcula el costo por tarea completa de un agente tuyo con sus fichas reales.
5. Escribe tu meta de servicio en una línea, con percentil y carga.

Quedó bien si tu reporte dice cuánta gente había cuando mediste.

## Preguntas de entrevista técnica

**1. ¿Cuánta memoria necesita un modelo de 70 mil millones a 4 bits?** Unos 35 GB de pesos, más la caché de las sesiones y un margen.

**2. ¿Qué son los lotes continuos?** Reemplazar en cada vuelta los pedidos que terminan por otros en espera. Aumentan el uso de la GPU y bajan la cola.

**3. ¿Por qué la primera ficha tarda más?** Porque antes hay que leer toda la entrada y, si hay carga, esperar cupo.

**4. ¿Por dónde empiezas a bajar costos?** Por la entrada: contexto, prefijo en caché y enrutar lo fácil a un modelo pequeño.

## Dónde profundizar en tu cuaderno

- *AI Engineering* y *llmengineershandbooks*, en tu cuaderno 14: por sus títulos, para inferencia y despliegue.

## Comprueba que lo entendiste

1. ¿Cuánta caché usan diez sesiones de 4 096 fichas en el modelo del ejemplo?
2. Con aceptación de 60 %, ¿por qué proponer 8 fichas es peor que 2?
3. Tu sistema aguanta 1 pedido por segundo. ¿Qué esperas con 1,3?
