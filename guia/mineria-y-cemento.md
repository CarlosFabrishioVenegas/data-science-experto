# Ciencia de datos en minería y cemento: qué se ha hecho

Investigación del 22 de diciembre de 2026 para armar la especialización Minería y cemento de la plataforma. Reúne 47 casos y estudios con su fuente, y dice de cada uno quién da el dato.

## La pregunta

¿En qué partes de la cadena, de la exploración al despacho de cemento, se han usado datos y aprendizaje automático, con qué resultado y con qué evidencia? De ahí sale qué debe dominar alguien que quiera trabajar en esto.

## Qué dicen las revisiones

- En minería superficial, el carguío, el acarreo y la extracción siguen menos explorados que otras etapas ([Applied Sciences, 2026](https://doi.org/10.3390/app16073246), 57 estudios).
- La revisión general más reciente cubre 99 estudios de 2021 a 2025 ([Algorithms, 2026](https://doi.org/10.3390/a19030197)). Otra, de 2021, revisó 109 artículos de la década anterior ([Jung y Choi](https://doi.org/10.3390/min11020148)).
- Los gemelos digitales con IA se han aplicado sobre todo a equipos, plantas y sistemas de operación ([Technologies, 2026](https://www.mdpi.com/2227-7080/14/5/269)).
- En flotación, la visión de la espuma es la medición sin contacto más madura, y la pregunta abierta es qué necesita un modelo para funcionar como sensor industrial ([Sensors, 2026](https://www.mdpi.com/1424-8220/26/17/5560)).
- En geometalurgia, los métodos que más se repiten son Random Forest, máquinas de soporte vectorial, redes neuronales y gradient boosting. Rinden con el mineral que conocen y empeoran con uno nuevo ([Bedregal y otros, 2025](https://www.iieta.org/download/file/fid/189668)).
- En depósitos de relaves, cerca de un tercio de los estudios experimentales no cuantifica su incertidumbre ([Geomatics, 2026](https://www.mdpi.com/2673-7418/6/5/124)).

## Casos y estudios

### Exploración y mina

- INGEMMET armó mapas de prospectividad con aprendizaje automático a partir de datos de más de 40 depósitos. [Gobierno Digital, sobre proEXPLO 2026](https://gobiernodigital.pe/noticias/peru-el-segundo-pais-de-latinoamerica-que-utiliza-inteligencia-artificial-en-area-minera/), nota de prensa.
- KoBold y Stanford describen un agente que decide dónde perforar teniendo en cuenta cuánto se ignora del yacimiento; se usó en Mingomba (Zambia). El depósito ya se conocía antes de que KoBold entrara, y su producción futura es una proyección. [Intelligent Prospector v2.0, arXiv 2024](https://arxiv.org/pdf/2410.10610), preprint, sin revisión de pares.
- Un reporte de Mind the Bridge y BHP menciona a Buenaventura por usar IA en la estimación de recursos y a Antamina por optimizar procesos. [Actualidad Minera, 2025](https://actualidadminera.com/peru-acelera-adopcion-de-ia-en-mineria-y-gana-presencia-en-el-ecosistema-global-de-innovacion/), nota de prensa.
- En una mina de hierro de la India, planear con varios escenarios geológicos dio 6 % más de valor presente que planear con uno solo. Es un resultado de cálculo sobre un caso, no de producción. [Application of Stochastic Mine Production Scheduling, 2022](https://www.researchgate.net/publication/362593695_The_Application_of_Stochastic_Mine_Production_Scheduling_in_the_Presence_of_Geological_Uncertainty), artículo técnico.
- En Porgera (Papúa Nueva Guinea), rediseñar la voladura para dar más finos subió 15 % el tonelaje del molino SAG. [Maximising SAG mill throughput at Porgera](https://www.academia.edu/21743957/Maximising_SAG_mill_throughput_at_Porgera_gold_mine_by_optimising_blast_fragmentation), artículo técnico.
- Una revisión de proyectos de mina a molino reporta aumentos de tonelaje entre 5 % y 30 %, según la dureza del mineral. El autor es consultor en el tema. [Esen, 2013](https://www.esenmining.com/wp-content/uploads/2025/03/2.Esen-2013.pdf), artículo técnico.
- En San Rafael (Minsur, Puno), sensores de rayos X subieron la ley de estaño de 0,6 % a 2,76 % con 90,4 % de recuperación y solo 20 % del peso. [Rumbo Minero, 2018](https://www.rumbominero.com/peru/noticias/mineria/experiencia-del-ore-sorting-en-san-rafael-y-estudio-con-minerales-de-cobre-polimetalicos/), dato de la empresa o su proveedor.
- Después de instalar esa clasificación, la recuperación de la planta principal de San Rafael pasó de 90,5 % a 92,5 %. [Minerals Engineering, 2019](https://www.academia.edu/99293322/X_ray_transmission_based_ore_sorting_at_the_San_Rafael_tin_mine), artículo técnico.
- Un despacho de camiones que aprende por refuerzo movió entre 18 % y 29 % más material por hora que el mismo sistema sin aprendizaje. Se probó en simulación con datos de una mina chilena. [Applied Sciences, 2026](https://www.mdpi.com/2076-3417/16/5/2343), artículo técnico.
- Otra propuesta de aprendizaje por refuerzo reporta hasta 8,2 % más producción y 4,2 % menos emisiones en despacho. También en simulación. [Universidad de Beihang, Transportmetrica A, 2025](https://research.buaa.edu.cn/en/publications/hierarchical-multiagent-reinforcement-learning-for-sustainable-tr/), artículo técnico.

### Planta concentradora

- En Bagdad (Arizona), Freeport ajustó el molino con recomendaciones de un modelo: 5 % más cobre en los meses siguientes y, en un trimestre, 10 % más tonelaje y 1 punto más de recuperación. Lo cuenta la consultora que hizo el proyecto. [McKinsey Quarterly](https://mckinsey.com/capabilities/mckinsey-digital/our-insights/freeport-mcmoran-turns-data-into-value), dato de la empresa o su proveedor.
- En Cerro Verde, modelos de Random Forest y gradient boosting sobre leyes, dureza, P80 y reactivos se asocian a 6,5 % más libras de cobre y 0,8 % más de recuperación. [Bedregal, Torres-Guerra y Soto-Juscamayta, 2025](https://www.iieta.org/download/file/fid/189668), artículo técnico.
- En Pucamarca (Minsur), un recomendador para lixiviar oro llegó a una correlación de 0,81 contra 0,60 de la ecuación de Klimpel, con USD 1,4 millones de beneficio el primer año. El resumen llama R² a lo que el texto llama correlación. [Bedregal, Torres-Guerra y Soto-Juscamayta, 2025](https://www.iieta.org/download/file/fid/189668), artículo técnico.
- Con datos de una mina de cobre de Chile, un modelo del molino SAG estimó 4,4 % más de producción al mejorar la fragmentación. Es una simulación, no una medición en planta. [Materials, 2023](https://doi.org/10.3390/ma16083220), artículo técnico.
- Una revisión de 2026 concluye que la visión artificial de la espuma es la medición sin contacto más madura, y revisa qué necesita un modelo para funcionar como sensor industrial. [Multimodal Flotation Sensing, Sensors, 2026](https://www.mdpi.com/1424-8220/26/17/5560), revisión académica.

### Cemento y concreto

- Cementos Pacasmayo estima la finura Blaine con un modelo que se aproxima en 95 %: el resultado llega en minutos y antes tomaba cerca de día y medio. [Revista Economía, noviembre de 2026](https://www.revistaeconomia.com/cementos-pacasmayo-multiplica-por-cinco-su-capacidad-de-prospeccion-comercial-con-inteligencia-artificial/), dato de la empresa o su proveedor.
- En Mokrá (Chequia), Heidelberg Materials bajó 4 % el costo del combustible y 2 % las emisiones del combustible en el primer mes de operación continua con IA en el horno. [Trellis, 2026](https://trellis.net/article/how-companies-use-sustainability-goals/), nota de prensa.
- Ese mismo proyecto se comprobó alternando un mes con la IA encendida y un mes apagada. Un solo ciclo: conviene repetirlo antes de generalizar. [AI Agents for Manufacturing, 2026](https://aiagentsformanufacturing.com/companies/secil/), nota de prensa.
- En Siggenthal (Suiza), Holcim usa un gemelo digital que combina física y datos, con explicaciones SHAP: entre 150 y 200 kJ menos por kg de clínker. [Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa o su proveedor.
- En Els Monjos (España), sumar sensores virtuales al control del horno bajó 17 % la variación de la cal libre. [Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa o su proveedor.
- Una cámara infrarroja en el cabezal del horno y una red temporal clasifican la cal libre con cerca de 3 % de error. [ci-tec, Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa o su proveedor.
- KHD combinó ecuaciones y datos para una prensa de rodillos: el error del modelo pasó de 3,47 % a 0,38 %. [Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa o su proveedor.
- Con cámaras visibles e infrarrojas para estimar el poder calorífico, el combustible alterno sin quemar bajó de 6 % a 3 %. [Ripik.AI, Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa o su proveedor.
- En una planta de cal de Alemania, cámaras sobre la faja permitieron aceptar 3 % más material para chancar. [OreScanner, Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa o su proveedor.
- Un estudio diseñó un controlador predictivo para moler cemento en un molino de bolas, con un modelo obtenido de pruebas de escalón. Se hizo sobre un simulador industrial. [Scientific Reports, 2024](https://www.nature.com/articles/s41598-024-82708-w), artículo técnico.
- Meta, Amrize y la Universidad de Illinois hallaron con optimización bayesiana una mezcla de concreto que gana resistencia 43 % más rápido, con 35 % menos carbono. [Engineering News-Record, 2025](https://www.enr.com/articles/61140-amrize-meta-partner-on-low-carbon-concrete-for-minnesota-data-center), nota de prensa.

### Equipos y mantenimiento

- En Quellaveco, Anglo American empezó con cuatro bombas de molienda: el modelo avisa de posibles fallas con semanas de anticipación. [Anglo American Perú](https://peru.angloamerican.com/es-es/nuestras-historias/mina-digital/como-la-intelengencia-artificial-esta-revolucionando-la-minera-en-quellaveco), dato de la empresa o su proveedor.
- Titan Cement lleva mantenimiento predictivo en sus 12 plantas, y Vigier (Suiza) reporta cientos de miles de euros en paradas evitadas. Cifras de los proveedores, sin verificación externa. [Global CementAI 2026](https://www.globalcement.com/conferences/cementai/previous/review-2026), dato de la empresa o su proveedor.

### Taludes, relaves y seguridad

- Cerro Verde usa aprendizaje automático para estimar el potencial de deslizamiento de taludes dentro del tajo. [Minergy](https://minergy.pe/la-revolucion-silenciosa-como-la-inteligencia-artificial-esta-transformando-el-sector-minero-energetico-peruano/), nota de prensa.
- El radar satelital sirve sobre todo para deformaciones lentas y progresivas, porque pasa pocas veces sobre el mismo punto. [Sebothoma, ISSMGE](https://www.issmge.org/uploads/publications/51/135/21._L_Sebothoma.pdf), artículo técnico.
- Un equipo unió radar satelital, un modelo geomecánico y aprendizaje profundo para dar alerta temprana en un depósito de relaves. [Artículo en PubMed Central, 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13385925/), artículo técnico.
- Revisión de monitoreo de relaves: 32 % de los estudios experimentales no cuantifica su incertidumbre. [Geomatics, 2026](https://www.mdpi.com/2673-7418/6/5/124), revisión académica.
- Con puntos faciales y redes ligeras, un estudio en minas peruanas detectó más de 72 % de los síntomas de fatiga en conductores de camiones. [IEEE, 2022](https://ieeexplore.ieee.org/document/9870046/), artículo técnico.
- Una mina comparó 9 meses antes y 9 después de instalar cámaras con IA, revisión humana y descansos para bajar incidentes por fatiga. Sin grupo de control: no separa el efecto de la cámara del de los descansos. [Zenodo, 2026](https://zenodo.org/records/23061917), preprint, sin revisión de pares.

### Revisiones y datos públicos

- Revisión de 99 estudios (2021 a 2025) sobre aprendizaje automático en minería: aplicaciones, algoritmos, beneficios y retos. [Algorithms, 2026](https://doi.org/10.3390/a19030197), revisión académica.
- Revisión de 57 estudios en minería superficial: el carguío, el acarreo y la extracción siguen menos explorados que otras etapas. [Applied Sciences, 2026](https://doi.org/10.3390/app16073246), revisión académica.
- Revisión de gemelos digitales con IA en minería (2015 a 2025): la mayoría trata equipos, plantas y sistemas de operación. [Technologies, 2026](https://www.mdpi.com/2227-7080/14/5/269), revisión académica.
- Revisión de 109 artículos sobre aprendizaje automático en exploración, explotación y cierre de minas. [Jung y Choi, Minerals, 2021](https://doi.org/10.3390/min11020148), revisión académica.
- Revisión de 92 estudios (2004 a 2024) que usan teledetección para caracterizar roca, mineral y desmonte. [European Journal of Remote Sensing, 2025](https://www.tandfonline.com/doi/full/10.1080/22797254.2025.2524622), revisión académica.
- Revisión de una década de aprendizaje automático en flotación: predicción de ley y recuperación, importancia de variables e imágenes de espuma. [Minerals, 2024](https://www.mdpi.com/2075-163X/14/4/331), revisión académica.
- Revisión sobre IA y electricidad en cemento: describe control predictivo en la mezcla de crudo y en la molienda, y gemelos de física y datos. [Sustainability, 2024](https://doi.org/10.3390/su16114798), revisión académica.
- Revisión de sensores virtuales: con un sensor de cal libre se reportó hasta 9,3 % menos combustible en un horno. [Advancements in Soft-Sensor Technologies for Quality Control](https://rims.institutims.rs/bitstream/handle/123456789/1032/bitstream_2509.pdf?sequence=1), revisión académica.
- Un estudio con cementos de varios productores examina hasta dónde se puede predecir el desempeño con los ensayos de rutina. [arXiv 2607.22512, 2026](https://arxiv.org/pdf/2607.22512), preprint, sin revisión de pares.
- Antamina describe que primero construyó la arquitectura de datos y después puso en operación los modelos. [Revista Minería 556, enero de 2024](https://revistamineria.com.pe/actualidad/mineria-del-futuro:-como-la-arquitectura-de-datos-potencia-el-machine-learning-y-la-ia), dato de la empresa o su proveedor.
- Datos públicos de una planta real de flotación de hierro, para predecir la sílice del concentrado. [OpenML 43311 (también en Kaggle)](https://api.openml.org/d/43311), datos públicos.
- MineLib reúne problemas públicos de tajo final y secuencia; un trabajo de 2019 mejoró los resultados de 10 de ellos. [Jélvez, Morales y Nancel-Penard, MPES 2018](https://www.springerprofessional.de/en/open-pit-mine-production-scheduling-improvements-to-minelib-libr/16498446), artículo técnico.
- El modelo de esas mezclas (BOxCrete) y los datos con que se ajustó son abiertos. [Engineering at Meta, 2026](https://engineering.fb.com/2026/03/30/data-center-engineering/ai-for-american-produced-cement-and-concrete/), datos públicos.

## Lo que falta demostrar

- Casi todas las cifras industriales las da la empresa o su proveedor. Pocas salen de una prueba con encendido y apagado. Tema para estudiarlo: [4.15 Pruebas en planta: encendido, apagado y ahorro real](../04-inferencia-causal/04-15-pruebas-en-planta-encendido-apagado-y-ahorro-real/).
- El despacho de camiones que aprende por refuerzo mejora mucho en simulación. Falta verlo en operación. Tema para estudiarlo: [12.7 Optimización de despacho y flota](../12-aplicaciones-especializadas/12-07-optimizacion-de-despacho-y-flota/).
- Los modelos rinden con el mineral que conocen y empeoran con uno nuevo. Tema para estudiarlo: [8.16 Modelos híbridos: física, datos y redes informadas](../08-aprendizaje-profundo/08-16-modelos-hibridos-fisica-datos-y-redes-informadas/).
- En relaves, cerca de un tercio de los estudios experimentales no dice cuánta incertidumbre tiene. Tema para estudiarlo: [12.28 Geotecnia y relaves: taludes, radar e InSAR](../12-aplicaciones-especializadas/12-28-geotecnia-y-relaves-taludes-radar-e-insar/).
- En cemento, varios especialistas piden estabilizar el proceso antes de ponerle IA encima. Tema para estudiarlo: [12.27 Control avanzado: del PID al control predictivo](../12-aplicaciones-especializadas/12-27-control-avanzado-del-pid-al-control-predictivo/).

## Qué estudiar

La especialización tiene 41 temas en 9 etapas. Los marcados con (nuevo) se crearon a partir de esta investigación. Todos tienen lección: teoría, un ejemplo resuelto a mano, código que se ejecutó, casos con su fuente cuando los hay, práctica y preguntas de entrevista.

### Etapa 1. Datos y medición

- [6.17 Datos de planta: historiador, laboratorio y mantenimiento](../06-ciencia-de-datos-y-preprocesamiento/06-17-datos-de-planta-historiador-laboratorio-y-mantenimiento/leccion-claude.md) (nuevo). Juntar historiador, laboratorio y mantenimiento en una tabla confiable.
- [12.17 Muestreo de minerales y QA/QC: Gy y variograma](../12-aplicaciones-especializadas/12-17-muestreo-de-minerales-y-qa-qc-gy-y-variograma/leccion-claude.md) (nuevo). Saber cuánto del error viene de la muestra y no del proceso.
- [12.21 Balance metalúrgico y reconciliación de datos](../12-aplicaciones-especializadas/12-21-balance-metalurgico-y-reconciliacion-de-datos/leccion-claude.md) (nuevo). Cerrar el balance de metal y hallar el medidor con sesgo.
- [12.3 Control estadístico de procesos](../12-aplicaciones-especializadas/12-03-control-estadistico-de-procesos/leccion-claude.md). Separar el ruido de un cambio real en la planta.

### Etapa 2. Geología y plan de mina

- [12.16 Exploración mineral: mapas de prospectividad](../12-aplicaciones-especializadas/12-16-exploracion-mineral-mapas-de-prospectividad/leccion-claude.md) (nuevo). Dónde perforar primero y con cuánta certeza.
- [12.6 Geometalurgia y modelo de bloques](../12-aplicaciones-especializadas/12-06-geometalurgia-y-modelo-de-bloques/leccion-claude.md). Del sondaje al modelo de bloques: ley, dureza y recuperación.
- [5.8 Procesos gaussianos](../05-metodos-bayesianos/05-08-procesos-gaussianos/leccion-claude.md). La base del kriging: estimar entre puntos con su incertidumbre.
- [1.15 Programación lineal y entera](../01-matematicas-y-analisis/01-15-programacion-lineal-y-entera/leccion-claude.md). Escribir mezclas, turnos y secuencias como un problema con restricciones.
- [12.18 Planeamiento de mina: tajo final, fases y secuencia](../12-aplicaciones-especializadas/12-18-planeamiento-de-mina-tajo-final-fases-y-secuencia/leccion-claude.md) (nuevo). Qué extraer, en qué orden y con cuánto riesgo.

### Etapa 3. Operación de mina

- [12.19 Perforación, voladura y de la mina al molino](../12-aplicaciones-especializadas/12-19-perforacion-voladura-y-de-la-mina-al-molino/leccion-claude.md) (nuevo). Romper la roca pensando en el molino y no solo en la voladura.
- [12.20 Clasificación de mineral con sensores (ore sorting)](../12-aplicaciones-especializadas/12-20-clasificacion-de-mineral-con-sensores-ore-sorting/leccion-claude.md) (nuevo). Separar el desmonte antes de gastar energía en molerlo.
- [12.7 Optimización de despacho y flota](../12-aplicaciones-especializadas/12-07-optimizacion-de-despacho-y-flota/leccion-claude.md). Asignar camiones a palas sin crear colas.
- [12.31 Telemetría de flota: combustible, neumáticos y autonomía](../12-aplicaciones-especializadas/12-31-telemetria-de-flota-combustible-neumaticos-y-autonomia/leccion-claude.md) (nuevo). Explicar combustible y neumáticos descontando la ruta.
- [12.10 Simulación de eventos discretos y gemelos digitales](../12-aplicaciones-especializadas/12-10-simulacion-de-eventos-discretos-y-gemelos-digitales/leccion-claude.md). Probar cambios en una mina o un despacho simulados.

### Etapa 4. Planta concentradora

- [12.4 Optimización de molienda y consumo energético](../12-aplicaciones-especializadas/12-04-optimizacion-de-molienda-y-consumo-energetico/leccion-claude.md). Energía por tonelada, carga circulante y dureza del mineral.
- [12.22 Flotación: espuma, leyes y recuperación](../12-aplicaciones-especializadas/12-22-flotacion-espuma-leyes-y-recuperacion/leccion-claude.md) (nuevo). Ley contra recuperación: el punto de operación que más vale.
- [12.23 Lixiviación, espesadores y agua](../12-aplicaciones-especializadas/12-23-lixiviacion-espesadores-y-agua/leccion-claude.md) (nuevo). Proyectar la producción de una pila y recuperar agua.
- [12.2 Soft sensors y calidad en línea](../12-aplicaciones-especializadas/12-02-soft-sensors-y-calidad-en-linea/leccion-claude.md). Estimar en minutos lo que el laboratorio tarda horas.

### Etapa 5. Cemento

- [12.24 Crudo de cemento: LSF, módulos y dosificación](../12-aplicaciones-especializadas/12-24-crudo-de-cemento-lsf-modulos-y-dosificacion/leccion-claude.md) (nuevo). Dosificar caliza, arcilla, arena y hierro para un LSF estable.
- [12.25 Horno de clínker: cal libre, calor y combustibles alternos](../12-aplicaciones-especializadas/12-25-horno-de-clinker-cal-libre-calor-y-combustibles-alternos/leccion-claude.md) (nuevo). Cal libre, calor y combustibles alternos en el horno.
- [12.5 Predicción de calidad de clínker y cemento](../12-aplicaciones-especializadas/12-05-prediccion-de-calidad-de-clinker-y-cemento/leccion-claude.md). Predecir clínker, finura y resistencia a 28 días.
- [5.9 Optimización bayesiana](../05-metodos-bayesianos/05-09-optimizacion-bayesiana/leccion-claude.md). Elegir el siguiente ensayo cuando cada uno tarda 28 días.
- [12.26 Cementos con menos clínker y mezclas de concreto](../12-aplicaciones-especializadas/12-26-cementos-con-menos-clinker-y-mezclas-de-concreto/leccion-claude.md) (nuevo). Bajar el clínker sin perder resistencia.

### Etapa 6. Control y optimización

- [3.6 ANOVA y diseño de experimentos](../03-estadistica-e-inferencia/03-06-anova-y-diseno-de-experimentos/leccion-claude.md). Mover varias variables a la vez y aprender de cada prueba.
- [12.27 Control avanzado: del PID al control predictivo](../12-aplicaciones-especializadas/12-27-control-avanzado-del-pid-al-control-predictivo/leccion-claude.md) (nuevo). Del PID al controlador que anticipa y respeta límites.
- [8.16 Modelos híbridos: física, datos y redes informadas](../08-aprendizaje-profundo/08-16-modelos-hibridos-fisica-datos-y-redes-informadas/leccion-claude.md) (nuevo). Unir las ecuaciones de la planta con lo que dicen los datos.
- [4.15 Pruebas en planta: encendido, apagado y ahorro real](../04-inferencia-causal/04-15-pruebas-en-planta-encendido-apagado-y-ahorro-real/leccion-claude.md) (nuevo). Demostrar que el ahorro es real y no un mineral más blando.

### Etapa 7. Equipos y mantenimiento

- [12.1 Mantenimiento predictivo](../12-aplicaciones-especializadas/12-01-mantenimiento-predictivo/leccion-claude.md). Avisar la falla con tiempo para programar la parada.
- [9.14 Análisis espectral y estacionalidad múltiple](../09-series-de-tiempo-y-forecasting/09-14-analisis-espectral-y-estacionalidad-multiple/leccion-claude.md). Leer una vibración en frecuencia.
- [9.10 Detección de anomalías en series](../09-series-de-tiempo-y-forecasting/09-10-deteccion-de-anomalias-en-series/leccion-claude.md). Detectar comportamientos raros sin ejemplos de falla.
- [12.9 Confiabilidad: Weibull, MTBF y análisis RAM](../12-aplicaciones-especializadas/12-09-confiabilidad-weibull-mtbf-y-analisis-ram/leccion-claude.md). Weibull, disponibilidad y cuándo reemplazar.
- [12.11 Inventarios, repuestos y demanda intermitente](../12-aplicaciones-especializadas/12-11-inventarios-repuestos-y-demanda-intermitente/leccion-claude.md). Qué repuestos tener y cuántos.

### Etapa 8. Energía, relaves y seguridad

- [12.8 Pronóstico de demanda eléctrica y despacho hidrotérmico](../12-aplicaciones-especializadas/12-08-pronostico-de-demanda-electrica-y-despacho-hidrotermico/leccion-claude.md). Pronosticar la demanda y entender el costo de la energía.
- [12.30 Energía y CO2 en planta: medir, pronosticar y reducir](../12-aplicaciones-especializadas/12-30-energia-y-co2-en-planta-medir-pronosticar-y-reducir/leccion-claude.md) (nuevo). Medir el CO₂ y mover carga fuera de la hora punta.
- [12.28 Geotecnia y relaves: taludes, radar e InSAR](../12-aplicaciones-especializadas/12-28-geotecnia-y-relaves-taludes-radar-e-insar/leccion-claude.md) (nuevo). Vigilar taludes y relaves con umbrales que se cumplen.
- [8.5 Redes convolucionales](../08-aprendizaje-profundo/08-05-redes-convolucionales/leccion-claude.md). La base de la visión: filtros que aprenden.
- [8.11 Arquitecturas visuales: ResNet, detección y segmentación](../08-aprendizaje-profundo/08-11-arquitecturas-visuales-resnet-deteccion-y-segmentacion/leccion-claude.md). Detectar objetos y separar regiones en una imagen.
- [12.29 Seguridad operacional: fatiga, EPP y proximidad](../12-aplicaciones-especializadas/12-29-seguridad-operacional-fatiga-epp-y-proximidad/leccion-claude.md) (nuevo). Fatiga, EPP y proximidad sin inundar de alertas.

### Etapa 9. Llevarlo a la planta

- [13.5 Despliegue de modelos: API y batch](../13-ingenieria-de-software-y-mlops/13-05-despliegue-de-modelos-api-y-batch/leccion-claude.md). Poner el modelo al servicio del operador.
- [13.8 Monitoreo, drift y reentrenamiento](../13-ingenieria-de-software-y-mlops/13-08-monitoreo-drift-y-reentrenamiento/leccion-claude.md). Notar cuándo cambió el mineral o el sensor.
- [14.8 Agentes en banca y en operaciones industriales](../14-agentes-de-ia/14-08-agentes-en-banca-y-en-operaciones-industriales/leccion-claude.md). Dónde ayuda un agente en mantenimiento y operación.

## Cómo se buscó

- Búsqueda web en inglés y español, con 17 consultas y 3 páginas leídas completas: revisiones de aprendizaje automático en minería y en cemento, exploración, planeamiento, voladura, clasificación con sensores, despacho, flotación, control de hornos y molinos, relaves, fatiga, mezclas de concreto, datos públicos y casos en Perú.
- Entró lo que tenía fuente localizable y un dato concreto. Quedaron fuera las páginas de proveedores que solo prometen porcentajes.
- Cada caso lleva su tipo de evidencia: revisión académica, artículo técnico, preprint, dato de la empresa o nota de prensa.

## Límites

- No es una revisión sistemática. Hay trabajos que no aparecieron en la búsqueda, sobre todo los que no están en abierto.
- De la mayoría de artículos se leyó el resumen y no el texto completo. Antes de citar una cifra en una tesis o en un informe, abre la fuente.
- Las cifras de empresas y proveedores no tienen verificación externa.
- La búsqueda, la síntesis y la redacción se hicieron con ayuda de Claude (Anthropic).
