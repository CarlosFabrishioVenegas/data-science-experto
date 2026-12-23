# Capacidad de pago y sobreendeudamiento

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Lo normativo lleva enlace o la marca [verificar].

## La idea en una frase

El puntaje dice si el cliente **quiere** pagar, según cómo pagó antes. La capacidad de pago dice si **puede**, con lo que gana y lo que ya debe. Alguien muy cumplido con demasiadas cuotas deja de pagar igual.

## Intuición

Un camión de 30 toneladas con un chofer excelente no lleva 45. Puede que el primer viaje salga bien. En la primera subida, se rompe.

El puntaje es el chofer. La capacidad es el camión. Y para saber cuánto cabe hay que mirar lo que **ya lleva encima**, no solo la carga que tú le vas a poner.

Hay un problema práctico: muchas veces el camión no trae placa con su tonelaje. En el Perú, buena parte de los clientes gana de manera informal y su ingreso se estima. Si te equivocas, prefieres equivocarte hacia abajo.

## Definición formal

- **Carga financiera** = suma de cuotas mensuales / ingreso mensual.
- **Deuda sobre ingreso** = deuda total / ingreso anual. Mira el tamaño, no el flujo.
- **Excedente** = ingreso − gastos del hogar − cuotas. Lo que de verdad queda.
- **Cuota potencial:** la que tendría si usara su línea libre, por ejemplo 5 % de esa línea al mes.
- **Ingreso prudente:** un valor bajo de lo que podría ganar, como el percentil 25, en lugar del promedio.

**Cuota máxima** = límite × ingreso prudente − cuotas que ya paga

Con ella se calcula el préstamo: monto = cuota · (1 − (1 + i)⁻ᵐ)/i

**Para una empresa:** cobertura del servicio de deuda = (utilidad operativa antes de depreciación − impuestos − inversión de mantenimiento) / (intereses + amortización del año). Por debajo de 1, no alcanza. Muchos bancos piden 1,2 o más.

**La norma.** La SBS tiene un reglamento sobre el riesgo de sobreendeudamiento de deudores minoristas (Resolución N.° 6941-2008) [verificar versión vigente]. El [proyecto de 2026](https://microfinanzas.pe/las-entidades-financieras-tendran-que-provisionar-mas-por-tarjetas-de-credito-bajo-el-nuevo-reglamento-de-la-sbs/) sobre clasificación y provisiones propone permitir información transaccional para evaluar a la micro y pequeña empresa sin documentos formales, con aprobación del directorio y un tope de 10 % de esa cartera. Aún hay que confirmar el texto final.

## Desarrollo paso a paso

**Paso 1. Ingreso.** Boleta, abonos de sueldo, declaraciones o estimación. Anota la fuente: no merecen la misma confianza.

**Paso 2. Error del ingreso.** Compara lo estimado con lo comprobado en una muestra. La dispersión, no solo el promedio, define cuánto descontar.

**Paso 3. Deudas.** Todas las del sistema, más lo que el cliente declare fuera de él.

**Paso 4. Líneas libres.** Suma una cuota potencial por lo que podría usar mañana.

**Paso 5. Curva.** Default por tramo de carga **dentro de cada tramo de puntaje**. Si las miras juntas, el puntaje tapa el efecto.

**Paso 6. Límite.** Donde la curva se quiebra, ajustado por lo que cada segmento tolera.

**Paso 7. Prueba de esfuerzo.** Ingreso 15 % menor, tasa 3 puntos mayor en créditos variables, dos meses flojos.

**Paso 8. Excepciones.** Quién las aprueba, cuántas al mes y cómo les fue.

**Microempresa.** El negocio y la casa comparten billetera. Se arma un flujo mes a mes: ventas menos compras, gastos del negocio y gastos de la familia. La cuota se fija con los meses **bajos**, no con el promedio.

## Ejemplo resuelto con números

**Una persona a mano.** Ingreso estimado de S/ 2 400. Su valor prudente es 1 980. Ya paga 520 en otras entidades. Límite de 40 %, tasa de 2 % mensual y 24 meses.

| Cálculo | Cuota máxima | Préstamo |
|---|---|---|
| 40 % de 2 400, sin mirar deudas | 960 | **S/ 18 157** |
| 40 % de 1 980 menos 520 | 272 | **S/ 5 145** |

El primero presta tres veces y media lo que el segundo. A fin de mes ese cliente tendría cuotas por 1 480 sobre un ingreso que quizá sea 1 980: 75 %.

**Una bodega.** Vende 9 000 al mes, compra mercadería por 6 300, gasta 700 en el local y 1 300 en la casa. Le quedan 700. En febrero y marzo vende 25 % menos y compra menos: margen de 2 025 en vez de 2 700. Le quedan 25. Con una cuota de 400, el promedio dice que sí y marzo dice que no.

**12 000 clientes simulados.** Default por carga, medida con ingreso prudente y todas las deudas:

| Puntaje | Menos de 20 % | 20-30 | 30-40 | 40-50 | 50-60 | Más de 60 % |
|---|---|---|---|---|---|---|
| Bajo | 8,8 % | 10,1 % | 9,6 % | **15,9 %** | 22,8 % | 27,8 % |
| Medio | 4,1 % | 4,2 % | 6,0 % | 6,9 % | 10,7 % | 13,7 % |
| Alto | 1,4 % | 1,6 % | 2,5 % | 5,0 % | 4,5 % | 8,1 % |

- Hasta 30 % o 40 %, la carga casi no importa. Después sube rápido. Eso es un quiebre, y ahí va el límite.
- Con puntaje bajo, pasar de 40 % sube el default en más de la mitad. Un límite de 40 % para ellos y de 50 % para el puntaje alto es defendible con esta tabla.
- El puntaje alto no compra inmunidad: con más de 60 % de carga cae 8,1 %, casi lo mismo que un puntaje bajo con carga menor de 20 %.

**¿Qué medida conviene?** Se aprueba siempre al 70 % con menor carga:

| Cómo se mide la carga | Default | Sobreendeudados que frena |
|---|---|---|
| Cuota nueva / ingreso estimado | 7,26 % | 46 % |
| Todas las cuotas / ingreso estimado | **6,06 %** | **69 %** |
| Todas las cuotas / ingreso prudente | 5,95 % | 71 % |
| Además, 5 % de la línea libre | 5,86 % | 72 % |

Casi toda la mejora viene de **mirar las deudas de afuera**. El ingreso prudente y la línea libre suman poco en esta simulación. Si solo puedes arreglar una cosa este trimestre, ya sabes cuál.

**Prueba de esfuerzo.** Si el ingreso de todos baja 15 %, los aprobados con carga real mayor de 50 % pasan de 8 % a 19 %.

## En Python

```python
import numpy as np
rng = np.random.default_rng(9); n = 12_000; inv = lambda x: 1/(1 + np.exp(-x))
# ---------- a mano: cuánto le puedes prestar a una persona ----------
monto = lambda c, tm, m: c*(1 - (1 + tm)**-m)/tm                        # cuota, tasa mensual y meses → préstamo
CASO = [("ingreso promedio, sin ver sus deudas", 2400, 0), ("ingreso prudente y todas sus deudas", 1980, 520)]
for q, ing, deu in CASO:
    c = .40*ing - deu; print(f"{q:38s} cuota máxima S/ {c:4.0f} → préstamo de S/ {monto(c, .02, 24):6,.0f}")

# ---------- 12 000 clientes: ingreso real, lo que el banco cree y lo que ya deben ----------
puntaje = rng.normal(size=n); real = np.exp(rng.normal(7.75 + .10*puntaje, .45, n))       # ingreso mensual
informal = rng.random(n) < .55; error = np.where(informal, .38, .10)      # desviación del error, en logaritmos
estimado = real*np.exp(rng.normal(.06*informal, error))                   # al informal se le estima peor
prudente = estimado*np.exp(-.06*informal - .67*error)                     # percentil 25 de lo que podría ganar
deudas = real*rng.beta(1.6, 7.5, n)                                       # cuotas en otras entidades
linea = real*rng.gamma(1.3, 2.4, n)*(rng.random(n) < .6)                  # línea de tarjetas sin usar
nueva = estimado*rng.uniform(.06, .24, n)                                 # cuota del crédito que pide
usa = .05*linea*rng.beta(.7, 1.1, n)                                      # lo que terminará usando de esa línea
carga = (nueva + deudas + usa)/real                                       # la carga verdadera, que nadie ve
cae = rng.random(n) < inv(-3.35 - .75*puntaje + 7.5*np.clip(carga - .38, 0, .6))

# ---------- ¿desde qué carga sube el default, dentro de cada tramo de puntaje? ----------
B = [0, .2, .3, .4, .5, .6, 9]; tr = np.digitize(puntaje, [-.6, .6]); medida = (nueva + deudas)/prudente
print("\ncarga con ingreso prudente ", "".join(f"{t:>9s}" for t in "<20% 20-30 30-40 40-50 50-60 >60%".split()))
for k, q in enumerate(["puntaje bajo", "puntaje medio", "puntaje alto"]):
    f = [cae[(tr == k) & (medida >= a) & (medida < b)].mean() for a, b in zip(B, B[1:])]
    print(f"{q:27s}", "".join(f"{x:9.1%}" for x in f))

# ---------- cuatro formas de medir la carga, con el mismo número de aprobados ----------
todas = nueva + deudas
FORMAS = {"cuota nueva / ingreso estimado": nueva/estimado, "todas las cuotas / estimado": todas/estimado,
          "todas las cuotas / prudente": medida, "y además 5 % de la línea libre": (todas + .05*linea)/prudente}
sobre = carga > .5; print(f"\ncae {cae.mean():.1%}; {sobre.mean():.0%} tendrá una carga real mayor de 50 %")
print("si se aprueba al 70 % con menor carga   límite   default   sobreendeudados que frena")
for q, x in FORMAS.items():
    c = np.quantile(x, .70); ok = x <= c
    print(f"{q:36s}{c:10.0%}{cae[ok].mean():10.2%}{(~ok)[sobre].mean():15.0%}")
# ---------- y si el ingreso de todos baja 15 % ----------
print(f"si el ingreso baja 15 %, los aprobados con carga real mayor de 50 % pasan de {sobre[ok].mean():.0%} "
      f"a {(carga[ok]/.85 > .5).mean():.0%}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **La causalidad es delicada.** Quien pide más cuota puede ser distinto en algo que no ves. La curva dice dónde se concentra el riesgo, no cuánto bajaría si le recortas la cuota a la misma persona.
- **Deudas informales.** Juntas, prestamistas y familia no salen en el reporte. En microempresa, pregunta y observa.
- **Dos en la misma casa.** Dos créditos de esposos con un solo ingreso suman una carga que nadie está viendo.
- **Ingreso inferido que se retroalimenta.** Si el modelo estima el ingreso a partir de la línea que otros bancos le dieron, copias sus errores.
- **El límite se vuelve meta.** Cuando se fija 40 %, aparecen muchos expedientes con 39 %. Mira el histograma.

## Comparación con alternativas

| Medida | Buena para | Debilidad |
|---|---|---|
| Cuota / ingreso | consumo con sueldo | ignora gastos del hogar |
| Excedente | ingresos bajos | cuesta medir gastos |
| Deuda / ingreso | comparar países o segmentos | no ve el plazo |
| Flujo del negocio | microempresa | requiere visita |
| Cobertura del servicio | empresas | sensible a un año raro |

Con ingresos bajos, 40 % puede ser demasiado: el 60 % que queda no alcanza para comer. Por eso el excedente es mejor medida ahí.

## En minería y cemento

Es la capacidad de carga de una faja. No basta el promedio de toneladas: se dimensiona para el pico y se descuenta lo que ya viene de la otra línea. Y un maestro de obra que compra cemento al crédito en tres ferreterías a la vez tiene el mismo problema que un cliente con tres tarjetas.

## En banca

- **Orden de la evaluación.** Primero reglas, luego puntaje, luego capacidad. El monto final es el menor entre lo que permite el riesgo y lo que permite el bolsillo.
- **Preaprobados.** Una campaña que solo mira el puntaje le ofrece el doble a quien ya está al tope.
- **Validación.** Pide el error del modelo de ingresos por segmento, la curva de default por carga y el listado de excepciones con su resultado.
- **Cliente.** Decir que no con la cuenta en la mano («con esta cuota te quedarían S/ 180 al mes») es mejor servicio que aprobar.

## Errores comunes

1. **Evaluar solo la cuota nueva** y olvidar las deudas y líneas en otras entidades.
2. **Usar el ingreso promedio** de quien vende helados.
3. **Alargar el plazo hasta que la cuota entre.** Baja la carga de hoy y sube la deuda total.
4. **Un límite único** para quien gana 1 200 y para quien gana 12 000.
5. **Tratar la capacidad como una variable más del puntaje.** Un buen historial no compensa una cuota imposible.
6. **No seguir las excepciones.**

## Práctica guiada

Estima con 12 000 clientes simulados desde qué carga financiera sube el default dentro de cada tramo de puntaje y propón un límite.

1. Corre el código y dibuja las tres curvas en un gráfico.
2. Sube a 0,60 el error del ingreso informal. ¿Cuánto vale ahora usar el ingreso prudente?
3. Separa formales e informales. ¿El quiebre está en el mismo lugar?
4. Arma el flujo de doce meses de una bodega con dos meses malos y halla la cuota que nunca deja saldo negativo.
5. Escribe la política en media página: medida, límite por segmento, excepciones y seguimiento.

Quedó bien si tu límite sale de un gráfico y no de «siempre ha sido 40 %».

## Preguntas de entrevista técnica

**1. ¿Qué agrega la capacidad de pago si ya tienes un buen puntaje?** Otra dimensión. El puntaje resume conducta pasada; la capacidad mira si la cuota nueva cabe. Dentro de un mismo puntaje, el default cambia mucho con la carga.

**2. ¿Cómo evalúas a alguien sin boletas?** Con abonos en cuenta, ventas con tarjeta, consumo eléctrico, visita o un modelo de ingresos. Mido el error contra casos comprobados y uso un valor prudente.

**3. ¿Cómo fijas el límite de carga?** Con la curva de default por carga dentro de cada tramo de puntaje, una prueba de caída de ingresos y el excedente mínimo para vivir.

**4. El área comercial pide subir el límite de 40 % a 50 %. ¿Qué haces?** Calculo cuántos entrarían, su default esperado y el resultado con precio incluido. Si sale bien, propongo una prueba acotada antes de cambiarlo para todos.

## Dónde profundizar en tu cuaderno

- Las fuentes de este cuaderno no tratan capacidad de pago, según sus títulos.
- Tus temas 7.13 (scorecard), 6.18 (datos alternativos) y 12.33 (estrategia de admisión) completan este.
- Conviene agregar el reglamento de la SBS sobre sobreendeudamiento, las guías de la EBA sobre originación y seguimiento de créditos (EBA/GL/2020/06) y a Thomas, *Consumer Credit Models*.

## Comprueba que lo entendiste

1. Ingreso prudente de S/ 3 000, deudas por 700 y límite de 45 %. ¿Qué préstamo cabe a 36 meses y 1,5 % mensual?
2. ¿Por qué hay que mirar la carga dentro de cada tramo de puntaje y no en el total?
3. Una clienta tiene carga de 25 % y tres tarjetas sin usar por 8 veces su sueldo. ¿Qué te preocupa y cómo lo mides?
