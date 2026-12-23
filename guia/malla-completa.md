# Malla completa

261 temas en 14 ámbitos. De cada uno: qué cubre, qué se debe poder hacer al terminar, la práctica propuesta y el error más común de quien empieza. Es la misma ficha que usa la plataforma para escribir las lecciones y las preguntas. Los temas de minería y cemento, y algunos de crédito, traen además casos o normas con su fuente.

## Índice

- [01 Matemáticas y Análisis](#01-matemáticas-y-análisis) · 16 temas
- [02 Probabilidad](#02-probabilidad) · 11 temas
- [03 Estadística e Inferencia](#03-estadística-e-inferencia) · 14 temas
- [04 Inferencia Causal](#04-inferencia-causal) · 15 temas
- [05 Métodos Bayesianos](#05-métodos-bayesianos) · 14 temas
- [06 Ciencia de Datos y Preprocesamiento](#06-ciencia-de-datos-y-preprocesamiento) · 18 temas
- [07 Aprendizaje Automático](#07-aprendizaje-automático) · 24 temas
- [08 Aprendizaje Profundo](#08-aprendizaje-profundo) · 16 temas
- [09 Series de Tiempo y Forecasting](#09-series-de-tiempo-y-forecasting) · 15 temas
- [10 Cálculo Estocástico y Procesos](#10-cálculo-estocástico-y-procesos) · 23 temas
- [11 Visualización de Datos y Storytelling](#11-visualización-de-datos-y-storytelling) · 11 temas
- [12 Aplicaciones Especializadas](#12-aplicaciones-especializadas) · 47 temas
- [13 Ingeniería de Software y MLOps](#13-ingeniería-de-software-y-mlops) · 20 temas
- [14 Agentes de IA](#14-agentes-de-ia) · 17 temas

## 01 Matemáticas y Análisis

### [1.1 Vectores, matrices y combinaciones lineales](../01-matematicas-y-analisis/01-01-vectores-matrices-y-combinaciones-lineales/)

**Cubre:** Vectores como listas y como flechas; suma, escalado y combinación lineal; espacio generado, dependencia lineal y base; Ax como combinación de columnas; existencia y unicidad de Ax = b; primera idea de condicionamiento.

**Al terminar:**

1. Decidir si b está en el espacio generado por las columnas y dar los pesos.
2. Probar dependencia lineal a mano y con el rango.
3. Leer una matriz de datos por filas (casos) y por columnas (variables).

**Práctica:** Con tres materias primas y cuatro óxidos, comprobar qué composiciones objetivo se alcanzan y cuáles no.

**Error típico:** Revisar la independencia por pares: tres vectores independientes dos a dos pueden ser dependientes.

### [1.2 Sistemas de ecuaciones lineales y eliminación gaussiana](../01-matematicas-y-analisis/01-02-sistemas-de-ecuaciones-lineales-y-eliminacion-gaussiana/)

**Cubre:** Eliminación con pivoteo parcial, forma escalonada, rango y teorema de Rouché-Frobenius; factorizaciones LU y Cholesky, con costo (2/3)n³ y n³/3; sustitución; sistemas sobredeterminados; error y número de condición.

**Al terminar:**

1. Resolver un sistema 3×3 a mano y reconstruir L y U.
2. Elegir entre LU, Cholesky y QR según la matriz.
3. Explicar por qué no se invierte A.

**Práctica:** Programar la eliminación con pivoteo, compararla con numpy y medir el error con matrices de Hilbert de tamaño 4 a 12.

**Error típico:** Calcular A⁻¹ para resolver un sistema.

### [1.3 Espacios y subespacios vectoriales](../01-matematicas-y-analisis/01-03-espacios-y-subespacios-vectoriales/)

**Cubre:** Axiomas, subespacios, generado, base y dimensión; los cuatro subespacios de una matriz; rango-nulidad; suma e intersección; coordenadas y cambio de base; conjuntos afines y convexos frente a subespacios.

**Al terminar:**

1. Hallar bases de los cuatro subespacios.
2. Usar rango-nulidad para contar grados de libertad.
3. Explicar la trampa de las variables dummy como espacio nulo.

**Práctica:** Construir una matriz de diseño con todas las dummies e intercepto y mostrar dos vectores β con idéntica predicción.

**Error típico:** Creer que la unión de subespacios es un subespacio.

### [1.4 Espacios con producto interno y ortogonalidad](../01-matematicas-y-analisis/01-04-espacios-con-producto-interno-y-ortogonalidad/)

**Cubre:** Producto interno euclidiano y ponderado, norma y ángulo; Cauchy-Schwarz; ortogonalidad y complemento ortogonal; mejor aproximación; correlación como coseno; distancia de Mahalanobis; productos internos de funciones y base de Fourier.

**Al terminar:**

1. Probar Cauchy-Schwarz y deducir que la correlación está entre −1 y 1.
2. Cambiar de producto interno y prever qué cambia.
3. Separar ortogonalidad, correlación cero e independencia.

**Práctica:** Comparar distancia euclidiana y de Mahalanobis para detectar atípicos en dos variables muy correlacionadas.

**Error típico:** Comparar productos punto sin centrar ni normalizar.

### [1.5 Ortogonalización y proyecciones matriciales](../01-matematicas-y-analisis/01-05-ortogonalizacion-y-proyecciones-matriciales/)

**Cubre:** Proyección sobre una recta y un subespacio, ecuaciones normales y matriz de proyección; Gram-Schmidt clásico y modificado, reflexiones de Householder y factorización QR; teorema de Frisch-Waugh-Lovell; estabilidad numérica.

**Al terminar:**

1. Derivar P = A(AᵀA)⁻¹Aᵀ y sus propiedades.
2. Resolver mínimos cuadrados con QR a mano.
3. Explicar un coeficiente parcial como regresión de residuos.

**Práctica:** Verificar Frisch-Waugh-Lovell con datos simulados y medir la pérdida de ortogonalidad de Gram-Schmidt clásico y modificado.

**Error típico:** Formar AᵀA con columnas casi colineales: eleva al cuadrado el número de condición.

### [1.6 Autovalores, autovectores y diagonalización](../01-matematicas-y-analisis/01-06-autovalores-autovectores-y-diagonalizacion/)

**Cubre:** Ecuación característica, autovectores, multiplicidades y diagonalización; teorema espectral para matrices simétricas; formas cuadráticas y matrices definidas positivas; potencias de matrices y sistemas dinámicos; método de la potencia; matrices no negativas y Perron-Frobenius.

**Al terminar:**

1. Diagonalizar una matriz 2×2 y una 3×3 simétrica.
2. Reconocer una matriz definida positiva por autovalores, menores o Cholesky.
3. Predecir el comportamiento a largo plazo de xₖ₊₁ = Axₖ.

**Práctica:** Hallar la distribución estacionaria de una matriz de transición de mora con el método de la potencia.

**Error típico:** Suponer que toda matriz es diagonalizable o que sus autovectores son siempre ortogonales.

### [1.7 Descomposición SVD y PCA](../01-matematicas-y-analisis/01-07-descomposicion-svd-y-pca/)

**Cubre:** Existencia y lectura geométrica de la SVD; mejor aproximación de rango k (Eckart-Young); pseudoinversa; PCA como SVD de datos centrados, varianza explicada, cargas y puntajes; escalado previo; error de reconstrucción y estadísticos T² y Q.

**Al terminar:**

1. Derivar PCA por máxima varianza y por mínimo error.
2. Elegir cuántos componentes conservar y justificarlo.
3. Interpretar cargas sin forzar un nombre.

**Práctica:** Aplicar PCA a la curva de tasas o a los sensores de un molino y detectar un día anómalo con T² y Q.

**Error típico:** Aplicar PCA sin estandarizar variables de unidades distintas.

### [1.8 Normas, distancias y condicionamiento](../01-matematicas-y-analisis/01-08-normas-distancias-y-condicionamiento/)

**Cubre:** Normas vectoriales y matriciales (1, 2, ∞ y Frobenius) y normas inducidas; distancias Manhattan, coseno, Mahalanobis, Hamming y Gower; número de condición y propagación del error; bolas L1 y L2 como origen de los coeficientes nulos; distancias en alta dimensión.

**Al terminar:**

1. Elegir una distancia según el tipo de dato.
2. Acotar el error relativo con κ(A).
3. Explicar con un dibujo por qué L1 anula coeficientes.

**Práctica:** Medir cómo se concentran las distancias al pasar de 2 a 500 dimensiones y qué le pasa a k-NN.

**Error típico:** Usar distancia euclidiana con variables mixtas o sin escalar.

### [1.9 Cálculo multivariable: gradiente, jacobiano y hessiano](../01-matematicas-y-analisis/01-09-calculo-multivariable-gradiente-jacobiano-y-hessiano/)

**Cubre:** Derivadas parciales y direccionales, gradiente, jacobiano y regla de la cadena; hessiano y curvatura; Taylor de segundo orden; clasificación de puntos críticos; integrales múltiples y cambio de variable con el determinante del jacobiano.

**Al terminar:**

1. Derivar el gradiente de la log-loss.
2. Clasificar puntos críticos con el hessiano.
3. Aplicar el cambio de variable a una densidad.

**Práctica:** Comprobar gradientes analíticos contra diferencias finitas y encontrar el paso que minimiza el error.

**Error típico:** Confundir gradiente nulo con mínimo.

### [1.10 Optimización convexa y condiciones KKT](../01-matematicas-y-analisis/01-10-optimizacion-convexa-y-condiciones-kkt/)

**Cubre:** Conjuntos y funciones convexas y operaciones que conservan la convexidad; problema primal y dual, holgura complementaria, condiciones KKT y condición de Slater; multiplicadores como precios sombra; mínimos cuadrados con restricciones, SVM y cartera de mínima varianza.

**Al terminar:**

1. Probar que un problema es convexo.
2. Escribir y resolver las condiciones KKT de un caso con dos restricciones.
3. Interpretar un multiplicador en soles o toneladas.

**Práctica:** Resolver una dosificación de crudo con restricciones de calidad y leer sus precios sombra.

**Error típico:** Dar por óptimo un punto KKT en un problema que no es convexo.

### [1.11 Descenso de gradiente y variantes](../01-matematicas-y-analisis/01-11-descenso-de-gradiente-y-variantes/)

**Cubre:** Descenso de gradiente, tamaño de paso y constante de Lipschitz; velocidad de convergencia según convexidad y condicionamiento; versión estocástica y por minilotes; momentum y Nesterov; Newton, BFGS y L-BFGS; descenso por coordenadas y gradiente proximal para L1.

**Al terminar:**

1. Deducir el paso máximo estable 2/L en una cuadrática.
2. Elegir entre Newton, L-BFGS y SGD según el número de filas y variables.
3. Diagnosticar divergencia, oscilación y estancamiento.

**Práctica:** Ajustar una logística con gradiente, Newton y L-BFGS y comparar iteraciones y tiempo.

**Error típico:** No escalar las variables y culpar al algoritmo.

### [1.12 Multiplicadores y relajación lagrangiana](../01-matematicas-y-analisis/01-12-multiplicadores-y-relajacion-lagrangiana/)

**Cubre:** Restricciones de igualdad, función de Lagrange y significado del multiplicador; dualidad débil y brecha; relajación lagrangiana de restricciones difíciles, subgradiente para el dual, cotas y heurísticas para recuperar factibilidad; lagrangiano aumentado y ADMM.

**Al terminar:**

1. Resolver un problema con igualdad y verificar el multiplicador por perturbación.
2. Construir una cota con relajación lagrangiana.
3. Explicar cuándo el dual es más fácil que el primal.

**Práctica:** Relajar la restricción de agua en un despacho hidrotérmico pequeño y mejorar la cota con subgradiente.

**Error típico:** Creer que la solución del problema relajado siempre es factible.

### [1.13 Cálculo matricial y diferenciación automática](../01-matematicas-y-analisis/01-13-calculo-matricial-y-diferenciacion-automatica/)

**Cubre:** Convenciones de derivadas respecto de vectores y matrices; derivadas de formas cuadráticas, trazas, determinantes e inversas; regla de la cadena matricial; productos jacobiano-vector; diferenciación automática en modo directo e inverso, grafo de cómputo y costo de memoria.

**Al terminar:**

1. Derivar en forma matricial OLS, la verosimilitud normal multivariada y softmax.
2. Explicar por qué el modo inverso es barato cuando hay una sola salida.
3. Programar un motor de derivadas mínimo.

**Práctica:** Escribir un motor de diferenciación automática de 100 líneas y entrenar con él una regresión logística.

**Error típico:** Mezclar dos convenciones de derivada a mitad de una demostración.

**Antes conviene:** 1.9 Cálculo multivariable: gradiente, jacobiano y hessiano; 8.1 Perceptrón multicapa y retropropagación.

**Lecturas:** Petersen y Pedersen, The Matrix Cookbook; Goodfellow, Bengio y Courville, Deep Learning.

### [1.14 Series de Taylor, métodos numéricos y punto flotante](../01-matematicas-y-analisis/01-14-series-de-taylor-metodos-numericos-y-punto-flotante/)

**Cubre:** Taylor y error de truncamiento; aritmética IEEE 754, épsilon de máquina, cancelación y desbordamiento; el truco log-sum-exp; raíces por bisección, Newton y Brent; integración por trapecio, Simpson y cuadratura de Gauss; interpolación y splines; estabilidad del algoritmo frente a condicionamiento del problema.

**Al terminar:**

1. Acotar el error de una aproximación.
2. Reescribir una fórmula para evitar la cancelación.
3. Escoger un método de raíces y justificar su convergencia.

**Práctica:** Calcular la tasa interna de retorno de un cronograma de pagos con tres métodos y comparar convergencia y fallas.

**Error típico:** Restar números casi iguales y confiar en todos los decimales.

**Antes conviene:** 1.8 Normas, distancias y condicionamiento; 1.9 Cálculo multivariable: gradiente, jacobiano y hessiano.

**Lecturas:** Burden y Faires, Análisis numérico; Higham, Accuracy and Stability of Numerical Algorithms.

### [1.15 Programación lineal y entera](../01-matematicas-y-analisis/01-15-programacion-lineal-y-entera/)

**Cubre:** Formulación de variables, objetivo y restricciones; geometría y método simplex; dualidad, precios sombra y análisis de sensibilidad; variables enteras y binarias, ramificación y acotamiento, cortes y brecha de optimalidad; condiciones lógicas con big-M; mezcla, transporte, asignación y secuenciación.

**Al terminar:**

1. Formular un problema real y leer sus precios sombra.
2. Modelar condiciones lógicas con variables binarias.
3. Juzgar una solución por su brecha de optimalidad.

**Práctica:** Optimizar una mezcla de crudo al mínimo costo, con límites de módulos y un cargo fijo por usar cada cantera.

**Error típico:** Elegir un big-M enorme: debilita la relajación y crea inestabilidad numérica.

**Antes conviene:** 1.2 Sistemas de ecuaciones lineales y eliminación gaussiana; 1.10 Optimización convexa y condiciones KKT; 12.7 Optimización de despacho y flota.

**Lecturas:** Bertsimas y Tsitsiklis, Introduction to Linear Optimization; Williams, Model Building in Mathematical Programming; Taha, Investigación de operaciones.

### [1.16 Medida, integral de Lebesgue y convergencia](../01-matematicas-y-analisis/01-16-medida-integral-de-lebesgue-y-convergencia/)

**Cubre:** Sigma-álgebras, medidas y funciones medibles; integral de Lebesgue; teoremas de convergencia monótona, de Fatou y dominada; espacios Lᵖ; medida producto y Fubini; teorema de Radon-Nikodym como base de las densidades, la esperanza condicional y el cambio de medida.

**Al terminar:**

1. Justificar cuándo se puede intercambiar límite e integral.
2. Explicar una densidad como derivada de Radon-Nikodym.
3. Distinguir los modos de convergencia con contraejemplos.

**Práctica:** Construir una sucesión que converge en L¹ pero no casi seguramente, y simularla.

**Error típico:** Intercambiar límite y esperanza sin una cota integrable.

**Antes conviene:** 2.1 Espacios de probabilidad y variables aleatorias; 10.1 Procesos estocásticos y filtraciones.

**Lecturas:** Cohn, Measure Theory (ya está en tu cuaderno).

## 02 Probabilidad

### [2.1 Espacios de probabilidad y variables aleatorias](../02-probabilidad/02-01-espacios-de-probabilidad-y-variables-aleatorias/)

**Cubre:** Experimento, espacio muestral, eventos y axiomas de Kolmogorov; técnicas de conteo; independencia de eventos; variable aleatoria como función medible; función de distribución, masa y densidad; cuantiles; variables mixtas, como un saldo con masa en cero.

**Al terminar:**

1. Calcular probabilidades por conteo y por complemento.
2. Pasar entre densidad, acumulada y cuantil.
3. Describir una variable mixta sin forzarla a continua.

**Práctica:** Modelar la utilización de una tarjeta, con masa en 0 % y en 100 %, y simularla desde su acumulada inversa.

**Error típico:** Leer una densidad como probabilidad: puede ser mayor que 1.

### [2.2 Distribuciones discretas y continuas](../02-probabilidad/02-02-distribuciones-discretas-y-continuas/)

**Cubre:** Bernoulli, binomial, geométrica, binomial negativa, Poisson e hipergeométrica; uniforme, exponencial, gamma, beta, normal, lognormal, Weibull y Pareto; relaciones entre ellas, colas y falta de memoria; elección por mecanismo generador; ajuste y gráficos cuantil-cuantil.

**Al terminar:**

1. Elegir la distribución por cómo se genera el dato.
2. Relacionar Poisson, exponencial y gamma.
3. Detectar colas pesadas con un gráfico cuantil-cuantil.

**Práctica:** Ajustar lognormal, gamma y Pareto a montos de pérdida y comparar la cola por encima del percentil 95.

**Error típico:** Usar la normal por costumbre en variables positivas y asimétricas.

### [2.3 Esperanza, varianza y momentos](../02-probabilidad/02-03-esperanza-varianza-y-momentos/)

**Cubre:** Esperanza, linealidad y esperanza de una función; varianza, asimetría y curtosis; funciones generadoras de momentos y característica; esperanza y varianza condicionales, leyes de esperanza y varianza total; desigualdades de Markov, Chebyshev y Jensen.

**Al terminar:**

1. Aplicar la ley de varianza total a una cartera por segmentos.
2. Obtener momentos desde la función generadora.
3. Usar Jensen para prever el signo de un sesgo.

**Práctica:** Descomponer la varianza de la mora entre agencias y dentro de ellas, y comprobarla por simulación.

**Error típico:** Suponer que E[g(X)] = g(E[X]).

### [2.4 Probabilidad condicional y teorema de Bayes](../02-probabilidad/02-04-probabilidad-condicional-y-teorema-de-bayes/)

**Cubre:** Probabilidad condicional, regla del producto, probabilidad total y teorema de Bayes; forma en odds y razón de verosimilitud; independencia condicional; tasa base y falacia del fiscal; pruebas en serie y en paralelo; actualización secuencial.

**Al terminar:**

1. Resolver un caso de prueba diagnóstica con una tabla de frecuencias.
2. Pasar de prior a posterior en odds.
3. Reconocer cuándo falla la independencia condicional.

**Práctica:** Calcular la precisión de una alerta de fraude con 0,1 % de prevalencia y el efecto de una segunda verificación.

**Error típico:** Confundir P(alerta | fraude) con P(fraude | alerta).

### [2.5 Distribuciones conjuntas, covarianza y correlación](../02-probabilidad/02-05-distribuciones-conjuntas-covarianza-y-correlacion/)

**Cubre:** Distribuciones conjuntas, marginales y condicionales; covarianza, matriz de covarianzas y correlaciones de Pearson, Spearman y Kendall; correlación parcial; independencia frente a no correlación; paradoja de Simpson; correlaciones espurias por tendencia o por totales compartidos.

**Al terminar:**

1. Obtener marginales y condicionales de una conjunta.
2. Elegir la medida de asociación adecuada.
3. Explicar una paradoja de Simpson con datos.

**Práctica:** Construir un caso donde la mora baja en cada segmento y sube en el total, y explicarlo.

**Error típico:** Concluir independencia porque la correlación es cero.

### [2.6 Ley de grandes números y teorema central del límite](../02-probabilidad/02-06-ley-de-grandes-numeros-y-teorema-central-del-limite/)

**Cubre:** Convergencia en probabilidad, casi segura y en distribución; leyes débil y fuerte de los grandes números; teorema central del límite y velocidad de Berry-Esseen; teorema de Slutsky; desigualdades de Hoeffding y Bernstein para muestras finitas; casos en que el teorema falla.

**Al terminar:**

1. Enunciar qué garantiza cada teorema y con qué supuestos.
2. Acotar un error con Hoeffding sin suponer normalidad.
3. Reconocer datos sin varianza finita.

**Práctica:** Simular medias de una exponencial, una lognormal extrema y una Cauchy y comparar su convergencia.

**Error típico:** Creer que con n = 30 la media siempre es normal.

### [2.7 Cadenas de Markov](../02-probabilidad/02-07-cadenas-de-markov/)

**Cubre:** Propiedad de Markov, matriz de transición y ecuaciones de Chapman-Kolmogorov; clasificación de estados, periodicidad y recurrencia; distribución estacionaria y ergodicidad; estados absorbentes y tiempos de absorción; estimación de la matriz y prueba de homogeneidad.

**Al terminar:**

1. Calcular la distribución a n pasos y la estacionaria.
2. Hallar la probabilidad y el tiempo esperado hasta un default absorbente.
3. Estimar una matriz de transición por cohortes.

**Práctica:** Construir una matriz de tramos de atraso, proyectarla 12 meses y compararla con lo observado.

**Error típico:** Multiplicar matrices mensuales sin revisar si son estables en el tiempo.

### [2.8 Simulación Monte Carlo](../02-probabilidad/02-08-simulacion-monte-carlo/)

**Cubre:** Integración por simulación y error de orden 1/√n; generadores y semillas; transformada inversa y aceptación-rechazo; reducción de varianza con variables antitéticas, de control, estratificación y muestreo por importancia; sucesiones cuasialeatorias; cuántas simulaciones hacen falta.

**Al terminar:**

1. Reportar una estimación con su error estándar.
2. Reducir la varianza con una variable de control.
3. Diseñar muestreo por importancia para un evento raro.

**Práctica:** Estimar una pérdida extrema de cartera con Monte Carlo simple y con importancia, al mismo presupuesto.

**Error típico:** Aumentar simulaciones sin calcular el error ni fijar la semilla.

### [2.9 Normal multivariada y distribuciones t, χ² y F](../02-probabilidad/02-09-normal-multivariada-y-distribuciones-t-y-f/)

**Cubre:** Vector normal, media y matriz de covarianzas; contornos y transformaciones lineales; marginales y condicionales, y su lectura como regresión; simulación con Cholesky; formas cuadráticas; origen de χ², t y F; T² de Hotelling; transformación de variables con el jacobiano.

**Al terminar:**

1. Derivar la distribución condicional de una normal bivariada.
2. Simular variables correlacionadas.
3. Explicar de dónde salen t, χ² y F.

**Práctica:** Simular cuatro factores de riesgo correlacionados y verificar medias, covarianzas y elipses de confianza.

**Error típico:** Suponer que marginales normales implican una conjunta normal.

**Antes conviene:** 2.5 Distribuciones conjuntas, covarianza y correlación; 1.2 Sistemas de ecuaciones lineales y eliminación gaussiana.

**Lecturas:** Johnson y Wichern, Applied Multivariate Statistical Analysis.

### [2.10 Teoría de la información: entropía, KL e información mutua](../02-probabilidad/02-10-teoria-de-la-informacion-entropia-kl-e-informacion-mutua/)

**Cubre:** Sorpresa y entropía; entropía conjunta y condicional; entropía cruzada y divergencia de Kullback-Leibler, su asimetría y su relación con la máxima verosimilitud; información mutua; divergencia de Jensen-Shannon; máxima entropía; vínculo con log-loss, ganancia de información, IV y PSI.

**Al terminar:**

1. Calcular entropía y KL a mano en una tabla.
2. Probar que minimizar log-loss es minimizar KL.
3. Interpretar IV y PSI como divergencias simétricas.

**Práctica:** Medir la información mutua de diez variables con el default y compararla con su IV y su correlación.

**Error típico:** Tratar la KL como una distancia: no es simétrica.

**Antes conviene:** 2.4 Probabilidad condicional y teorema de Bayes; 6.11 Binning, WoE e Information Value.

**Lecturas:** Cover y Thomas, Elements of Information Theory; MacKay, Information Theory, Inference, and Learning Algorithms.

### [2.11 Cópulas y valores extremos](../02-probabilidad/02-11-copulas-y-valores-extremos/)

**Cubre:** Teorema de Sklar; cópulas gaussiana, t y arquimedianas; dependencia de cola; estimación por pseudo-observaciones; máximos por bloques y distribución generalizada de valores extremos; excesos sobre un umbral y Pareto generalizada; vida media residual; niveles de retorno.

**Al terminar:**

1. Separar las marginales de la dependencia.
2. Elegir un umbral y ajustar una Pareto generalizada.
3. Comparar la cola conjunta de una cópula gaussiana y una t.

**Práctica:** Estimar el VaR al 99,9 % de pérdidas operacionales con una Pareto generalizada y compararlo con la lognormal.

**Error típico:** Usar la cópula gaussiana donde importan los extremos simultáneos.

**Antes conviene:** 2.5 Distribuciones conjuntas, covarianza y correlación; 10.8 Medidas de riesgo: VaR y CVaR.

**Lecturas:** McNeil, Frey y Embrechts, Quantitative Risk Management; Coles, An Introduction to Statistical Modeling of Extreme Values.

## 03 Estadística e Inferencia

### [3.1 Estimación puntual y máxima verosimilitud](../03-estadistica-e-inferencia/03-01-estimacion-puntual-y-maxima-verosimilitud/)

**Cubre:** Estimadores, sesgo, varianza, error cuadrático medio, consistencia y eficiencia; método de momentos; verosimilitud, log-verosimilitud y ecuación de score; suficiencia; ejemplos con Bernoulli, Poisson, normal y datos censurados; solución numérica; verosimilitud penalizada.

**Al terminar:**

1. Derivar el estimador de máxima verosimilitud de cuatro modelos.
2. Comparar dos estimadores por su error cuadrático.
3. Ajustar un modelo sin fórmula cerrada.

**Práctica:** Estimar una Weibull con datos censurados maximizando la log-verosimilitud con scipy.

**Error típico:** Olvidar que un estimador insesgado puede ser peor que uno sesgado.

### [3.2 Intervalos de confianza](../03-estadistica-e-inferencia/03-02-intervalos-de-confianza/)

**Cubre:** Qué significa la cobertura; pivotes; intervalos para media, proporción, varianza y diferencias; Wilson y Clopper-Pearson para proporciones; intervalos por verosimilitud y por bootstrap; intervalos de predicción y de tolerancia; tamaño de muestra según la precisión.

**Al terminar:**

1. Interpretar la cobertura sin decir «probabilidad de que el parámetro esté ahí».
2. Elegir el intervalo de una tasa con pocos eventos.
3. Distinguir confianza, predicción y tolerancia.

**Práctica:** Simular la cobertura real de Wald, Wilson y Clopper-Pearson con PD de 1 % y 200 clientes.

**Error típico:** Usar el intervalo de Wald con pocos defaults: puede incluir valores negativos.

### [3.3 Pruebas de hipótesis y p-valor](../03-estadistica-e-inferencia/03-03-pruebas-de-hipotesis-y-p-valor/)

**Cubre:** Hipótesis, estadístico, región crítica y p-valor; errores tipo I y II y potencia; pruebas t, de proporciones, χ² y F; lema de Neyman-Pearson; relación con los intervalos; significancia frente a relevancia; malas prácticas y crisis de replicación.

**Al terminar:**

1. Escribir bien la hipótesis nula de un problema de negocio.
2. Elegir la prueba y verificar sus supuestos.
3. Reportar efecto e intervalo, no solo el p-valor.

**Práctica:** Contrastar si la tasa de mora de dos canales difiere y redactar la conclusión para un comité.

**Error típico:** Leer el p-valor como la probabilidad de que la hipótesis nula sea cierta.

### [3.4 Regresión lineal y sus supuestos](../03-estadistica-e-inferencia/03-04-regresion-lineal-y-sus-supuestos/)

**Cubre:** Modelo y supuestos; derivación de mínimos cuadrados, Gauss-Markov e inferencia con t y F; lectura de coeficientes, categóricas, interacciones y logaritmos; R² y R² ajustado; residuos, palanca y distancia de Cook; multicolinealidad y VIF; intervalo de confianza frente a intervalo de predicción.

**Al terminar:**

1. Derivar el estimador de mínimos cuadrados y su varianza.
2. Interpretar coeficientes con logaritmos e interacciones.
3. Diagnosticar con cuatro gráficos y decidir qué corregir.

**Práctica:** Modelar la resistencia a 28 días con finura y composición, diagnosticar y comunicar el efecto de cada variable.

**Error típico:** Interpretar un coeficiente como efecto causal porque «se controló» por otras variables.

### [3.5 Modelos lineales generalizados](../03-estadistica-e-inferencia/03-05-modelos-lineales-generalizados/)

**Cubre:** Familia exponencial, predictor lineal y función de enlace; ajuste por IRLS; logística, Poisson, binomial negativa, gamma y Tweedie; offset y exposición; devianza, AIC y residuos; sobredispersión y cuasi-verosimilitud; modelos con exceso de ceros.

**Al terminar:**

1. Elegir familia y enlace según la respuesta.
2. Interpretar coeficientes en la escala del enlace.
3. Detectar y corregir la sobredispersión.

**Práctica:** Modelar las paradas de un molino con exposición en horas y comparar Poisson con binomial negativa.

**Error típico:** Ignorar la exposición y comparar conteos de periodos distintos.

### [3.6 ANOVA y diseño de experimentos](../03-estadistica-e-inferencia/03-06-anova-y-diseno-de-experimentos/)

**Cubre:** Descomposición de la variabilidad y prueba F; supuestos y remedios; comparaciones post hoc; diseños completamente aleatorizado, en bloques, factorial 2ᵏ y fraccionado; confusión e interacción; superficie de respuesta; bloqueo y aleatorización.

**Al terminar:**

1. Diseñar un factorial 2³ y estimar efectos e interacciones.
2. Explicar por qué se aleatoriza y se bloquea.
3. Leer la confusión de un diseño fraccionado.

**Práctica:** Diseñar un ensayo de molienda con dosis de aditivo, carga y tiempo, y optimizarlo con superficie de respuesta.

**Error típico:** Variar un factor a la vez y perder las interacciones.

### [3.7 Bootstrap y remuestreo](../03-estadistica-e-inferencia/03-07-bootstrap-y-remuestreo/)

**Cubre:** Principio de sustitución; bootstrap no paramétrico y paramétrico; intervalos percentil, básico y BCa; jackknife; pruebas de permutación; versiones por bloques, por grupos y para regresión; cuántas réplicas; casos en que falla.

**Al terminar:**

1. Construir un intervalo BCa para el Gini.
2. Escoger la unidad de remuestreo con datos agrupados o temporales.
3. Diferenciar permutación de bootstrap.

**Práctica:** Estimar el intervalo de la diferencia de AUC entre dos modelos evaluados en la misma muestra.

**Error típico:** Remuestrear filas cuando la unidad independiente es el cliente.

### [3.8 Pruebas no paramétricas](../03-estadistica-e-inferencia/03-08-pruebas-no-parametricas/)

**Cubre:** Estadísticos de orden y rangos; Wilcoxon, Mann-Whitney, Kruskal-Wallis y Friedman; prueba de signos; Kolmogorov-Smirnov y Anderson-Darling; correlaciones por rangos; tamaño del efecto; estimación de densidad por núcleos y elección del ancho de banda.

**Al terminar:**

1. Decidir entre la prueba t y Mann-Whitney según la pregunta.
2. Relacionar Mann-Whitney con el AUC.
3. Elegir el ancho de banda de una densidad.

**Práctica:** Comparar la ley de dos frentes de mina con colas pesadas y reportar efecto e intervalo.

**Error típico:** Decir que Mann-Whitney compara medianas sin exigir formas iguales.

### [3.9 Kaplan-Meier: supervivencia con datos censurados](../03-estadistica-e-inferencia/03-09-kaplan-meier-supervivencia-con-datos-censurados/)

**Cubre:** Tiempo hasta el evento, censura y truncamiento; función de supervivencia y de riesgo; estimador de Kaplan-Meier como máxima verosimilitud; varianza de Greenwood; mediana y media restringida; prueba log-rank; riesgos competitivos como límite del método.

**Al terminar:**

1. Calcular la curva a mano con censuras.
2. Comparar grupos con log-rank.
3. Explicar por qué el prepago no es una censura cualquiera.

**Práctica:** Estimar la curva de tres cosechas de créditos y comparar su mora a 12 meses con el número en riesgo a la vista.

**Error típico:** Eliminar los censurados o contarlos como eventos.

### [3.10 Supervivencia en crédito: Cox y riesgos competitivos](../03-estadistica-e-inferencia/03-10-supervivencia-en-credito-cox-y-riesgos-competitivos/)

**Cubre:** Tiempo hasta el default, censura y truncamiento por la izquierda. De Kaplan-Meier a la función de riesgo. Modelo de Cox: verosimilitud parcial, razón de riesgos y prueba de proporcionalidad. Modelos en tiempo discreto como logística por periodos. Prepago como riesgo competitivo: incidencia acumulada y por qué 1 menos Kaplan-Meier la sobreestima. Construcción de la curva de PD de por vida. Ejemplo con una cartera pequeña.

**Al terminar:**

1. Pasar de Kaplan-Meier a un modelo de Cox y leer sus razones de riesgo.
2. Probar la proporcionalidad y corregirla.
3. Construir una curva de PD de por vida con prepago como riesgo competitivo.

**Práctica:** Estimar la PD acumulada a 36 meses de una cartera con y sin tratar el prepago como riesgo competitivo.

**Error típico:** Interpretar 1 menos Kaplan-Meier como probabilidad de default cuando hay prepagos.

**Antes conviene:** 3.9 Kaplan-Meier: supervivencia con datos censurados; 3.5 Modelos lineales generalizados.

**Lecturas:** Baesens, Roesch y Scheule, Credit Risk Analytics; Bellini, IFRS 9 and CECL Credit Risk Modelling and Validation.

### [3.11 Teoría asintótica: Fisher, método delta y razón de verosimilitud](../03-estadistica-e-inferencia/03-11-teoria-asintotica-fisher-metodo-delta-y-razon-de-verosim/)

**Cubre:** Información de Fisher y cota de Cramér-Rao; normalidad asintótica del máximo verosímil; método delta; pruebas de Wald, score y razón de verosimilitud; errores estándar robustos tipo sándwich; modelos mal especificados; criterios AIC y BIC.

**Al terminar:**

1. Obtener el error estándar de una razón de odds con el método delta.
2. Comparar modelos anidados con razón de verosimilitud.
3. Explicar qué estima AIC y qué busca BIC.

**Práctica:** Calcular a mano la información de Fisher de una logística y contrastarla con la salida de statsmodels.

**Error típico:** Usar razón de verosimilitud con modelos que no son anidados.

**Antes conviene:** 3.1 Estimación puntual y máxima verosimilitud; 3.5 Modelos lineales generalizados.

**Lecturas:** Casella y Berger, Statistical Inference; Wasserman, All of Statistics.

### [3.12 Potencia, tamaño de muestra y comparaciones múltiples](../03-estadistica-e-inferencia/03-12-potencia-tamano-de-muestra-y-comparaciones-multiples/)

**Cubre:** Potencia, efecto mínimo detectable y tamaño de muestra para medias, proporciones y supervivencia; potencia por simulación; pruebas de equivalencia y no inferioridad; error familiar con Bonferroni y Holm; tasa de falsos descubrimientos y Benjamini-Hochberg.

**Al terminar:**

1. Calcular el tamaño de muestra de una prueba de tasas.
2. Ajustar 40 comparaciones y explicar el costo.
3. Plantear una prueba de no inferioridad.

**Práctica:** Diseñar una prueba de un nuevo corte de aprobación que detecte 0,5 puntos de mora con 80 % de potencia.

**Error típico:** Calcular la potencia después del experimento con el efecto observado.

**Antes conviene:** 3.3 Pruebas de hipótesis y p-valor; 4.3 Experimentos aleatorizados y pruebas A/B.

**Lecturas:** Cohen, Statistical Power Analysis for the Behavioral Sciences.

### [3.13 Regresión robusta, cuantílica y errores heterocedásticos](../03-estadistica-e-inferencia/03-13-regresion-robusta-cuantilica-y-errores-heterocedasticos/)

**Cubre:** Heterocedasticidad, errores robustos y por clúster; mínimos cuadrados ponderados; estimadores M, de Huber y MM; punto de quiebre; regresión cuantílica, pérdida pinball y cruce de cuantiles; lectura de efectos por cuantil.

**Al terminar:**

1. Elegir entre errores robustos y modelar la varianza.
2. Interpretar un coeficiente del cuantil 90.
3. Medir cuánto pesa un atípico en la conclusión.

**Práctica:** Modelar la LGD o el consumo de energía en los cuantiles 10, 50 y 90 y compararlos con la media.

**Error típico:** Borrar atípicos para mejorar el R².

**Antes conviene:** 3.4 Regresión lineal y sus supuestos.

**Lecturas:** Koenker, Quantile Regression; Maronna, Martin y Yohai, Robust Statistics.

### [3.14 Modelos mixtos y datos de panel](../03-estadistica-e-inferencia/03-14-modelos-mixtos-y-datos-de-panel/)

**Cubre:** Datos agrupados y longitudinales; efectos fijos y aleatorios; intercepto y pendiente aleatorios; correlación intraclase y encogimiento; máxima verosimilitud restringida; estimador within, primeras diferencias y prueba de Hausman; modelos mixtos generalizados y GEE.

**Al terminar:**

1. Escribir el modelo mixto de un problema con niveles.
2. Elegir entre efectos fijos y aleatorios.
3. Interpretar la correlación intraclase.

**Práctica:** Modelar la productividad de 20 equipos en 24 meses y separar las diferencias entre equipos de la tendencia.

**Error típico:** Tratar mediciones repetidas como independientes.

**Antes conviene:** 3.4 Regresión lineal y sus supuestos; 5.6 Modelos jerárquicos.

**Lecturas:** Gelman y Hill, Data Analysis Using Regression and Multilevel/Hierarchical Models; Wooldridge, Econometric Analysis of Cross Section and Panel Data.

## 04 Inferencia Causal

### [4.1 Resultados potenciales y efecto promedio del tratamiento](../04-inferencia-causal/04-01-resultados-potenciales-y-efecto-promedio-del-tratamiento/)

**Cubre:** Resultados potenciales, problema fundamental y SUTVA; efectos ATE, ATT y LATE; sesgo de selección; ignorabilidad y traslape; aleatorización como identificación; diferencia de medias y su varianza; estimando, estimador y estimación.

**Al terminar:**

1. Definir el estimando antes de tocar los datos.
2. Descomponer una diferencia ingenua en efecto y sesgo.
3. Decir qué supuesto sostiene cada conclusión.

**Práctica:** Simular una campaña de cobranza dirigida a los más morosos y mostrar por qué la comparación directa la hace ver dañina.

**Error típico:** Confundir «controlar por todo» con identificar un efecto.

### [4.2 Grafos causales y criterio backdoor](../04-inferencia-causal/04-02-grafos-causales-y-criterio-backdoor/)

**Cubre:** Grafos dirigidos acíclicos; cadenas, bifurcaciones y colisionadores; d-separación; criterios backdoor y frontdoor; conjunto de ajuste mínimo; sesgo por colisionador y por mediador; operador do; implicaciones comprobables del grafo.

**Al terminar:**

1. Dibujar el grafo de un problema y hallar el conjunto de ajuste.
2. Detectar un colisionador.
3. Explicar por qué ajustar de más puede sesgar.

**Práctica:** Dibujar el grafo de «límite de crédito y mora» y comparar tres regresiones con ajustes distintos.

**Error típico:** Incluir como controles variables posteriores al tratamiento.

### [4.3 Experimentos aleatorizados y pruebas A/B](../04-inferencia-causal/04-03-experimentos-aleatorizados-y-pruebas-a-b/)

**Cubre:** Hipótesis, unidad de aleatorización, métrica principal y de resguardo; tamaño de muestra; asignación y verificación del desbalance de muestra; análisis por intención de tratar; pruebas con proporciones y razones; efecto novedad; ética y reglas de parada.

**Al terminar:**

1. Diseñar una prueba completa con su plan de análisis.
2. Detectar un desbalance de asignación.
3. Decidir lanzar, iterar o descartar.

**Práctica:** Planificar y analizar una prueba de dos mensajes de cobranza con métrica de pago y resguardo de reclamos.

**Error típico:** Mirar el resultado cada día y parar cuando sale significativo.

### [4.4 Propensity score y matching](../04-inferencia-causal/04-04-propensity-score-y-matching/)

**Cubre:** Puntaje de propensión y su teorema de balance; emparejamiento, estratificación y ponderación inversa; recorte y pesos estabilizados; diagnóstico con diferencias estandarizadas; estimadores doblemente robustos (AIPW); límites ante confusores no observados.

**Al terminar:**

1. Evaluar el balance antes de mirar el resultado.
2. Elegir entre emparejar y ponderar.
3. Explicar la doble robustez.

**Práctica:** Estimar el efecto de una refinanciación sobre la recaída con datos observacionales y AIPW.

**Error típico:** Juzgar el modelo de propensión por su AUC en vez de por el balance que logra.

### [4.5 Diferencias en diferencias](../04-inferencia-causal/04-05-diferencias-en-diferencias/)

**Cubre:** Supuesto de tendencias paralelas; modelo 2×2 y con efectos fijos de dos vías; estudio de eventos y pruebas previas; errores por clúster; adopción escalonada y sesgo de la regresión de dos vías; estimadores de Callaway y Sant'Anna y de Sun y Abraham.

**Al terminar:**

1. Calcular el 2×2 a mano.
2. Leer un estudio de eventos.
3. Explicar por qué falla la regresión con adopción escalonada.

**Práctica:** Medir el efecto de un programa de mantenimiento implantado en plantas en meses distintos.

**Error típico:** Dar por probadas las tendencias paralelas porque la prueba previa no rechaza.

### [4.6 Variables instrumentales](../04-inferencia-causal/04-06-variables-instrumentales/)

**Cubre:** Endogeneidad; relevancia, exclusión e independencia; mínimos cuadrados en dos etapas; efecto local y cumplidores; instrumentos débiles y estadístico F; sobreidentificación; uso en experimentos con incumplimiento.

**Al terminar:**

1. Argumentar la exclusión de un instrumento.
2. Estimar en dos etapas y leer la primera.
3. Explicar para quién vale el efecto.

**Práctica:** Usar la asignación aleatoria a analistas con distinta tolerancia para medir el efecto de aprobar un crédito.

**Error típico:** Aceptar un instrumento solo porque se correlaciona con el tratamiento.

### [4.7 Regresión discontinua](../04-inferencia-causal/04-07-regresion-discontinua/)

**Cubre:** Corte, variable de asignación y continuidad; diseño nítido y difuso; regresión local lineal, ancho de banda y núcleos; intervalos robustos; prueba de manipulación de la densidad; continuidad de covariables y cortes placebo.

**Al terminar:**

1. Justificar la continuidad en el corte.
2. Elegir el ancho de banda y mostrar la sensibilidad.
3. Detectar manipulación del puntaje.

**Práctica:** Estimar el efecto de ser aprobado comparando solicitantes justo por encima y por debajo del corte del score.

**Error típico:** Ajustar polinomios globales de grado alto.

### [4.8 Uplift modeling](../04-inferencia-causal/04-08-uplift-modeling/)

**Cubre:** Efecto individual frente a propensión; cuatro tipos de cliente; enfoque de dos modelos, transformación de clase y árboles de uplift; curva Qini y área bajo la curva; política óptima con costos; necesidad de datos experimentales.

**Al terminar:**

1. Distinguir propensión de persuasión.
2. Leer una curva Qini.
3. Fijar a quién contactar según costo y beneficio.

**Práctica:** Elegir a qué clientes ofrecer un descuento de retención y comparar la ganancia con contactar a los de mayor riesgo.

**Error típico:** Contactar a los más propensos, que habrían comprado igual.

### [4.9 Double machine learning](../04-inferencia-causal/04-09-double-machine-learning/)

**Cubre:** Parámetro de interés con controles de alta dimensión; ortogonalidad de Neyman; residualización y ajuste cruzado; modelos parcialmente lineal e interactivo; elección de aprendices; errores estándar válidos; relación con Frisch-Waugh-Lovell.

**Al terminar:**

1. Explicar por qué la regularización sesga y la ortogonalidad corrige.
2. Programar el método con ajuste cruzado.
3. Reportar efecto e intervalo.

**Práctica:** Estimar el efecto de la tasa ofrecida sobre la aceptación con cientos de controles.

**Error típico:** Usar el coeficiente de un Lasso como efecto causal.

### [4.10 Inferencia de rechazados y sesgo de selección](../04-inferencia-causal/04-10-inferencia-de-rechazados-y-sesgo-de-seleccion/)

**Cubre:** Por qué modelar solo con aprobados sesga la PD: selección por observables y por no observables, y qué supuesto hace cada método. Técnicas: reponderación, asignación proporcional (parceling), aumento difuso, corrección de Heckman, datos de buró y experimentos con aprobaciones aleatorias controladas. Cómo evaluar si la inferencia ayudó y cuándo no conviene usarla. Conexión con propensity score y grafos causales.

**Al terminar:**

1. Explicar qué se pierde al modelar solo aprobados.
2. Aplicar parceling y reponderación y compararlos.
3. Defender ante un comité si conviene usar la inferencia.

**Práctica:** Simular un banco con política de corte, ocultar los rechazados y medir qué método recupera mejor la PD real.

**Error típico:** Asignar a los rechazados el default que predice el mismo modelo y creer que se ganó información.

**Antes conviene:** 4.2 Grafos causales y criterio backdoor; 4.4 Propensity score y matching.

**Lecturas:** Siddiqi, Intelligent Credit Scoring (2.ª ed.); Thomas, Crook y Edelman, Credit Scoring and Its Applications.

### [4.11 Control sintético](../04-inferencia-causal/04-11-control-sintetico/)

**Cubre:** Una sola unidad tratada; pesos convexos sobre donantes; ajuste previo y brecha posterior; inferencia por placebos en el espacio y en el tiempo; razón de errores; versión aumentada y diferencias en diferencias sintéticas; impacto causal con series estructurales bayesianas.

**Al terminar:**

1. Construir el contrafactual y juzgar su ajuste previo.
2. Hacer inferencia con placebos.
3. Elegir donantes sin contaminación.

**Práctica:** Medir el efecto de un cambio de combustible en una planta usando las otras plantas como donantes.

**Error típico:** Confiar en la brecha cuando el ajuste previo es malo.

**Antes conviene:** 4.5 Diferencias en diferencias.

**Lecturas:** Cunningham, Causal Inference: The Mixtape (ya está en tu cuaderno); Abadie, Using Synthetic Controls (2021).

### [4.12 Efectos heterogéneos: meta-learners y causal forest](../04-inferencia-causal/04-12-efectos-heterogeneos-meta-learners-y-causal-forest/)

**Cubre:** Efecto condicional promedio (CATE); aprendices S, T, X, R y DR; árboles y bosques causales con división honesta; validación con curvas de ordenamiento y calibración del efecto; intervalos; aprendizaje de políticas; riesgo de buscar subgrupos.

**Al terminar:**

1. Elegir el aprendiz según el desbalance del tratamiento.
2. Validar un modelo de efectos sin observar el efecto.
3. Convertir el CATE en una regla de decisión.

**Práctica:** Hallar en qué segmentos sirve una reprogramación de deuda y validar la regla en datos separados.

**Error típico:** Reportar el subgrupo con mayor efecto sin corregir por la búsqueda.

**Antes conviene:** 4.8 Uplift modeling; 4.9 Double machine learning.

**Lecturas:** Chernozhukov et al., Applied Causal Inference Powered by ML and AI.

### [4.13 Sensibilidad, mediación y confusión no observada](../04-inferencia-causal/04-13-sensibilidad-mediacion-y-confusion-no-observada/)

**Cubre:** Cotas de Rosenbaum y valor E; sensibilidad a una variable omitida; controles negativos de resultado y de tratamiento; efectos directos e indirectos y los supuestos de la mediación; cotas de Manski; cómo comunicar la fragilidad de un hallazgo.

**Al terminar:**

1. Decir qué tan fuerte debe ser un confusor para anular el efecto.
2. Usar un control negativo.
3. Separar efecto directo e indirecto con sus supuestos.

**Práctica:** Revisar un estudio observacional de tu empresa y escribir su análisis de sensibilidad en una página.

**Error típico:** Presentar un resultado observacional sin decir qué lo derrumbaría.

**Antes conviene:** 4.2 Grafos causales y criterio backdoor; 4.4 Propensity score y matching.

**Lecturas:** Hernán y Robins, Causal Inference: What If; Rosenbaum, Causal Inference (ya está en tu cuaderno).

### [4.14 Experimentos avanzados: CUPED, secuenciales e interferencia](../04-inferencia-causal/04-14-experimentos-avanzados-cuped-secuenciales-e-interferenci/)

**Cubre:** Reducción de varianza con covariables previas (CUPED); pruebas secuenciales y límites siempre válidos; experimentos por conglomerado, switchback y geográficos; interferencia entre unidades; experimentos traslapados; métricas de largo plazo y sustitutas.

**Al terminar:**

1. Reducir la varianza con datos previos y calcular la ganancia.
2. Diseñar una prueba que se pueda mirar a diario.
3. Detectar interferencia y cambiar la unidad de asignación.

**Práctica:** Rediseñar una prueba de tasa de interés por agencia para evitar el contagio entre clientes.

**Error típico:** Aleatorizar clientes cuando el efecto se transmite por la agencia.

**Antes conviene:** 4.3 Experimentos aleatorizados y pruebas A/B; 3.12 Potencia, tamaño de muestra y comparaciones múltiples.

**Lecturas:** Kohavi, Tang y Xu, Trustworthy Online Controlled Experiments.

### [4.15 Pruebas en planta: encendido, apagado y ahorro real](../04-inferencia-causal/04-15-pruebas-en-planta-encendido-apagado-y-ahorro-real/)

**Cubre:** Por qué un antes y después engaña; diseño de encendido y apagado, bloques y orden al azar; duración del periodo, transición y datos descartados; autocorrelación y errores estándar por bloques; ajuste por mineral o clima; línea base y protocolo de medición y verificación; error del balance metalúrgico; beneficio neto y decisión de adopción.

**Al terminar:**

1. Diseñar una prueba de encendido y apagado y calcular cuántos periodos necesita.
2. Estimar el efecto con su intervalo respetando la autocorrelación.
3. Convertir el efecto en soles y descontar el costo del sistema.

**Práctica:** Evaluar con 60 días simulados si un nuevo control baja el consumo de un molino, y compararlo con lo que diría un antes y después.

**Error típico:** Declarar un ahorro que en realidad vino de un mineral más blando.

**Casos reales:**

- Ese mismo proyecto se comprobó alternando un mes con la IA encendida y un mes apagada. Un solo ciclo: conviene repetirlo antes de generalizar. [AI Agents for Manufacturing, 2026](https://aiagentsformanufacturing.com/companies/secil/), nota de prensa.
- En Bagdad (Arizona), Freeport ajustó el molino con recomendaciones de un modelo: 5 % más cobre en los meses siguientes y, en un trimestre, 10 % más tonelaje y 1 punto más de recuperación. Lo cuenta la consultora que hizo el proyecto. [McKinsey Quarterly](https://mckinsey.com/capabilities/mckinsey-digital/our-insights/freeport-mcmoran-turns-data-into-value), dato de la empresa o su proveedor.

**Antes conviene:** 4.3 Experimentos aleatorizados y pruebas A/B; 3.12 Potencia, tamaño de muestra y comparaciones múltiples; 4.14 Experimentos avanzados: CUPED, secuenciales e interferencia.

**Lecturas:** Kohavi, Tang y Xu, Trustworthy Online Controlled Experiments (2020); Montgomery, Design and Analysis of Experiments; EVO, International Performance Measurement and Verification Protocol (IPMVP).

## 05 Métodos Bayesianos

### [5.1 Prior, verosimilitud y posterior](../05-metodos-bayesianos/05-01-prior-verosimilitud-y-posterior/)

**Cubre:** Prior, verosimilitud, evidencia y posterior; casos beta-binomial y normal-normal; aproximación por grilla; media, mediana y moda posterior; intervalos creíbles; actualización secuencial; distribución predictiva; sensibilidad al prior.

**Al terminar:**

1. Derivar el posterior beta-binomial.
2. Distinguir intervalo creíble de intervalo de confianza.
3. Mostrar cuánto pesa el prior.

**Práctica:** Estimar la mora de un producto nuevo con 50 créditos y tres priors distintos, y comparar las decisiones.

**Error típico:** Asignar probabilidad cero a valores posibles.

### [5.2 Priors conjugados](../05-metodos-bayesianos/05-02-priors-conjugados/)

**Cubre:** Familia exponencial y conjugación; beta-binomial, gamma-Poisson, normal-gamma y Dirichlet-multinomial; lectura como datos ficticios; priors débiles, de Jeffreys y de referencia; elicitación con expertos; mezclas de conjugados; predictivas en forma cerrada.

**Al terminar:**

1. Obtener hiperparámetros desde una media y un tamaño equivalente.
2. Actualizar un gamma-Poisson a mano.
3. Elicitar el prior de un experto y comprobarlo.

**Práctica:** Modelar las fallas mensuales de un molino con gamma-Poisson y predecir las del próximo trimestre.

**Error típico:** Elegir el conjugado por comodidad cuando contradice lo que se sabe.

### [5.3 MCMC: Metropolis-Hastings y Gibbs](../05-metodos-bayesianos/05-03-mcmc-metropolis-hastings-y-gibbs/)

**Cubre:** Cadenas con la distribución estacionaria deseada; balance detallado; Metropolis-Hastings y tasa de aceptación; Gibbs y condicionales completas; calentamiento, autocorrelación, tamaño efectivo y R-hat; reparametrización; cuándo no usar MCMC.

**Al terminar:**

1. Programar Metropolis y probar su balance.
2. Diagnosticar con trazas, R-hat y tamaño efectivo.
3. Ajustar la escala de la propuesta.

**Práctica:** Programar Metropolis para una logística bayesiana y compararlo con una librería.

**Error típico:** Reportar resultados de una sola cadena sin diagnóstico.

### [5.4 Monte Carlo hamiltoniano y NUTS](../05-metodos-bayesianos/05-04-monte-carlo-hamiltoniano-y-nuts/)

**Cubre:** Variables de momento, energía y dinámica hamiltoniana; integrador leapfrog; tamaño de paso y número de pasos; NUTS y su criterio de parada; adaptación de la matriz de masa; divergencias y parametrización no centrada; uso en Stan y PyMC.

**Al terminar:**

1. Explicar por qué HMC escala mejor que una caminata aleatoria.
2. Interpretar y eliminar divergencias.
3. Reparametrizar un modelo jerárquico.

**Práctica:** Ajustar el embudo de Neal centrado y no centrado y comparar sus divergencias.

**Error típico:** Subir el número de muestras en vez de resolver las divergencias.

### [5.5 Inferencia variacional](../05-metodos-bayesianos/05-05-inferencia-variacional/)

**Cubre:** ELBO y su derivación desde la KL; familia de campo medio y ascenso por coordenadas; inferencia variacional estocástica y truco de reparametrización; aproximación de Laplace; flujos normalizantes; subestimación de la varianza; cuándo preferirla a MCMC.

**Al terminar:**

1. Derivar la ELBO.
2. Explicar por qué se subestima la incertidumbre.
3. Comparar inferencia variacional y MCMC en un mismo modelo.

**Práctica:** Ajustar una mezcla con campo medio y contrastar medias y desviaciones con MCMC.

**Error típico:** Usar los intervalos de campo medio como si fueran exactos.

### [5.6 Modelos jerárquicos](../05-metodos-bayesianos/05-06-modelos-jerarquicos/)

**Cubre:** Agrupación completa, nula y parcial; intercambiabilidad; encogimiento; priors para varianzas; modelos de dos y tres niveles; predictores de grupo; predicción para un grupo nuevo; parametrización no centrada.

**Al terminar:**

1. Explicar el encogimiento con números.
2. Escribir un modelo de clientes en agencias en regiones.
3. Predecir para una agencia nueva.

**Práctica:** Ordenar 60 agencias por mora con agrupación parcial y comparar con el ranking crudo.

**Error típico:** Comparar grupos con pocos datos usando tasas crudas.

### [5.7 Regresión bayesiana](../05-metodos-bayesianos/05-07-regresion-bayesiana/)

**Cubre:** Regresión lineal y logística con priors; relación con Ridge y Lasso; prior horseshoe y selección de variables; distribución predictiva; comparación con la regresión clásica; separación perfecta; priors en la escala de los datos.

**Al terminar:**

1. Elegir priors en unidades del problema.
2. Obtener Ridge como caso particular.
3. Comunicar una predicción con su distribución.

**Práctica:** Ajustar una logística de PD con 40 defaults y priors informativos y compararla con la de máxima verosimilitud.

**Error típico:** Poner priors planos en una logística con separación.

### [5.8 Procesos gaussianos](../05-metodos-bayesianos/05-08-procesos-gaussianos/)

**Cubre:** Proceso gaussiano como distribución sobre funciones; núcleos cuadrático exponencial, Matérn y periódico; posterior en forma cerrada; verosimilitud marginal para los hiperparámetros; costo cúbico y aproximaciones dispersas; relación con el kriging.

**Al terminar:**

1. Calcular el posterior con tres puntos.
2. Elegir y combinar núcleos.
3. Explicar el parentesco con el kriging.

**Práctica:** Interpolar la ley de un tajo con un núcleo Matérn y mapear la incertidumbre.

**Error típico:** Extrapolar lejos de los datos: el proceso vuelve a la media.

### [5.9 Optimización bayesiana](../05-metodos-bayesianos/05-09-optimizacion-bayesiana/)

**Cubre:** Función costosa de evaluar; modelo sustituto; funciones de adquisición: mejora esperada, límite superior de confianza y Thompson; exploración y explotación; restricciones y ruido; optimización por lotes; alternativas como TPE.

**Al terminar:**

1. Derivar la mejora esperada.
2. Elegir la adquisición según el presupuesto.
3. Saber cuándo basta una búsqueda aleatoria.

**Práctica:** Ajustar cinco hiperparámetros de LightGBM con 40 evaluaciones y comparar con búsqueda aleatoria.

**Error típico:** Usarla con funciones baratas o en decenas de dimensiones.

**Casos reales:**

- Meta, Amrize y la Universidad de Illinois hallaron con optimización bayesiana una mezcla de concreto que gana resistencia 43 % más rápido, con 35 % menos carbono. [Engineering News-Record, 2025](https://www.enr.com/articles/61140-amrize-meta-partner-on-low-carbon-concrete-for-minnesota-data-center), nota de prensa.
- El modelo de esas mezclas (BOxCrete) y los datos con que se ajustó son abiertos. [Engineering at Meta, 2026](https://engineering.fb.com/2026/03/30/data-center-engineering/ai-for-american-produced-cement-and-concrete/), datos públicos.

### [5.10 Verificación y comparación de modelos bayesianos](../05-metodos-bayesianos/05-10-verificacion-y-comparacion-de-modelos-bayesianos/)

**Cubre:** Flujo de trabajo: predictiva previa, ajuste, predictiva posterior y mejora; calibración por simulación; verosimilitud marginal y factores de Bayes; WAIC y validación dejando uno fuera con PSIS; ponderación de modelos; análisis de sensibilidad.

**Al terminar:**

1. Rechazar un modelo con una verificación predictiva.
2. Comparar dos modelos con LOO y leer su error estándar.
3. Explicar los límites del factor de Bayes.

**Práctica:** Mostrar con verificación predictiva que una Poisson no describe las paradas de planta, y mejorarla.

**Error típico:** Elegir el modelo con mejor LOO aunque la diferencia sea menor que su error.

**Antes conviene:** 5.3 MCMC: Metropolis-Hastings y Gibbs; 5.6 Modelos jerárquicos.

**Lecturas:** Gelman et al., Bayesian Data Analysis (3.ª ed.); McElreath, Statistical Rethinking.

### [5.11 Modelos de mezcla y algoritmo EM](../05-metodos-bayesianos/05-11-modelos-de-mezcla-y-algoritmo-em/)

**Cubre:** Variables latentes; mezcla de gaussianas y responsabilidades; algoritmo EM, su cota y su convergencia; inicialización y máximos locales; número de componentes con BIC; mezclas bayesianas y proceso de Dirichlet; modelos ocultos de Markov como extensión.

**Al terminar:**

1. Derivar los pasos E y M de dos gaussianas.
2. Elegir el número de componentes.
3. Explicar cuándo EM se degenera.

**Práctica:** Separar los regímenes de operación de un horno con una mezcla y validarlos con los operadores.

**Error típico:** Interpretar los componentes como grupos reales sin validarlos.

**Antes conviene:** 3.1 Estimación puntual y máxima verosimilitud; 7.8 Clustering: k-means, DBSCAN y jerárquico.

**Lecturas:** Bishop, Pattern Recognition and Machine Learning.

### [5.12 Redes bayesianas y modelos gráficos](../05-metodos-bayesianos/05-12-redes-bayesianas-y-modelos-graficos/)

**Cubre:** Factorización por un grafo dirigido; independencia condicional; inferencia exacta por eliminación de variables y árbol de uniones; inferencia aproximada; aprendizaje de parámetros y de estructura; campos aleatorios de Markov; diagnóstico y decisión con evidencia parcial.

**Al terminar:**

1. Factorizar una conjunta desde el grafo.
2. Calcular una probabilidad con evidencia.
3. Distinguir una red probabilística de una causal.

**Práctica:** Construir una red con ayuda de expertos para diagnosticar fallas de un horno a partir de cinco síntomas.

**Error típico:** Leer como causas las flechas aprendidas de los datos.

**Antes conviene:** 2.4 Probabilidad condicional y teorema de Bayes; 4.2 Grafos causales y criterio backdoor.

**Lecturas:** Koller y Friedman, Probabilistic Graphical Models; Neapolitan, Learning Bayesian Networks (ya está en tu cuaderno).

### [5.13 Filtros de Kalman y de partículas](../05-metodos-bayesianos/05-13-filtros-de-kalman-y-de-particulas/)

**Cubre:** Modelo de espacio de estados; predicción y actualización; derivación del filtro de Kalman, ganancia y suavizado; versiones extendida y unscented; filtro de partículas y degeneración; estimación de parámetros; tendencia y estacionalidad como estados.

**Al terminar:**

1. Ejecutar dos pasos del filtro a mano.
2. Interpretar la ganancia de Kalman.
3. Elegir el filtro según la linealidad y el ruido.

**Práctica:** Estimar la ley de alimentación de una planta combinando un analizador en línea ruidoso y ensayos cada 4 horas.

**Error típico:** Fijar los ruidos a ojo y no revisar las innovaciones.

**Antes conviene:** 2.9 Normal multivariada y distribuciones t, χ² y F; 9.4 Suavizamiento exponencial (ETS).

**Lecturas:** Särkkä, Bayesian Filtering and Smoothing (ya está en tu cuaderno).

### [5.14 Decisión bayesiana y bandits](../05-metodos-bayesianos/05-14-decision-bayesiana-y-bandits/)

**Cubre:** Función de pérdida, acción óptima y valor de la información; pruebas A/B bayesianas y pérdida esperada; exploración y explotación; ε-greedy, UCB y Thompson sampling; arrepentimiento; bandits contextuales; evaluación fuera de política.

**Al terminar:**

1. Convertir un posterior en una decisión con costos.
2. Programar Thompson sampling.
3. Elegir entre prueba A/B y bandit.

**Práctica:** Repartir tráfico entre cuatro ofertas con Thompson y medir el arrepentimiento frente a una A/B fija.

**Error típico:** Usar un bandit cuando la respuesta tarda meses en verse.

**Antes conviene:** 5.1 Prior, verosimilitud y posterior; 4.3 Experimentos aleatorizados y pruebas A/B.

**Lecturas:** Lattimore y Szepesvári, Bandit Algorithms.

## 06 Ciencia de Datos y Preprocesamiento

### [6.1 Análisis exploratorio de datos](../06-ciencia-de-datos-y-preprocesamiento/06-01-analisis-exploratorio-de-datos/)

**Cubre:** Preguntas antes que gráficos; tipos de variable y unidad de análisis; resumen univariado con medidas robustas; relaciones entre pares y por segmento; faltantes, duplicados y valores imposibles; estabilidad en el tiempo; hipótesis y su registro; límites de explorar y confirmar con los mismos datos.

**Al terminar:**

1. Definir el grano de una tabla y probar que es único.
2. Resumir 30 variables y priorizar cinco hallazgos.
3. Separar lo que se exploró de lo que se confirmó.

**Práctica:** Explorar una base de créditos o de operación de planta y entregar una página con cinco hallazgos y sus dudas.

**Error típico:** Mirar promedios globales sin abrir por segmento ni por mes.

### [6.2 Calidad de datos y valores faltantes](../06-ciencia-de-datos-y-preprocesamiento/06-02-calidad-de-datos-y-valores-faltantes/)

**Cubre:** Dimensiones de calidad y reglas de validación; mecanismos MCAR, MAR y MNAR; patrones de ausencia; eliminación de casos y su sesgo; imputación simple, por modelos y múltiple con las reglas de Rubin; indicador de faltante; qué imputar en producción; conciliación con la fuente.

**Al terminar:**

1. Clasificar el mecanismo de ausencia con argumentos.
2. Combinar imputaciones múltiples.
3. Escribir diez reglas de calidad automáticas.

**Práctica:** Borrar datos de tres maneras distintas y medir cuánto se sesga la media con cada método de imputación.

**Error típico:** Imputar con la media y no registrar que el dato faltaba.

### [6.3 Detección y tratamiento de atípicos](../06-ciencia-de-datos-y-preprocesamiento/06-03-deteccion-y-tratamiento-de-atipicos/)

**Cubre:** Error, valor extremo legítimo o población distinta; reglas de rango intercuartílico, z robusto y MAD; atípicos multivariados con Mahalanobis robusta; efecto en medias, regresiones y árboles; opciones: corregir, recortar, winsorizar, transformar o modelar aparte; documentación.

**Al terminar:**

1. Decidir con el experto del proceso qué hacer con cada atípico.
2. Calcular un z robusto con MAD.
3. Mostrar la conclusión con y sin atípicos.

**Práctica:** Revisar los ingresos declarados de una cartera y justificar un tratamiento por tipo de error.

**Error típico:** Eliminar automáticamente todo lo que pasa de tres desviaciones.

### [6.4 Codificación de variables categóricas](../06-ciencia-de-datos-y-preprocesamiento/06-04-codificacion-de-variables-categoricas/)

**Cubre:** Variables nominales y ordinales; one-hot, ordinal, frecuencia y hashing; codificación por el objetivo con suavizado y ajuste cruzado; WoE; categorías raras y nuevas en producción; alta cardinalidad y embeddings; qué codificación conviene a modelos lineales y a árboles.

**Al terminar:**

1. Codificar por el objetivo sin fuga.
2. Definir qué pasa con una categoría nunca vista.
3. Elegir la codificación según el modelo.

**Práctica:** Comparar cuatro codificaciones de la actividad económica con validación cruzada.

**Error típico:** Calcular la codificación por el objetivo con toda la muestra.

### [6.5 Escalamiento y transformaciones](../06-ciencia-de-datos-y-preprocesamiento/06-05-escalamiento-y-transformaciones/)

**Cubre:** Estandarización, mínimo-máximo y escalado robusto; logaritmo, Box-Cox y Yeo-Johnson; transformación por cuantiles; qué modelos lo necesitan; ajuste solo con entrenamiento; retransformación y sesgo al volver a la escala original; razones y normalización por exposición.

**Al terminar:**

1. Decidir si un modelo necesita escalado.
2. Corregir el sesgo al volver de logaritmos.
3. Guardar los parámetros del escalado con el modelo.

**Práctica:** Predecir un monto en logaritmos y comparar el error al volver a soles con y sin corrección.

**Error típico:** Ajustar el escalador con todos los datos antes de partir.

### [6.6 Ingeniería de variables](../06-ciencia-de-datos-y-preprocesamiento/06-06-ingenieria-de-variables/)

**Cubre:** Variables a partir de conocimiento del negocio: razones, tendencias, recencia, frecuencia y monto; ventanas temporales y agregaciones a fecha de corte; interacciones y no linealidades; variables de fecha y cíclicas; de texto y de geografía; evaluación de su aporte y de su costo en producción.

**Al terminar:**

1. Construir variables a fecha de corte sin mirar el futuro.
2. Traducir una idea del experto en una variable.
3. Medir si el aporte compensa el costo.

**Práctica:** Crear 20 variables de comportamiento con 12 meses de pagos y quedarte con las seis que más aportan.

**Error típico:** Usar información posterior a la fecha de decisión.

### [6.7 Selección de variables](../06-ciencia-de-datos-y-preprocesamiento/06-07-seleccion-de-variables/)

**Cubre:** Filtros, envolventes y métodos integrados; información mutua, IV y correlación; eliminación recursiva y selección con Lasso; importancia por permutación; redundancia y VIF; estabilidad de la selección; sesgo por seleccionar fuera de la validación; criterio experto y normativo.

**Al terminar:**

1. Poner la selección dentro de la validación cruzada.
2. Medir la estabilidad con remuestreo.
3. Defender por qué una variable entra o sale.

**Práctica:** Seleccionar variables en 50 remuestras y graficar cuántas veces aparece cada una.

**Error típico:** Elegir variables con todos los datos y validar después.

### [6.8 Desbalance de clases](../06-ciencia-de-datos-y-preprocesamiento/06-08-desbalance-de-clases/)

**Cubre:** Cuándo el desbalance es un problema y cuándo no; métricas adecuadas; ponderación, submuestreo, sobremuestreo y SMOTE; efecto en la calibración y corrección de la probabilidad a priori; umbral según costos; validación con pocos eventos; focal loss.

**Al terminar:**

1. Elegir el umbral con una matriz de costos.
2. Corregir probabilidades tras submuestrear.
3. Argumentar cuándo no hace falta balancear.

**Práctica:** Comparar una logística sin balancear, con pesos y con SMOTE en discriminación y en calibración.

**Error típico:** Aplicar SMOTE antes de partir los datos.

### [6.9 Fuga de datos y partición train/valid/test](../06-ciencia-de-datos-y-preprocesamiento/06-09-fuga-de-datos-y-particion-train-valid-test/)

**Cubre:** Tipos de fuga: del objetivo, temporal, por grupo y de preprocesamiento; particiones aleatoria, estratificada, por grupos y temporal; muestra fuera de tiempo; conjunto de prueba intocable; validación anidada; señales de alarma y auditoría de variables.

**Al terminar:**

1. Diseñar la partición según cómo se usará el modelo.
2. Detectar una fuga con importancia y fechas.
3. Justificar el tamaño de cada conjunto.

**Práctica:** Introducir a propósito tres fugas en un modelo y medir cuánto inflan el AUC.

**Error típico:** Celebrar un AUC de 0,98 sin buscar la variable que filtra la respuesta.

### [6.10 Definición de default, ventanas y cosechas](../06-ciencia-de-datos-y-preprocesamiento/06-10-definicion-de-default-ventanas-y-cosechas/)

**Cubre:** Definición de default: 90 días de atraso, improbabilidad de pago, materialidad, contagio y cura; qué cambia por producto. Ventana de observación y de desempeño, punto de corte, clientes indeterminados y exclusiones. Análisis de cosechas (vintage) y roll rates para fijar la madurez y elegir la definición de malo. Construcción de la base de modelado sin fuga de datos. Ejemplo con una tabla de cosechas calculada a mano.

**Al terminar:**

1. Justificar la ventana de desempeño con una curva de cosechas.
2. Escribir una definición de malo con materialidad y cura.
3. Armar la base de modelado con fecha de corte.

**Práctica:** Calcular a mano una tabla de cosechas de seis meses y fijar la ventana de maduración.

**Error típico:** Mezclar en la base clientes que no tuvieron tiempo de caer en mora.

**Antes conviene:** 6.2 Calidad de datos y valores faltantes; 6.9 Fuga de datos y partición train/valid/test.

**Lecturas:** Siddiqi, Intelligent Credit Scoring (2.ª ed.); Baesens, Roesch y Scheule, Credit Risk Analytics; Reglamento de la SBS para la evaluación y clasificación del deudor y la exigencia de provisiones (versión vigente).

### [6.11 Binning, WoE e Information Value](../06-ciencia-de-datos-y-preprocesamiento/06-11-binning-woe-e-information-value/)

**Cubre:** Agrupación fina y gruesa, monotonicidad, tratamiento de faltantes y categorías raras. Weight of Evidence: derivación desde el logaritmo de odds y por qué linealiza la logística. Information Value: fórmula, relación con la divergencia de Kullback-Leibler, umbrales de uso común y sus límites. Binning óptimo, estabilidad en el tiempo y ceros en una celda. Cálculo completo de WoE e IV con una variable de 4 tramos.

**Al terminar:**

1. Derivar el WoE desde el logaritmo de odds.
2. Hacer un binning monótono y estable.
3. Interpretar un IV alto como señal o como fuga.

**Práctica:** Agrupar la antigüedad laboral en cuatro tramos y calcular WoE e IV a mano.

**Error típico:** Definir los tramos con toda la muestra, incluida la fuera de tiempo.

**Antes conviene:** 6.4 Codificación de variables categóricas; 6.7 Selección de variables.

**Lecturas:** Siddiqi, Intelligent Credit Scoring (2.ª ed.); Baesens, Roesch y Scheule, Credit Risk Analytics.

### [6.12 Del problema de negocio a la variable objetivo](../06-ciencia-de-datos-y-preprocesamiento/06-12-del-problema-de-negocio-a-la-variable-objetivo/)

**Cubre:** Traducir una decisión en una pregunta de datos; quién decide, cuándo y con qué información; unidad de análisis, horizonte y variable objetivo; métrica de negocio y métrica del modelo; línea base y regla simple; costo de errores; cuándo no usar ML; ficha de proyecto y criterios de éxito.

**Al terminar:**

1. Escribir la ficha de un proyecto en una página.
2. Definir un objetivo medible a la fecha de decisión.
3. Estimar el valor de una mejora en soles.

**Práctica:** Convertir «queremos reducir la mora» en tres problemas distintos, con objetivo, horizonte, línea base y valor.

**Error típico:** Empezar por el algoritmo sin saber qué decisión cambia.

**Antes conviene:** 6.1 Análisis exploratorio de datos; 6.9 Fuga de datos y partición train/valid/test.

**Lecturas:** Provost y Fawcett, Data Science for Business (ya está en tu cuaderno).

### [6.13 SQL para análisis: ventanas, CTE y rendimiento](../06-ciencia-de-datos-y-preprocesamiento/06-13-sql-para-analisis-ventanas-cte-y-rendimiento/)

**Cubre:** Consultas con agregación, uniones y sus trampas; expresiones de tabla comunes; funciones de ventana para rezagos, acumulados y rankings; fechas y cohortes; subconsultas correlacionadas; pivotes; tablas a fecha de corte; plan de ejecución, índices y particiones; pruebas de unicidad y de conteo.

**Al terminar:**

1. Construir una base a fecha de corte sin duplicados.
2. Resolver retención y rezagos con ventanas.
3. Leer un plan de ejecución y acelerar una consulta.

**Práctica:** Armar en SQL la base de un modelo con 12 meses de historia y un objetivo a 12 meses.

**Error típico:** Unir dos tablas de muchos a muchos e inflar los montos.

**Antes conviene:** 6.6 Ingeniería de variables; 6.12 Del problema de negocio a la variable objetivo.

**Lecturas:** Molinaro y De Graaf, SQL Cookbook; Kleppmann, Designing Data-Intensive Applications.

### [6.14 Manipulación de datos con pandas y Polars](../06-ciencia-de-datos-y-preprocesamiento/06-14-manipulacion-de-datos-con-pandas-y-polars/)

**Cubre:** Índices, tipos y memoria; selección, agrupación, uniones y cambio de forma; series de tiempo y ventanas; operaciones vectorizadas frente a bucles; encadenamiento legible; evaluación diferida y expresiones en Polars; Arrow y Parquet; categorías; pruebas sobre DataFrames.

**Al terminar:**

1. Reescribir un bucle como operación vectorizada.
2. Reducir a la mitad la memoria de una tabla.
3. Elegir entre pandas, Polars y SQL.

**Práctica:** Procesar 10 millones de filas con pandas y Polars y comparar tiempo y memoria.

**Error típico:** Ignorar SettingWithCopyWarning o encadenar asignaciones.

**Antes conviene:** 6.1 Análisis exploratorio de datos; 6.13 SQL para análisis: ventanas, CTE y rendimiento.

**Lecturas:** McKinney, Python for Data Analysis (ya está en tu cuaderno).

### [6.15 Datos masivos con Spark y Delta Lake](../06-ciencia-de-datos-y-preprocesamiento/06-15-datos-masivos-con-spark-y-delta-lake/)

**Cubre:** Arquitectura de driver y ejecutores; evaluación diferida, transformaciones y acciones; particiones, shuffle y sesgo de datos; uniones por difusión; Catalyst y ejecución adaptativa; formato Delta: transacciones, versiones y MERGE; arquitectura medallón; lectura de la interfaz de Spark.

**Al terminar:**

1. Explicar qué provoca un shuffle y cómo reducirlo.
2. Diagnosticar una tarea con datos sesgados.
3. Diseñar una carga incremental con MERGE.

**Práctica:** Construir una tabla bronce, plata y oro con cargas incrementales y medir el efecto de particionar.

**Error típico:** Traer todo al driver con collect() o toPandas().

**Antes conviene:** 6.13 SQL para análisis: ventanas, CTE y rendimiento; 13.3 Pipelines reproducibles.

**Lecturas:** Chambers y Zaharia, Spark: The Definitive Guide; Damji et al., Learning Spark (2.ª ed.).

### [6.16 Texto a variables: NLP clásico](../06-ciencia-de-datos-y-preprocesamiento/06-16-texto-a-variables-nlp-clasico/)

**Cubre:** Normalización, tokenización y expresiones regulares; bolsa de palabras, n-gramas y TF-IDF; similitud y búsqueda BM25; clasificación con modelos lineales; modelado de temas; extracción de entidades; embeddings de palabras; evaluación y etiquetado; cuándo basta lo clásico frente a un LLM.

**Al terminar:**

1. Construir un clasificador TF-IDF con logística como línea base.
2. Leer los términos que más pesan.
3. Medir el acuerdo entre etiquetadores.

**Práctica:** Clasificar glosas de transacciones o reportes de falla y comparar la línea base con embeddings.

**Error típico:** Saltar al LLM sin una línea base barata.

**Antes conviene:** 6.4 Codificación de variables categóricas; 7.3 Regresión logística.

**Lecturas:** Jurafsky y Martin, Speech and Language Processing.

### [6.17 Datos de planta: historiador, laboratorio y mantenimiento](../06-ciencia-de-datos-y-preprocesamiento/06-17-datos-de-planta-historiador-laboratorio-y-mantenimiento/)

**Cubre:** De la señal al dato: sensor, PLC, DCS o SCADA e historiador; excepción y compresión; etiquetas y modelo de activos; sensores congelados y descalibrados; unir historiador, laboratorio, órdenes de trabajo y plan de producción; retardos y tiempo de residencia; ventanas y agregación; paradas y regímenes; seguridad entre la red industrial y la de oficina.

**Al terminar:**

1. Detectar señales congeladas, saltos y huecos antes de modelar.
2. Alinear una muestra de laboratorio con las condiciones que la produjeron.
3. Separar operación estable, arranque y parada.

**Práctica:** Unir un año de datos de molino, laboratorio y órdenes de trabajo, y entregar una tabla horaria lista para modelar con su informe de calidad.

**Error típico:** Promediar por hora sin quitar las paradas y modelar un equipo que estaba detenido.

**Casos reales:**

- Antamina describe que primero construyó la arquitectura de datos y después puso en operación los modelos. [Revista Minería 556, enero de 2024](https://revistamineria.com.pe/actualidad/mineria-del-futuro:-como-la-arquitectura-de-datos-potencia-el-machine-learning-y-la-ia), dato de la empresa o su proveedor.

**Antes conviene:** 6.2 Calidad de datos y valores faltantes; 6.13 SQL para análisis: ventanas, CTE y rendimiento; 12.2 Soft sensors y calidad en línea.

**Lecturas:** Reis y Housley, Fundamentals of Data Engineering; Norma ISA-95 (IEC 62264), integración de planta y empresa; Seborg et al., Process Dynamics and Control.

### [6.18 Crédito sin historial: flujo de caja y datos alternativos](../06-ciencia-de-datos-y-preprocesamiento/06-18-credito-sin-historial-flujo-de-caja-y-datos-alternativos/)

**Cubre:** Qué es un cliente sin historial; fuentes: movimientos de cuenta, servicios, telefonía, ventas con tarjeta y huella digital; de la transacción a la variable: ingreso, estabilidad, saldo mínimo y días en rojo; cobertura y sesgo de quién tiene el dato; qué agrega sobre el buró; consentimiento, privacidad y discriminación indirecta; costo y caída del proveedor.

**Al terminar:**

1. Convertir movimientos de cuenta en variables de ingreso, estabilidad y holgura.
2. Medir cuánto agrega una fuente nueva sobre el buró.
3. Decidir si una fuente se puede usar: permiso, cobertura y sesgo.

**Práctica:** Construir con movimientos simulados las variables de flujo de caja de 6 000 microempresarios y medir cuánto suben el Gini y la aprobación.

**Error típico:** Medir la mejora solo en los clientes que tienen el dato y prometerla para todos.

**Antes conviene:** 6.11 Binning, WoE e Information Value; 7.3 Regresión logística; 13.16 Privacidad y seguridad de datos en ML.

**Lecturas:** FinRegLab, The Use of Cash-Flow Data in Underwriting Credit (2019); Siddiqi, Intelligent Credit Scoring; Ley N.° 29733, Ley de Protección de Datos Personales, y su reglamento.

## 07 Aprendizaje Automático

### [7.1 Sesgo-varianza y validación cruzada](../07-aprendizaje-automatico/07-01-sesgo-varianza-y-validacion-cruzada/)

**Cubre:** Descomposición del error en sesgo, varianza y ruido; curvas de aprendizaje y de validación; k-fold, repetida, estratificada, por grupos y temporal; validación anidada; error estándar entre particiones; doble descenso; reglas para comparar modelos.

**Al terminar:**

1. Derivar la descomposición.
2. Diagnosticar con una curva de aprendizaje si faltan datos o variables.
3. Elegir el esquema según la estructura de los datos.

**Práctica:** Comparar k-fold aleatorio, por grupos y temporal con los mismos datos y explicar la diferencia.

**Error típico:** Reportar como error final la validación usada para ajustar.

### [7.2 Regresión regularizada: Ridge, Lasso y Elastic Net](../07-aprendizaje-automatico/07-02-regresion-regularizada-ridge-lasso-y-elastic-net/)

**Cubre:** Penalización L2 y su solución cerrada; L1, umbral suave y selección; Elastic Net; geometría de las restricciones; ruta de regularización y descenso por coordenadas; elección de λ y regla de un error estándar; lectura bayesiana; grados de libertad efectivos; sesgo de los coeficientes.

**Al terminar:**

1. Derivar Ridge y relacionarla con la SVD.
2. Calcular a mano un paso de Lasso.
3. Elegir entre las tres según la correlación de las variables.

**Práctica:** Comparar OLS, Ridge, Lasso y Elastic Net con 200 variables correlacionadas y 300 filas.

**Error típico:** Interpretar como causales las variables que Lasso conserva.

### [7.3 Regresión logística](../07-aprendizaje-automatico/07-03-regresion-logistica/)

**Cubre:** Sigmoide, logit y verosimilitud; gradiente, hessiano e IRLS; odds ratio y efectos marginales; regularización y separación; linealidad en el logit, interacciones y no linealidades; versiones multinomial y ordinal; umbral por costos; calibración; inferencia sobre coeficientes.

**Al terminar:**

1. Derivar el gradiente y probar la convexidad.
2. Interpretar un coeficiente para un comité.
3. Diagnosticar separación y falta de linealidad.

**Práctica:** Ajustar una logística desde cero con IRLS y comparar sus coeficientes con los de statsmodels.

**Error típico:** Leer un coeficiente como cambio en la probabilidad.

### [7.4 Árboles de decisión](../07-aprendizaje-automatico/07-04-arboles-de-decision/)

**Cubre:** Particiones recursivas; Gini, entropía y reducción de varianza; elección del corte; poda por costo-complejidad; faltantes y categorías; inestabilidad; probabilidades de las hojas; reglas legibles y segmentación; ventajas y límites frente a modelos lineales.

**Al terminar:**

1. Calcular la ganancia de un corte a mano.
2. Podar con validación.
3. Convertir un árbol en reglas y juzgar su estabilidad.

**Práctica:** Construir un árbol de segmentación de cartera con mínimo de casos y mora monótona por hoja.

**Error típico:** Dejar crecer el árbol y confiar en hojas con diez casos.

### [7.5 Random Forest](../07-aprendizaje-automatico/07-05-random-forest/)

**Cubre:** Bagging y su reducción de varianza; submuestreo de variables y correlación entre árboles; error fuera de bolsa; hiperparámetros que importan; importancia por impureza frente a permutación; bosques de cuantiles; extrapolación; combinación de modelos y stacking.

**Al terminar:**

1. Explicar con la fórmula por qué baja la varianza.
2. Usar el error fuera de bolsa.
3. Combinar tres modelos con stacking sin fuga.

**Práctica:** Medir cómo cambia el error con el número de árboles y con la correlación entre ellos.

**Error típico:** Creer en la importancia por impureza con variables de alta cardinalidad.

### [7.6 Gradient Boosting: XGBoost, LightGBM y CatBoost](../07-aprendizaje-automatico/07-06-gradient-boosting-xgboost-lightgbm-y-catboost/)

**Cubre:** Boosting como descenso de gradiente en el espacio de funciones; pérdida, gradiente y hessiano; aprendizaje lento, profundidad y submuestreo; XGBoost, LightGBM y CatBoost: qué cambia; faltantes y categorías; restricciones de monotonía; parada temprana; ajuste ordenado de hiperparámetros.

**Al terminar:**

1. Hacer dos iteraciones de boosting a mano.
2. Ajustar un modelo con un orden razonable.
3. Imponer monotonía y medir su costo.

**Práctica:** Entrenar un modelo de PD con monotonía y compararlo con la scorecard en AUC, calibración y estabilidad.

**Error típico:** Ajustar decenas de hiperparámetros sin fijar antes la validación.

### [7.7 Máquinas de soporte vectorial y kernels](../07-aprendizaje-automatico/07-07-maquinas-de-soporte-vectorial-y-kernels/)

**Cubre:** Margen máximo y problema dual; vectores de soporte; margen blando y parámetro C; truco del núcleo; núcleos polinomial y gaussiano; teorema del representante; regresión con vectores de soporte; costo con muchas filas; salida a probabilidades con Platt.

**Al terminar:**

1. Plantear el primal y el dual.
2. Explicar C y gamma con dibujos.
3. Decidir cuándo ya no conviene una SVM.

**Práctica:** Mostrar en dos dimensiones cómo cambia la frontera con C y gamma y elegirlos con validación.

**Error típico:** Usar una SVM sin escalar o con cientos de miles de filas.

### [7.8 Clustering: k-means, DBSCAN y jerárquico](../07-aprendizaje-automatico/07-08-clustering-k-means-dbscan-y-jerarquico/)

**Cubre:** Similitud y escalado; k-means, inicialización y función objetivo; mezclas gaussianas; jerárquico y enlaces; DBSCAN y HDBSCAN; número de grupos con silueta, brecha y estabilidad; datos mixtos con Gower; validación con el negocio; perfilado y uso.

**Al terminar:**

1. Ejecutar k-means a mano en dos iteraciones.
2. Elegir el algoritmo según la forma de los grupos.
3. Probar si la segmentación es estable.

**Práctica:** Segmentar clientes o frentes de mina, describir cada grupo en una línea y proponer una acción distinta.

**Error típico:** Interpretar grupos que aparecen también en datos aleatorios.

### [7.9 Métricas de clasificación y regresión](../07-aprendizaje-automatico/07-09-metricas-de-clasificacion-y-regresion/)

**Cubre:** Matriz de confusión, precisión, sensibilidad y F1; ROC, AUC y Gini; precisión-recall; KS; log-loss y Brier; métricas con costos y curva de ganancia; MAE, RMSE, MAPE y pinball; intervalos por bootstrap; elección según la decisión.

**Al terminar:**

1. Interpretar el AUC como probabilidad de ordenar bien.
2. Elegir la métrica desde el costo del error.
3. Poner un intervalo a la diferencia entre modelos.

**Práctica:** Calcular a mano ROC, AUC y KS con diez casos.

**Error típico:** Usar la exactitud con 2 % de eventos o el MAPE con valores cercanos a cero.

### [7.10 Calibración de probabilidades](../07-aprendizaje-automatico/07-10-calibracion-de-probabilidades/)

**Cubre:** Diferencia entre ordenar y calibrar; curva de confiabilidad y sus intervalos; Brier y su descomposición; error de calibración esperado; Platt, isotónica y beta; recalibración por intercepto; calibración por segmento y en el tiempo; efecto del balanceo.

**Al terminar:**

1. Leer una curva de confiabilidad.
2. Recalibrar a una nueva tasa media.
3. Elegir entre Platt e isotónica según la muestra.

**Práctica:** Calibrar un LightGBM de PD con tres métodos y evaluarlo fuera de tiempo por segmento.

**Error típico:** Calibrar con los mismos datos del entrenamiento.

### [7.11 Ajuste de hiperparámetros](../07-aprendizaje-automatico/07-11-ajuste-de-hiperparametros/)

**Cubre:** Espacio de búsqueda y escalas; rejilla, aleatoria, bayesiana (TPE) e Hyperband; parada temprana; validación anidada; interacción con el tamaño de muestra; ruido de la validación; presupuesto y paralelización; registro; ajustes que más pagan por modelo.

**Al terminar:**

1. Definir rangos y escalas sensatos.
2. Explicar por qué la búsqueda aleatoria gana a la rejilla.
3. Evitar el sobreajuste a la validación.

**Práctica:** Comparar rejilla, aleatoria y TPE con el mismo presupuesto de 60 evaluaciones.

**Error típico:** Perseguir la tercera cifra decimal, menor que el ruido de la validación.

### [7.12 Interpretabilidad con SHAP](../07-aprendizaje-automatico/07-12-interpretabilidad-con-shap/)

**Cubre:** Interpretabilidad global y local; valores de Shapley, axiomas y cálculo exacto; TreeSHAP y versión condicional o intervencional; gráficos de resumen y dependencia; permutación, dependencia parcial, ICE y ALE; variables correlacionadas; contrafactuales; motivos de rechazo.

**Al terminar:**

1. Calcular valores de Shapley con tres variables a mano.
2. Explicar una decisión individual en lenguaje simple.
3. Decir qué no demuestra SHAP.

**Práctica:** Generar los tres motivos de rechazo de un cliente y contrastarlos con los de la scorecard.

**Error típico:** Leer SHAP como causalidad.

### [7.13 Scorecard de crédito: de la logística al puntaje](../07-aprendizaje-automatico/07-13-scorecard-de-credito-de-la-logistica-al-puntaje/)

**Cubre:** Regresión logística sobre WoE, signo y significancia de coeficientes, multicolinealidad. Escalamiento a puntos: factor, offset, puntaje base y puntos para duplicar los odds (PDO), con derivación y ejemplo numérico. Puntos de corte según tasa de aprobación, mora y rentabilidad. Scores de admisión, comportamiento y cobranza. Razones de rechazo. Comparación honesta con gradient boosting: qué se gana, qué cuesta explicar y qué cuesta gobernar.

**Al terminar:**

1. Derivar factor y offset para un PDO dado.
2. Convertir coeficientes en puntos y verificar con un cliente.
3. Fijar un corte según aprobación, mora y margen.

**Práctica:** Construir una scorecard de cinco variables y presentar tres cortes con su efecto en el negocio.

**Error típico:** Aceptar un coeficiente con signo contrario al WoE.

**Antes conviene:** 7.3 Regresión logística; 7.10 Calibración de probabilidades.

**Lecturas:** Siddiqi, Intelligent Credit Scoring (2.ª ed.); Baesens, Roesch y Scheule, Credit Risk Analytics; Thomas, Crook y Edelman, Credit Scoring and Its Applications.

### [7.14 Modelos de LGD y EAD](../07-aprendizaje-automatico/07-14-modelos-de-lgd-y-ead/)

**Cubre:** LGD: recuperos descontados, tasa de descuento, costos de cobranza, garantías, operaciones aún abiertas y curas. Distribución bimodal y modelos: dos etapas, regresión beta, fraccional y árboles; métricas adecuadas. LGD en desaceleración (downturn). EAD y factor de conversión de crédito (CCF) en líneas revolventes: definiciones, ventanas y valores fuera de 0 a 1. Ejemplo de LGD de un crédito con flujos de recupero.

**Al terminar:**

1. Calcular la LGD de un crédito con flujos, costos y descuento.
2. Elegir un modelo para una distribución bimodal.
3. Estimar un factor de conversión en líneas revolventes.

**Práctica:** Modelar la LGD en dos etapas y compararla con el promedio histórico por garantía.

**Error típico:** Dejar fuera los casos aún en recuperación, que suelen ser los peores.

**Antes conviene:** 7.1 Sesgo-varianza y validación cruzada; 3.5 Modelos lineales generalizados.

**Lecturas:** Baesens, Roesch y Scheule, Credit Risk Analytics; Bellini, IFRS 9 and CECL Credit Risk Modelling and Validation; Marco de Basilea, enfoque IRB (CRE30 a CRE36).

### [7.15 k-NN, Naive Bayes y análisis discriminante](../07-aprendizaje-automatico/07-15-k-nn-naive-bayes-y-analisis-discriminante/)

**Cubre:** Clasificador de Bayes como referencia; k vecinos, distancia, escalado y maldición de la dimensión; Naive Bayes gaussiano y multinomial, suavizado y probabilidades extremas; análisis discriminante lineal y cuadrático; relación entre LDA y logística; modelos generativos frente a discriminativos.

**Al terminar:**

1. Calcular Naive Bayes a mano con suavizado.
2. Derivar la frontera de LDA.
3. Usarlos como línea base y saber cuándo ganan.

**Práctica:** Comparar los tres con una logística en muestras de 50, 500 y 5000 casos.

**Error típico:** Tomar como PD las probabilidades de Naive Bayes sin calibrarlas.

**Antes conviene:** 2.4 Probabilidad condicional y teorema de Bayes; 7.3 Regresión logística.

**Lecturas:** Hastie, Tibshirani y Friedman, The Elements of Statistical Learning.

### [7.16 Splines y modelos aditivos: GAM y EBM](../07-aprendizaje-automatico/07-16-splines-y-modelos-aditivos-gam-y-ebm/)

**Cubre:** Polinomios por tramos, splines cúbicos y naturales; bases B y penalización de la curvatura; grados de libertad efectivos; modelos aditivos generalizados y su ajuste; interacciones suaves; Explainable Boosting Machine; lectura de las curvas; precisión e interpretabilidad frente a boosting.

**Al terminar:**

1. Construir una base de splines.
2. Elegir la suavidad con validación cruzada generalizada o REML.
3. Presentar las curvas de un GAM a un comité.

**Práctica:** Ajustar una PD con GAM y EBM y compararlos con la logística con WoE y con LightGBM.

**Error típico:** Interpretar las curvas donde casi no hay datos.

**Antes conviene:** 7.2 Regresión regularizada: Ridge, Lasso y Elastic Net; 7.12 Interpretabilidad con SHAP.

**Lecturas:** Wood, Generalized Additive Models (ya está en tu cuaderno).

### [7.17 Visualización de alta dimensión: t-SNE y UMAP](../07-aprendizaje-automatico/07-17-visualizacion-de-alta-dimension-t-sne-y-umap/)

**Cubre:** Reducción lineal frente a no lineal; variedades; t-SNE: afinidades, perplejidad y divergencia KL; UMAP: vecinos y distancia mínima; qué se conserva y qué no; semillas y estabilidad; PCA previo; uso para explorar embeddings y revisar segmentaciones.

**Al terminar:**

1. Explicar qué optimiza t-SNE.
2. Mostrar cómo cambian los mapas con sus parámetros.
3. Decir qué conclusiones no permite el gráfico.

**Práctica:** Proyectar 5000 clientes con tres perplejidades y tres semillas y anotar qué patrón persiste.

**Error típico:** Medir distancias o tamaños entre grupos en un mapa t-SNE.

**Antes conviene:** 1.7 Descomposición SVD y PCA; 7.8 Clustering: k-means, DBSCAN y jerárquico.

**Lecturas:** Van der Maaten y Hinton, Visualizing Data using t-SNE (2008).

### [7.18 Detección de anomalías: Isolation Forest y LOF](../07-aprendizaje-automatico/07-18-deteccion-de-anomalias-isolation-forest-y-lof/)

**Cubre:** Tipos de anomalía; métodos por distancia, densidad (LOF), aislamiento, frontera (One-Class SVM) y reconstrucción; contaminación y umbral; evaluación con pocas etiquetas y precisión en los primeros casos; explicación de alertas; retroalimentación de analistas; relación con fraude y mantenimiento.

**Al terminar:**

1. Explicar por qué una anomalía se aísla con pocos cortes.
2. Fijar el umbral según la capacidad de revisión.
3. Evaluar sin etiquetas completas.

**Práctica:** Detectar consumos anómalos y medir cuántas de las 50 primeras alertas son útiles.

**Error típico:** Llamar fraude a todo lo raro.

**Antes conviene:** 6.3 Detección y tratamiento de atípicos; 7.8 Clustering: k-means, DBSCAN y jerárquico.

**Lecturas:** Aggarwal, Outlier Analysis.

### [7.19 Sistemas de recomendación](../07-aprendizaje-automatico/07-19-sistemas-de-recomendacion/)

**Cubre:** Contenido, filtrado colaborativo por vecinos y factorización de matrices; retroalimentación implícita; arranque en frío; modelos de dos torres y reordenamiento; reglas de asociación; métricas NDCG, MAP y cobertura; sesgo de exposición; evaluación fuera de línea y en vivo.

**Al terminar:**

1. Factorizar una matriz pequeña con descenso.
2. Calcular NDCG a mano.
3. Plantear el arranque en frío.

**Práctica:** Recomendar el siguiente producto financiero con datos implícitos y compararlo con «el más vendido».

**Error típico:** Evaluar solo con lo que ya se mostró.

**Antes conviene:** 1.7 Descomposición SVD y PCA; 7.9 Métricas de clasificación y regresión.

**Lecturas:** Aggarwal, Recommender Systems: The Textbook.

### [7.20 Predicción conforme: intervalos con garantía](../07-aprendizaje-automatico/07-20-prediccion-conforme-intervalos-con-garantia/)

**Cubre:** Intercambiabilidad y cobertura marginal; método dividido y su demostración; puntuaciones para regresión y clasificación; regresión cuantílica conforme; versiones Jackknife+ y por grupos; cobertura condicional; datos temporales y cambio de distribución; uso para derivar casos a revisión.

**Al terminar:**

1. Programar el método dividido en diez líneas.
2. Probar por qué la cobertura es al menos 1 − α.
3. Decir qué se pierde con datos temporales.

**Práctica:** Poner intervalos de 90 % a un modelo de tiempo de ciclo y verificar la cobertura por turno.

**Error típico:** Prometer 90 % en cada subgrupo cuando la garantía es global.

**Antes conviene:** 3.2 Intervalos de confianza; 7.10 Calibración de probabilidades.

**Lecturas:** Angelopoulos y Bates, A Gentle Introduction to Conformal Prediction (2021).

### [7.21 Aprendizaje por refuerzo: MDP, Q-learning y políticas](../07-aprendizaje-automatico/07-21-aprendizaje-por-refuerzo-mdp-q-learning-y-politicas/)

**Cubre:** Proceso de decisión de Markov, política y función de valor; ecuaciones de Bellman; iteración de valor y de política; Monte Carlo y diferencias temporales; SARSA y Q-learning; aproximación de funciones y DQN; gradiente de política y actor-crítico; evaluación fuera de línea y seguridad.

**Al terminar:**

1. Resolver un MDP de tres estados a mano.
2. Programar Q-learning.
3. Reconocer cuándo basta un bandit o una regla.

**Práctica:** Aprender una política de mantenimiento con costos de falla y de parada y compararla con un umbral fijo.

**Error típico:** Entrenar en un simulador irreal y confiar en la política.

**Antes conviene:** 2.7 Cadenas de Markov; 5.14 Decisión bayesiana y bandits.

**Lecturas:** Sutton y Barto, Reinforcement Learning: An Introduction (2.ª ed.).

### [7.22 Equidad algorítmica y sesgo en modelos](../07-aprendizaje-automatico/07-22-equidad-algoritmica-y-sesgo-en-modelos/)

**Cubre:** Fuentes de sesgo en los datos y en el proceso; paridad demográfica, igualdad de oportunidades y calibración por grupo; resultado de imposibilidad; proxies de atributos protegidos; mitigación antes, durante y después del modelo; impacto dispar; documentación y revisión humana; marco normativo por verificar.

**Al terminar:**

1. Calcular tres métricas de equidad y explicar su conflicto.
2. Detectar una variable proxy.
3. Proponer una mitigación con su costo.

**Práctica:** Auditar un modelo de crédito por sexo y edad y redactar un hallazgo con recomendación.

**Error típico:** Quitar el atributo protegido y dar el problema por resuelto.

**Antes conviene:** 7.12 Interpretabilidad con SHAP; 13.9 Gobierno y riesgo de modelos.

**Lecturas:** Barocas, Hardt y Narayanan, Fairness and Machine Learning; O'Neil, Weapons of Math Destruction (en tu cuaderno 13).

### [7.23 Score de comportamiento con variables de uso y pago](../07-aprendizaje-automatico/07-23-score-de-comportamiento-con-variables-de-uso-y-pago/)

**Cubre:** Qué cambia frente al score de admisión: cliente vigente, observación mensual y varios meses por cliente; variables de uso, pago, atraso, antigüedad y buró en ventanas de 3, 6 y 12 meses; nivel, tendencia y recencia; solapamiento de ventanas y errores por cliente; segmentos por producto y atraso; usos: líneas, renovación, preaprobados, cobranza y provisión.

**Al terminar:**

1. Armar una base panel con fecha de observación y ventanas sin fuga.
2. Resumir el comportamiento en nivel, tendencia y recencia.
3. Validar por cliente y por fecha a la vez.

**Práctica:** Armar un score de comportamiento con 24 meses simulados y comparar su Gini con el del score de admisión según la antigüedad del cliente.

**Error típico:** Tratar los 12 meses de un mismo cliente como 12 casos independientes.

**Antes conviene:** 7.13 Scorecard de crédito: de la logística al puntaje; 6.9 Fuga de datos y partición train/valid/test; 3.7 Bootstrap y remuestreo.

**Lecturas:** Thomas, Crook y Edelman, Credit Scoring and Its Applications; Siddiqi, Intelligent Credit Scoring.

### [7.24 Rating de empresas y carteras con pocos defaults](../07-aprendizaje-automatico/07-24-rating-de-empresas-y-carteras-con-pocos-defaults/)

**Cubre:** Qué cambia frente a personas: estados financieros, grupo económico, sector y criterio del analista; razones financieras y Z de Altman; modelo estructural de Merton; cuestionario cualitativo y ajustes con reglas; escala maestra; financiamiento especializado y categorías de supervisión; pocos defaults: Pluto y Tasche, enfoque bayesiano y datos externos; migraciones.

**Al terminar:**

1. Calcular la distancia al default de una empresa con el modelo de Merton.
2. Estimar una PD prudente para un grado sin defaults.
3. Construir y probar una escala maestra.

**Práctica:** Dar una PD a siete grados de una cartera de 800 empresas con nueve defaults, y explicar la del grado que no tuvo ninguno.

**Error típico:** Poner PD cero a un grado porque nunca tuvo un default.

**Antes conviene:** 5.2 Priors conjugados; 3.5 Modelos lineales generalizados; 2.7 Cadenas de Markov.

**Lecturas:** Pluto y Tasche, Estimating Probabilities of Default for Low Default Portfolios (2005); Altman, Financial Ratios, Discriminant Analysis and the Prediction of Corporate Bankruptcy (1968); Löffler y Posch, Credit Risk Modeling Using Excel and VBA.

## 08 Aprendizaje Profundo

### [8.1 Perceptrón multicapa y retropropagación](../08-aprendizaje-profundo/08-01-perceptron-multicapa-y-retropropagacion/)

**Cubre:** Neurona, capas y no linealidad; paso hacia adelante; función de pérdida; retropropagación como regla de la cadena en un grafo; formas de las matrices; aproximación universal y sus límites; entrenamiento por minilotes; comprobación de gradientes.

**Al terminar:**

1. Hacer un paso completo a mano en una red 2-2-1.
2. Escribir las ecuaciones matriciales con sus dimensiones.
3. Programar la red solo con NumPy.

**Práctica:** Entrenar una red de una capa oculta en NumPy para un problema no lineal y verificar sus gradientes.

**Error típico:** Programar sin comprobar dimensiones ni gradientes.

### [8.2 Funciones de activación e inicialización de pesos](../08-aprendizaje-profundo/08-02-funciones-de-activacion-e-inicializacion-de-pesos/)

**Cubre:** Sigmoide, tanh, ReLU, GELU y softmax; saturación, neuronas muertas y gradientes que se desvanecen o explotan; varianza de las señales entre capas; inicialización de Xavier y de He con su derivación; relación con normalización y conexiones residuales.

**Al terminar:**

1. Derivar la varianza de Xavier y de He.
2. Diagnosticar capas saturadas con histogramas.
3. Elegir activación e inicialización por arquitectura.

**Práctica:** Medir la varianza de activaciones en 20 capas con tres inicializaciones.

**Error típico:** Inicializar todos los pesos con el mismo valor.

### [8.3 Optimizadores: SGD, momentum y Adam](../08-aprendizaje-profundo/08-03-optimizadores-sgd-momentum-y-adam/)

**Cubre:** SGD y ruido del minilote; momentum y Nesterov; AdaGrad, RMSProp, Adam y AdamW; corrección de sesgo; tasa de aprendizaje, calentamiento y decaimiento; tamaño de lote; recorte de gradiente; mínimos planos y generalización.

**Al terminar:**

1. Derivar la corrección de sesgo de Adam.
2. Hallar la tasa de aprendizaje con una prueba de rango.
3. Diferenciar L2 de weight decay en Adam.

**Práctica:** Comparar cuatro optimizadores en el mismo problema con su tasa ajustada, no con la de fábrica.

**Error típico:** Cambiar de optimizador antes de ajustar la tasa de aprendizaje.

### [8.4 Regularización: dropout y batch normalization](../08-aprendizaje-profundo/08-04-regularizacion-dropout-y-batch-normalization/)

**Cubre:** Sobreajuste en redes; dropout y su lectura como ensamble; batch, layer y RMS norm; modo entrenamiento y evaluación; weight decay, parada temprana y aumento de datos; suavizado de etiquetas; mixup; orden de las capas.

**Al terminar:**

1. Explicar qué cambia entre entrenar y evaluar.
2. Elegir la normalización según lote y arquitectura.
3. Atribuir la mejora a cada técnica con ablación.

**Práctica:** Hacer una ablación de dropout, weight decay y aumento de datos y presentar la tabla.

**Error típico:** Olvidar model.eval() al medir.

### [8.5 Redes convolucionales](../08-aprendizaje-profundo/08-05-redes-convolucionales/)

**Cubre:** Convolución, relleno, paso y canales; campo receptivo; parámetros frente a capas densas; agrupación; equivarianza; conteo de parámetros; bloque convolucional moderno; convoluciones 1D para señales; interpretación con mapas de calor.

**Al terminar:**

1. Calcular tamaño de salida, parámetros y campo receptivo.
2. Convolucionar a mano una matriz 5×5.
3. Usar una red 1D en una señal de vibración.

**Práctica:** Clasificar imágenes de clínker o señales de rodamientos con una red pequeña y revisar sus errores.

**Error típico:** Partir al azar imágenes de la misma muestra entre entrenamiento y prueba.

### [8.6 Redes recurrentes: LSTM y GRU](../08-aprendizaje-profundo/08-06-redes-recurrentes-lstm-y-gru/)

**Cubre:** Recurrencia y retropropagación en el tiempo; gradientes que se desvanecen; compuertas de LSTM y GRU con sus ecuaciones; bidireccionales y apiladas; secuencia a secuencia; truncamiento; relleno y máscaras; cuándo usar convoluciones temporales o Transformers.

**Al terminar:**

1. Seguir una celda LSTM con números.
2. Contar sus parámetros.
3. Preparar lotes de secuencias con máscara.

**Práctica:** Predecir la temperatura de un horno con GRU y compararla con un modelo de rezagos.

**Error típico:** Filtrar el futuro al construir las ventanas.

### [8.7 Atención y Transformers](../08-aprendizaje-profundo/08-07-atencion-y-transformers/)

**Cubre:** Consulta, clave y valor; producto punto escalado y por qué se divide entre √d; máscara causal y múltiples cabezas; codificación posicional; bloque Transformer; codificador, decodificador y ambos; costo cuadrático y variantes eficientes; lectura de los pesos de atención.

**Al terminar:**

1. Calcular una atención con tres tokens a mano.
2. Contar los parámetros de un bloque.
3. Explicar cada componente y qué pasa si se quita.

**Práctica:** Programar un bloque de atención con máscara causal y entrenarlo en un corpus pequeño.

**Error típico:** Tomar los pesos de atención como explicación del modelo.

### [8.8 Autoencoders](../08-aprendizaje-profundo/08-08-autoencoders/)

**Cubre:** Codificador, cuello de botella y reconstrucción; relación con PCA; versiones con ruido, dispersas y convolucionales; autoencoder variacional: ELBO y truco de reparametrización; detección de anomalías por error de reconstrucción; compresión y limpieza de señales.

**Al terminar:**

1. Mostrar que el caso lineal recupera el subespacio de PCA.
2. Fijar un umbral de reconstrucción.
3. Derivar la pérdida del variacional.

**Práctica:** Detectar operación anómala de un equipo con un autoencoder entrenado solo con datos normales.

**Error típico:** Usar un cuello de botella tan grande que copia la entrada.

### [8.9 Transfer learning y fine-tuning](../08-aprendizaje-profundo/08-09-transfer-learning-y-fine-tuning/)

**Cubre:** Extracción de características y ajuste fino; congelar y descongelar por etapas; tasas por capa; datos pequeños y cambio de dominio; olvido catastrófico; adaptadores; evaluación honesta frente a entrenar desde cero; licencias y sesgos del modelo base.

**Al terminar:**

1. Elegir qué capas congelar según datos y parecido.
2. Ajustar un modelo con pocos ejemplos.
3. Comparar con una línea base simple.

**Práctica:** Afinar un modelo de imágenes con 500 fotos propias y medir la ganancia al descongelar.

**Error típico:** Usar una tasa de aprendizaje alta que borra lo aprendido.

### [8.10 Entrenamiento en la práctica con PyTorch](../08-aprendizaje-profundo/08-10-entrenamiento-en-la-practica-con-pytorch/)

**Cubre:** Tensores, autograd y módulos; Dataset y DataLoader; bucle de entrenamiento y validación; GPU y precisión mixta; acumulación de gradientes; puntos de control y semillas; depuración: sobreajustar un lote, curvas y normas del gradiente; entrenamiento distribuido; exportación.

**Al terminar:**

1. Escribir un bucle completo sin copiarlo.
2. Diagnosticar una pérdida que no baja con una lista ordenada.
3. Hacer reproducible un entrenamiento.

**Práctica:** Construir una plantilla propia de entrenamiento con registro, puntos de control y parada temprana.

**Error típico:** Lanzar el entrenamiento largo sin probar antes que el modelo sobreajusta un lote.

**Antes conviene:** 8.1 Perceptrón multicapa y retropropagación; 8.3 Optimizadores: SGD, momentum y Adam.

**Lecturas:** Stevens, Antiga y Viehmann, Deep Learning with PyTorch.

### [8.11 Arquitecturas visuales: ResNet, detección y segmentación](../08-aprendizaje-profundo/08-11-arquitecturas-visuales-resnet-deteccion-y-segmentacion/)

**Cubre:** De LeNet a ResNet, EfficientNet y Vision Transformer; conexiones residuales; detección en una y dos etapas, anclas, IoU y supresión de no máximos; segmentación con U-Net; métricas mAP y Dice; etiquetado; inferencia en el borde.

**Al terminar:**

1. Explicar por qué las conexiones residuales ayudan.
2. Calcular IoU y precisión media.
3. Elegir arquitectura según tarea y equipo.

**Práctica:** Segmentar fases de clínker en micrografías o detectar rocas en una faja con un modelo preentrenado.

**Error típico:** Medir con imágenes casi iguales a las de entrenamiento.

**Antes conviene:** 8.5 Redes convolucionales; 8.9 Transfer learning y fine-tuning.

**Lecturas:** Prince, Understanding Deep Learning (ya está en tu cuaderno).

### [8.12 Embeddings y aprendizaje autosupervisado](../08-aprendizaje-profundo/08-12-embeddings-y-aprendizaje-autosupervisado/)

**Cubre:** Representaciones densas; word2vec y muestreo negativo; embeddings de categorías en datos tabulares; aprendizaje contrastivo, InfoNCE y CLIP; tareas de pretexto; evaluación por vecinos y sonda lineal; redes para tablas frente a boosting; uso en búsqueda y segmentación.

**Al terminar:**

1. Derivar la pérdida contrastiva.
2. Entrenar embeddings de una variable de alta cardinalidad.
3. Evaluar un embedding sin mirar solo el dibujo.

**Práctica:** Aprender embeddings de comercios desde secuencias de compras y usarlos en un modelo de riesgo.

**Error típico:** Comparar vectores de modelos distintos.

**Antes conviene:** 8.7 Atención y Transformers; 6.4 Codificación de variables categóricas.

**Lecturas:** Goodfellow, Bengio y Courville, Deep Learning; Tomczak, Deep Generative Modeling (ya está en tu cuaderno).

### [8.13 Preentrenamiento de lenguaje: BERT, GPT y T5](../08-aprendizaje-profundo/08-13-preentrenamiento-de-lenguaje-bert-gpt-y-t5/)

**Cubre:** Tokenización por subpalabras; objetivo enmascarado, causal y de texto a texto; datos y limpieza; leyes de escala; arquitecturas de codificador, decodificador y mixtas; ajuste por instrucciones; decodificación: temperatura, top-p y búsqueda en haz; perplejidad; elección para clasificar, extraer o generar.

**Al terminar:**

1. Explicar qué aprende cada objetivo.
2. Construir un tokenizador BPE pequeño.
3. Elegir la familia según la tarea.

**Práctica:** Entrenar un GPT mínimo de caracteres y seguir su perplejidad.

**Error típico:** Usar un modelo generativo enorme para una clasificación que resuelve un codificador pequeño.

**Antes conviene:** 8.7 Atención y Transformers; 14.1 Fundamentos de LLM y diseño de prompts.

**Lecturas:** Raschka, Build a Large Language Model (From Scratch).

### [8.14 Modelos generativos: GAN, VAE y difusión](../08-aprendizaje-profundo/08-14-modelos-generativos-gan-vae-y-difusion/)

**Cubre:** Qué es modelar una distribución; VAE y su cota; juego de la GAN, colapso de modos y Wasserstein; difusión: proceso directo, inverso y predicción del ruido; guía sin clasificador; difusión latente; evaluación con FID; datos tabulares sintéticos y privacidad.

**Al terminar:**

1. Derivar la pérdida simplificada de difusión.
2. Comparar las tres familias en calidad, diversidad y costo.
3. Evaluar datos sintéticos por utilidad y privacidad.

**Práctica:** Generar datos sintéticos de clientes y medir si un modelo entrenado con ellos sirve en datos reales.

**Error típico:** Dar por anónimos los datos sintéticos sin probar la fuga.

**Antes conviene:** 8.8 Autoencoders; 2.10 Teoría de la información: entropía, KL e información mutua.

**Lecturas:** Tomczak, Deep Generative Modeling (ya está en tu cuaderno).

### [8.15 Redes neuronales sobre grafos](../08-aprendizaje-profundo/08-15-redes-neuronales-sobre-grafos/)

**Cubre:** Grafos, matriz de adyacencia y centralidades; paso de mensajes; GCN, GraphSAGE y atención; tareas de nodo, arista y grafo; sobresuavizado; muestreo en grafos grandes; partición sin fuga; aplicaciones: redes de fraude, grupos económicos, cadenas de suministro.

**Al terminar:**

1. Ejecutar un paso de mensajes a mano.
2. Partir un grafo sin fuga.
3. Comparar contra variables de grafo con boosting.

**Práctica:** Detectar cuentas sospechosas en una red de transferencias y medir el aporte del grafo.

**Error típico:** Usar una red de grafos sin probar primero centralidades simples.

**Antes conviene:** 8.1 Perceptrón multicapa y retropropagación; 1.6 Autovalores, autovectores y diagonalización.

**Lecturas:** W. Hamilton, Graph Representation Learning.

### [8.16 Modelos híbridos: física, datos y redes informadas](../08-aprendizaje-profundo/08-16-modelos-hibridos-fisica-datos-y-redes-informadas/)

**Cubre:** Caja blanca, gris y negra; balances de masa y energía como restricción; modelo físico con corrección aprendida del residuo; parámetros físicos estimados con datos; redes informadas por la física: pérdida de datos, de ecuación y de frontera; restricciones de monotonía; extrapolación; identificación de sistemas; cuándo basta la ecuación; gemelo digital.

**Al terminar:**

1. Corregir un modelo físico con un modelo del residuo.
2. Escribir la pérdida de una red informada por una ecuación de balance.
3. Probar un modelo fuera del rango de entrenamiento.

**Práctica:** Modelar la potencia de un molino con la ley de Bond, con boosting y con un híbrido, y comparar los tres con un mineral más duro que todos los vistos.

**Error típico:** Confiar en un modelo solo de datos para condiciones que la planta nunca tuvo.

**Casos reales:**

- KHD combinó ecuaciones y datos para una prensa de rodillos: el error del modelo pasó de 3,47 % a 0,38 %. [Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa o su proveedor.
- En Siggenthal (Suiza), Holcim usa un gemelo digital que combina física y datos, con explicaciones SHAP: entre 150 y 200 kJ menos por kg de clínker. [Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa o su proveedor.

**Antes conviene:** 8.1 Perceptrón multicapa y retropropagación; 12.4 Optimización de molienda y consumo energético; 7.6 Gradient Boosting: XGBoost, LightGBM y CatBoost.

**Lecturas:** Brunton y Kutz, Data-Driven Science and Engineering; Raissi, Perdikaris y Karniadakis, Physics-Informed Neural Networks (2019).

## 09 Series de Tiempo y Forecasting

### [9.1 Componentes, estacionariedad y raíz unitaria](../09-series-de-tiempo-y-forecasting/09-01-componentes-estacionariedad-y-raiz-unitaria/)

**Cubre:** Tendencia, estacionalidad, ciclo y ruido; descomposición clásica y STL; estacionariedad débil y estricta; raíz unitaria y paseo aleatorio; pruebas ADF y KPSS y su lectura conjunta; diferenciación; cambios estructurales; regresión espuria; transformaciones de varianza.

**Al terminar:**

1. Distinguir tendencia determinista de estocástica.
2. Combinar ADF y KPSS para concluir.
3. Decidir cuántas diferencias aplicar.

**Práctica:** Analizar la tasa de morosidad mensual del sistema y documentar quiebres, estacionalidad y raíz unitaria.

**Error típico:** Aplicar pruebas de raíz unitaria sin mirar quiebres.

### [9.2 Autocorrelación: ACF y PACF](../09-series-de-tiempo-y-forecasting/09-02-autocorrelacion-acf-y-pacf/)

**Cubre:** Autocovarianza y autocorrelación; ACF y PACF teóricas de AR, MA y ARMA; bandas de confianza; Ljung-Box; autocorrelación en residuos; correlación cruzada y preblanqueo; efecto sobre los errores estándar.

**Al terminar:**

1. Derivar la ACF de un AR(1) y un MA(1).
2. Proponer un modelo desde los gráficos.
3. Verificar que los residuos son ruido.

**Práctica:** Simular cuatro procesos, ocultar sus nombres e identificarlos por ACF y PACF.

**Error típico:** Leer la correlación cruzada entre dos series con tendencia.

### [9.3 ARIMA y SARIMA](../09-series-de-tiempo-y-forecasting/09-03-arima-y-sarima/)

**Cubre:** Modelos AR, MA y ARIMA; operador de rezago; causalidad e invertibilidad; estacionales; metodología Box-Jenkins; estimación por verosimilitud; selección con AICc; pronóstico e intervalos; diagnóstico; selección automática y sus riesgos.

**Al terminar:**

1. Escribir un SARIMA con el operador de rezago.
2. Pronosticar un AR(1) a mano con su intervalo.
3. Diagnosticar y corregir residuos con patrón.

**Práctica:** Pronosticar despachos de cemento con SARIMA y compararlo con el ingenuo estacional.

**Error típico:** Sobrediferenciar la serie.

### [9.4 Suavizamiento exponencial (ETS)](../09-series-de-tiempo-y-forecasting/09-04-suavizamiento-exponencial-ets/)

**Cubre:** Suavizado simple, de Holt y de Holt-Winters; tendencia amortiguada; familia ETS y su forma de espacio de estados; estacionalidad aditiva y multiplicativa; estimación, selección e intervalos; relación con ARIMA; método Theta; combinación de pronósticos.

**Al terminar:**

1. Actualizar Holt-Winters a mano por tres periodos.
2. Elegir entre forma aditiva y multiplicativa.
3. Explicar por qué amortiguar la tendencia mejora.

**Práctica:** Pronosticar 100 series de repuestos con ETS automático y revisar las diez peores.

**Error típico:** Usar estacionalidad multiplicativa con ceros en la serie.

### [9.5 Modelos con variables exógenas](../09-series-de-tiempo-y-forecasting/09-05-modelos-con-variables-exogenas/)

**Cubre:** Regresión con errores ARIMA; rezagos distribuidos y función de transferencia; variables de calendario e intervenciones; exógenas conocidas y por pronosticar; causalidad de Granger y sus límites; escenarios condicionales; cointegración como advertencia; regularización.

**Al terminar:**

1. Separar exógenas conocidas de las inciertas.
2. Modelar una intervención con variable escalón.
3. Construir un pronóstico condicional a escenarios.

**Práctica:** Pronosticar demanda eléctrica con temperatura y feriados, y repetirlo con temperatura pronosticada.

**Error típico:** Evaluar con los valores reales futuros de la exógena.

### [9.6 Validación temporal y backtesting](../09-series-de-tiempo-y-forecasting/09-06-validacion-temporal-y-backtesting/)

**Cubre:** Origen móvil con ventana creciente o deslizante; horizonte y frecuencia de reentrenamiento; hueco entre entrenamiento y prueba; líneas base ingenuas; MAE, RMSE, MASE y pinball; prueba de Diebold-Mariano; evaluación por horizonte y por segmento.

**Al terminar:**

1. Diseñar un backtesting que imite la producción.
2. Calcular MASE e interpretarlo.
3. Comparar dos modelos con Diebold-Mariano.

**Práctica:** Construir un backtesting de 12 orígenes con tres modelos y graficar el error por horizonte.

**Error típico:** Validar con particiones aleatorias.

### [9.7 Forecasting con ML: rezagos y ventanas](../09-series-de-tiempo-y-forecasting/09-07-forecasting-con-ml-rezagos-y-ventanas/)

**Cubre:** De serie a tabla: rezagos, ventanas, calendario y escalado por serie; estrategia recursiva, directa y múltiple; modelos globales; tendencia en árboles y cómo tratarla; fuga en ventanas; intervalos con cuantiles o conformes; importancia de variables.

**Al terminar:**

1. Construir rezagos válidos para cada horizonte.
2. Elegir entre recursiva y directa.
3. Entrenar un modelo global para muchas series.

**Práctica:** Pronosticar 28 días de demanda con LightGBM global y compararlo con ETS serie por serie.

**Error típico:** Usar un rezago más corto que el horizonte.

### [9.8 Deep learning para series de tiempo](../09-series-de-tiempo-y-forecasting/09-08-deep-learning-para-series-de-tiempo/)

**Cubre:** Ventanas y normalización; MLP, redes temporales convolucionales, DeepAR, N-BEATS, N-HiTS, TFT y PatchTST; salida probabilística; covariables; cantidad de series necesaria; evaluación frente a métodos simples; costo y mantenimiento.

**Al terminar:**

1. Elegir arquitectura según datos y horizonte.
2. Entrenar con salida por cuantiles.
3. Mostrar si supera a ETS y LightGBM.

**Práctica:** Comparar N-HiTS, LightGBM y ETS con el mismo backtesting.

**Error típico:** Adoptar una red porque ganó en un conjunto público.

### [9.9 Pronóstico jerárquico y probabilístico](../09-series-de-tiempo-y-forecasting/09-09-pronostico-jerarquico-y-probabilistico/)

**Cubre:** Pronóstico por cuantiles y densidad; pinball y CRPS; calibración y nitidez; jerarquías y agrupaciones; enfoques ascendente, descendente y MinT; coherencia de medias y de distribuciones; uso en inventarios y presupuesto.

**Al terminar:**

1. Calcular la pérdida pinball a mano.
2. Reconciliar una jerarquía de dos niveles.
3. Elegir el cuantil según el costo de faltar o sobrar.

**Práctica:** Reconciliar ventas por planta, región y país y medir quién gana y quién pierde precisión.

**Error típico:** Sumar cuantiles de las partes para obtener el del total.

### [9.10 Detección de anomalías en series](../09-series-de-tiempo-y-forecasting/09-10-deteccion-de-anomalias-en-series/)

**Cubre:** Anomalías puntuales, contextuales y de tramo; residuos de un modelo; límites adaptativos; CUSUM y EWMA; detección de cambios (PELT y bayesiana); matriz de perfiles; métodos multivariados; alarmas, retraso de detección y falsos positivos; atención de eventos.

**Al terminar:**

1. Elegir el método según el tipo de anomalía.
2. Medir retraso y falsas alarmas.
3. Separar cambio de nivel de valor aislado.

**Práctica:** Detectar cambios de régimen en un molino y contrastar con el registro de operación.

**Error típico:** Usar un umbral fijo en una serie estacional.

### [9.11 PD point-in-time, through-the-cycle y escenarios macro](../09-series-de-tiempo-y-forecasting/09-11-pd-point-in-time-through-the-cycle-y-escenarios-macro/)

**Cubre:** Diferencia entre PD point-in-time y through-the-cycle, y para qué se usa cada una. Series de tasas de default y variables macro: transformación logit, rezagos, estacionariedad, regresión espuria y muestras cortas. Modelos satélite, coherencia de signos y selección de variables. Escenarios base, adverso y favorable, ponderación y pruebas de estrés. Paso de TTC a PIT con el factor de Vasicek. Ejemplo de ajuste de una PD ante un escenario.

**Al terminar:**

1. Pasar una PD a través del ciclo a una puntual con el factor de Vasicek.
2. Construir un modelo satélite con signos coherentes.
3. Ponderar escenarios y explicar por qué no basta el escenario medio.

**Práctica:** Proyectar la PD de una cartera en tres escenarios y calcular la ponderada.

**Error típico:** Ajustar un modelo macro con 20 trimestres y ocho variables.

**Antes conviene:** 9.5 Modelos con variables exógenas; 9.6 Validación temporal y backtesting.

**Lecturas:** Bellini, IFRS 9 and CECL Credit Risk Modelling and Validation; Baesens, Roesch y Scheule, Credit Risk Analytics.

### [9.12 Modelos VAR, cointegración y corrección de errores](../09-series-de-tiempo-y-forecasting/09-12-modelos-var-cointegracion-y-correccion-de-errores/)

**Cubre:** VAR y su estabilidad; elección de rezagos; impulso-respuesta, descomposición de varianza e identificación; causalidad de Granger; raíces unitarias conjuntas; cointegración con Engle-Granger y Johansen; modelo de corrección de errores; pronóstico multivariado; VAR bayesiano.

**Al terminar:**

1. Interpretar una función impulso-respuesta.
2. Probar cointegración y escribir el modelo de corrección.
3. Explicar el orden de identificación.

**Práctica:** Relacionar tasa de política, tipo de cambio y morosidad con un VAR y graficar respuestas.

**Error típico:** Diferenciar series cointegradas y perder la relación de largo plazo.

**Antes conviene:** 9.1 Componentes, estacionariedad y raíz unitaria; 9.5 Modelos con variables exógenas.

**Lecturas:** Hamilton, Time Series Analysis (ya está en tu cuaderno); Lütkepohl, New Introduction to Multiple Time Series Analysis.

### [9.13 Volatilidad: ARCH y GARCH](../09-series-de-tiempo-y-forecasting/09-13-volatilidad-arch-y-garch/)

**Cubre:** Hechos estilizados de los rendimientos; ARCH y GARCH(1,1), persistencia y varianza de largo plazo; estimación por verosimilitud con normal y t; asimetría con GJR y EGARCH; EWMA; volatilidad realizada; pronóstico de volatilidad y VaR condicional; correlación dinámica.

**Al terminar:**

1. Derivar la varianza incondicional.
2. Pronosticar volatilidad a varios días.
3. Validar un VaR con pruebas de Kupiec y Christoffersen.

**Práctica:** Estimar un GARCH del tipo de cambio sol-dólar y comparar su VaR con el histórico.

**Error típico:** Escalar la volatilidad con la raíz del tiempo cuando hay persistencia.

**Antes conviene:** 9.3 ARIMA y SARIMA; 10.8 Medidas de riesgo: VaR y CVaR.

**Lecturas:** Tsay, Analysis of Financial Time Series.

### [9.14 Análisis espectral y estacionalidad múltiple](../09-series-de-tiempo-y-forecasting/09-14-analisis-espectral-y-estacionalidad-multiple/)

**Cubre:** Series como suma de senos; transformada discreta de Fourier; periodograma, fuga espectral y ventanas; densidad espectral y su vínculo con la autocovarianza; filtros; estacionalidades diaria, semanal y anual con términos de Fourier; MSTL y TBATS; onditas; vibraciones.

**Al terminar:**

1. Leer un periodograma y nombrar los periodos.
2. Modelar dos estacionalidades con Fourier.
3. Reconocer aliasing y fijar la frecuencia de muestreo.

**Práctica:** Hallar la frecuencia de falla de un rodamiento o los ciclos de una demanda horaria.

**Error típico:** Interpretar picos de una serie con tendencia sin quitarla.

**Antes conviene:** 9.1 Componentes, estacionariedad y raíz unitaria; 1.4 Espacios con producto interno y ortogonalidad.

**Lecturas:** Shumway y Stoffer, Time Series Analysis and Its Applications.

### [9.15 Modelos fundacionales para series de tiempo](../09-series-de-tiempo-y-forecasting/09-15-modelos-fundacionales-para-series-de-tiempo/)

**Cubre:** Preentrenamiento en muchas series; familias TimeGPT, Chronos, TimesFM, Moirai y Lag-Llama; uso sin ajuste y con ajuste fino; covariables; intervalos; fuga por datos ya vistos en el entrenamiento; costo, confidencialidad y licencia; cuándo ganan a métodos locales.

**Al terminar:**

1. Evaluar un modelo sin ajuste contra ETS y LightGBM.
2. Detectar el riesgo de datos ya vistos.
3. Decidir si conviene por costo y confidencialidad.

**Práctica:** Probar un modelo abierto en 50 series propias posteriores a su fecha de entrenamiento.

**Error típico:** Creer en resultados sobre conjuntos públicos que el modelo pudo haber visto.

**Antes conviene:** 9.8 Deep learning para series de tiempo; 9.6 Validación temporal y backtesting.

**Lecturas:** Time Series Forecasting Using Foundation Models (ya está en tu cuaderno).

## 10 Cálculo Estocástico y Procesos

### [10.1 Procesos estocásticos y filtraciones](../10-calculo-estocastico-y-procesos/10-01-procesos-estocasticos-y-filtraciones/)

**Cubre:** Familias de variables aleatorias y trayectorias; procesos en tiempo discreto y continuo; distribuciones finito-dimensionales; filtración como información disponible; procesos adaptados y previsibles; tiempos de parada; esperanza condicional respecto de una sigma-álgebra; estacionariedad e incrementos.

**Al terminar:**

1. Escribir la filtración de tres lanzamientos.
2. Reconocer un tiempo de parada.
3. Calcular esperanzas condicionales en un árbol.

**Práctica:** Modelar en un árbol la información disponible al decidir una refinanciación y valorar la opción de esperar.

**Error típico:** Usar información futura en una regla de decisión.

### [10.2 Movimiento browniano](../10-calculo-estocastico-y-procesos/10-02-movimiento-browniano/)

**Cubre:** Paseo aleatorio y su límite; definición y propiedades; no diferenciabilidad y variación cuadrática; principio de reflexión y tiempos de llegada; puente browniano; movimiento geométrico; correlación entre brownianos; simulación.

**Al terminar:**

1. Probar que la variación cuadrática es t.
2. Calcular la probabilidad de tocar una barrera.
3. Simular trayectorias correlacionadas.

**Práctica:** Estimar la probabilidad de que un precio toque un nivel en 90 días y compararla con la fórmula.

**Error típico:** Tratar dW como una derivada ordinaria.

### [10.3 Martingalas](../10-calculo-estocastico-y-procesos/10-03-martingalas/)

**Cubre:** Juego justo; martingalas, sub y supermartingalas; ejemplos con sumas, productos y verosimilitudes; muestreo opcional; desigualdades de Doob y convergencia; descomposición de Doob; relación con precios sin arbitraje y con pruebas secuenciales.

**Al terminar:**

1. Verificar si un proceso es martingala.
2. Resolver la ruina del jugador con muestreo opcional.
3. Explicar por qué fallan las estrategias de doblar.

**Práctica:** Calcular la probabilidad de ruina con y sin ventaja y comprobarla por simulación.

**Error típico:** Aplicar muestreo opcional sin revisar sus condiciones.

### [10.4 Integral y lema de Itô](../10-calculo-estocastico-y-procesos/10-04-integral-y-lema-de-ito/)

**Cubre:** Por qué no basta la integral usual; construcción con procesos simples, isometría y propiedad de martingala; variación cuadrática y reglas dt, dW; lema de Itô en una y varias dimensiones; regla del producto; Itô frente a Stratonovich.

**Al terminar:**

1. Aplicar Itô a W², e^W y log S.
2. Calcular la varianza de una integral con la isometría.
3. Explicar el término de segundo orden.

**Práctica:** Derivar la solución del movimiento geométrico y contrastar media y mediana con simulación.

**Error típico:** Olvidar el término ½σ² al pasar a logaritmos.

### [10.5 Ecuaciones diferenciales estocásticas](../10-calculo-estocastico-y-procesos/10-05-ecuaciones-diferenciales-estocasticas/)

**Cubre:** Deriva y difusión; existencia y unicidad; soluciones cerradas y por factor integrante; proceso geométrico, Vasicek y CIR; ecuación de Fokker-Planck; fórmula de Feynman-Kac; estimación de parámetros con datos discretos; elección del modelo.

**Al terminar:**

1. Resolver una ecuación lineal con factor integrante.
2. Pasar de una EDE a la ecuación de su densidad.
3. Estimar deriva y volatilidad desde datos.

**Práctica:** Ajustar un proceso geométrico y uno con reversión al precio del cobre y comparar su bondad.

**Error típico:** Estimar la deriva con pocos años y creer en su precisión.

### [10.6 Procesos de Poisson y de saltos](../10-calculo-estocastico-y-procesos/10-06-procesos-de-poisson-y-de-saltos/)

**Cubre:** Definición e intervalos exponenciales; superposición y adelgazamiento; procesos no homogéneos y compuestos; proceso de Cox e intensidad estocástica; saltos en precios (Merton); intensidad de default; procesos de renovación; estimación y pruebas de bondad.

**Al terminar:**

1. Derivar la distribución de los tiempos entre eventos.
2. Simular un proceso no homogéneo por adelgazamiento.
3. Pasar de una intensidad a una probabilidad de default.

**Práctica:** Modelar paradas no programadas con intensidad que depende de la antigüedad y estimar las del mes.

**Error típico:** Suponer tasa constante en equipos que envejecen.

### [10.7 Reversión a la media: Ornstein-Uhlenbeck](../10-calculo-estocastico-y-procesos/10-07-reversion-a-la-media-ornstein-uhlenbeck/)

**Cubre:** Reversión a la media; solución, media, varianza y covarianza; distribución estacionaria y vida media; equivalencia con un AR(1); estimación por regresión y por verosimilitud; versión exponencial para precios; modelo de Vasicek; arbitraje de pares y sus riesgos.

**Al terminar:**

1. Derivar media y varianza del proceso.
2. Calcular la vida media desde un AR(1).
3. Probar si hay reversión antes de suponerla.

**Práctica:** Estimar la vida media del margen entre dos precios y evaluar una regla de operación.

**Error típico:** Suponer reversión a la media en un paseo aleatorio.

### [10.8 Medidas de riesgo: VaR y CVaR](../10-calculo-estocastico-y-procesos/10-08-medidas-de-riesgo-var-y-cvar/)

**Cubre:** VaR y Expected Shortfall: definición, propiedades y coherencia; métodos paramétrico, histórico y Monte Carlo; volatilidad condicional; colas y valores extremos; descomposición por posición; backtesting con Kupiec y Christoffersen; pruebas de estrés; límites de uso.

**Al terminar:**

1. Calcular VaR y ES por tres métodos.
2. Mostrar un caso en que el VaR no es subaditivo.
3. Validar el modelo con sus excepciones.

**Práctica:** Comparar los tres métodos en una cartera de dos posiciones durante 500 días.

**Error típico:** Leer el VaR como la pérdida máxima.

### [10.9 Pérdida esperada según NIIF 9](../10-calculo-estocastico-y-procesos/10-09-perdida-esperada-segun-niif-9/)

**Cubre:** Pérdida esperada = PD × LGD × EAD descontada. Etapas 1, 2 y 3, incremento significativo del riesgo, presunciones refutables por días de atraso y regreso de etapa. PD a 12 meses frente a PD de por vida, PD marginal y condicional. Matrices de transición como cadena de Markov para obtener PD multiperiodo. Escenarios ponderados. Diferencia entre NIIF 9 y las provisiones regulatorias de la SBS. Cálculo completo de la pérdida de un crédito a 3 años en etapa 1 y en etapa 2.

**Al terminar:**

1. Calcular la pérdida esperada de un crédito en etapa 1 y en etapa 2.
2. Obtener PD marginales desde una matriz de transición.
3. Explicar la diferencia con las provisiones regulatorias.

**Práctica:** Armar en una hoja la pérdida de por vida de un crédito a 36 meses con tres escenarios.

**Error típico:** Descontar con una tasa distinta de la efectiva sin justificarlo.

**Antes conviene:** 2.7 Cadenas de Markov; 10.8 Medidas de riesgo: VaR y CVaR.

**Lecturas:** NIIF 9 Instrumentos financieros, sección de deterioro; Bellini, IFRS 9 and CECL Credit Risk Modelling and Validation; Reglamento de la SBS para la evaluación y clasificación del deudor y la exigencia de provisiones (versión vigente).

### [10.10 Capital por riesgo de crédito: Vasicek y Basilea](../10-calculo-estocastico-y-procesos/10-10-capital-por-riesgo-de-credito-vasicek-y-basilea/)

**Cubre:** Pérdida esperada frente a inesperada. Modelo de un factor: activos latentes, correlación, PD condicional y distribución de pérdidas de cartera; derivación de la fórmula IRB con el cuantil 99,9 %. Ajuste por vencimiento, activos ponderados por riesgo y requerimiento de capital. Granularidad y concentración. Simulación Monte Carlo de una cartera y comparación con la fórmula. Límites del modelo.

**Al terminar:**

1. Derivar la PD condicional del modelo de un factor.
2. Calcular el requerimiento de una exposición con la fórmula.
3. Explicar qué supone el cuantil 99,9 %.

**Práctica:** Simular 100 000 escenarios de una cartera de 500 créditos y comparar su cuantil con la fórmula.

**Error típico:** Aplicar la fórmula a una cartera concentrada en pocos deudores.

**Antes conviene:** 10.8 Medidas de riesgo: VaR y CVaR; 2.8 Simulación Monte Carlo.

**Lecturas:** Marco de Basilea, enfoque IRB (CRE30 a CRE36); Baesens, Roesch y Scheule, Credit Risk Analytics.

### [10.11 Cadenas de Markov en tiempo continuo y colas](../10-calculo-estocastico-y-procesos/10-11-cadenas-de-markov-en-tiempo-continuo-y-colas/)

**Cubre:** Matriz generadora y exponencial de matrices; tiempos exponenciales de permanencia; ecuaciones de Kolmogorov; nacimiento y muerte; distribución estacionaria; colas M/M/1, M/M/c y con capacidad; ley de Little; fórmula de Erlang; migración de ratings.

**Al terminar:**

1. Pasar de una matriz anual a una mensual con el generador.
2. Calcular espera y ocupación de una cola.
3. Usar la ley de Little en un proceso real.

**Práctica:** Dimensionar palas y camiones o ventanillas con M/M/c y verificarlo con simulación.

**Error típico:** Planificar al 100 % de ocupación: la espera crece sin límite.

**Antes conviene:** 2.7 Cadenas de Markov; 10.6 Procesos de Poisson y de saltos.

**Lecturas:** Ross, Introduction to Probability Models; Norris, Markov Chains.

### [10.12 Cambio de medida y Black-Scholes](../10-calculo-estocastico-y-procesos/10-12-cambio-de-medida-y-black-scholes/)

**Cubre:** Arbitraje y réplica; árbol binomial; medida neutral al riesgo; teorema de Girsanov; derivación de Black-Scholes por réplica y por esperanza; griegas y cobertura; volatilidad implícita y sonrisa; valoración por Monte Carlo; cambio de numerario; límites.

**Al terminar:**

1. Valorar una opción con un árbol de dos pasos.
2. Derivar la fórmula por esperanza.
3. Explicar por qué desaparece la deriva real.

**Práctica:** Valorar una cobertura del tipo de cambio con árbol, fórmula y simulación y comparar.

**Error típico:** Usar probabilidades neutrales al riesgo para pronosticar.

**Antes conviene:** 10.3 Martingalas; 10.4 Integral y lema de Itô.

**Lecturas:** Shreve, Stochastic Calculus for Finance II.

### [10.13 Modelos de tasas de interés: Vasicek, CIR y Hull-White](../10-calculo-estocastico-y-procesos/10-13-modelos-de-tasas-de-interes-vasicek-cir-y-hull-white/)

**Cubre:** Curva cupón cero, tasas forward y bootstrapping; Nelson-Siegel; tasa corta y precio de bonos; Vasicek, CIR y Hull-White: fórmulas, tasas negativas y ajuste a la curva; calibración; componentes principales de la curva; escenarios reales frente a neutrales al riesgo.

**Al terminar:**

1. Construir una curva cupón cero desde bonos.
2. Derivar el precio de un bono en Vasicek.
3. Calibrar y simular escenarios de curva.

**Práctica:** Ajustar Nelson-Siegel a la curva soberana en soles y simular 1000 escenarios a un año.

**Error típico:** Calibrar con datos históricos y valorar como si fuera neutral al riesgo.

**Antes conviene:** 10.7 Reversión a la media: Ornstein-Uhlenbeck; 10.5 Ecuaciones diferenciales estocásticas.

**Lecturas:** Brigo y Mercurio, Interest Rate Models: Theory and Practice.

### [10.14 Simulación numérica de ecuaciones estocásticas](../10-calculo-estocastico-y-procesos/10-14-simulacion-numerica-de-ecuaciones-estocasticas/)

**Cubre:** Euler-Maruyama y Milstein; convergencia fuerte y débil; estabilidad y tamaño de paso; positividad en CIR; reducción de varianza y puente browniano; Monte Carlo multinivel; diferencias finitas como alternativa; medición empírica del orden.

**Al terminar:**

1. Medir el orden de convergencia con un gráfico log-log.
2. Elegir el esquema según la cantidad que interesa.
3. Evitar valores negativos en CIR.

**Práctica:** Comparar Euler y Milstein en un proceso geométrico contra su solución exacta.

**Error típico:** Afinar el paso y dejar pocas trayectorias, o al revés.

**Antes conviene:** 10.5 Ecuaciones diferenciales estocásticas; 2.8 Simulación Monte Carlo.

**Lecturas:** Glasserman, Monte Carlo Methods in Financial Engineering.

### [10.15 Riesgo de tasa del balance (ALM): ΔEVE, ΔNII y depósitos](../10-calculo-estocastico-y-procesos/10-15-riesgo-de-tasa-del-balance-alm-eve-nii-y-depositos/)

**Cubre:** Fuentes del riesgo de tasa: reprecio, base, curva y opcionalidad; brechas de reprecio; duración y convexidad; valor económico y margen financiero; choques prescritos; prepago y depósitos sin vencimiento: parte estable, beta y vida media; coberturas con swaps; validación de estos modelos.

**Al terminar:**

1. Calcular ΔEVE y ΔNII de un balance pequeño.
2. Modelar el decaimiento de depósitos y su beta.
3. Cuestionar los supuestos de comportamiento.

**Práctica:** Medir ΔEVE y ΔNII de un balance de seis partidas ante un choque paralelo de 200 puntos.

**Error típico:** Tratar todos los depósitos a la vista como si vencieran mañana o como si nunca se fueran.

**Antes conviene:** 10.13 Modelos de tasas de interés: Vasicek, CIR y Hull-White; 13.9 Gobierno y riesgo de modelos.

**Lecturas:** Comité de Basilea, Interest rate risk in the banking book (BCBS 368, 2016).

### [10.16 Riesgo de liquidez: LCR, NSFR y flujo de caja](../10-calculo-estocastico-y-procesos/10-16-riesgo-de-liquidez-lcr-nsfr-y-flujo-de-caja/)

**Cubre:** Liquidez de fondeo y de mercado; flujos contractuales y de comportamiento; brechas por plazo y horizonte de supervivencia; LCR: activos líquidos y salidas a 30 días; NSFR: fondeo estable; depósitos: parte estable, concentración y fuga; escenarios propio, de mercado y combinado; plan de contingencia; costo de la liquidez; norma local [verificar].

**Al terminar:**

1. Construir una escalera de vencimientos con supuestos de comportamiento.
2. Calcular LCR y NSFR y decir qué los mueve.
3. Diseñar un escenario de retiro y medir días de supervivencia.

**Práctica:** Armar la escalera de un banco pequeño, calcular LCR y NSFR y hallar el retiro diario que agota sus activos en 30 días.

**Error típico:** Tratar todos los depósitos a la vista como si se fueran mañana, o como si nunca se fueran.

**Antes conviene:** 10.15 Riesgo de tasa del balance (ALM): ΔEVE, ΔNII y depósitos; 10.8 Medidas de riesgo: VaR y CVaR; 3.10 Supervivencia en crédito: Cox y riesgos competitivos.

**Lecturas:** Comité de Basilea, normas LCR (2013) y NSFR (2014); Choudhry, The Principles of Banking.

### [10.17 Precios de transferencia de fondos (FTP)](../10-calculo-estocastico-y-procesos/10-17-precios-de-transferencia-de-fondos-ftp/)

**Cubre:** Para qué sirve: separar el margen comercial del margen de tesorería; curva base y prima de liquidez; fondeo casado por plazo y frecuencia de reprecio; productos sin vencimiento y con prepago; costo de las opciones; efecto en el precio y la rentabilidad por producto; incentivos y gobierno; relación con ΔNII, ΔEVE y liquidez.

**Al terminar:**

1. Asignar una tasa de transferencia a un crédito amortizable.
2. Descomponer el margen de un producto en crédito, fondeo y tesorería.
3. Detectar un incentivo equivocado de la curva.

**Práctica:** Calcular el margen por producto de cinco carteras con curva única y con curva por plazo, y explicar quién gana y quién pierde.

**Error típico:** Usar una sola tasa para todos los plazos y premiar el crédito largo fondeado a corto.

**Antes conviene:** 10.13 Modelos de tasas de interés: Vasicek, CIR y Hull-White; 10.15 Riesgo de tasa del balance (ALM): ΔEVE, ΔNII y depósitos; 12.15 Precio por riesgo, RAROC y estrategia de corte.

**Lecturas:** Choudhry, The Principles of Banking; Comité de Basilea, Principles for Sound Liquidity Risk Management (2008).

### [10.18 Etapas NIIF 9: aumento del riesgo, curvas y ajustes](../10-calculo-estocastico-y-procesos/10-18-etapas-niif-9-aumento-del-riesgo-curvas-y-ajustes/)

**Cubre:** Aumento significativo del riesgo: PD de por vida de hoy frente a la del origen, umbral relativo y absoluto, respaldo de 30 días; regreso de etapa y periodo de prueba; curvas de por vida con prepago; vida esperada de una línea; escenarios y no linealidad; ajustes posteriores con sustento y fecha de salida; cuadro de movimiento de la provisión y sensibilidad.

**Al terminar:**

1. Definir y probar un umbral de aumento significativo del riesgo.
2. Calcular la provisión con tres escenarios y explicar por qué no basta el promedio.
3. Sustentar un ajuste posterior y su condición de retiro.

**Práctica:** Clasificar en etapas una cartera de 10 000 créditos con tres umbrales y explicar cuánto cambia la provisión y por qué.

**Error típico:** Clasificar por el nivel de la PD y no por cuánto empeoró desde el origen.

**Antes conviene:** 10.9 Pérdida esperada según NIIF 9; 3.10 Supervivencia en crédito: Cox y riesgos competitivos; 9.11 PD point-in-time, through-the-cycle y escenarios macro.

**Lecturas:** NIIF 9 Instrumentos Financieros, sección 5.5 y apéndice B; Bellini, IFRS 9 and CECL Credit Risk Modelling and Validation.

### [10.19 Clasificación del deudor y provisiones en el Perú](../10-calculo-estocastico-y-procesos/10-19-clasificacion-del-deudor-y-provisiones-en-el-peru/)

**Cubre:** Tipos de crédito y categorías: Normal, CPP, Deficiente, Dudoso y Pérdida; días de atraso por tipo; alineamiento entre entidades; provisión genérica, específica y procíclica; garantías preferidas; refinanciados y reprogramados; castigo; diferencia con la pérdida esperada; proyecto de reglamento en consulta desde 2026 [verificar norma vigente].

**Al terminar:**

1. Clasificar a un deudor con deudas en varias entidades y aplicar el alineamiento.
2. Calcular la provisión de una cartera con la tabla regulatoria.
3. Explicar la diferencia entre la provisión regulatoria y la pérdida esperada.

**Práctica:** Calcular la provisión de una cartera con la tabla vigente y con la del proyecto, y explicar en qué producto sube más.

**Error típico:** Usar la categoría de tu propio banco sin revisar la de las demás entidades.

**Casos y normas:**

- La SBS puso en consulta un nuevo reglamento de clasificación del deudor y provisiones, que reemplazaría al de 2008. Propone regir desde enero de 2027, con tasas que suben cada año hasta 2030, sin componente procíclico y con la categoría CPP dividida en A y B. A julio de 2026 era un proyecto: confirma si ya se aprobó y con qué cambios. [Microfinanzas, julio de 2026](https://microfinanzas.pe/las-entidades-financieras-tendran-que-provisionar-mas-por-tarjetas-de-credito-bajo-el-nuevo-reglamento-de-la-sbs/), nota de prensa.
- Texto del proyecto: categorías por días de atraso, tablas de tasas, alineamiento, refinanciados, reprogramados y castigo. [SBS, proyecto normativo](https://intranet2.sbs.gob.pe/preproyectosApp/download.asp?f=9232US4SNPTG6CEECRXIHVRG42LKTYSOX6A.PDF), norma o proyecto de norma.

**Antes conviene:** 10.9 Pérdida esperada según NIIF 9; 6.10 Definición de default, ventanas y cosechas; 12.14 Cobranza y mora temprana.

**Lecturas:** Reglamento para la Evaluación y Clasificación del Deudor y la Exigencia de Provisiones, Resolución SBS N.° 11356-2008; Proyecto de reglamento en consulta, Resolución SBS N.° 01250-2026; Reglamento de Gestión de Riesgo de Crédito, Resolución SBS N.° 3780-2011.

### [10.20 Calibración regulatoria: promedio largo, margen y pruebas](../10-calculo-estocastico-y-procesos/10-20-calibracion-regulatoria-promedio-largo-margen-y-pruebas/)

**Cubre:** Del puntaje a la PD regulatoria: tasa de default a un año, promedio de largo plazo y años representativos del ciclo; calibrar por grado; corregir el sesgo aparte del margen de conservadurismo: datos, cambios y error de estimación; LGD de desaceleración y factor de conversión; pisos de entrada; prueba binomial y de Jeffreys; recalibrar sin cambiar el orden.

**Al terminar:**

1. Calcular la tasa central de una cartera con ocho años de datos.
2. Estimar un margen de conservadurismo y justificarlo.
3. Decidir con la prueba de Jeffreys si un grado está mal calibrado.

**Práctica:** Calibrar siete grados con ocho años de tasas de default, sumar el margen y probar los dos años siguientes.

**Error típico:** Meter la prudencia dentro del modelo, sin separar la mejor estimación del margen.

**Antes conviene:** 7.10 Calibración de probabilidades; 13.10 Validación de modelos de crédito: Gini, KS, PSI y backtesting; 9.11 PD point-in-time, through-the-cycle y escenarios macro.

**Lecturas:** EBA, Guidelines on PD estimation, LGD estimation and the treatment of defaulted exposures (EBA/GL/2017/16); Löffler y Posch, Credit Risk Modeling Using Excel and VBA.

### [10.21 Activos ponderados por riesgo: estándar, IRB y pisos](../10-calculo-estocastico-y-procesos/10-21-activos-ponderados-por-riesgo-estandar-irb-y-pisos/)

**Cubre:** Del saldo al activo ponderado: exposición, factor de conversión y ponderador; método estándar por tipo de deudor, calificación y relación préstamo-garantía; IRB básico y avanzado; mitigantes: garantías, avales y colateral con descuento; pisos de entrada y piso de salida de 72,5 %; ratio de capital; efecto en precio y mezcla de cartera [verificar norma vigente].

**Al terminar:**

1. Calcular el activo ponderado de una exposición con colateral y línea no usada.
2. Comparar el método estándar con IRB y aplicar el piso de salida.
3. Distinguir una palanca que baja el riesgo de una que solo baja el capital.

**Práctica:** Calcular el capital de ocho exposiciones con los dos métodos, aplicar el piso de salida y decir cuál decide.

**Error típico:** Aplicar el ponderador al saldo y olvidar la parte no usada de la línea.

**Antes conviene:** 10.10 Capital por riesgo de crédito: Vasicek y Basilea; 7.14 Modelos de LGD y EAD; 12.15 Precio por riesgo, RAROC y estrategia de corte.

**Lecturas:** Comité de Basilea, Basel III: Finalising post-crisis reforms (2017); Reglamento para el Requerimiento de Patrimonio Efectivo por Riesgo de Crédito, Resolución SBS N.° 14354-2009.

### [10.22 Pruebas de estrés y autoevaluación de capital](../10-calculo-estocastico-y-procesos/10-22-pruebas-de-estres-y-autoevaluacion-de-capital/)

**Cubre:** Qué decisión cambia una prueba de estrés; escenarios base, de estrés y severo a tres años; de la macro a la mora, la PD, la LGD y las etapas; balance estático o dinámico; margen, provisiones, activos ponderados y capital por año; estrés por sector y por clima; prueba inversa; nivel objetivo de capital, medidas e informe al directorio [verificar norma vigente].

**Al terminar:**

1. Traducir un escenario macro en mora, provisiones y capital a tres años.
2. Hallar con una prueba inversa qué pérdida agota la holgura de capital.
3. Presentar al directorio el resultado y las medidas.

**Práctica:** Proyectar tres años el ratio de capital de un banco pequeño en tres escenarios y hallar la mora que lo lleva al mínimo.

**Error típico:** Mover solo la mora y dejar igual la LGD, el margen y el crecimiento.

**Casos reales:**

- Desde diciembre de 2026, bancos, financieras y cajas deben evaluar cada año si su capital alcanza para los tres años siguientes en un escenario base, uno de estrés y uno de estrés severo. El primer informe se presenta en abril de 2027. Resolución SBS N.° 02387-2026. Lee el texto oficial antes de aplicarla. [Infobae, 30 de setiembre de 2026](https://www.infobae.com/peru/2026/09/30/sbs-exigira-a-bancos-cajas-y-financieras-demostrar-desde-2027-si-tienen-capital-suficiente-para-resistir-tres-anos-de-crisis/), nota de prensa.

**Antes conviene:** 9.11 PD point-in-time, through-the-cycle y escenarios macro; 10.10 Capital por riesgo de crédito: Vasicek y Basilea; 9.5 Modelos con variables exógenas.

**Lecturas:** Comité de Basilea, Stress testing principles (2018); Resolución SBS N.° 02387-2026, autoevaluación de suficiencia de patrimonio efectivo; Siddique y Hasan (eds.), Stress Testing: Approaches, Methods and Applications.

### [10.23 Concentración, capital económico y límites de cartera](../10-calculo-estocastico-y-procesos/10-23-concentracion-capital-economico-y-limites-de-cartera/)

**Cubre:** Por qué dos carteras con igual pérdida esperada tienen colas distintas; concentración por nombre, grupo económico, sector y región; índice de Herfindahl y número efectivo de deudores; varios factores y correlación entre sectores; ajuste por granularidad; capital económico y su reparto por contribución a la cola; límites y apetito de riesgo; venta, garantía y cobertura.

**Al terminar:**

1. Medir la concentración con Herfindahl y número efectivo de deudores.
2. Repartir el capital por contribución a la pérdida extrema.
3. Fijar un límite por deudor y por sector con un criterio de pérdida.

**Práctica:** Simular una cartera con tres sectores, medir cuánto aporta cada deudor a la cola y proponer un límite.

**Error típico:** Repartir el capital por pérdida esperada y dejar barato al deudor más grande.

**Antes conviene:** 10.10 Capital por riesgo de crédito: Vasicek y Basilea; 10.8 Medidas de riesgo: VaR y CVaR; 2.8 Simulación Monte Carlo.

**Lecturas:** Bluhm, Overbeck y Wagner, Introduction to Credit Risk Modeling; McNeil, Frey y Embrechts, Quantitative Risk Management; Gordy, A Risk-Factor Model Foundation for Ratings-Based Bank Capital Rules (2003).

## 11 Visualización de Datos y Storytelling

### [11.1 Principios de percepción visual](../11-visualizacion-de-datos-y-storytelling/11-01-principios-de-percepcion-visual/)

**Cubre:** Atributos preatentivos; precisión de posición, longitud, ángulo, área y color según Cleveland y McGill; principios de Gestalt; carga cognitiva; espacios de color perceptuales y paletas secuenciales, divergentes y categóricas; daltonismo y contraste; tinta útil frente a adorno.

**Al terminar:**

1. Ordenar los canales visuales por precisión.
2. Elegir paleta según el tipo de dato y verificar su contraste.
3. Señalar qué quitar de un gráfico.

**Práctica:** Rediseñar tres gráficos de un informe real y justificar cada cambio con un principio.

**Error típico:** Usar color para decorar y no para señalar.

### [11.2 Elección del gráfico correcto](../11-visualizacion-de-datos-y-storytelling/11-02-eleccion-del-grafico-correcto/)

**Cubre:** Del mensaje al gráfico: comparación, composición, distribución, relación, evolución y mapa; barras, puntos, histogramas, cajas, violines, dispersión y mapas de calor; ejes, base cero y escalas; pequeños múltiplos; mapas y su normalización; errores que engañan.

**Al terminar:**

1. Elegir el gráfico desde la pregunta.
2. Reconocer un gráfico engañoso y corregirlo.
3. Decidir cuándo una tabla es mejor.

**Práctica:** Mostrar los mismos datos con cinco gráficos y escribir qué responde cada uno.

**Error típico:** Truncar el eje de las barras o usar tortas con diez categorías.

### [11.3 Diseño de dashboards](../11-visualizacion-de-datos-y-storytelling/11-03-diseno-de-dashboards/)

**Cubre:** Usuario, decisión y frecuencia de uso; jerarquía de indicadores y lectura en cinco segundos; cuadrícula, filtros y profundización; metas, comparaciones y contexto; tableros estratégicos, tácticos y operativos; rendimiento; accesibilidad; adopción y mantenimiento.

**Al terminar:**

1. Definir las decisiones que apoya un tablero antes de dibujarlo.
2. Bocetar tres niveles de detalle.
3. Medir si se usa.

**Práctica:** Diseñar el tablero de una cartera de créditos con una página ejecutiva y dos de detalle.

**Error típico:** Llenar la pantalla con todos los indicadores disponibles.

### [11.4 Storytelling con datos](../11-visualizacion-de-datos-y-storytelling/11-04-storytelling-con-datos/)

**Cubre:** Contexto, conflicto y resolución; idea principal en una frase; guion antes que diapositivas; títulos que concluyen; énfasis con color y anotación; orden de la evidencia; objeciones previsibles; llamada a la acción; honestidad al simplificar.

**Al terminar:**

1. Escribir la idea principal en una oración.
2. Convertir un análisis en cinco láminas con títulos que concluyen.
3. Responder tres objeciones con datos.

**Práctica:** Contar un hallazgo propio en tres minutos y grabarte para corregirlo.

**Error típico:** Contar el proceso del análisis en vez de la conclusión.

### [11.5 Visualización de incertidumbre](../11-visualizacion-de-datos-y-storytelling/11-05-visualizacion-de-incertidumbre/)

**Cubre:** Intervalos, bandas y barras de error: qué representan; gráficos de densidad, de cuantiles y de puntos; gráficos en abanico; resultados hipotéticos animados; probabilidades como frecuencias; incertidumbre del modelo y del dato; redacción que acompaña al gráfico.

**Al terminar:**

1. Distinguir desviación, error estándar e intervalo en un gráfico.
2. Dibujar un pronóstico con su abanico.
3. Explicar un riesgo con frecuencias naturales.

**Práctica:** Comunicar un pronóstico de mora con tres formas distintas y probar cuál entienden tus colegas.

**Error típico:** Poner barras de error sin decir qué son.

### [11.6 Visualización de series de tiempo](../11-visualizacion-de-datos-y-storytelling/11-06-visualizacion-de-series-de-tiempo/)

**Cubre:** Línea, área y barras en el tiempo; escala, proporción y comparación de periodos; índices base 100 y escala logarítmica; estacionalidad con gráficos de ciclo y mapas de calendario; ejes dobles y alternativas; suavizado, anotación de eventos; muchas series con pequeños múltiplos.

**Al terminar:**

1. Comparar series de distinta magnitud sin eje doble.
2. Mostrar estacionalidad y tendencia por separado.
3. Anotar eventos que explican quiebres.

**Práctica:** Graficar cinco años de demanda diaria para tres públicos distintos.

**Error típico:** Forzar una correlación con dos ejes elegidos a conveniencia.

### [11.7 Comunicación para audiencias ejecutivas](../11-visualizacion-de-datos-y-storytelling/11-07-comunicacion-para-audiencias-ejecutivas/)

**Cubre:** Qué decide cada comité; conclusión primero y pirámide de Minto; resumen de una página; traducción de métricas técnicas a dinero, riesgo y clientes; supuestos y límites en lenguaje simple; recomendación con alternativas; manejo de preguntas difíciles.

**Al terminar:**

1. Redactar un resumen ejecutivo de 150 palabras.
2. Traducir un AUC en aprobación, mora y margen.
3. Presentar una recomendación con dos alternativas.

**Práctica:** Preparar una página para el comité de riesgos con recomendación, evidencia y límites.

**Error típico:** Abrir con la metodología.

### [11.8 Gráficos interactivos con Plotly](../11-visualizacion-de-datos-y-storytelling/11-08-graficos-interactivos-con-plotly/)

**Cubre:** Figuras, trazas y diseño; Plotly Express y objetos de grafo; información emergente, filtros y animación; subgráficos; rendimiento con muchos puntos; aplicaciones con Dash o Streamlit; mapas interactivos; exportación; cuándo la interacción estorba.

**Al terminar:**

1. Construir una figura con información emergente útil.
2. Vincular dos gráficos con un filtro.
3. Exportar una versión estática legible.

**Práctica:** Crear un explorador de una cartera por segmento y cosecha en una sola página.

**Error típico:** Esconder el mensaje principal detrás de un clic.

### [11.9 Matplotlib y Seaborn a nivel profesional](../11-visualizacion-de-datos-y-storytelling/11-09-matplotlib-y-seaborn-a-nivel-profesional/)

**Cubre:** Figura, ejes y artistas; interfaz orientada a objetos; estilos y plantillas propias; escalas, marcas y formatos en español; anotaciones; pequeños múltiplos con gridspec y FacetGrid; gráficos estadísticos de Seaborn; tamaño, resolución y tipografía para publicar; funciones reutilizables y pruebas de imagen.

**Al terminar:**

1. Construir un gráfico desde ejes vacíos.
2. Crear una plantilla con tu tipografía y colores.
3. Exportar en vector para un artículo.

**Práctica:** Reproducir un gráfico de calidad editorial con tus datos y dejarlo como función.

**Error típico:** Encadenar llamadas de pyplot sin controlar los ejes.

**Antes conviene:** 11.2 Elección del gráfico correcto; 11.6 Visualización de series de tiempo.

**Lecturas:** Wilke, Fundamentals of Data Visualization.

### [11.10 Power BI: modelo estrella, relaciones y Power Query](../11-visualizacion-de-datos-y-storytelling/11-10-power-bi-modelo-estrella-relaciones-y-power-query/)

**Cubre:** Hechos, dimensiones y grano; modelo estrella y copo de nieve; relaciones, cardinalidad y dirección del filtro; tabla de fechas; dimensiones que cambian en el tiempo; Power Query: tipos, pasos, parámetros y plegado de consultas; Import, DirectQuery y Direct Lake; actualización incremental; seguridad por filas; despliegue.

**Al terminar:**

1. Convertir una tabla plana en un modelo estrella.
2. Explicar qué filtra cada relación.
3. Lograr que la transformación se ejecute en el origen.

**Práctica:** Modelar créditos, pagos y clientes con tabla de fechas y seguridad por agencia.

**Error típico:** Activar relaciones bidireccionales para que «salga» el número.

**Antes conviene:** 11.3 Diseño de dashboards; 6.13 SQL para análisis: ventanas, CTE y rendimiento.

**Lecturas:** Kimball y Ross, The Data Warehouse Toolkit; Expert Data Modeling with Power BI (ya está en tu cuaderno).

### [11.11 DAX: contexto de fila, de filtro y medidas](../11-visualizacion-de-datos-y-storytelling/11-11-dax-contexto-de-fila-de-filtro-y-medidas/)

**Cubre:** Columnas calculadas frente a medidas; contexto de fila y de filtro; CALCULATE y transición de contexto; FILTER, ALL y KEEPFILTERS; iteradores; variables; inteligencia de tiempo; rankings y acumulados; motores de fórmulas y de almacenamiento, y optimización con DAX Studio.

**Al terminar:**

1. Predecir el resultado de una medida antes de ejecutarla.
2. Escribir comparaciones interanuales y acumulados.
3. Diagnosticar una medida lenta.

**Práctica:** Crear las medidas de mora por cosecha, saldo y participación y verificarlas contra SQL.

**Error típico:** Usar una columna calculada donde hacía falta una medida.

**Antes conviene:** 11.10 Power BI: modelo estrella, relaciones y Power Query; 11.3 Diseño de dashboards.

**Lecturas:** Russo y Ferrari, The Definitive Guide to DAX; Extreme DAX (ya está en tu cuaderno).

## 12 Aplicaciones Especializadas

### [12.1 Mantenimiento predictivo](../12-aplicaciones-especializadas/12-01-mantenimiento-predictivo/)

**Cubre:** Estrategias correctiva, preventiva, por condición y predictiva; señales de vibración, temperatura, corriente y aceite; indicadores en el tiempo y la frecuencia; clasificación de falla, vida remanente y supervivencia; etiquetas escasas; costo de falsa alarma y de falla; integración con órdenes de trabajo.

**Al terminar:**

1. Elegir el enfoque según el modo de falla.
2. Definir ventana de aviso y de exclusión.
3. Calcular el ahorro esperado.

**Práctica:** Diseñar un modelo de aviso a 7 días para rodamientos y fijar el umbral por costos.

**Error típico:** Incluir en el entrenamiento datos posteriores al inicio de la falla.

**Casos reales:**

- En Quellaveco, Anglo American empezó con cuatro bombas de molienda: el modelo avisa de posibles fallas con semanas de anticipación. [Anglo American Perú](https://peru.angloamerican.com/es-es/nuestras-historias/mina-digital/como-la-intelengencia-artificial-esta-revolucionando-la-minera-en-quellaveco), dato de la empresa o su proveedor.
- Titan Cement lleva mantenimiento predictivo en sus 12 plantas, y Vigier (Suiza) reporta cientos de miles de euros en paradas evitadas. Cifras de los proveedores, sin verificación externa. [Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa o su proveedor.

### [12.2 Soft sensors y calidad en línea](../12-aplicaciones-especializadas/12-02-soft-sensors-y-calidad-en-linea/)

**Cubre:** Variable difícil de medir y variables auxiliares; alineación de tiempos y retardos; frecuencia de laboratorio; PLS, regresión regularizada y boosting; actualización por sesgo y ventanas móviles; validación por campañas; confianza, fallas de sensores y respaldo; uso en control.

**Al terminar:**

1. Alinear muestras de laboratorio con datos de proceso.
2. Actualizar el modelo con cada ensayo.
3. Definir cuándo no usar la predicción.

**Práctica:** Estimar la cal libre entre ensayos y comparar el modelo con repetir el último valor.

**Error típico:** Validar con particiones aleatorias de datos minuto a minuto.

**Casos reales:**

- Cementos Pacasmayo estima la finura Blaine con un modelo que se aproxima en 95 %: el resultado llega en minutos y antes tomaba cerca de día y medio. [Revista Economía, noviembre de 2026](https://www.revistaeconomia.com/cementos-pacasmayo-multiplica-por-cinco-su-capacidad-de-prospeccion-comercial-con-inteligencia-artificial/), dato de la empresa o su proveedor.
- Una cámara infrarroja en el cabezal del horno y una red temporal clasifican la cal libre con cerca de 3 % de error. [ci-tec, Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa o su proveedor.
- Revisión de sensores virtuales: con un sensor de cal libre se reportó hasta 9,3 % menos combustible en un horno. [Advancements in Soft-Sensor Technologies for Quality Control](https://rims.institutims.rs/bitstream/handle/123456789/1032/bitstream_2509.pdf?sequence=1), revisión académica.

### [12.3 Control estadístico de procesos](../12-aplicaciones-especializadas/12-03-control-estadistico-de-procesos/)

**Cubre:** Causas comunes y especiales; cartas de media y rango, I-MR, p y u; reglas de Western Electric; EWMA y CUSUM; T² multivariado; longitud media de corrida; capacidad Cp, Cpk y Pp; muestreo racional; datos autocorrelacionados; plan de reacción.

**Al terminar:**

1. Construir una carta I-MR a mano.
2. Distinguir control de capacidad.
3. Elegir entre Shewhart, EWMA y CUSUM según el cambio a detectar.

**Práctica:** Monitorear la finura de un molino y calcular su capacidad antes y después de un ajuste.

**Error típico:** Usar los límites de especificación como límites de control.

### [12.4 Optimización de molienda y consumo energético](../12-aplicaciones-especializadas/12-04-optimizacion-de-molienda-y-consumo-energetico/)

**Cubre:** Balance de masa y energía del circuito; leyes de Bond y energía específica; carga circulante, separador y curva de Tromp; variables manipuladas y perturbaciones; modelos de respuesta; optimización con restricciones de calidad; control avanzado; pruebas en planta y ahorro verificado.

**Al terminar:**

1. Calcular la energía de Bond.
2. Interpretar una curva de Tromp.
3. Plantear la optimización con sus restricciones.

**Práctica:** Proponer un punto de operación que reduzca kWh/t sin perder finura y diseñar la prueba que lo confirma.

**Error típico:** Atribuir al modelo un ahorro que vino de un clínker más blando.

**Casos reales:**

- En Bagdad (Arizona), Freeport ajustó el molino con recomendaciones de un modelo: 5 % más cobre en los meses siguientes y, en un trimestre, 10 % más tonelaje y 1 punto más de recuperación. Lo cuenta la consultora que hizo el proyecto. [McKinsey Quarterly](https://mckinsey.com/capabilities/mckinsey-digital/our-insights/freeport-mcmoran-turns-data-into-value), dato de la empresa o su proveedor.
- Con datos de una mina de cobre de Chile, un modelo del molino SAG estimó 4,4 % más de producción al mejorar la fragmentación. Es una simulación, no una medición en planta. [Materials, 2023](https://doi.org/10.3390/ma16083220), artículo técnico.
- Revisión sobre IA y electricidad en cemento: describe control predictivo en la mezcla de crudo y en la molienda, y gemelos de física y datos. [Sustainability, 2024](https://doi.org/10.3390/su16114798), revisión académica.
- TITAN tiene optimizadores en tiempo real en más de 80 % de sus hornos y molinos. Informa entre 5 % y 15 % más producción y entre 5 % y 10 % menos energía por tonelada. [ONUDI, mayo de 2026, p. 26](https://decarbonization.unido.org/wp-content/uploads/2026/05/2026514-ai-in-the-cement-industry.pdf), dato de la empresa o su proveedor.

### [12.5 Predicción de calidad de clínker y cemento](../12-aplicaciones-especializadas/12-05-prediccion-de-calidad-de-clinker-y-cemento/)

**Cubre:** Química del crudo: LSF, módulos de sílice y de alúmina; fases por Bogue y por difracción; cal libre, quemabilidad y enfriamiento; finura y distribución de tamaños; resistencia a 1, 3, 7 y 28 días; modelos con composición y proceso; control de dosificación; normas de cemento.

**Al terminar:**

1. Calcular módulos y fases de Bogue.
2. Predecir la resistencia a 28 días con datos tempranos.
3. Explicar qué variable mover y su efecto secundario.

**Práctica:** Construir un modelo de resistencia a 28 días y compararlo con la regla del laboratorio.

**Error típico:** Usar variables que se conocen después del despacho.

**Casos reales:**

- Cementos Pacasmayo estima la finura Blaine con un modelo que se aproxima en 95 %: el resultado llega en minutos y antes tomaba cerca de día y medio. [Revista Economía, noviembre de 2026](https://www.revistaeconomia.com/cementos-pacasmayo-multiplica-por-cinco-su-capacidad-de-prospeccion-comercial-con-inteligencia-artificial/), dato de la empresa o su proveedor.
- Un estudio con cementos de varios productores examina hasta dónde se puede predecir el desempeño con los ensayos de rutina. [arXiv 2607.22512, 2026](https://arxiv.org/pdf/2607.22512), preprint, sin revisión de pares.
- Cementos Molins predijo la resistencia en una planta de Barcelona y bajó casi 2 % la proporción de clínker. En sus hornos informa entre 2 % y 2,5 % menos consumo térmico y 4 % más producción. [ONUDI, mayo de 2026, p. 22 y 31](https://decarbonization.unido.org/wp-content/uploads/2026/05/2026514-ai-in-the-cement-industry.pdf), dato de la empresa o su proveedor.

### [12.6 Geometalurgia y modelo de bloques](../12-aplicaciones-especializadas/12-06-geometalurgia-y-modelo-de-bloques/)

**Cubre:** Leyes, dureza, recuperación y dominios; soporte, muestreo y compósitos; variograma y kriging ordinario; simulación condicional; variables composicionales; clasificación de recursos; modelo de bloques económico y ley de corte; conciliación mina-planta.

**Al terminar:**

1. Ajustar un variograma y defender sus parámetros.
2. Estimar un bloque con kriging a mano.
3. Pasar de leyes a valor económico.

**Práctica:** Estimar un sector con kriging y con aprendizaje automático y comparar validación cruzada espacial.

**Error típico:** Validar con partición aleatoria datos espacialmente correlacionados.

**Casos reales:**

- En Cerro Verde, modelos de Random Forest y gradient boosting sobre leyes, dureza, P80 y reactivos se asocian a 6,5 % más libras de cobre y 0,8 % más de recuperación. [Bedregal, Torres-Guerra y Soto-Juscamayta, 2025](https://www.iieta.org/download/file/fid/189668), artículo técnico.
- Un reporte de Mind the Bridge y BHP menciona a Buenaventura por usar IA en la estimación de recursos y a Antamina por optimizar procesos. [Actualidad Minera, 2025](https://actualidadminera.com/peru-acelera-adopcion-de-ia-en-mineria-y-gana-presencia-en-el-ecosistema-global-de-innovacion/), nota de prensa.

### [12.7 Optimización de despacho y flota](../12-aplicaciones-especializadas/12-07-optimizacion-de-despacho-y-flota/)

**Cubre:** Ciclo pala-camión, tiempos y factor de acoplamiento; asignación en dos etapas; programación lineal para flujos; colas y simulación; mezcla y restricciones de planta; indicadores de utilización; ruteo de vehículos en reparto; decisión en tiempo real y sus reglas.

**Al terminar:**

1. Calcular el factor de acoplamiento.
2. Formular la asignación óptima de flujos.
3. Evaluar una regla de despacho en simulación.

**Práctica:** Comparar asignación fija, por menor espera y óptima en una mina con 3 palas y 15 camiones.

**Error típico:** Maximizar la utilización de camiones y crear colas en las palas.

**Casos reales:**

- Un despacho de camiones que aprende por refuerzo movió entre 18 % y 29 % más material por hora que el mismo sistema sin aprendizaje. Se probó en simulación con datos de una mina chilena. [Applied Sciences, 2026](https://www.mdpi.com/2076-3417/16/5/2343), artículo técnico.
- Otra propuesta de aprendizaje por refuerzo reporta hasta 8,2 % más producción y 4,2 % menos emisiones en despacho. También en simulación. [Universidad de Beihang, Transportmetrica A, 2025](https://research.buaa.edu.cn/en/publications/hierarchical-multiagent-reinforcement-learning-for-sustainable-tr/), artículo técnico.
- Revisión de 57 estudios en minería superficial: el carguío, el acarreo y la extracción siguen menos explorados que otras etapas. [Applied Sciences, 2026](https://doi.org/10.3390/app16073246), revisión académica.

### [12.8 Pronóstico de demanda eléctrica y despacho hidrotérmico](../12-aplicaciones-especializadas/12-08-pronostico-de-demanda-electrica-y-despacho-hidrotermico/)

**Cubre:** Demanda por horizonte; temperatura, calendario y economía; pronóstico probabilístico; centrales hidráulicas, embalses y valor del agua; despacho económico y costo marginal; compromiso de unidades; programación dinámica estocástica dual; escenarios hidrológicos; mercado peruano y su operador.

**Al terminar:**

1. Pronosticar la demanda horaria con intervalos.
2. Resolver un despacho de tres centrales.
3. Explicar el valor del agua.

**Práctica:** Optimizar un embalse en cuatro etapas con tres escenarios de caudal.

**Error típico:** Decidir con el caudal promedio.

### [12.9 Confiabilidad: Weibull, MTBF y análisis RAM](../12-aplicaciones-especializadas/12-09-confiabilidad-weibull-mtbf-y-analisis-ram/)

**Cubre:** Función de confiabilidad, de riesgo y curva de la bañera; Weibull: parámetros y ajuste con censura; MTBF, MTTR y disponibilidad; sistemas en serie, paralelo y k de n; árbol de fallas; procesos de reparación; reemplazo óptimo; análisis RAM por simulación; criticidad y FMEA.

**Al terminar:**

1. Ajustar una Weibull e interpretar β.
2. Calcular la disponibilidad de un sistema.
3. Hallar el intervalo óptimo de reemplazo.

**Práctica:** Analizar las fallas de una faja, decidir si conviene reemplazo preventivo y calcular el intervalo.

**Error típico:** Programar reemplazos preventivos cuando β es menor o igual que 1.

**Antes conviene:** 3.9 Kaplan-Meier: supervivencia con datos censurados; 12.1 Mantenimiento predictivo.

**Lecturas:** Meeker, Escobar y Pascual, Statistical Methods for Reliability Data.

### [12.10 Simulación de eventos discretos y gemelos digitales](../12-aplicaciones-especializadas/12-10-simulacion-de-eventos-discretos-y-gemelos-digitales/)

**Cubre:** Entidades, recursos, colas y eventos; ajuste de distribuciones de entrada; construcción con SimPy; calentamiento, réplicas e intervalos; verificación y validación; comparación de alternativas con números comunes; optimización por simulación; gemelo digital: sincronización, alcance y costo.

**Al terminar:**

1. Modelar un proceso con SimPy.
2. Calcular réplicas y su intervalo.
3. Validar contra datos de operación.

**Práctica:** Simular el despacho de cemento desde la llegada del camión hasta la salida y evaluar un carril más.

**Error típico:** Sacar conclusiones de una sola corrida.

**Casos reales:**

- Revisión de gemelos digitales con IA en minería (2015 a 2025): la mayoría trata equipos, plantas y sistemas de operación. [Technologies, 2026](https://www.mdpi.com/2227-7080/14/5/269), revisión académica.

**Antes conviene:** 10.11 Cadenas de Markov en tiempo continuo y colas; 2.8 Simulación Monte Carlo.

**Lecturas:** Law, Simulation Modeling and Analysis.

### [12.11 Inventarios, repuestos y demanda intermitente](../12-aplicaciones-especializadas/12-11-inventarios-repuestos-y-demanda-intermitente/)

**Cubre:** Lote económico, punto de pedido y stock de seguridad; nivel de servicio y tasa de llenado; políticas (s, Q) y (R, S); problema del vendedor de periódicos; demanda intermitente con Croston, SBA y TSB; clasificación ABC-XYZ; repuestos críticos; varios escalones; plazo de entrega variable.

**Al terminar:**

1. Calcular el stock de seguridad con plazo variable.
2. Elegir una política según el artículo.
3. Pronosticar demanda intermitente y evaluarla.

**Práctica:** Definir la política de 200 repuestos de planta y calcular capital inmovilizado y riesgo de quiebre.

**Error típico:** Usar la fórmula normal con repuestos que se piden dos veces al año.

**Antes conviene:** 9.9 Pronóstico jerárquico y probabilístico; 1.15 Programación lineal y entera.

**Lecturas:** Silver, Pyke y Thomas, Inventory and Production Management in Supply Chains.

### [12.12 Detección de fraude y lavado de activos](../12-aplicaciones-especializadas/12-12-deteccion-de-fraude-y-lavado-de-activos/)

**Cubre:** Tipologías de fraude y de lavado; reglas, modelos supervisados y anomalías; variables de velocidad, dispositivo y red; desbalance extremo y retraso de etiquetas; costo por alerta y capacidad de revisión; decisión en milisegundos; adaptación del adversario; reporte y obligaciones ante la UIF [verificar norma vigente].

**Al terminar:**

1. Construir variables de velocidad sin fuga.
2. Fijar el umbral con la capacidad del equipo.
3. Medir valor detectado y molestia al cliente.

**Práctica:** Diseñar un sistema de alertas de tarjetas con 100 revisiones diarias y estimar el monto evitado.

**Error típico:** Evaluar con AUC y olvidar cuántas alertas se pueden revisar.

**Antes conviene:** 7.18 Detección de anomalías: Isolation Forest y LOF; 8.15 Redes neuronales sobre grafos.

**Lecturas:** Baesens, Van Vlasselaer y Verbeke, Fraud Analytics.

### [12.13 Propensión, abandono y valor del cliente](../12-aplicaciones-especializadas/12-13-propension-abandono-y-valor-del-cliente/)

**Cubre:** Modelos de propensión a compra, venta cruzada y abandono; definición de abandono en relaciones sin contrato; ventanas y objetivo; valor del cliente con BG/NBD y Gamma-Gamma y con riesgo de crédito; mejor oferta siguiente; campañas con grupo de control; uplift; saturación y elegibilidad.

**Al terminar:**

1. Definir abandono y su ventana.
2. Estimar el valor de un cliente con margen, pérdida y descuento.
3. Medir una campaña contra su control.

**Práctica:** Priorizar 5000 clientes para una oferta según valor esperado, no solo propensión.

**Error típico:** Ofrecer crédito a los más propensos sin mirar su riesgo.

**Antes conviene:** 4.8 Uplift modeling; 7.9 Métricas de clasificación y regresión.

**Lecturas:** Kumar y Reinartz, Customer Relationship Management; Fader y Hardie, notas sobre BG/NBD (brucehardie.com).

### [12.14 Cobranza y mora temprana](../12-aplicaciones-especializadas/12-14-cobranza-y-mora-temprana/)

**Cubre:** Tramos de mora y tasas de paso; score de cobranza y probabilidad de contacto y de pago; intensidad, canal y horario; autocura; reprogramación y refinanciación y su efecto en la clasificación; valor presente de la recuperación; pruebas con campeón y retador; reglas de contacto con el cliente [verificar norma vigente].

**Al terminar:**

1. Construir una matriz de paso entre tramos.
2. Segmentar por riesgo y saldo con una estrategia por grupo.
3. Medir el efecto de una acción con grupo de control.

**Práctica:** Proponer una estrategia de mora de 1 a 30 días para tres segmentos y su prueba de campeón y retador.

**Error típico:** Atribuir a la gestión pagos que habrían llegado solos.

**Antes conviene:** 7.13 Scorecard de crédito: de la logística al puntaje; 4.8 Uplift modeling.

**Lecturas:** Thomas, Crook y Edelman, Credit Scoring and Its Applications.

### [12.15 Precio por riesgo, RAROC y estrategia de corte](../12-aplicaciones-especializadas/12-15-precio-por-riesgo-raroc-y-estrategia-de-corte/)

**Cubre:** Componentes de la tasa: fondeo, operación, pérdida esperada, capital y margen; RAROC y valor económico agregado; elasticidad y probabilidad de aceptación; selección adversa; tasa ajustada al riesgo por segmento; corte óptimo con beneficio por cliente; asignación de límites; topes legales de tasa [verificar norma vigente].

**Al terminar:**

1. Armar el precio de un crédito componente por componente.
2. Calcular el RAROC de un segmento.
3. Mover el corte y mostrar beneficio, mora y volumen.

**Práctica:** Encontrar el corte que maximiza el valor esperado de una cartera y contrastarlo con el corte por mora máxima.

**Error típico:** Subir la tasa a todos y quedarse con los clientes de mayor riesgo.

**Antes conviene:** 7.13 Scorecard de crédito: de la logística al puntaje; 10.10 Capital por riesgo de crédito: Vasicek y Basilea.

**Lecturas:** Thomas, Consumer Credit Models: Pricing, Profit and Portfolios; Phillips, Pricing Credit Products.

### [12.16 Exploración mineral: mapas de prospectividad](../12-aplicaciones-especializadas/12-16-exploracion-mineral-mapas-de-prospectividad/)

**Cubre:** Modelo de sistema mineral y variables indicadoras; geoquímica, geofísica, estructuras e imágenes satelitales; de puntos y mapas a una grilla común; pesos de evidencia, logística y bosques; pocos positivos y negativos que no se conocen; validación espacial por bloques; incertidumbre y valor de un sondaje; comparación con el criterio del geólogo.

**Al terminar:**

1. Construir una grilla con capas de distinta resolución.
2. Validar por bloques espaciales y explicar por qué baja el desempeño.
3. Elegir el próximo sondaje según probabilidad e incertidumbre.

**Práctica:** Crear un mapa de prospectividad con datos simulados, validarlo al azar y por bloques, y explicar la diferencia.

**Error típico:** Tratar las zonas sin perforar como si fueran estériles.

**Casos reales:**

- INGEMMET armó mapas de prospectividad con aprendizaje automático a partir de datos de más de 40 depósitos. [Gobierno Digital, sobre proEXPLO 2026](https://gobiernodigital.pe/noticias/peru-el-segundo-pais-de-latinoamerica-que-utiliza-inteligencia-artificial-en-area-minera/), nota de prensa.
- KoBold y Stanford describen un agente que decide dónde perforar teniendo en cuenta cuánto se ignora del yacimiento; se usó en Mingomba (Zambia). El depósito ya se conocía antes de que KoBold entrara, y su producción futura es una proyección. [Intelligent Prospector v2.0, arXiv 2024](https://arxiv.org/pdf/2410.10610), preprint, sin revisión de pares.
- Balance crítico de la exploración con IA: Mingomba es el mejor ejemplo público, pero no es un hallazgo desde cero. [Discovery Alert, diciembre de 2026](https://discoveryalert.com/analysis/ai-mineral-exploration-copper-december-2026/), nota de prensa.

**Antes conviene:** 7.5 Random Forest; 5.8 Procesos gaussianos; 12.6 Geometalurgia y modelo de bloques.

**Lecturas:** Carranza, Geochemical Anomaly and Mineral Prospectivity Mapping in GIS; Rossi y Deutsch, Mineral Resource Estimation.

### [12.17 Muestreo de minerales y QA/QC: Gy y variograma](../12-aplicaciones-especializadas/12-17-muestreo-de-minerales-y-qa-qc-gy-y-variograma/)

**Cubre:** Por qué la muestra suele ser el mayor error; teoría de Pierre Gy: error fundamental, segregación, delimitación y extracción; masa mínima según el tamaño de partícula; muestreo de fajas y pulpas; variograma de proceso e intervalo de muestreo; duplicados, blancos y estándares; precisión, sesgo y cartas de control; efecto en la ley, la conciliación y los modelos.

**Al terminar:**

1. Calcular el error fundamental y la masa mínima de una muestra.
2. Leer un programa de QA/QC y decidir si se acepta el lote.
3. Separar la variación del proceso de la del muestreo y el laboratorio.

**Práctica:** Evaluar con duplicados, blancos y estándares simulados si un laboratorio tiene sesgo, y estimar cuánto del error viene del muestreo.

**Error típico:** Afinar un modelo para bajar un error que en realidad viene de la muestra.

**Antes conviene:** 3.6 ANOVA y diseño de experimentos; 12.3 Control estadístico de procesos; 12.6 Geometalurgia y modelo de bloques.

**Lecturas:** Gy, Sampling for Analytical Purposes; Pitard, Theory of Sampling and Sampling Practice.

### [12.18 Planeamiento de mina: tajo final, fases y secuencia](../12-aplicaciones-especializadas/12-18-planeamiento-de-mina-tajo-final-fases-y-secuencia/)

**Cubre:** Valor económico de un bloque y ley de corte; precedencias y ángulo de talud; tajo final como corte mínimo, Lerchs-Grossmann y pseudoflujo; fases por factor de ingreso; secuencia con capacidad de mina y planta; valor presente y tasa; mezcla; escenarios geológicos y planeamiento estocástico; planes de largo, mediano y corto plazo.

**Al terminar:**

1. Calcular el valor de un bloque y su ley de corte.
2. Hallar el tajo final de una sección con programación lineal o flujo máximo.
3. Medir cuánto cambia el plan cuando cambia la ley simulada.

**Práctica:** Resolver el tajo final y una secuencia de cuatro periodos en una sección de 300 bloques, con 20 escenarios de ley.

**Error típico:** Optimizar con la ley promedio y presentar un solo valor presente, sin riesgo.

**Casos reales:**

- En una mina de hierro de la India, planear con varios escenarios geológicos dio 6 % más de valor presente que planear con uno solo. Es un resultado de cálculo sobre un caso, no de producción. [Application of Stochastic Mine Production Scheduling, 2022](https://www.researchgate.net/publication/362593695_The_Application_of_Stochastic_Mine_Production_Scheduling_in_the_Presence_of_Geological_Uncertainty), artículo técnico.
- MineLib reúne problemas públicos de tajo final y secuencia; un trabajo de 2019 mejoró los resultados de 10 de ellos. [Jélvez, Morales y Nancel-Penard, MPES 2018](https://www.springerprofessional.de/en/open-pit-mine-production-scheduling-improvements-to-minelib-libr/16498446), artículo técnico.

**Antes conviene:** 1.15 Programación lineal y entera; 12.6 Geometalurgia y modelo de bloques; 2.8 Simulación Monte Carlo.

**Lecturas:** Hustrulid, Kuchta y Martin, Open Pit Mine Planning and Design; Dimitrakopoulos (ed.), Advances in Applied Strategic Mine Planning.

### [12.19 Perforación, voladura y de la mina al molino](../12-aplicaciones-especializadas/12-19-perforacion-voladura-y-de-la-mina-al-molino/)

**Cubre:** Malla, burden, espaciamiento, taco y factor de carga; datos que el equipo registra mientras perfora; dureza por taladro; fragmentación con Kuz-Ram y por imágenes; P80 y finos; vibraciones y distancia escalada; daño al talud; dilución por movimiento; efecto en palas, chancado y molino SAG; costo total de la mina al molino.

**Al terminar:**

1. Predecir la curva de fragmentación de una malla.
2. Ajustar una ley de vibración y fijar la carga máxima por retardo.
3. Elegir el factor de carga que minimiza el costo total y no solo el de voladura.

**Práctica:** Comparar tres mallas por fragmentación, vibración y costo total hasta el molino.

**Error típico:** Minimizar el costo de voladura y pagar la diferencia en energía de molienda.

**Casos reales:**

- En Porgera (Papúa Nueva Guinea), rediseñar la voladura para dar más finos subió 15 % el tonelaje del molino SAG. [Maximising SAG mill throughput at Porgera](https://www.academia.edu/21743957/Maximising_SAG_mill_throughput_at_Porgera_gold_mine_by_optimising_blast_fragmentation), artículo técnico.
- Una revisión de proyectos de mina a molino reporta aumentos de tonelaje entre 5 % y 30 %, según la dureza del mineral. El autor es consultor en el tema. [Esen, 2013](https://www.esenmining.com/wp-content/uploads/2025/03/2.Esen-2013.pdf), artículo técnico.
- Con datos de una mina de cobre de Chile, un modelo del molino SAG estimó 4,4 % más de producción al mejorar la fragmentación. Es una simulación, no una medición en planta. [Materials, 2023](https://doi.org/10.3390/ma16083220), artículo técnico.

**Antes conviene:** 12.4 Optimización de molienda y consumo energético; 3.4 Regresión lineal y sus supuestos; 12.6 Geometalurgia y modelo de bloques.

**Lecturas:** Hustrulid, Blasting Principles for Open Pit Mining; Darling (ed.), SME Mining Engineering Handbook.

### [12.20 Clasificación de mineral con sensores (ore sorting)](../12-aplicaciones-especializadas/12-20-clasificacion-de-mineral-con-sensores-ore-sorting/)

**Cubre:** Heterogeneidad y liberación gruesa; clasificar partículas, palas, camiones o fajas; sensores de rayos X, infrarrojo, láser, color y activación neutrónica; de la señal a la decisión por partícula; matriz de confusión y umbral; curva de ley, recuperación y masa; tamaño, humedad y capacidad; valor económico y desmonte que vuelve a ser mineral.

**Al terminar:**

1. Decidir con la heterogeneidad si un mineral se puede clasificar.
2. Construir la curva de ley y recuperación al mover el umbral.
3. Elegir el umbral por valor económico.

**Práctica:** Clasificar partículas simuladas con dos sensores, dibujar la curva de ley y recuperación, y hallar el umbral que más gana.

**Error típico:** Elegir el umbral por exactitud y descartar mineral valioso.

**Casos reales:**

- En San Rafael (Minsur, Puno), sensores de rayos X subieron la ley de estaño de 0,6 % a 2,76 % con 90,4 % de recuperación y solo 20 % del peso. [Rumbo Minero, 2018](https://www.rumbominero.com/peru/noticias/mineria/experiencia-del-ore-sorting-en-san-rafael-y-estudio-con-minerales-de-cobre-polimetalicos/), dato de la empresa o su proveedor.
- Después de instalar esa clasificación, la recuperación de la planta principal de San Rafael pasó de 90,5 % a 92,5 %. [Minerals Engineering, 2019](https://www.academia.edu/99293322/X_ray_transmission_based_ore_sorting_at_the_San_Rafael_tin_mine), artículo técnico.
- En una planta de cal de Alemania, cámaras sobre la faja permitieron aceptar 3 % más material para chancar. [OreScanner, Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa o su proveedor.

**Antes conviene:** 7.3 Regresión logística; 7.9 Métricas de clasificación y regresión; 12.6 Geometalurgia y modelo de bloques.

**Lecturas:** Robben y Wotruba, Sensor-Based Ore Sorting Technology in Mining (Minerals, 2019); Wills y Finch, Wills' Mineral Processing Technology.

### [12.21 Balance metalúrgico y reconciliación de datos](../12-aplicaciones-especializadas/12-21-balance-metalurgico-y-reconciliacion-de-datos/)

**Cubre:** Balance de masa y de metal en un nodo y en un circuito; fórmulas de dos y tres productos; recuperación y su error; mediciones que no cierran; reconciliación por mínimos cuadrados ponderados con restricciones; detección de errores gruesos; redundancia y observabilidad; factores mina-planta; balance en línea y su uso como etiqueta de modelos.

**Al terminar:**

1. Cerrar el balance de un circuito de flotación con mediciones ruidosas.
2. Detectar qué medidor tiene sesgo.
3. Calcular el intervalo de la recuperación.

**Práctica:** Reconciliar tonelajes y leyes de un circuito con siete flujos, encontrar el flujómetro con sesgo y reportar la recuperación con su intervalo.

**Error típico:** Repartir el error por igual entre un pesómetro preciso y una muestra mala.

**Antes conviene:** 3.4 Regresión lineal y sus supuestos; 1.12 Multiplicadores y relajación lagrangiana; 12.17 Muestreo de minerales y QA/QC: Gy y variograma.

**Lecturas:** Narasimhan y Jordache, Data Reconciliation and Gross Error Detection; Wills y Finch, Wills' Mineral Processing Technology.

### [12.22 Flotación: espuma, leyes y recuperación](../12-aplicaciones-especializadas/12-22-flotacion-espuma-leyes-y-recuperacion/)

**Cubre:** Colector, espumante, pH, aire y nivel de espuma; cinética de primer orden y bancos de celdas; curva de ley y recuperación; arrastre y liberación; analizador en línea y sus retardos; sensores virtuales de ley; visión de la espuma: tamaño de burbuja, velocidad y textura; recomendación de consignas; control y límites que pone el operador.

**Al terminar:**

1. Ajustar una cinética de flotación y dimensionar un banco.
2. Predecir la ley del concentrado respetando el retardo del laboratorio.
3. Elegir el punto de operación por valor y no por recuperación.

**Práctica:** Predecir la sílice del concentrado con los datos públicos de una planta de hierro, con validación en el tiempo.

**Error típico:** Usar el hierro del concentrado para predecir su sílice, cuando ambos salen del mismo ensayo.

**Casos reales:**

- En Cerro Verde, modelos de Random Forest y gradient boosting sobre leyes, dureza, P80 y reactivos se asocian a 6,5 % más libras de cobre y 0,8 % más de recuperación. [Bedregal, Torres-Guerra y Soto-Juscamayta, 2025](https://www.iieta.org/download/file/fid/189668), artículo técnico.
- Una revisión de 2026 concluye que la visión artificial de la espuma es la medición sin contacto más madura, y revisa qué necesita un modelo para funcionar como sensor industrial. [Multimodal Flotation Sensing, Sensors, 2026](https://www.mdpi.com/1424-8220/26/17/5560), revisión académica.
- Revisión de una década de aprendizaje automático en flotación: predicción de ley y recuperación, importancia de variables e imágenes de espuma. [Minerals, 2024](https://www.mdpi.com/2075-163X/14/4/331), revisión académica.
- Datos públicos de una planta real de flotación de hierro, para predecir la sílice del concentrado. [OpenML 43311 (también en Kaggle)](https://api.openml.org/d/43311), datos públicos.

**Antes conviene:** 12.2 Soft sensors y calidad en línea; 9.6 Validación temporal y backtesting; 7.6 Gradient Boosting: XGBoost, LightGBM y CatBoost.

**Lecturas:** Wills y Finch, Wills' Mineral Processing Technology; Fuerstenau, Jameson y Yoon (eds.), Froth Flotation: A Century of Innovation.

### [12.23 Lixiviación, espesadores y agua](../12-aplicaciones-especializadas/12-23-lixiviacion-espesadores-y-agua/)

**Cubre:** Lixiviación en pilas y tanques; reactivo, pH, riego, altura y tamaño; cinética de núcleo decreciente y curvas de recuperación; producción de una pila con celdas de distinta edad; recomendación de riego y de cianuro o ácido; espesadores: sedimentación, floculante y torque; agua recuperada y balance de agua; restricciones ambientales.

**Al terminar:**

1. Ajustar una curva de recuperación por celda y proyectar onzas o libras.
2. Comparar un modelo cinético con uno de aprendizaje automático.
3. Controlar un espesador con señales de torque y nivel.

**Práctica:** Proyectar la producción de una pila con 12 celdas de distinta edad y comparar la ecuación cinética con un modelo de boosting.

**Error típico:** Mezclar días de una misma celda entre entrenamiento y prueba.

**Casos reales:**

- En Pucamarca (Minsur), un recomendador para lixiviar oro llegó a una correlación de 0,81 contra 0,60 de la ecuación de Klimpel, con USD 1,4 millones de beneficio el primer año. El resumen llama R² a lo que el texto llama correlación. [Bedregal, Torres-Guerra y Soto-Juscamayta, 2025](https://www.iieta.org/download/file/fid/189668), artículo técnico.

**Antes conviene:** 12.22 Flotación: espuma, leyes y recuperación; 7.6 Gradient Boosting: XGBoost, LightGBM y CatBoost; 3.14 Modelos mixtos y datos de panel.

**Lecturas:** Marsden y House, The Chemistry of Gold Extraction; Schlesinger et al., Extractive Metallurgy of Copper.

### [12.24 Crudo de cemento: LSF, módulos y dosificación](../12-aplicaciones-especializadas/12-24-crudo-de-cemento-lsf-modulos-y-dosificacion/)

**Cubre:** Caliza, arcilla, arena y mineral de hierro; óxidos y módulos LSF, de sílice y de alúmina; mezcla como sistema lineal y como programa lineal; variabilidad de cantera y pila de prehomogeneización; factor de homogeneización; analizador en faja; control de dosificación con retardo; quemabilidad y costo; corrección por la ceniza del combustible.

**Al terminar:**

1. Calcular la mezcla de cuatro materias primas para un LSF y módulos objetivo.
2. Minimizar el costo de la mezcla con restricciones químicas.
3. Diseñar el control de LSF con un análisis por hora.

**Práctica:** Dosificar cuatro materias primas con química variable durante una semana y comparar control fijo, proporcional y óptimo.

**Error típico:** Corregir cada muestra por completo y hacer oscilar el LSF.

**Casos reales:**

- Revisión sobre IA y electricidad en cemento: describe control predictivo en la mezcla de crudo y en la molienda, y gemelos de física y datos. [Sustainability, 2024](https://doi.org/10.3390/su16114798), revisión académica.

**Antes conviene:** 1.2 Sistemas de ecuaciones lineales y eliminación gaussiana; 1.15 Programación lineal y entera; 12.3 Control estadístico de procesos.

**Lecturas:** Taylor, Cement Chemistry; Alsop, Cement Plant Operations Handbook.

### [12.25 Horno de clínker: cal libre, calor y combustibles alternos](../12-aplicaciones-especializadas/12-25-horno-de-clinker-cal-libre-calor-y-combustibles-alternos/)

**Cubre:** Precalentador, calcinador, horno y enfriador; balance térmico y kJ por kg de clínker; cal libre, zona de quemado, torque y NOx; oxígeno y CO; anillos y costra; temperatura de casco y refractario; sensores virtuales con laboratorio cada una o dos horas; combustibles alternos: humedad, poder calorífico y cloro; lógica difusa, control predictivo y autonomía supervisada.

**Al terminar:**

1. Hacer un balance térmico simple y hallar dónde se va el calor.
2. Predecir la cal libre con retardos y con su incertidumbre.
3. Estimar el efecto de un combustible alterno en calor, cal libre y CO₂.

**Práctica:** Construir un sensor virtual de cal libre con datos simulados y medir cuánto calor se ahorra al operar más cerca del límite.

**Error típico:** Quemar de más por miedo a la cal libre y llamarlo margen de seguridad.

**Casos reales:**

- En Mokrá (Chequia), Heidelberg Materials bajó 4 % el costo del combustible y 2 % las emisiones del combustible en el primer mes de operación continua con IA en el horno. [Trellis, 2026](https://trellis.net/article/how-companies-use-sustainability-goals/), nota de prensa.
- Ese mismo proyecto se comprobó alternando un mes con la IA encendida y un mes apagada. Un solo ciclo: conviene repetirlo antes de generalizar. [AI Agents for Manufacturing, 2026](https://aiagentsformanufacturing.com/companies/secil/), nota de prensa.
- En Siggenthal (Suiza), Holcim usa un gemelo digital que combina física y datos, con explicaciones SHAP: entre 150 y 200 kJ menos por kg de clínker. [Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa o su proveedor.
- En Els Monjos (España), sumar sensores virtuales al control del horno bajó 17 % la variación de la cal libre. [Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa o su proveedor.
- Con cámaras visibles e infrarrojas para estimar el poder calorífico, el combustible alterno sin quemar bajó de 6 % a 3 %. [Ripik.AI, Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa o su proveedor.
- En un horno de 5 000 t/día en Wuhu (China), Conch informa 18,5 % menos variación de la cal libre y 1,5 % menos carbón después de ocho meses. [ONUDI, mayo de 2026, p. 32](https://decarbonization.unido.org/wp-content/uploads/2026/05/2026514-ai-in-the-cement-industry.pdf), dato de la empresa o su proveedor.

**Antes conviene:** 12.5 Predicción de calidad de clínker y cemento; 12.2 Soft sensors y calidad en línea; 12.24 Crudo de cemento: LSF, módulos y dosificación.

**Lecturas:** Peray, The Rotary Cement Kiln; Alsop, Cement Plant Operations Handbook.

### [12.26 Cementos con menos clínker y mezclas de concreto](../12-aplicaciones-especializadas/12-26-cementos-con-menos-clinker-y-mezclas-de-concreto/)

**Cubre:** Factor clínker y CO₂ por tonelada; caliza, puzolana, escoria, ceniza y arcilla calcinada; reactividad, finura y agua; resistencia a distintas edades; diseño de mezclas con restricciones; superficie de respuesta y optimización bayesiana con varios objetivos; frontera entre resistencia, costo y CO₂; norma, durabilidad y ensayos de validación.

**Al terminar:**

1. Estimar el CO₂ de un cemento según su composición.
2. Proponer la siguiente mezcla con optimización bayesiana.
3. Leer una frontera de Pareto y defender un punto.

**Práctica:** Hallar en 25 ensayos simulados una mezcla con 30 % menos CO₂ que cumpla la resistencia a 28 días.

**Error típico:** Extrapolar a una adición que no estaba en los ensayos.

**Casos reales:**

- Meta, Amrize y la Universidad de Illinois hallaron con optimización bayesiana una mezcla de concreto que gana resistencia 43 % más rápido, con 35 % menos carbono. [Engineering News-Record, 2025](https://www.enr.com/articles/61140-amrize-meta-partner-on-low-carbon-concrete-for-minnesota-data-center), nota de prensa.
- El modelo de esas mezclas (BOxCrete) y los datos con que se ajustó son abiertos. [Engineering at Meta, 2026](https://engineering.fb.com/2026/03/30/data-center-engineering/ai-for-american-produced-cement-and-concrete/), datos públicos.
- Un estudio con cementos de varios productores examina hasta dónde se puede predecir el desempeño con los ensayos de rutina. [arXiv 2607.22512, 2026](https://arxiv.org/pdf/2607.22512), preprint, sin revisión de pares.

**Antes conviene:** 5.9 Optimización bayesiana; 12.5 Predicción de calidad de clínker y cemento; 3.6 ANOVA y diseño de experimentos.

**Lecturas:** Hewlett y Liska (eds.), Lea's Chemistry of Cement and Concrete; Scrivener et al., Calcined Clay Limestone Cements (2018).

### [12.27 Control avanzado: del PID al control predictivo](../12-aplicaciones-especializadas/12-27-control-avanzado-del-pid-al-control-predictivo/)

**Cubre:** Lazo de control, ganancia, constante de tiempo y retardo; PID y sintonía; identificación con pruebas de escalón; razón y cascada; sistemas expertos y lógica difusa; control predictivo: modelo, horizonte, restricciones y función objetivo; optimizador en tiempo real; operar cerca del límite; modelos aprendidos dentro del control; horas en automático y mantenimiento del controlador.

**Al terminar:**

1. Identificar un modelo de primer orden con retardo a partir de un escalón.
2. Sintonizar un PID y reconocer cuándo no alcanza.
3. Programar un control predictivo pequeño con restricciones.

**Práctica:** Controlar un molino simulado con PID y con control predictivo, y comparar variación, tonelaje y violaciones de límite.

**Error típico:** Instalar control avanzado sobre válvulas, sensores y lazos básicos que no funcionan.

**Casos reales:**

- En Els Monjos (España), sumar sensores virtuales al control del horno bajó 17 % la variación de la cal libre. [Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa o su proveedor.
- Un estudio diseñó un controlador predictivo para moler cemento en un molino de bolas, con un modelo obtenido de pruebas de escalón. Se hizo sobre un simulador industrial. [Scientific Reports, 2024](https://www.nature.com/articles/s41598-024-82708-w), artículo técnico.
- En esa conferencia varios expositores advirtieron que un control basado solo en datos puede ser riesgoso, y que primero hay que estabilizar el proceso. [Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa o su proveedor.
- Cementos Argos informa 38 lazos automáticos en 6 plantas y 5 moliendas, con hasta 5 % menos clínker y hasta 6 % menos energía por tonelada. [ONUDI, mayo de 2026, p. 30](https://decarbonization.unido.org/wp-content/uploads/2026/05/2026514-ai-in-the-cement-industry.pdf), dato de la empresa o su proveedor.

**Antes conviene:** 12.3 Control estadístico de procesos; 12.4 Optimización de molienda y consumo energético; 1.10 Optimización convexa y condiciones KKT.

**Lecturas:** Seborg et al., Process Dynamics and Control; Camacho y Bordons, Model Predictive Control.

### [12.28 Geotecnia y relaves: taludes, radar e InSAR](../12-aplicaciones-especializadas/12-28-geotecnia-y-relaves-taludes-radar-e-insar/)

**Cubre:** Factor de seguridad y probabilidad de falla; cohesión, fricción y presión de agua; variabilidad y simulación; radar de talud, prismas, piezómetros y satélite; velocidad inversa y tiempo de falla; umbrales y plan de respuesta; presas de relaves: piezometría, borde libre y drenaje; alertas con pocos eventos; costo de una falsa alarma y de una alerta perdida.

**Al terminar:**

1. Calcular la probabilidad de falla de un talud por simulación.
2. Estimar el tiempo de falla con velocidad inversa y su incertidumbre.
3. Definir umbrales con un plan de respuesta.

**Práctica:** Analizar una serie de desplazamiento, proyectar la falla con datos hasta tres días antes y medir cuánto cambia el pronóstico cada día.

**Error típico:** Reportar la fecha de falla sin su intervalo, o esperar a tener certeza para evacuar.

**Casos y normas:**

- Cerro Verde usa aprendizaje automático para estimar el potencial de deslizamiento de taludes dentro del tajo. [Minergy](https://minergy.pe/la-revolucion-silenciosa-como-la-inteligencia-artificial-esta-transformando-el-sector-minero-energetico-peruano/), nota de prensa.
- El radar satelital sirve sobre todo para deformaciones lentas y progresivas, porque pasa pocas veces sobre el mismo punto. [Sebothoma, ISSMGE](https://www.issmge.org/uploads/publications/51/135/21._L_Sebothoma.pdf), artículo técnico.
- Un equipo unió radar satelital, un modelo geomecánico y aprendizaje profundo para dar alerta temprana en un depósito de relaves. [Artículo en PubMed Central, 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13385925/), artículo técnico.
- Revisión de monitoreo de relaves: 32 % de los estudios experimentales no cuantifica su incertidumbre. [Geomatics, 2026](https://www.mdpi.com/2673-7418/6/5/124), revisión académica.
- La versión de 2026 del reglamento peruano de seguridad minera trae un anexo sobre monitoreo geotécnico de los depósitos de relaves. Es el anexo 43. Revisa el texto vigente. [D.S. N.° 024-2016-EM y modificatorias, Gobierno del Perú](https://cdn.www.gob.pe/uploads/document/file/6437172/5631689-rsso-reglamento-2026.pdf?v=1774646092), norma o proyecto de norma.

**Antes conviene:** 2.8 Simulación Monte Carlo; 9.10 Detección de anomalías en series; 12.9 Confiabilidad: Weibull, MTBF y análisis RAM.

**Lecturas:** Read y Stacey (eds.), Guidelines for Open Pit Slope Design; Estándar Global de Gestión de Relaves (GISTM, 2020).

### [12.29 Seguridad operacional: fatiga, EPP y proximidad](../12-aplicaciones-especializadas/12-29-seguridad-operacional-fatiga-epp-y-proximidad/)

**Cubre:** Jerarquía de controles y lugar de la analítica; detección de casco, chaleco y personas; fatiga por ojos, bostezos y conducción; proximidad entre equipos y peatones; falsas alarmas y cansancio de alertas; iluminación, polvo y sesgo entre personas; eventos raros: tasas, Poisson y comparación justa; series interrumpidas; privacidad y acuerdo con los trabajadores.

**Al terminar:**

1. Fijar el umbral de una alerta según sus falsas alarmas por turno.
2. Comparar tasas de incidentes con exposición distinta.
3. Evaluar si una medida redujo incidentes con un grupo de control.

**Práctica:** Evaluar con datos simulados un sistema de fatiga: alertas por turno, eventos perdidos y efecto en incidentes con y sin grupo de control.

**Error típico:** Celebrar una baja de incidentes que solo es regreso a la media.

**Casos reales:**

- Con puntos faciales y redes ligeras, un estudio en minas peruanas detectó más de 72 % de los síntomas de fatiga en conductores de camiones. [IEEE, 2022](https://ieeexplore.ieee.org/document/9870046/), artículo técnico.
- Una mina comparó 9 meses antes y 9 después de instalar cámaras con IA, revisión humana y descansos para bajar incidentes por fatiga. Sin grupo de control: no separa el efecto de la cámara del de los descansos. [Zenodo, 2026](https://zenodo.org/records/23061917), preprint, sin revisión de pares.

**Antes conviene:** 8.11 Arquitecturas visuales: ResNet, detección y segmentación; 4.5 Diferencias en diferencias; 2.2 Distribuciones discretas y continuas.

**Lecturas:** Reason, Managing the Risks of Organizational Accidents; Szeliski, Computer Vision: Algorithms and Applications.

### [12.30 Energía y CO2 en planta: medir, pronosticar y reducir](../12-aplicaciones-especializadas/12-30-energia-y-co2-en-planta-medir-pronosticar-y-reducir/)

**Cubre:** Alcances 1, 2 y 3; CO₂ de proceso y de combustible en cemento; factor clínker y calor específico; electricidad por etapa; línea base normalizada por producción y dureza; hora punta, máxima demanda y contratos; desplazamiento de carga de molinos; pronóstico; curva de costo de reducción; captura; reporte y verificación.

**Al terminar:**

1. Calcular el CO₂ por tonelada de cemento separando proceso y combustible.
2. Construir una línea base de energía que descuente producción y dureza.
3. Programar molinos fuera de hora punta sin vaciar los silos.

**Práctica:** Programar una semana de molienda con tarifa horaria, silos y demanda, y calcular el ahorro en soles.

**Error típico:** Comparar el consumo por tonelada de dos meses con producción distinta.

**Casos reales:**

- En Mokrá (Chequia), Heidelberg Materials bajó 4 % el costo del combustible y 2 % las emisiones del combustible en el primer mes de operación continua con IA en el horno. [Trellis, 2026](https://trellis.net/article/how-companies-use-sustainability-goals/), nota de prensa.
- Meta, Amrize y la Universidad de Illinois hallaron con optimización bayesiana una mezcla de concreto que gana resistencia 43 % más rápido, con 35 % menos carbono. [Engineering News-Record, 2025](https://www.enr.com/articles/61140-amrize-meta-partner-on-low-carbon-concrete-for-minnesota-data-center), nota de prensa.

**Antes conviene:** 12.8 Pronóstico de demanda eléctrica y despacho hidrotérmico; 1.15 Programación lineal y entera; 12.4 Optimización de molienda y consumo energético.

**Lecturas:** IEA, Technology Roadmap: Low-Carbon Transition in the Cement Industry (2018); GCCA, Cement CO₂ and Energy Protocol.

### [12.31 Telemetría de flota: combustible, neumáticos y autonomía](../12-aplicaciones-especializadas/12-31-telemetria-de-flota-combustible-neumaticos-y-autonomia/)

**Cubre:** Señales del camión: carga, velocidad, pendiente, frenado y temperatura; limpieza de GPS, tramos y pendientes; combustible por tonelada-kilómetro y su modelo físico; hábitos de operación; vida de neumáticos y TKPH; rutas y estado de la vía; transporte autónomo: qué cambia en productividad y en datos; electrificación.

**Al terminar:**

1. Limpiar trayectorias GPS y hallar tramos y pendientes.
2. Separar en el consumo la ruta, la carga y el operador.
3. Estimar la vida de un neumático con datos incompletos.

**Práctica:** Modelar el combustible por viaje con física y con boosting, y comparar operadores descontando ruta y carga.

**Error típico:** Comparar operadores por litros por hora sin mirar la ruta que les tocó.

**Casos reales:**

- Revisión de 57 estudios en minería superficial: el carguío, el acarreo y la extracción siguen menos explorados que otras etapas. [Applied Sciences, 2026](https://doi.org/10.3390/app16073246), revisión académica.

**Antes conviene:** 12.7 Optimización de despacho y flota; 3.14 Modelos mixtos y datos de panel; 8.16 Modelos híbridos: física, datos y redes informadas.

**Lecturas:** Darling (ed.), SME Mining Engineering Handbook; Hustrulid, Kuchta y Martin, Open Pit Mine Planning and Design.

### [12.32 Capacidad de pago y sobreendeudamiento](../12-aplicaciones-especializadas/12-32-capacidad-de-pago-y-sobreendeudamiento/)

**Cubre:** Voluntad frente a capacidad de pago; ingreso formal, informal e inferido, y su error; cuota sobre ingreso, deuda sobre ingreso y excedente; cuota potencial de líneas no usadas; microempresa: flujo del negocio y del hogar, y estacionalidad; empresa: cobertura del servicio de deuda; caída de ingreso y alza de tasa; límites y excepciones [verificar norma vigente].

**Al terminar:**

1. Calcular la cuota máxima con ingreso incierto y deudas en otras entidades.
2. Usar un ingreso estimado con un valor prudente y no con el promedio.
3. Definir un límite de endeudamiento con datos y no por costumbre.

**Práctica:** Estimar con 12 000 clientes simulados desde qué carga financiera sube el default dentro de cada tramo de puntaje y proponer un límite.

**Error típico:** Evaluar solo la cuota nueva y olvidar las deudas y líneas en otras entidades.

**Antes conviene:** 7.13 Scorecard de crédito: de la logística al puntaje; 6.10 Definición de default, ventanas y cosechas; 7.3 Regresión logística.

**Lecturas:** Reglamento para la Administración del Riesgo de Sobreendeudamiento de Deudores Minoristas, Resolución SBS N.° 6941-2008; EBA, Guidelines on loan origination and monitoring (EBA/GL/2020/06); Thomas, Consumer Credit Models.

### [12.33 Estrategia de admisión: reglas, campeón y retador](../12-aplicaciones-especializadas/12-33-estrategia-de-admision-reglas-campeon-y-retador/)

**Cubre:** Del modelo a la decisión: reglas duras, política, puntaje y capacidad de pago; orden de las reglas y motivo principal de rechazo; matriz de dos puntajes; qué aporta cada regla; excepciones y su seguimiento; campeón y retador: asignación, tamaño, duración y pérdida máxima; simulación histórica y clientes que nunca se aprobaron; despliegue y reversión.

**Al terminar:**

1. Medir qué aporta cada regla que no aporte ya el puntaje.
2. Diseñar una prueba de campeón y retador con pérdida máxima definida.
3. Explicar a un cliente el motivo principal de su rechazo.

**Práctica:** Evaluar en 20 000 solicitudes simuladas seis reglas y un puntaje, quitar las que sobran y diseñar la prueba que lo confirme.

**Error típico:** Cambiar la política para todos a la vez y no poder decir qué funcionó.

**Antes conviene:** 4.3 Experimentos aleatorizados y pruebas A/B; 7.13 Scorecard de crédito: de la logística al puntaje; 12.15 Precio por riesgo, RAROC y estrategia de corte.

**Lecturas:** Siddiqi, Intelligent Credit Scoring; Thomas, Crook y Edelman, Credit Scoring and Its Applications.

### [12.34 Gestión de líneas: aumentos, reducciones y preaprobados](../12-aplicaciones-especializadas/12-34-gestion-de-lineas-aumentos-reducciones-y-preaprobados/)

**Cubre:** Una línea es una opción del cliente: saldo de hoy y exposición al caer; uso y factor de conversión según el riesgo; línea inicial por puntaje e ingreso; aumento, reducción y bloqueo; efecto del aumento en saldo, margen y default; selección adversa y prueba al azar; valor por cliente; reparto con topes de pérdida y capital; preaprobados; provisión de lo no usado.

**Al terminar:**

1. Calcular el valor de aumentar una línea con su pérdida y su capital.
2. Separar el efecto del aumento de la selección del cliente.
3. Repartir un presupuesto de línea entre segmentos con restricciones.

**Práctica:** Repartir 10 millones de línea entre cinco segmentos con una prueba al azar simulada y un tope de pérdida.

**Error típico:** Subir la línea a quien más la usa, que suele ser quien más la necesita.

**Antes conviene:** 7.14 Modelos de LGD y EAD; 12.15 Precio por riesgo, RAROC y estrategia de corte; 4.3 Experimentos aleatorizados y pruebas A/B.

**Lecturas:** Thomas, Consumer Credit Models: Pricing, Profit and Portfolios; Baesens, Roesch y Scheule, Credit Risk Analytics.

### [12.35 Seguimiento de cartera, alertas y pronóstico de pérdidas](../12-aplicaciones-especializadas/12-35-seguimiento-de-cartera-alertas-y-pronostico-de-perdidas/)

**Cubre:** Tablero de cartera: mora por tramo, cosechas, tasas de paso y primer pago incumplido; separar edad, cosecha y momento económico; mora tapada por el crecimiento; alertas tempranas: variables, umbral, anticipo y capacidad del equipo; empresas: señales contables, de pago y de mercado; pronóstico con cosechas y con tasas de paso; contraste con lo real e informe.

**Al terminar:**

1. Leer una tabla de cosechas y separar edad, cosecha y periodo.
2. Diseñar una alerta con su anticipo y su carga de trabajo.
3. Pronosticar las pérdidas de 12 meses con dos métodos y explicar la diferencia.

**Práctica:** Proyectar con tasas de paso y con cosechas las pérdidas de 12 meses de una cartera que crece 40 % al año.

**Error típico:** Decir que la cartera mejora porque el ratio de mora baja, cuando solo creció el saldo.

**Antes conviene:** 6.10 Definición de default, ventanas y cosechas; 2.7 Cadenas de Markov; 13.8 Monitoreo, drift y reentrenamiento.

**Lecturas:** Breeden, Reinventing Retail Lending Analytics; Siddiqi, Intelligent Credit Scoring.

### [12.36 Control de leyes y reconciliación de la mina a la planta](../12-aplicaciones-especializadas/12-36-control-de-leyes-y-reconciliacion-de-la-mina-a-la-planta/)

**Cubre:** Del modelo de recursos al polígono de minado: pozos de voladura, muestreo y ley de corte; error de clasificación, dilución y pérdida; valor de clasificar bien; desplazamiento por la voladura; sensores en pala y en faja, calibrados contra ensayos; factores F1, F2 y F3; reconciliar por mes y por zona; errores que se compensan; qué corregir primero.

**Al terminar:**

1. Calcular dilución, pérdida y valor de un polígono con la ley verdadera simulada.
2. Medir cuánto vale una muestra mejor o un sensor en pala.
3. Leer los factores F1, F2 y F3 y ubicar el error.

**Práctica:** Clasificar en mineral y desmonte 40 bancos simulados con pozos de voladura y con sensor en pala, y armar la reconciliación de seis meses.

**Error típico:** Celebrar que el factor del mes salió 1,00 cuando dos errores se cancelaron.

**Casos reales:**

- Un reporte de Mind the Bridge y BHP menciona a Buenaventura por usar IA en la estimación de recursos y a Antamina por optimizar procesos. [Actualidad Minera, 2025](https://actualidadminera.com/peru-acelera-adopcion-de-ia-en-mineria-y-gana-presencia-en-el-ecosistema-global-de-innovacion/), nota de prensa.

**Antes conviene:** 12.17 Muestreo de minerales y QA/QC: Gy y variograma; 12.6 Geometalurgia y modelo de bloques; 12.21 Balance metalúrgico y reconciliación de datos.

**Lecturas:** Rossi y Deutsch, Mineral Resource Estimation; Verly, Grade Control Classification of Ore and Waste (2005); Parker, Reconciliation Principles for the Mining Industry (2012).

### [12.37 Simulación geoestadística y clasificación de recursos](../12-aplicaciones-especializadas/12-37-simulacion-geoestadistica-y-clasificacion-de-recursos/)

**Cubre:** Por qué el kriging suaviza y qué error causa con una ley de corte; transformación a normal y variograma; simulación por descomposición y secuencial; verificar histograma y variograma; cambio de soporte; probabilidad de superar la ley de corte; riesgo por periodo; malla de sondajes y confianza; medidos, indicados e inferidos según JORC y NI 43-101.

**Al terminar:**

1. Simular cien versiones de un yacimiento que respeten datos y variograma.
2. Comparar tonelaje y metal de kriging y simulación sobre una ley de corte.
3. Decidir cuánto cerrar la malla para un error dado.

**Práctica:** Simular 100 veces un banco con 40 sondajes, comparar con kriging y hallar la malla que da 15 % de error trimestral con 90 % de confianza.

**Error típico:** Usar el mapa de kriging para contar toneladas sobre la ley de corte.

**Antes conviene:** 5.8 Procesos gaussianos; 12.6 Geometalurgia y modelo de bloques; 2.8 Simulación Monte Carlo.

**Lecturas:** Goovaerts, Geostatistics for Natural Resources Evaluation; Chilès y Delfiner, Geostatistics: Modeling Spatial Uncertainty; CRIRSCO, International Reporting Template.

### [12.38 Minería subterránea: ventilación, ciclos y reingreso](../12-aplicaciones-especializadas/12-38-mineria-subterranea-ventilacion-ciclos-y-reingreso/)

**Cubre:** Métodos y ciclo: perforar, volar, ventilar, limpiar, sostener y acarrear; cuello de botella por labor; demanda de aire por personas, equipos diésel y altitud según norma; velocidad mínima; dilución de gases y tiempo de reingreso; ventilación a demanda y ley cúbica del ventilador; ubicación de personas y equipos; radio y datos con cortes.

**Al terminar:**

1. Calcular el aire que exige una mina con la norma peruana.
2. Estimar el tiempo de reingreso con lecturas de gas y su incertidumbre.
3. Medir el ahorro de ventilar a demanda sin romper el mínimo.

**Práctica:** Calcular el aire de una mina a 4 200 m con 12 labores, programar los ventiladores por hora y estimar cuándo se puede volver a entrar tras la voladura.

**Error típico:** Bajar el aire por promedio y dejar una labor por debajo del mínimo legal.

**Norma:**

- El reglamento peruano pide al menos 3 m³/min de aire por persona hasta 1 500 m de altitud, 3 m³/min por cada HP diésel y una velocidad de 20 a 250 m/min en las labores de explotación. Sobre los 1 500 m la exigencia por persona sube. Revisa el texto vigente. [D.S. N.° 024-2016-EM, artículos 247, 248 y 254](https://lpderecho.pe/reglamento-de-seguridad-y-salud-ocupacional-en-mineria-ds-024-2016-em/), norma o proyecto de norma.

**Antes conviene:** 12.10 Simulación de eventos discretos y gemelos digitales; 1.15 Programación lineal y entera; 12.29 Seguridad operacional: fatiga, EPP y proximidad.

**Lecturas:** McPherson, Subsurface Ventilation Engineering; Hustrulid y Bullock, Underground Mining Methods; Reglamento de Seguridad y Salud Ocupacional en Minería, D.S. N.° 024-2016-EM y sus modificatorias.

### [12.39 Centro integrado: tiempos, OEE y control por intervalos](../12-aplicaciones-especializadas/12-39-centro-integrado-tiempos-oee-y-control-por-intervalos/)

**Cubre:** Modelo de tiempos: calendario, disponible, operativo y efectivo; disponibilidad, utilización y OEE; de los estados del equipo a las pérdidas; cascada del plan al real; cuello de botella; control cada dos o cuatro horas con pronóstico de cierre; desviación o ruido; reglas de decisión y escalamiento; qué se gana al juntar mina, planta y mantenimiento.

**Al terminar:**

1. Convertir un registro de estados en tiempos, OEE y toneladas perdidas.
2. Pronosticar el cierre del turno con su intervalo desde la hora cuatro.
3. Separar una desviación real del ruido y decidir quién actúa.

**Práctica:** Con un mes simulado de cuatro equipos, armar la cascada del plan al real y medir cuánto se recupera si se decide a la mitad del turno.

**Error típico:** Perseguir el equipo con peor OEE aunque no sea el cuello de botella.

**Casos reales:**

- Chinalco Perú dice que dirige desde Lima, con un centro integrado, toda la cadena de su mina Toromocho. [Desde Adentro, mayo de 2026](https://www.desdeadentro.pe/2026/05/mineria-digital-el-salto-hacia-la-operacion-integrada-y-autonoma/), dato de la empresa o su proveedor.
- Quellaveco opera con camiones y perforadoras autónomos y un centro integrado de operaciones. [Energiminas, julio de 2026](https://digital.energiminas.com/edicion/128), nota de prensa.

**Antes conviene:** 12.3 Control estadístico de procesos; 12.10 Simulación de eventos discretos y gemelos digitales; 12.7 Optimización de despacho y flota.

**Lecturas:** Global Mining Guidelines Group, A Standardized Time Classification Framework for Mobile Equipment in Surface Mining; ISO 22400-2, indicadores para la gestión de la manufactura; Hopp y Spearman, Factory Physics.

### [12.40 Gestión de alarmas: avalanchas, ruido y secuencias](../12-aplicaciones-especializadas/12-40-gestion-de-alarmas-avalanchas-ruido-y-secuencias/)

**Cubre:** Qué es y qué no es una alarma: acción, consecuencia y tiempo de respuesta; registro de eventos; tasa por operador, avalanchas, alarmas que parpadean, permanentes y las diez peores; banda muerta y retardo; racionalización y prioridades; supresión por estado del equipo; secuencias que se repiten y primera causa; alarmas de un modelo junto a las del control.

**Al terminar:**

1. Calcular tasa, avalanchas y las diez peores desde un registro.
2. Elegir banda muerta y retardo sin perder eventos reales.
3. Encontrar secuencias que se repiten y su primer evento.

**Práctica:** Auditar un mes de alarmas simuladas de un molino, bajar la carga a menos de seis por hora y demostrar que no se perdió ningún evento real.

**Error típico:** Subir el límite de la alarma para que deje de sonar.

**Casos reales:**

- En esa conferencia varios expositores advirtieron que un control basado solo en datos puede ser riesgoso, y que primero hay que estabilizar el proceso. [Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa o su proveedor.

**Antes conviene:** 9.10 Detección de anomalías en series; 12.3 Control estadístico de procesos; 12.27 Control avanzado: del PID al control predictivo.

**Lecturas:** ANSI/ISA-18.2, Management of Alarm Systems for the Process Industries; EEMUA 191, Alarm Systems: A Guide to Design, Management and Procurement; Hollifield y Habibi, The Alarm Management Handbook.

### [12.41 Simular el circuito: molienda, ciclones y flotación](../12-aplicaciones-especializadas/12-41-simular-el-circuito-molienda-ciclones-y-flotacion/)

**Cubre:** Distribución de tamaños y P80; balance poblacional: selección y fractura; tiempo de residencia; hidrociclón: curva de partición, d50 y cortocircuito; circuito cerrado y carga circulante; calibrar con un muestreo reconciliado; simular más tonelaje o mineral más duro; cinética de flotación por tamaño; simuladores comerciales: qué hacen por dentro y dónde fallan.

**Al terminar:**

1. Programar un molino de bolas en circuito cerrado con ciclones.
2. Calibrar el modelo con un muestreo y medir su error en otro.
3. Decir qué escenario se puede simular y cuál no.

**Práctica:** Calibrar un circuito con un muestreo simulado, predecir P80 y carga circulante con 10 % más de tonelaje y comparar con la planta verdadera.

**Error típico:** Calibrar todos los parámetros con un solo muestreo y creerle fuera de ese punto.

**Casos reales:**

- La revista del Instituto de Ingenieros de Minas del Perú revisó dos casos peruanos de gemelos digitales en plantas de minerales. Los retos que señala: unir la red de planta con la de oficina, la calidad del dato, la ciberseguridad y el cambio en la organización. [Revista Minería 586, julio de 2026](https://revistamineria.com.pe/mineria/586/61/), artículo técnico.
- Revisión de gemelos digitales con IA en minería (2015 a 2025): la mayoría trata equipos, plantas y sistemas de operación. [Technologies, 2026](https://www.mdpi.com/2227-7080/14/5/269), revisión académica.

**Antes conviene:** 12.4 Optimización de molienda y consumo energético; 12.21 Balance metalúrgico y reconciliación de datos; 12.22 Flotación: espuma, leyes y recuperación.

**Lecturas:** Napier-Munn et al., Mineral Comminution Circuits: Their Operation and Optimisation; King, Modeling and Simulation of Mineral Processing Systems; Wills y Finch, Wills' Mineral Processing Technology.

### [12.42 Recomendador de consignas: del modelo al operador](../12-aplicaciones-especializadas/12-42-recomendador-de-consignas-del-modelo-al-operador/)

**Cubre:** Del pronóstico a la recomendación; historia en lazo cerrado: el modelo aprende al operador y no al proceso; perturbaciones medidas y pruebas de escalón; función objetivo en dólares por hora; límites, tasa de cambio y zona conocida; incertidumbre; códigos de razón; aceptar, rechazar y registrar; modo sombra, lazo abierto y lazo cerrado; medir el beneficio.

**Al terminar:**

1. Demostrar con datos que el signo aprendido está invertido y corregirlo.
2. Optimizar dentro de límites y de la zona con datos.
3. Medir aceptación y beneficio con encendido y apagado.

**Práctica:** Aprender de un año simulado de un molino operado por personas, recomendar agua y velocidad, y medir el beneficio con 40 bloques al azar.

**Error típico:** Optimizar un modelo entrenado con historia sin preguntar por qué se movió cada variable.

**Casos reales:**

- TITAN tiene optimizadores en tiempo real en más de 80 % de sus hornos y molinos. Informa entre 5 % y 15 % más producción y entre 5 % y 10 % menos energía por tonelada. [ONUDI, mayo de 2026, p. 26](https://decarbonization.unido.org/wp-content/uploads/2026/05/2026514-ai-in-the-cement-industry.pdf), dato de la empresa o su proveedor.
- En Bagdad (Arizona), Freeport ajustó el molino con recomendaciones de un modelo: 5 % más cobre en los meses siguientes y, en un trimestre, 10 % más tonelaje y 1 punto más de recuperación. Lo cuenta la consultora que hizo el proyecto. [McKinsey Quarterly](https://mckinsey.com/capabilities/mckinsey-digital/our-insights/freeport-mcmoran-turns-data-into-value), dato de la empresa o su proveedor.
- En Cerro Verde, modelos de Random Forest y gradient boosting sobre leyes, dureza, P80 y reactivos se asocian a 6,5 % más libras de cobre y 0,8 % más de recuperación. [Bedregal, Torres-Guerra y Soto-Juscamayta, 2025](https://www.iieta.org/download/file/fid/189668), artículo técnico.
- En un horno de 5 000 t/día en Wuhu (China), Conch informa 18,5 % menos variación de la cal libre y 1,5 % menos carbón después de ocho meses. [ONUDI, mayo de 2026, p. 32](https://decarbonization.unido.org/wp-content/uploads/2026/05/2026514-ai-in-the-cement-industry.pdf), dato de la empresa o su proveedor.

**Antes conviene:** 12.27 Control avanzado: del PID al control predictivo; 4.15 Pruebas en planta: encendido, apagado y ahorro real; 8.16 Modelos híbridos: física, datos y redes informadas.

**Lecturas:** Seborg et al., Process Dynamics and Control; Ljung, System Identification: Theory for the User; Skogestad, Plantwide Control: The Search for the Self-optimizing Control Structure (2000).

### [12.43 Horno de cemento: anillos, costras y atascos de ciclones](../12-aplicaciones-especializadas/12-43-horno-de-cemento-anillos-costras-y-atascos-de-ciclones/)

**Cubre:** Ciclo de cloro, azufre y álcalis; relación entre azufre y álcalis; dónde se forman costras, anillos y bolas; señales: presión por ciclón, torque, temperatura del casco, CO y tiro; evento raro: ventana de aviso y evaluación por evento; costo de limpiar, de parar y de avisar en falso; cañones de aire, limpieza y purga de gases con cloro.

**Al terminar:**

1. Calcular cloro, azufre y su relación en la harina caliente.
2. Evaluar un aviso por evento, con su anticipación y sus falsas alarmas por semana.
3. Fijar el umbral con el costo de parar y el de limpiar.

**Práctica:** Avisar atascos de ciclón con 180 días simulados y 14 eventos, y elegir el umbral que cuesta menos.

**Error típico:** Presumir 99,8 % de exactitud por minuto cuando casi nunca hay atasco.

**Antes conviene:** 12.25 Horno de clínker: cal libre, calor y combustibles alternos; 6.8 Desbalance de clases; 9.10 Detección de anomalías en series.

**Lecturas:** Chatterjee, Cement Production Technology: Principles and Practice; Peray, The Rotary Cement Kiln; Duda, Cement Data-Book.

### [12.44 Vida útil restante: degradación y cuándo intervenir](../12-aplicaciones-especializadas/12-44-vida-util-restante-degradacion-y-cuando-intervenir/)

**Cubre:** De la probabilidad de falla al tiempo que queda; indicador de salud; tendencia con efecto por unidad y proceso de Wiener; actualizar con cada medición; distribución y no un solo número; datos censurados; error que cuesta más: tarde que temprano; evaluar según la anticipación; decidir junto con la próxima parada; revestimientos, neumáticos y rodamientos.

**Al terminar:**

1. Ajustar una degradación con diferencias entre unidades.
2. Actualizar la vida restante con mediciones nuevas y dar su intervalo.
3. Elegir entre cambiar en esta parada o esperar a la siguiente.

**Práctica:** Pronosticar el desgaste de 30 revestimientos de molino y decidir en qué parada cambiar cada uno al menor costo esperado.

**Error típico:** Dar un solo número de días y esconder que el intervalo cubre dos paradas.

**Casos reales:**

- En Quellaveco, Anglo American empezó con cuatro bombas de molienda: el modelo avisa de posibles fallas con semanas de anticipación. [Anglo American Perú](https://peru.angloamerican.com/es-es/nuestras-historias/mina-digital/como-la-intelengencia-artificial-esta-revolucionando-la-minera-en-quellaveco), dato de la empresa o su proveedor.
- Holcim vigila más de 800 máquinas críticas en más de 80 plantas con 3 100 modelos. [ONUDI, mayo de 2026, p. 25](https://decarbonization.unido.org/wp-content/uploads/2026/05/2026514-ai-in-the-cement-industry.pdf), dato de la empresa o su proveedor.

**Antes conviene:** 12.1 Mantenimiento predictivo; 12.9 Confiabilidad: Weibull, MTBF y análisis RAM; 5.2 Priors conjugados.

**Lecturas:** Meeker y Escobar, Statistical Methods for Reliability Data; Si et al., Remaining Useful Life Estimation: A Review on the Statistical Data Driven Approaches (2011); Saxena et al., Damage Propagation Modeling for Aircraft Engine Run-to-Failure Simulation (2008).

### [12.45 Causa raíz con datos: eventos y modos de falla](../12-aplicaciones-especializadas/12-45-causa-raiz-con-datos-eventos-y-modos-de-falla/)

**Cubre:** Definir el problema con su pérdida; línea de tiempo que une historiador, alarmas y órdenes; Pareto por horas y gráfico de frecuencia contra duración; crónico o agudo; cinco porqués, espina de pescado y árbol de fallas; modos de falla y sus límites; contrastar hipótesis comparando con turnos sin falla; acción correctiva y prueba de que funcionó.

**Al terminar:**

1. Separar fallas crónicas de agudas y elegir por dónde empezar.
2. Contrastar tres causas candidatas con casos y controles.
3. Comprobar que la corrección redujo la tasa y no fue azar.

**Práctica:** Investigar 180 paradas simuladas de una faja, descartar dos causas que parecían obvias y demostrar la verdadera.

**Error típico:** Quedarse con la causa que coincide en el tiempo sin mirar los turnos en que también estaba y no hubo falla.

**Antes conviene:** 12.9 Confiabilidad: Weibull, MTBF y análisis RAM; 3.3 Pruebas de hipótesis y p-valor; 4.1 Resultados potenciales y efecto promedio del tratamiento.

**Lecturas:** IEC 62740, Root Cause Analysis; Knights, Rethinking Pareto Analysis: Maintenance Applications of Logarithmic Scatterplots (2001); Moubray, Reliability-centred Maintenance.

### [12.46 Paradas de planta: ruta crítica, recursos y riesgo](../12-aplicaciones-especializadas/12-46-paradas-de-planta-ruta-critica-recursos-y-riesgo/)

**Cubre:** Alcance congelado y lista de trabajos; red de precedencias, ruta crítica y holgura; duración incierta y sesgo de rutas que se juntan; simulación del término; cuadrillas y grúas limitadas; reserva; costo de cada hora; qué trabajo entra y cuál espera; hallazgos al abrir el equipo; avance por turno y pronóstico de cierre; lecciones para la próxima.

**Al terminar:**

1. Calcular ruta crítica y holgura de una red de trabajos.
2. Simular el término y prometer una fecha con probabilidad conocida.
3. Programar con cuadrillas limitadas y ver cuánto se alarga.

**Práctica:** Planificar una parada de horno de 25 trabajos, simular 10 000 veces su duración y decidir la reserva y dos trabajos que salen.

**Error típico:** Prometer la duración de la ruta crítica como si fuera el promedio.

**Antes conviene:** 2.8 Simulación Monte Carlo; 1.15 Programación lineal y entera; 12.9 Confiabilidad: Weibull, MTBF y análisis RAM.

**Lecturas:** Lenahan, Turnaround, Shutdown and Outage Management; Pinedo, Scheduling: Theory, Algorithms, and Systems; Goldratt, Cadena crítica.

### [12.47 Caso de negocio en planta: valor, costo y riesgo](../12-aplicaciones-especializadas/12-47-caso-de-negocio-en-planta-valor-costo-y-riesgo/)

**Cubre:** Cuánto vale un punto de recuperación o una tonelada más; ingreso neto de fundición; cuello de botella: ahorro o producción; costo fijo, variable y evitado; línea base; rampa de adopción; inversión, operación y modelo que se degrada; valor actual neto, periodo de recuperación y sensibilidad; simulación; beneficios contados dos veces; revisar después de invertir.

**Al terminar:**

1. Convertir una mejora técnica en dólares por año con sus supuestos.
2. Calcular valor actual neto, recuperación y gráfico de tornado.
3. Detectar un beneficio contado dos veces o que no se cobra.

**Práctica:** Evaluar tres proyectos de datos con presupuesto para uno solo, simular su valor y recomendar con su probabilidad de perder.

**Error típico:** Valorar cada tonelada extra al margen promedio cuando la planta no es el cuello de botella.

**Casos reales:**

- En Bagdad (Arizona), Freeport ajustó el molino con recomendaciones de un modelo: 5 % más cobre en los meses siguientes y, en un trimestre, 10 % más tonelaje y 1 punto más de recuperación. Lo cuenta la consultora que hizo el proyecto. [McKinsey Quarterly](https://mckinsey.com/capabilities/mckinsey-digital/our-insights/freeport-mcmoran-turns-data-into-value), dato de la empresa o su proveedor.
- Cementos Molins predijo la resistencia en una planta de Barcelona y bajó casi 2 % la proporción de clínker. En sus hornos informa entre 2 % y 2,5 % menos consumo térmico y 4 % más producción. [ONUDI, mayo de 2026, p. 22 y 31](https://decarbonization.unido.org/wp-content/uploads/2026/05/2026514-ai-in-the-cement-industry.pdf), dato de la empresa o su proveedor.

**Antes conviene:** 4.15 Pruebas en planta: encendido, apagado y ahorro real; 2.8 Simulación Monte Carlo; 11.7 Comunicación para audiencias ejecutivas.

**Lecturas:** Rudenno, The Mining Valuation Handbook; Runge, Mining Economics and Strategy; Sapag, Preparación y evaluación de proyectos.

## 13 Ingeniería de Software y MLOps

### [13.1 Git y control de versiones](../13-ingenieria-de-software-y-mlops/13-01-git-y-control-de-versiones/)

**Cubre:** Modelo de objetos: blobs, árboles, commits y referencias; ramas, fusión y rebase; resolución de conflictos; deshacer con reset, revert y reflog; flujos de trabajo y revisión de código; mensajes útiles; qué no versionar; datos y modelos con DVC o LFS; secretos filtrados.

**Al terminar:**

1. Explicar qué cambia en cada comando sobre los tres estados.
2. Recuperar un commit perdido.
3. Revisar un pull request con criterio.

**Práctica:** Simular un conflicto entre dos ramas, resolverlo y reconstruir la historia con reflog.

**Error típico:** Subir credenciales o datos de clientes al repositorio.

### [13.2 Código limpio, pruebas y empaquetado](../13-ingenieria-de-software-y-mlops/13-02-codigo-limpio-pruebas-y-empaquetado/)

**Cubre:** Nombres, funciones pequeñas y dependencias explícitas; tipos y validación; pruebas unitarias, de integración y de propiedades con pytest; pruebas para datos y modelos; formato y análisis estático; estructura de paquete y pyproject; documentación; refactorización de un notebook.

**Al terminar:**

1. Convertir un notebook en un paquete instalable.
2. Escribir pruebas que fallen por la razón correcta.
3. Detectar un diseño difícil de probar.

**Práctica:** Empaquetar tu cálculo de WoE, Gini y PSI con pruebas y documentación.

**Error típico:** Probar solo que el código corre, no que el número es correcto.

### [13.3 Pipelines reproducibles](../13-ingenieria-de-software-y-mlops/13-03-pipelines-reproducibles/)

**Cubre:** Reproducibilidad de código, datos, entorno y semilla; pasos idempotentes y parametrizados; Pipeline de scikit-learn; grafos de tareas; versiones de datos; configuración fuera del código; registro de linaje; cuadre de resultados entre desarrollo y producción.

**Al terminar:**

1. Volver a obtener un resultado de hace tres meses.
2. Escribir un paso idempotente.
3. Evitar diferencias entre entrenamiento y uso.

**Práctica:** Llevar un proyecto propio a un solo comando que regenere datos, modelo e informe.

**Error típico:** Guardar el modelo sin la versión de los datos que lo produjo.

### [13.4 Seguimiento de experimentos](../13-ingenieria-de-software-y-mlops/13-04-seguimiento-de-experimentos/)

**Cubre:** Qué registrar: datos, código, parámetros, métricas, artefactos y entorno; MLflow: ejecuciones, experimentos y registro de modelos; comparación honesta; etapas y aprobaciones; búsqueda de hiperparámetros registrada; notas de decisión; retención y costo.

**Al terminar:**

1. Registrar un experimento de forma que otro lo repita.
2. Comparar ejecuciones con criterios definidos antes.
3. Promover un modelo con evidencia.

**Práctica:** Registrar 30 ejecuciones de un modelo de PD y justificar cuál se promueve.

**Error típico:** Elegir la mejor ejecución por la métrica de prueba.

### [13.5 Despliegue de modelos: API y batch](../13-ingenieria-de-software-y-mlops/13-05-despliegue-de-modelos-api-y-batch/)

**Cubre:** Por lotes, en línea y en flujo; API con FastAPI, esquemas y validación; latencia, concurrencia y caché; versionado y compatibilidad; despliegue azul-verde, canario y en sombra; consistencia de variables; respaldo ante fallas; seguridad y autenticación; pruebas de carga.

**Al terminar:**

1. Elegir el modo de despliegue según la decisión.
2. Diseñar el contrato de una API.
3. Planear una reversión en minutos.

**Práctica:** Publicar un modelo como API con validación, registro y prueba de carga.

**Error típico:** Recalcular las variables de otra forma en producción.

### [13.6 Contenedores con Docker](../13-ingenieria-de-software-y-mlops/13-06-contenedores-con-docker/)

**Cubre:** Imagen, contenedor y capas; Dockerfile eficiente y por etapas; dependencias fijas; variables de entorno y secretos; volúmenes y redes; Compose para varios servicios; tamaño y vulnerabilidades; usuario sin privilegios; registro de imágenes; introducción a Kubernetes.

**Al terminar:**

1. Reducir una imagen a la mitad.
2. Explicar por qué se invalida la caché de capas.
3. Levantar una API con su base de datos.

**Práctica:** Contenerizar la API de tu modelo con construcción por etapas y un usuario sin privilegios.

**Error típico:** Guardar claves dentro de la imagen.

### [13.7 CI/CD para ML](../13-ingenieria-de-software-y-mlops/13-07-ci-cd-para-ml/)

**Cubre:** Integración, entrega y despliegue continuos; qué cambia con datos y modelos; pruebas de código, de datos, de modelo y de infraestructura; umbrales de aceptación; entornos y aprobaciones; automatización con GitHub Actions o Azure DevOps; reentrenamiento continuo; reversión.

**Al terminar:**

1. Escribir un flujo que pruebe y publique.
2. Definir una puerta de calidad para un modelo.
3. Separar entornos y secretos.

**Práctica:** Automatizar pruebas y publicación del paquete de validación en cada cambio.

**Error típico:** Desplegar automáticamente un reentrenamiento sin comparar con el modelo vigente.

### [13.8 Monitoreo, drift y reentrenamiento](../13-ingenieria-de-software-y-mlops/13-08-monitoreo-drift-y-reentrenamiento/)

**Cubre:** Deriva de datos, de concepto y de etiqueta; PSI, KS y divergencias; retraso de la etiqueta y métricas sustitutas; monitoreo por segmento; alertas y umbrales; diagnóstico de causa; reentrenar, recalibrar o rediseñar; periodicidad; tablero e informe de seguimiento.

**Al terminar:**

1. Distinguir cambio de población de cambio de relación.
2. Calcular PSI y decidir qué hacer.
3. Diseñar un plan de respuesta.

**Práctica:** Simular un cambio de mezcla y uno de comportamiento y mostrar qué indicador los detecta.

**Error típico:** Reentrenar en cada alerta sin buscar la causa.

### [13.9 Gobierno y riesgo de modelos](../13-ingenieria-de-software-y-mlops/13-09-gobierno-y-riesgo-de-modelos/)

**Cubre:** Ciclo de vida y tres líneas de defensa; inventario y criticidad; documentación y supuestos; validación independiente, hallazgos y planes; aprobación y uso; modelos de terceros y de IA; explicabilidad y equidad; Resolución SBS N.° 00053-2023 y sus modificaciones, SR 26-2 (reemplazó a SR 11-7 en 2026) y Basilea [verificar versión vigente].

**Al terminar:**

1. Clasificar un modelo por criticidad.
2. Redactar un hallazgo con evidencia, impacto y plan.
3. Explicar qué exige la norma y qué es buena práctica.

**Práctica:** Escribir la ficha de inventario y el informe de validación de dos páginas de un modelo propio.

**Error típico:** Documentar el modelo al final, cuando ya nadie recuerda los supuestos.

### [13.10 Validación de modelos de crédito: Gini, KS, PSI y backtesting](../13-ingenieria-de-software-y-mlops/13-10-validacion-de-modelos-de-credito-gini-ks-psi-y-backtesti/)

**Cubre:** Discriminación: AUC, Gini, KS y su intervalo de confianza. Calibración: prueba binomial por grado, Hosmer-Lemeshow, Brier y efecto de la correlación entre defaults. Estabilidad: PSI y análisis por características, umbrales usuales y sus límites. Muestras fuera de tiempo, modelos retadores, carteras con pocos defaults y análisis de sensibilidad. Backtesting de LGD y EAD. Hallazgos, severidad y plan de acción. Cálculo a mano de KS, Gini y PSI con una tabla por deciles.

**Al terminar:**

1. Calcular KS, Gini y PSI a mano con una tabla por deciles.
2. Evaluar la calibración por grado con intervalos.
3. Escribir un dictamen con severidad y plan.

**Práctica:** Validar un modelo de PD de principio a fin y presentar tres hallazgos priorizados.

**Error típico:** Aprobar por buen Gini un modelo mal calibrado.

**Antes conviene:** 13.8 Monitoreo, drift y reentrenamiento; 13.9 Gobierno y riesgo de modelos; 7.9 Métricas de clasificación y regresión.

**Lecturas:** Comité de Basilea, Working Paper 14: Studies on the Validation of Internal Rating Systems; Bellini, IFRS 9 and CECL Credit Risk Modelling and Validation; Siddiqi, Intelligent Credit Scoring (2.ª ed.).

### [13.11 Estructuras de datos, algoritmos y complejidad](../13-ingenieria-de-software-y-mlops/13-11-estructuras-de-datos-algoritmos-y-complejidad/)

**Cubre:** Notación O y medición real; listas, diccionarios, conjuntos, colas y montículos; ordenamiento y búsqueda binaria; recursión y programación dinámica; dos punteros y ventana deslizante; árboles y grafos: BFS, DFS y caminos mínimos; muestreo de reservorio; ejercicios de entrevista.

**Al terminar:**

1. Estimar la complejidad de un código ajeno.
2. Elegir la estructura que evita un bucle anidado.
3. Resolver un problema de programación dinámica.

**Práctica:** Resolver quince ejercicios de tipo entrevista y anotar el patrón de cada uno.

**Error típico:** Optimizar sin medir dónde se va el tiempo.

**Antes conviene:** 13.2 Código limpio, pruebas y empaquetado.

**Lecturas:** Cormen, Leiserson, Rivest y Stein, Introduction to Algorithms.

### [13.12 Python de alto rendimiento](../13-ingenieria-de-software-y-mlops/13-12-python-de-alto-rendimiento/)

**Cubre:** Perfilado de tiempo y memoria; vectorización y localidad de memoria; Numba y Cython; GIL, hilos, procesos y asincronía; joblib; generadores y lectura por partes; formatos columnares; cachés; GPU con CuPy; cuándo reescribir y cuándo comprar más máquina.

**Al terminar:**

1. Encontrar el cuello de botella con un perfilador.
2. Elegir hilos, procesos o asincronía.
3. Acelerar diez veces una función real.

**Práctica:** Acelerar una simulación Monte Carlo con NumPy, Numba y procesos, y graficar la ganancia.

**Error típico:** Usar hilos para cálculo puro en Python.

**Antes conviene:** 13.11 Estructuras de datos, algoritmos y complejidad; 6.14 Manipulación de datos con pandas y Polars.

**Lecturas:** Gorelick y Ozsvald, High Performance Python.

### [13.13 Orquestación, feature stores y pruebas de datos](../13-ingenieria-de-software-y-mlops/13-13-orquestacion-feature-stores-y-pruebas-de-datos/)

**Cubre:** Orquestadores: grafos de tareas, reintentos, dependencias y reprocesos con Airflow o Dagster; cargas incrementales; contratos y pruebas de datos con Great Expectations o dbt; linaje; feature store: definición única, consistencia en línea y fuera de línea y unión a fecha de corte; costos; alertas y guardias.

**Al terminar:**

1. Diseñar un flujo idempotente con reprocesos.
2. Escribir pruebas que detienen una carga mala.
3. Explicar la unión a fecha de corte.

**Práctica:** Orquestar la carga mensual de un modelo de PD con pruebas y aviso de fallas.

**Error típico:** Descubrir por un usuario que los datos llevan tres días sin actualizar.

**Antes conviene:** 13.3 Pipelines reproducibles; 6.15 Datos masivos con Spark y Delta Lake.

**Lecturas:** Reis y Housley, Fundamentals of Data Engineering.

### [13.14 ML en la nube: Azure ML y Databricks](../13-ingenieria-de-software-y-mlops/13-14-ml-en-la-nube-azure-ml-y-databricks/)

**Cubre:** Cómputo, almacenamiento, red e identidad; Azure Machine Learning: espacios de trabajo, trabajos, componentes, registros y puntos de conexión; Databricks: clústeres, Unity Catalog, MLflow, trabajos y servicio de modelos; identidades administradas; costos y apagado; cuándo usar cada uno; ruta hacia certificaciones.

**Al terminar:**

1. Entrenar y desplegar un modelo en una de las dos plataformas.
2. Asignar permisos mínimos con identidades.
3. Estimar y limitar el costo mensual.

**Práctica:** Llevar el modelo de PD de tu portafolio a un punto de conexión con monitoreo y presupuesto.

**Error típico:** Dejar encendido un clúster o usar claves en el código.

**Antes conviene:** 13.5 Despliegue de modelos: API y batch; 6.15 Datos masivos con Spark y Delta Lake.

**Lecturas:** Documentación oficial de Azure Machine Learning (learn.microsoft.com); Documentación oficial de Databricks (docs.databricks.com).

### [13.15 Diseño de sistemas de ML](../13-ingenieria-de-software-y-mlops/13-15-diseno-de-sistemas-de-ml/)

**Cubre:** Requisitos funcionales y no funcionales; planteo del problema y métricas; datos, variables y etiquetas; línea base y evolución; decisión por lotes o en línea; escalado, latencia y disponibilidad; bucles de retroalimentación; fallas y degradación; costo; caso completo como en una entrevista.

**Al terminar:**

1. Dibujar la arquitectura de un sistema completo y defenderla.
2. Estimar carga, latencia y costo.
3. Anticipar bucles de retroalimentación.

**Práctica:** Diseñar en 45 minutos un sistema de decisión de crédito en línea y escribir sus riesgos.

**Error típico:** Dibujar cajas sin números de volumen ni de latencia.

**Antes conviene:** 13.5 Despliegue de modelos: API y batch; 6.12 Del problema de negocio a la variable objetivo.

**Lecturas:** Huyen, Designing Machine Learning Systems (ya está en tu cuaderno).

### [13.16 Privacidad y seguridad de datos en ML](../13-ingenieria-de-software-y-mlops/13-16-privacidad-y-seguridad-de-datos-en-ml/)

**Cubre:** Datos personales y sensibles; principios, consentimiento y derechos según la Ley 29733 y su reglamento (D.S. 016-2024-JUS) [verificar versión vigente]; decisiones automatizadas; minimización y retención; seudonimización, k-anonimato y privacidad diferencial; ataques de inferencia y extracción; aprendizaje federado; accesos y registro.

**Al terminar:**

1. Clasificar los datos de un proyecto y su base legal.
2. Medir el riesgo de reidentificación.
3. Aplicar privacidad diferencial a un conteo.

**Práctica:** Evaluar el impacto en la privacidad de un modelo propio en dos páginas.

**Error típico:** Creer que quitar el nombre y el DNI anonimiza una base.

**Antes conviene:** 13.9 Gobierno y riesgo de modelos; 7.22 Equidad algorítmica y sesgo en modelos.

**Lecturas:** Dwork y Roth, The Algorithmic Foundations of Differential Privacy.

### [13.17 Réplica independiente y modelo retador](../13-ingenieria-de-software-y-mlops/13-17-replica-independiente-y-modelo-retador/)

**Cubre:** Por qué replicar: de la documentación al mismo número; réplica de datos, variables, ajuste y salida; tolerancias y causas de diferencia; revisión de código y de supuestos; modelo retador más simple, más complejo y de otra familia; pruebas de estrés y casos límite; modelos de proveedores sin código; evidencia, versión y semilla; conclusión del validador.

**Al terminar:**

1. Replicar un modelo desde su ficha y explicar cada diferencia.
2. Elegir un retador que ponga a prueba el supuesto central.
3. Escribir qué se replicó, qué no y con qué tolerancia.

**Práctica:** Replicar una scorecard solo con su documento, y enfrentarla a un retador de boosting y a uno de tres variables.

**Error típico:** Volver a correr el código del desarrollador y llamarlo réplica.

**Antes conviene:** 13.10 Validación de modelos de crédito: Gini, KS, PSI y backtesting; 13.9 Gobierno y riesgo de modelos; 13.2 Código limpio, pruebas y empaquetado.

**Lecturas:** Reglamento de Gestión de Riesgos de Modelo, Resolución SBS N.° 00053-2023; SR 26-2 de la Reserva Federal (2026), que reemplazó a SR 11-7; Siddiqi, Intelligent Credit Scoring.

### [13.18 De SAS a Python: leer y migrar código de riesgo](../13-ingenieria-de-software-y-mlops/13-18-de-sas-a-python-leer-y-migrar-codigo-de-riesgo/)

**Cubre:** Por qué queda código SAS en riesgos; paso DATA con BY, RETAIN, FIRST. y LAST.; PROC SQL, MEANS, LOGISTIC y macros, con su par en pandas y statsmodels; lo que cambia el resultado sin avisar: faltantes, fechas, redondeo, percentiles, uniones y evento modelado; inventario y corrida en paralelo; conciliación por registro y criterio de cierre.

**Al terminar:**

1. Leer un programa SAS de riesgo y explicar qué calcula.
2. Reproducir en Python un paso DATA con RETAIN y un PROC LOGISTIC.
3. Cerrar una migración con conciliación por registro y tolerancias.

**Práctica:** Migrar un cálculo de mora máxima y una PD logística, y explicar cada diferencia entre el original y la copia.

**Error típico:** Comparar solo el total de la cartera, donde dos errores opuestos se cancelan.

**Antes conviene:** 13.17 Réplica independiente y modelo retador; 6.13 SQL para análisis: ventanas, CTE y rendimiento; 13.2 Código limpio, pruebas y empaquetado.

**Lecturas:** Baesens, Roesch y Scheule, Credit Risk Analytics: Measurement Techniques, Applications, and Examples in SAS; Documentación oficial de pandas: Comparison with SAS.

### [13.19 Datos industriales en tiempo real: OPC UA, MQTT y borde](../13-ingenieria-de-software-y-mlops/13-19-datos-industriales-en-tiempo-real-opc-ua-mqtt-y-borde/)

**Cubre:** Niveles de la planta: sensor, PLC, DCS, historiador y nube; OPC UA y MQTT: qué resuelve cada uno; nombres de etiquetas y contrato de datos; compresión del historiador y lo que borra; eventos tardíos, desorden y ventanas; calidad del dato; guardar y reenviar; calcular en el borde o en la nube; zonas de red y ciberseguridad.

**Al terminar:**

1. Medir qué pierde una señal con la compresión del historiador.
2. Calcular ventanas con datos tardíos sin contar doble.
3. Decidir qué corre en el borde y qué en la nube.

**Práctica:** Procesar una semana simulada de vibración y temperatura con cortes de red, datos tardíos y repetidos, y entregar indicadores por minuto correctos.

**Error típico:** Entrenar con datos limpios del historiador y servir con datos crudos del borde.

**Casos reales:**

- Antamina describe que primero construyó la arquitectura de datos y después puso en operación los modelos. [Revista Minería 556, enero de 2024](https://revistamineria.com.pe/actualidad/mineria-del-futuro:-como-la-arquitectura-de-datos-potencia-el-machine-learning-y-la-ia), dato de la empresa o su proveedor.
- Para 400 directivos del sector, operar algo cada vez más complejo es el primer riesgo de 2027. La ciberseguridad entró entre los diez primeros: solo 18 % dice ver completos sus sistemas de control industrial. [EY, riesgos y oportunidades en minería y metales 2027](https://www.ey.com/en_sg/insights/mining-metals/risks-opportunities), encuesta.
- La revista del Instituto de Ingenieros de Minas del Perú revisó dos casos peruanos de gemelos digitales en plantas de minerales. Los retos que señala: unir la red de planta con la de oficina, la calidad del dato, la ciberseguridad y el cambio en la organización. [Revista Minería 586, julio de 2026](https://revistamineria.com.pe/mineria/586/61/), artículo técnico.

**Antes conviene:** 6.17 Datos de planta: historiador, laboratorio y mantenimiento; 13.5 Despliegue de modelos: API y batch; 13.16 Privacidad y seguridad de datos en ML.

**Lecturas:** OPC Foundation, OPC Unified Architecture (IEC 62541); OASIS, MQTT 5.0; IEC 62443, seguridad para la automatización industrial; Akidau, Chernyak y Lax, Streaming Systems.

### [13.20 Escalar un modelo a muchas plantas y equipos](../13-ingenieria-de-software-y-mlops/13-20-escalar-un-modelo-a-muchas-plantas-y-equipos/)

**Cubre:** De un piloto a decenas de plantas; un modelo por planta, uno para todas o uno intermedio con efectos por planta; arranque en frío; mapa de etiquetas y configuración en lugar de copias de código; validar dejando una planta fuera; vigilar cientos de modelos: falsas alarmas y prioridades; dueño, versión y retiro; preparación de cada planta.

**Al terminar:**

1. Comparar modelo común, por planta e intermedio con pocos datos.
2. Estimar cuántos datos necesita una planta nueva.
3. Vigilar cientos de modelos sin ahogarse en falsas alarmas.

**Práctica:** Predecir consumo de energía en 13 plantas simuladas, incorporar una nueva con dos semanas de datos y vigilar 300 modelos durante un año.

**Error típico:** Copiar el cuaderno del piloto y cambiarle los nombres de las etiquetas en cada planta.

**Casos reales:**

- Holcim vigila más de 800 máquinas críticas en más de 80 plantas con 3 100 modelos. [ONUDI, mayo de 2026, p. 25](https://decarbonization.unido.org/wp-content/uploads/2026/05/2026514-ai-in-the-cement-industry.pdf), dato de la empresa o su proveedor.
- Cementos Argos informa 38 lazos automáticos en 6 plantas y 5 moliendas, con hasta 5 % menos clínker y hasta 6 % menos energía por tonelada. [ONUDI, mayo de 2026, p. 30](https://decarbonization.unido.org/wp-content/uploads/2026/05/2026514-ai-in-the-cement-industry.pdf), dato de la empresa o su proveedor.
- TITAN tiene optimizadores en tiempo real en más de 80 % de sus hornos y molinos. Informa entre 5 % y 15 % más producción y entre 5 % y 10 % menos energía por tonelada. [ONUDI, mayo de 2026, p. 26](https://decarbonization.unido.org/wp-content/uploads/2026/05/2026514-ai-in-the-cement-industry.pdf), dato de la empresa o su proveedor.

**Antes conviene:** 13.8 Monitoreo, drift y reentrenamiento; 3.14 Modelos mixtos y datos de panel; 13.9 Gobierno y riesgo de modelos.

**Lecturas:** Gelman y Hill, Data Analysis Using Regression and Multilevel/Hierarchical Models; Benjamini y Hochberg, Controlling the False Discovery Rate (1995); Sculley et al., Hidden Technical Debt in Machine Learning Systems (2015).

## 14 Agentes de IA

### [14.1 Fundamentos de LLM y diseño de prompts](../14-agentes-de-ia/14-01-fundamentos-de-llm-y-diseno-de-prompts/)

**Cubre:** Tokens, contexto y generación; temperatura y muestreo; instrucciones, rol, ejemplos y formato; descomposición y razonamiento paso a paso; salidas estructuradas; contexto largo y orden; alucinación y calibración; versiones de prompts y pruebas; elección de modelo por costo y calidad.

**Al terminar:**

1. Escribir un prompt con criterio de éxito y probarlo con 20 casos.
2. Reducir alucinaciones con fuentes y abstención.
3. Elegir modelo por costo y calidad medidos.

**Práctica:** Construir un banco de 30 casos y mejorar un prompt en tres iteraciones registradas.

**Error típico:** Juzgar un prompt por una sola respuesta que salió bien.

### [14.2 RAG: recuperación y generación aumentada](../14-agentes-de-ia/14-02-rag-recuperacion-y-generacion-aumentada/)

**Cubre:** Cuándo recuperar y cuándo no; canal de ingesta, fragmentación, embeddings, índice, recuperación híbrida, reordenamiento y generación con citas; filtros por metadatos y permisos; expansión de consulta; evaluación separada de recuperación y de respuesta; fallas típicas y actualización.

**Al terminar:**

1. Medir Recall@k y fidelidad por separado.
2. Diagnosticar en qué etapa falla una respuesta.
3. Aplicar permisos en la recuperación.

**Práctica:** Construir un RAG sobre diez normas con 40 preguntas de prueba y comparar tres configuraciones.

**Error típico:** Evaluar solo la respuesta final.

### [14.3 Arquitectura de agentes y uso de herramientas](../14-agentes-de-ia/14-03-arquitectura-de-agentes-y-uso-de-herramientas/)

**Cubre:** Bucle de percepción, razonamiento, acción y observación; flujo fijo frente a agente; herramientas: esquema, errores y permisos; ReAct y planificación; estado y contexto; límites de pasos y de costo; intervención humana; patrones de enrutamiento, cadena y paralelo.

**Al terminar:**

1. Decidir entre flujo fijo y agente.
2. Diseñar una herramienta con errores que el modelo pueda corregir.
3. Limitar costo, pasos y permisos.

**Práctica:** Programar un agente mínimo con dos herramientas sin usar un framework.

**Error típico:** Usar un agente donde bastaba una función.

### [14.4 Skills, memoria y planificación](../14-agentes-de-ia/14-04-skills-memoria-y-planificacion/)

**Cubre:** Memoria de trabajo, episódica y semántica; resumen y recuperación de historial; skills como instrucciones y código reutilizables; carga progresiva; planificación, replanificación y descomposición; conflictos entre memorias; olvido y privacidad; evaluación de cada pieza.

**Al terminar:**

1. Escribir una skill con criterio de uso y prueba.
2. Decidir qué se recuerda, por cuánto y quién lo ve.
3. Detectar un plan que no avanza.

**Práctica:** Crear una skill para validar bases de datos y medir su efecto con y sin ella.

**Error típico:** Guardar todo en memoria y degradar las respuestas.

### [14.5 Validación, bucles de corrección y LLM como juez](../14-agentes-de-ia/14-05-validacion-bucles-de-correccion-y-llm-como-juez/)

**Cubre:** Verificación por reglas, por código y por modelo; esquemas y reintentos; autocrítica y límites; LLM como juez: rúbrica, comparación por pares, sesgos de posición, longitud y autopreferencia; acuerdo con humanos; criterios de parada; cuándo escalar a una persona.

**Al terminar:**

1. Escribir una rúbrica verificable.
2. Medir el acuerdo del juez con expertos (kappa).
3. Preferir la verificación por código cuando existe.

**Práctica:** Comparar un juez automático con tu propia calificación en 50 respuestas.

**Error típico:** Usar el mismo modelo para generar y juzgar sin contrastarlo con personas.

### [14.6 Seguridad de agentes y defensa ante inyección de prompts](../14-agentes-de-ia/14-06-seguridad-de-agentes-y-defensa-ante-inyeccion-de-prompts/)

**Cubre:** Modelo de amenazas; inyección directa e indirecta; fuga de datos; herramientas con demasiado permiso; separación entre datos e instrucciones; mínimo privilegio, listas permitidas y aislamiento; confirmación humana; filtrado y registro; pruebas de ataque; lista OWASP para LLM.

**Al terminar:**

1. Dibujar el modelo de amenazas de un agente.
2. Reducir el daño posible aunque la inyección funcione.
3. Diseñar un conjunto de ataques y medir la tasa de éxito.

**Práctica:** Atacar tu propio agente con 20 documentos trampa y corregir sus permisos.

**Error típico:** Confiar la defensa a una frase del prompt.

### [14.7 Evaluación y observabilidad de agentes](../14-agentes-de-ia/14-07-evaluacion-y-observabilidad-de-agentes/)

**Cubre:** Evaluar tareas, pasos y componentes; conjuntos de prueba y casos difíciles; métricas de éxito, costo y latencia; evaluación con jueces y con personas; variabilidad entre corridas; trazas, registros y repetición; regresiones; seguimiento en producción y muestreo de casos.

**Al terminar:**

1. Definir éxito de una tarea de varios pasos.
2. Leer una traza y ubicar la falla.
3. Comparar dos versiones con intervalos.

**Práctica:** Montar una evaluación de 30 tareas con cinco repeticiones y reportar éxito, costo y varianza.

**Error típico:** Medir una vez y declarar que mejoró.

### [14.8 Agentes en banca y en operaciones industriales](../14-agentes-de-ia/14-08-agentes-en-banca-y-en-operaciones-industriales/)

**Cubre:** Casos con valor: revisión documental, atención, análisis de crédito, validación de modelos, mantenimiento y operación de planta; selección por valor y riesgo; responsabilidad y control humano; integración con sistemas; gobierno, auditoría y regulación; piloto, medición y escalamiento.

**Al terminar:**

1. Priorizar casos por valor, riesgo y factibilidad.
2. Definir qué decide el agente y qué decide una persona.
3. Medir el retorno de un piloto.

**Práctica:** Escribir la ficha de un agente para validar modelos, con controles y métricas de piloto.

**Error típico:** Empezar por el caso más vistoso y no por el más medible.

### [14.9 Diseño de experiencia de usuario e interacción humano-agente](../14-agentes-de-ia/14-09-diseno-de-experiencia-de-usuario-e-interaccion-humano-ag/)

**Cubre:** Diseño de interfaces para sistemas autónomos: transparencia de los pasos intermedios, manejo de latencia, predictibilidad, comunicación sin sobrecarga cognitiva y mitigación del sesgo de automatización. Incluye la adopción organizacional de agentes. Nivel intermedio.

**Al terminar:**

1. Diseñar cómo se muestra lo que hace el agente y cómo se corrige.
2. Definir cuándo pedir confirmación.
3. Medir si las personas confían demasiado o muy poco.

**Práctica:** Prototipar la pantalla de un agente que propone y espera aprobación, y probarla con tres usuarios.

**Error típico:** Mostrar todo el razonamiento y ocultar la decisión que importa.

**Antes conviene:** 14.3 Arquitectura de agentes y uso de herramientas; 14.8 Agentes en banca y en operaciones industriales.

### [14.10 Ingeniería de datos para RAG: fragmentación, indexación vectorial y CDC](../14-agentes-de-ia/14-10-ingenieria-de-datos-para-rag-fragmentacion-indexacion-ve/)

**Cubre:** Comparativa de estrategias de chunking (por caracteres, recursiva, por oraciones, semántica y por proposiciones) y su efecto en la calidad y la latencia. Cubre la selección de embeddings y bases vectoriales, la indexación y los pipelines batch frente a streaming con Change Data Capture según la arquitectura FTI. Nivel intermedio a avanzado.

**Al terminar:**

1. Comparar tres estrategias de fragmentación con la misma batería de preguntas.
2. Diseñar una actualización incremental con CDC.
3. Definir los metadatos que permiten filtrar.

**Práctica:** Indexar un conjunto de normas con versiones y comprobar que una derogada ya no aparece.

**Error típico:** Elegir el tamaño de fragmento por costumbre.

**Antes conviene:** 14.2 RAG: recuperación y generación aumentada.

### [14.11 Agentes de ciencia de datos, generación de código y uso de computadora](../14-agentes-de-ia/14-11-agentes-de-ciencia-de-datos-generacion-de-codigo-y-uso-d/)

**Cubre:** Agentes que ejecutan Python, analizan DataFrames, entrenan modelos, aplican RAG sobre repositorios de código y operan interfaces gráficas mediante clics y teclado, con pruebas como el Invoice Test. Nivel intermedio a avanzado.

**Al terminar:**

1. Aislar la ejecución de código y limitar sus permisos.
2. Evaluar un agente que analiza datos contra respuestas conocidas.
3. Reconocer un análisis convincente pero equivocado.

**Práctica:** Pedir a un agente diez análisis con respuesta conocida y clasificar sus errores.

**Error típico:** Aceptar un número sin ver el código que lo produjo.

**Antes conviene:** 14.3 Arquitectura de agentes y uso de herramientas; 14.4 Skills, memoria y planificación.

### [14.12 Sistemas multi-agente y patrones de coordinación](../14-agentes-de-ia/14-12-sistemas-multi-agente-y-patrones-de-coordinacion/)

**Cubre:** Criterios para pasar de un agente único a varios agentes, cinco estrategias de coordinación, procesamiento paralelo, supervisión jerárquica, compartición de tareas y protocolos de comunicación. Incluye la implementación con AutoGen, CrewAI y Swarm. Nivel avanzado.

**Al terminar:**

1. Justificar por qué un solo agente no basta.
2. Elegir el patrón de coordinación.
3. Medir costo y calidad frente a la versión de un agente.

**Práctica:** Construir un par redactor-verificador y demostrar si mejora a un agente único.

**Error típico:** Agregar agentes para resolver un prompt mal escrito.

**Antes conviene:** 14.3 Arquitectura de agentes y uso de herramientas; 14.4 Skills, memoria y planificación.

### [14.13 Optimización de inferencia de LLM: memoria, latencia y costo](../14-agentes-de-ia/14-13-optimizacion-de-inferencia-de-llm-memoria-latencia-y-cos/)

**Cubre:** Cálculo de la huella de memoria de un LLM, compromisos entre latencia y costo, autoescalado de endpoints basado en métricas y costo por traza en sistemas RAG y agénticos. Se limita a lo propio de los LLM y deja Docker, CI/CD y despliegue genérico al ámbito 13. Nivel avanzado.

**Al terminar:**

1. Calcular la memoria de un modelo y de su caché KV.
2. Explicar cuantización, lotes continuos y decodificación especulativa.
3. Estimar el costo por consulta.

**Práctica:** Comparar tres configuraciones de servicio en tiempo al primer token, tokens por segundo y costo.

**Error típico:** Medir la latencia con un solo usuario.

**Antes conviene:** 14.1 Fundamentos de LLM y diseño de prompts; 14.7 Evaluación y observabilidad de agentes.

### [14.14 Alineamiento por preferencias y aprendizaje por refuerzo en agentes](../14-agentes-de-ia/14-14-alineamiento-por-preferencias-y-aprendizaje-por-refuerzo/)

**Cubre:** Alineamiento de LLM mediante RLHF y DPO, y aprendizaje por refuerzo para entrenar políticas de decisión en agentes, con el caso de agentes de trading. No repite el fine-tuning genérico del ámbito 08. Nivel avanzado o de posgrado.

**Al terminar:**

1. Derivar la pérdida de DPO.
2. Distinguir RLHF, DPO y aprendizaje por refuerzo con verificador.
3. Detectar que el modelo explota la recompensa.

**Práctica:** Afinar un modelo pequeño con 500 pares de preferencias y evaluarlo a ciegas.

**Error típico:** Optimizar una recompensa fácil de engañar.

**Antes conviene:** 14.1 Fundamentos de LLM y diseño de prompts; 14.5 Validación, bucles de corrección y LLM como juez; 14.8 Agentes en banca y en operaciones industriales.

### [14.15 Protocolo MCP, llamadas a funciones y salidas estructuradas](../14-agentes-de-ia/14-15-protocolo-mcp-llamadas-a-funciones-y-salidas-estructurad/)

**Cubre:** Contrato de una herramienta: nombre, descripción, esquema y errores; llamadas a funciones en paralelo; salidas con esquema JSON y decodificación restringida; arquitectura MCP: anfitrión, cliente y servidor; herramientas, recursos y plantillas; transporte y autenticación; confianza entre servidores; pruebas y versiones.

**Al terminar:**

1. Escribir un servidor MCP con dos herramientas.
2. Diseñar descripciones que reducen llamadas erróneas.
3. Revisar los riesgos de un servidor de terceros.

**Práctica:** Exponer tu calculadora de WoE y PSI como servidor MCP y usarla desde un agente.

**Error típico:** Dar a una herramienta más permisos de los que necesita.

**Antes conviene:** 14.3 Arquitectura de agentes y uso de herramientas; 14.6 Seguridad de agentes y defensa ante inyección de prompts.

**Lecturas:** Especificación oficial de MCP (modelcontextprotocol.io).

### [14.16 Ajuste eficiente de LLM: LoRA, QLoRA y destilación](../14-agentes-de-ia/14-16-ajuste-eficiente-de-llm-lora-qlora-y-destilacion/)

**Cubre:** Cuándo ajustar y cuándo no; datos de instrucciones: cantidad y calidad; LoRA: descomposición de bajo rango, rango y capas; QLoRA y cuantización a 4 bits; memoria necesaria; hiperparámetros; olvido y evaluación; fusión de adaptadores; destilación de un modelo grande a uno pequeño; licencias y datos.

**Al terminar:**

1. Calcular los parámetros entrenables de LoRA.
2. Preparar un conjunto de instrucciones sin fuga.
3. Decidir entre prompt, RAG y ajuste con evidencia.

**Práctica:** Ajustar un modelo abierto pequeño para clasificar glosas y compararlo con prompt y con TF-IDF.

**Error típico:** Ajustar para enseñar hechos que cambian cada mes.

**Antes conviene:** 8.9 Transfer learning y fine-tuning; 8.13 Preentrenamiento de lenguaje: BERT, GPT y T5.

**Lecturas:** Hu et al., LoRA: Low-Rank Adaptation of Large Language Models (2021); Dettmers et al., QLoRA (2023).

### [14.17 Grafos de conocimiento y GraphRAG](../14-agentes-de-ia/14-17-grafos-de-conocimiento-y-graphrag/)

**Cubre:** Entidades, relaciones y ontología; extracción de tripletas con LLM y su control de calidad; consultas con Cypher; recuperación por vecindario y por caminos; resúmenes por comunidades; combinación con búsqueda vectorial; preguntas de varios saltos; mantenimiento, costo y cuándo no compensa.

**Al terminar:**

1. Diseñar el esquema de un grafo pequeño.
2. Responder una pregunta de varios saltos con el grafo y con vectores.
3. Medir si el grafo mejora lo suficiente.

**Práctica:** Construir el grafo de una norma con sus artículos, definiciones y referencias cruzadas y consultarlo.

**Error típico:** Construir el grafo antes de probar que la búsqueda híbrida no alcanza.

**Antes conviene:** 14.2 RAG: recuperación y generación aumentada; 14.10 Ingeniería de datos para RAG: fragmentación, indexación vectorial y CDC.

**Lecturas:** Essential GraphRAG (está en tu cuaderno 08); Hogan et al., Knowledge Graphs (2021).
