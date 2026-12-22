# Capital por riesgo de crédito: Vasicek y Basilea

> Nota: esta lección no parte de un informe de NotebookLM. Los números son ilustrativos y salen del código que está más abajo. Los parámetros regulatorios van marcados con [verificar].

## La idea en una frase

La provisión cubre lo que se espera perder; el capital cubre lo que se perdería en un año muy malo. El modelo de Vasicek calcula ese año muy malo con una sola causa común, y Basilea convirtió esa cuenta en su fórmula.

## Intuición

Una mina tiene 100 camiones. Si cada uno falla por su cuenta con 2 % de probabilidad, casi siempre fallan entre 0 y 5. Pero si llega una tormenta, fallan 20 el mismo día. Lo peligroso no es el promedio ni la mala suerte individual: es lo que les pega a todos a la vez.

En una cartera, la tormenta es la recesión. Con mil clientes independientes, las sorpresas se compensan y la pérdida es casi fija. Con una economía común, no se compensan. Por eso el capital depende de la correlación, y por eso agregar más clientes parecidos no elimina el riesgo.

Basilea pregunta: ¿cuánto perderías en el peor de cada mil años? Resta lo que ya esperabas perder, y ese resto es el capital.

## Definición formal

- **Pérdida esperada:** PE = PD · LGD · EAD. Se cubre con provisiones y precio.
- **Pérdida inesperada:** distancia entre un cuantil muy alto de la pérdida y la esperada. Se cubre con capital.
- **Modelo de un factor:** Aᵢ = √R · Z + √(1 − R) · εᵢ. El cliente cae si Aᵢ < Φ⁻¹(PD). Z es la economía; R, la correlación entre los activos de dos clientes.

Requerimiento de capital por unidad de exposición (enfoque IRB, minorista):

K = LGD · [ Φ( (Φ⁻¹(PD) + √R · Φ⁻¹(0,999)) / √(1 − R) ) − PD ]

- Activos ponderados por riesgo: 12,5 · K · EAD. El 12,5 es la inversa de 8 %.
- En empresas se multiplica además por un ajuste por vencimiento [verificar].

## Desarrollo paso a paso

**Paso 1. PD condicional.** Fijado Z = z, el cliente cae si εᵢ < (Φ⁻¹(PD) − √R·z)/√(1 − R). Entonces:

PD(z) = Φ( (Φ⁻¹(PD) − √R·z)/√(1 − R) )

**Paso 2. Cartera infinita y repartida.** Dado z, los defaults son independientes. Por la ley de los grandes números, la fracción que cae es PD(z), sin azar. La pérdida de la cartera queda como función solo de z:

L(z) = LGD · PD(z)

**Paso 3. El cuantil.** L crece cuando z baja. El cuantil 99,9 % de la pérdida corresponde al cuantil 0,1 % de Z, que es −Φ⁻¹(0,999) = −3,09:

q₉₉,₉ = LGD · Φ( (Φ⁻¹(PD) + √R · 3,09)/√(1 − R) )

**Paso 4. Restar lo esperado.** K = q₉₉,₉ − LGD · PD. Esa es la fórmula de Basilea.

**Paso 5. Por qué el capital se puede sumar.** Con un solo factor y cartera repartida, el aporte de cada crédito no depende del resto. Eso permite calcular K crédito por crédito. Es una propiedad del modelo, no de la realidad.

**Paso 6. La correlación.** En «otros minoristas» baja con la PD:

R = 0,03 · w + 0,16 · (1 − w), con w = (1 − e^(−35·PD)) / (1 − e^(−35))

Hipotecas usa 0,15 y tarjetas 0,04 [verificar]. La idea: los clientes de peor calidad caen más por motivos propios que por la economía.

**Paso 7. Lo que falta.** Una cartera real es finita y está concentrada. La diferencia con la fórmula se mide por simulación o con ajustes de granularidad.

## Ejemplo resuelto con números

Cartera minorista de S/ 1 000 000, PD 2 %, LGD 45 %.

1. w = (1 − e^(−0,7)) / 1 = 0,5034. R = 0,03 · 0,5034 + 0,16 · 0,4966 = **0,0946**.
2. Φ⁻¹(0,02) = −2,0537 y Φ⁻¹(0,999) = 3,0902. √0,0946 = 0,3075; √0,9054 = 0,9516.
3. Dentro de Φ: (−2,0537 + 0,3075 · 3,0902)/0,9516 = −1,1035/0,9516 = −1,1597.
4. PD en el año extremo: Φ(−1,1597) = **12,3 %**. Seis veces la normal.
5. K = 0,45 · (0,1231 − 0,02) = **4,64 %**.
6. Pérdida esperada: S/ 9 000. Capital: S/ 46 389. Activos ponderados: 12,5 · 46 389 = S/ 579 864, un peso de 58 %.

**Comprobación por simulación**, con 60 000 años:

| Cartera | Pérdida media | Cuantil 99,9 % | Inesperada |
|---|---|---|---|
| Fórmula (infinita) | 0,90 % | 5,54 % | 4,64 % |
| 500 deudores iguales | 0,90 % | 5,76 % | 4,86 % |
| 5 deudores con un tercio | 0,90 % | 8,64 % | 7,74 % |

Con 500 iguales, la fórmula se queda corta por poco. Con concentración harían falta dos tercios más de capital, y la pérdida media no avisa: es la misma.

## En Python

```python
import numpy as np
from scipy.stats import norm

F, Q = norm.cdf, norm.ppf

def r_minorista(pd):                                    # correlación de "otros minoristas"
    w = (1 - np.exp(-35 * pd)) / (1 - np.exp(-35))
    return 0.03 * w + 0.16 * (1 - w)

def k_irb(pd, lgd, r, q=0.999):
    return lgd * (F((Q(pd) + np.sqrt(r) * Q(q)) / np.sqrt(1 - r)) - pd)

pd, lgd = 0.02, 0.45
R = r_minorista(pd)
cond = F((Q(pd) + np.sqrt(R) * Q(0.999)) / np.sqrt(1 - R))
K = k_irb(pd, lgd, R)
print(f"R = {R:.4f} | PD condicional al 99,9 %: {cond:.4f} | K = {K:.4%}")
print(f"Por S/ 1 000 000: PE {pd*lgd*1e6:,.0f}, capital {K*1e6:,.0f}, activos ponderados {12.5*K*1e6:,.0f}")

# Monte Carlo del modelo de un factor
rng = np.random.default_rng(8)
def cola(pesos, sims=60_000, bloque=2_000):
    pesos = pesos / pesos.sum(); umbral = Q(pd); out = []
    for _ in range(sims // bloque):
        z = rng.standard_normal((bloque, 1))            # estado de la economía
        a = np.sqrt(R) * z + np.sqrt(1 - R) * rng.standard_normal((bloque, pesos.size))
        out.append(lgd * (a < umbral) @ pesos)
    L = np.concatenate(out)
    return L.mean(), np.quantile(L, 0.999)

iguales = np.ones(500)
conc = np.r_[np.full(5, 50.0), np.ones(495)]             # cinco deudores con un tercio de la cartera
for nombre, w in (("500 iguales", iguales), ("concentrada", conc)):
    m, q = cola(w)
    print(f"{nombre}: pérdida media {m:.4f}, cuantil 99,9 % {q:.4f}, inesperada {q - m:.4f}")
print(f"fórmula: cuantil {lgd * cond:.4f}, inesperada {K:.4f}")
```

## Supuestos, casos límite y cómo diagnosticarlos

- **Un solo factor.** Si la mitad de tu cartera depende del cobre y la otra del turismo, un factor las mueve juntas y castiga de más, o ignora lo que comparten dentro de cada sector.
- **Normalidad.** La cópula gaussiana casi no tiene dependencia en la cola. Con una t, el cuantil extremo sube bastante. Pruébalo como sensibilidad.
- **Cartera repartida.** Calcula el índice de Herfindahl o el número efectivo de deudores: 1/Σwᵢ². En la cartera concentrada del ejemplo es cercano a 43, no 500.
- **PD de largo plazo.** Con PD de años buenos, el capital sale bajo justo antes de necesitarlo.
- **LGD fija.** En crisis sube con la PD. Por eso se pide LGD de desaceleración.
- **99,9 % es una convención.** Nadie ha visto mil años. El número ordena riesgos; no predice catástrofes.

## Comparación con alternativas

| Enfoque | A favor | En contra |
|---|---|---|
| Estándar de Basilea | simple, pesos fijos | poca sensibilidad al riesgo |
| IRB | usa tus PD y LGD | exige aprobación, datos y validación |
| Monte Carlo multifactor | concentración, sectores, colas | muchos parámetros, difícil de validar |
| CreditRisk+ | forma casi cerrada, rápido | sin migraciones |
| CreditMetrics | incluye migración de calificación | necesita matrices y precios |

Los bancos pequeños y medianos suelen usar el enfoque estándar para el requerimiento regulatorio y un modelo propio para gestión [verificar el enfoque autorizado en cada entidad].

## En minería y cemento

La lógica de causa común sirve para dimensionar repuestos y seguros: si las fallas dependen de una sola causa (calidad de energía, mineral abrasivo), el inventario calculado con independencia queda corto en el peor mes.

## En banca

- **Precio.** El capital por crédito entra al RAROC: un préstamo con más K debe cobrar más.
- **Límites.** El aporte de cada sector al cuantil dice dónde está la concentración mejor que el saldo.
- **Suficiencia de capital.** El Pilar 2 pide mirar lo que la fórmula no ve: concentración, tasa del balance, riesgo estratégico.
- **Validación.** Reproduce la fórmula con otro código, prueba R y el cuantil, contrasta la PD condicional con los peores años observados y revisa que PD, LGD y EAD usen la misma definición de default.

## Errores comunes

1. **Aplicar la fórmula a una cartera concentrada en pocos deudores.** El modelo supone infinitos.
2. **Olvidar restar la pérdida esperada.** Se cobra dos veces: en provisión y en capital.
3. **Confundir R con la correlación entre defaults.** La de defaults es mucho menor: con PD de 2 % y R de 0,09, ronda 1 a 2 %.
4. **Usar la PD actual en lugar de la de largo plazo.** El capital sube y baja con el ciclo.
5. **Leer 99,9 % como garantía.** Es un supuesto dentro de un modelo.
6. **Simular con pocas trayectorias.** Para el cuantil 99,9 % con 10 000 años solo hay 10 casos en la cola.

## Práctica guiada

Simula 100 000 escenarios de una cartera de 500 créditos y compara su cuantil con la fórmula.

1. Usa el código por bloques y PD distintas por cliente, entre 0,5 % y 8 %.
2. Calcula la fórmula crédito por crédito y súmala.
3. Compara tres carteras: pesos iguales, pesos lognormales y cinco grandes deudores.
4. Para cada una reporta número efectivo de deudores, cuantil y su intervalo (repite 10 veces con semillas distintas).
5. Cambia la distribución de Z y ε por una t con 4 grados de libertad y mide el efecto.

Quedó bien si con pesos iguales la diferencia con la fórmula es pequeña y si puedes explicar por qué crece en las otras dos.

## Preguntas de entrevista técnica

**1. ¿Por qué el capital depende de R si la pérdida esperada no?** Porque R no cambia el promedio, cambia la dispersión: junta los malos resultados en los mismos años.

**2. ¿Qué pasa con K si la PD es 100 %?** Es cero: no hay incertidumbre, todo es pérdida esperada. K crece con la PD hasta un máximo y luego baja.

**3. ¿Por qué la fórmula no tiene la cartera como insumo?** Porque con un factor y granularidad infinita el aporte de cada crédito es independiente del resto. Es cómodo y es su mayor límite.

**4. ¿Cómo validarías la correlación?** La estimo de la volatilidad de las tasas de default históricas, le pongo intervalo (será ancho) y muestro la sensibilidad del capital en ese rango.

## Dónde profundizar en tu cuaderno

- Tus temas 10.8 (VaR y CVaR) y 2.8 (Monte Carlo) sostienen el cálculo del cuantil.
- *61 - Poisson Processes (1993) - J. F. C. Kingman*: por su título, para los modelos de conteo que usa CreditRisk+.
- Conviene agregar el marco de Basilea sobre el enfoque IRB (capítulos CRE30 a CRE36) y a McNeil, Frey y Embrechts, *Quantitative Risk Management*.

## Comprueba que lo entendiste

1. Calcula K para una hipoteca con PD de 1 %, LGD de 20 % y R de 0,15.
2. ¿Por qué el cuantil de 500 deudores iguales es mayor que el de la fórmula?
3. Duplicas la cartera agregando otros 500 clientes del mismo sector. ¿Cuánto baja el capital por sol prestado según el modelo? ¿Y si fueran de un sector que no se mueve con el primero?
