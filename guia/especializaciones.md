# Las cuatro especializaciones

Cuatro listas de estudio armadas con temas de los 14 ámbitos. Son 137 temas distintos, porque varios sirven en más de una lista. Todos tienen lección: teoría, ejemplo resuelto a mano, código que se ejecutó, práctica y preguntas de entrevista. La de RAG (14.2) está en la plataforma; en su carpeta va el notebook resuelto. Los números de los ejemplos son simulados, salvo cuando se cita una fuente.

## Índice

- [Agentes](#agentes) · 23 temas
- [Risk Analytics](#risk-analytics) · 56 temas
- [Minería y cemento](#minería-y-cemento) · 66 temas
- [Validación de modelos de riesgo](#validación-de-modelos-de-riesgo) · 27 temas

## Agentes

De entender el modelo a tener un agente con herramientas, evaluado y en producción.

**Etapa 1. El modelo por dentro**

- [8.7 Atención y Transformers](../08-aprendizaje-profundo/08-07-atencion-y-transformers/leccion-claude.md). Qué hace la atención y por qué el contexto tiene límite.
- [8.13 Preentrenamiento de lenguaje: BERT, GPT y T5](../08-aprendizaje-profundo/08-13-preentrenamiento-de-lenguaje-bert-gpt-y-t5/leccion-claude.md). Qué aprende un modelo de lenguaje antes de que lo uses.
- [14.1 Fundamentos de LLM y diseño de prompts](../14-agentes-de-ia/14-01-fundamentos-de-llm-y-diseno-de-prompts/leccion-claude.md). Tokens, temperatura e instrucciones que dan respuestas estables.
- [8.9 Transfer learning y fine-tuning](../08-aprendizaje-profundo/08-09-transfer-learning-y-fine-tuning/leccion-claude.md). Cuándo ajustar el modelo y cuándo basta un buen prompt.
- [14.16 Ajuste eficiente de LLM: LoRA, QLoRA y destilación](../14-agentes-de-ia/14-16-ajuste-eficiente-de-llm-lora-qlora-y-destilacion/leccion-claude.md). Ajustar un modelo con poca memoria usando LoRA.

**Etapa 2. Conocimiento**

- [14.10 Ingeniería de datos para RAG: fragmentación, indexación vectorial y CDC](../14-agentes-de-ia/14-10-ingenieria-de-datos-para-rag-fragmentacion-indexacion-ve/leccion-claude.md). Fragmentar, indexar y mantener al día los documentos.
- [14.2 RAG: recuperación y generación aumentada](../14-agentes-de-ia/14-02-rag-recuperacion-y-generacion-aumentada/). Recuperar, reordenar y citar para que responda con tus fuentes.
- [14.17 Grafos de conocimiento y GraphRAG](../14-agentes-de-ia/14-17-grafos-de-conocimiento-y-graphrag/leccion-claude.md). Cuando la respuesta une varios documentos: grafos.

**Etapa 3. Herramientas y memoria**

- [14.3 Arquitectura de agentes y uso de herramientas](../14-agentes-de-ia/14-03-arquitectura-de-agentes-y-uso-de-herramientas/leccion-claude.md). El ciclo del agente: decide, usa una herramienta y revisa.
- [14.15 Protocolo MCP, llamadas a funciones y salidas estructuradas](../14-agentes-de-ia/14-15-protocolo-mcp-llamadas-a-funciones-y-salidas-estructurad/leccion-claude.md). Escribir herramientas que el modelo use bien, con MCP.
- [14.4 Skills, memoria y planificación](../14-agentes-de-ia/14-04-skills-memoria-y-planificacion/leccion-claude.md). Qué recuerda, qué planifica y qué reutiliza.
- [14.12 Sistemas multi-agente y patrones de coordinación](../14-agentes-de-ia/14-12-sistemas-multi-agente-y-patrones-de-coordinacion/leccion-claude.md). Cuándo conviene repartir el trabajo entre varios agentes.
- [14.11 Agentes de ciencia de datos, generación de código y uso de computadora](../14-agentes-de-ia/14-11-agentes-de-ciencia-de-datos-generacion-de-codigo-y-uso-d/leccion-claude.md). Agentes que escriben y ejecutan Python con tus datos.

**Etapa 4. Confianza**

- [14.5 Validación, bucles de corrección y LLM como juez](../14-agentes-de-ia/14-05-validacion-bucles-de-correccion-y-llm-como-juez/leccion-claude.md). Que el agente se corrija antes de responder.
- [14.7 Evaluación y observabilidad de agentes](../14-agentes-de-ia/14-07-evaluacion-y-observabilidad-de-agentes/leccion-claude.md). Medir aciertos, costo y cada paso que dio.
- [14.6 Seguridad de agentes y defensa ante inyección de prompts](../14-agentes-de-ia/14-06-seguridad-de-agentes-y-defensa-ante-inyeccion-de-prompts/leccion-claude.md). Defenderlo de instrucciones escondidas en los documentos.
- [14.14 Alineamiento por preferencias y aprendizaje por refuerzo en agentes](../14-agentes-de-ia/14-14-alineamiento-por-preferencias-y-aprendizaje-por-refuerzo/leccion-claude.md). Cómo se entrenan las preferencias de un modelo: RLHF y DPO.

**Etapa 5. Producción**

- [13.5 Despliegue de modelos: API y batch](../13-ingenieria-de-software-y-mlops/13-05-despliegue-de-modelos-api-y-batch/leccion-claude.md). Servir el agente por API o por lotes.
- [14.13 Optimización de inferencia de LLM: memoria, latencia y costo](../14-agentes-de-ia/14-13-optimizacion-de-inferencia-de-llm-memoria-latencia-y-cos/leccion-claude.md). Bajar la latencia y el costo sin perder calidad.
- [13.8 Monitoreo, drift y reentrenamiento](../13-ingenieria-de-software-y-mlops/13-08-monitoreo-drift-y-reentrenamiento/leccion-claude.md). Detectar cuándo empieza a fallar.
- [14.9 Diseño de experiencia de usuario e interacción humano-agente](../14-agentes-de-ia/14-09-diseno-de-experiencia-de-usuario-e-interaccion-humano-ag/leccion-claude.md). Mostrar lo que hace y pedir aprobación cuando toca.
- [13.9 Gobierno y riesgo de modelos](../13-ingenieria-de-software-y-mlops/13-09-gobierno-y-riesgo-de-modelos/leccion-claude.md). Responsables, límites y registro de decisiones.
- [14.8 Agentes en banca y en operaciones industriales](../14-agentes-de-ia/14-08-agentes-en-banca-y-en-operaciones-industriales/leccion-claude.md). Casos en banca y en planta, de la idea al piloto.

## Risk Analytics

Riesgo de crédito de punta a punta: datos, PD, LGD y EAD, provisión, capital, decisión de crédito y seguimiento de la cartera.

Qué pide el mercado y qué tema cubre cada pedido está en [qué pide el mercado en riesgo de crédito](risk-analytics.md).

**Etapa 1. Datos y default**

- [6.12 Del problema de negocio a la variable objetivo](../06-ciencia-de-datos-y-preprocesamiento/06-12-del-problema-de-negocio-a-la-variable-objetivo/leccion-claude.md). Qué decisión apoya el modelo y qué vas a predecir.
- [6.13 SQL para análisis: ventanas, CTE y rendimiento](../06-ciencia-de-datos-y-preprocesamiento/06-13-sql-para-analisis-ventanas-cte-y-rendimiento/leccion-claude.md). Armar en SQL la base a fecha de corte, sin duplicados.
- [6.15 Datos masivos con Spark y Delta Lake](../06-ciencia-de-datos-y-preprocesamiento/06-15-datos-masivos-con-spark-y-delta-lake/leccion-claude.md). Lo mismo con millones de filas al mes, en PySpark.
- [13.18 De SAS a Python: leer y migrar código de riesgo](../13-ingenieria-de-software-y-mlops/13-18-de-sas-a-python-leer-y-migrar-codigo-de-riesgo/leccion-claude.md). Entender el código SAS que ya existe y pasarlo a Python sin cambiar el resultado.
- [6.2 Calidad de datos y valores faltantes](../06-ciencia-de-datos-y-preprocesamiento/06-02-calidad-de-datos-y-valores-faltantes/leccion-claude.md). Faltantes, duplicados y datos de buró antes de armar la base.
- [6.10 Definición de default, ventanas y cosechas](../06-ciencia-de-datos-y-preprocesamiento/06-10-definicion-de-default-ventanas-y-cosechas/leccion-claude.md). Qué cuenta como malo, qué ventana usar y cuándo madura una cosecha.
- [6.9 Fuga de datos y partición train/valid/test](../06-ciencia-de-datos-y-preprocesamiento/06-09-fuga-de-datos-y-particion-train-valid-test/leccion-claude.md). Que ninguna variable use información posterior a la solicitud.
- [6.18 Crédito sin historial: flujo de caja y datos alternativos](../06-ciencia-de-datos-y-preprocesamiento/06-18-credito-sin-historial-flujo-de-caja-y-datos-alternativos/leccion-claude.md). Evaluar con movimientos de cuenta a quien no tiene historial.

**Etapa 2. Variables**

- [2.4 Probabilidad condicional y teorema de Bayes](../02-probabilidad/02-04-probabilidad-condicional-y-teorema-de-bayes/leccion-claude.md). De la tasa de malos a los odds: la base del WoE.
- [6.11 Binning, WoE e Information Value](../06-ciencia-de-datos-y-preprocesamiento/06-11-binning-woe-e-information-value/leccion-claude.md). Agrupar, calcular WoE e IV y revisar que el orden tenga sentido.
- [6.7 Selección de variables](../06-ciencia-de-datos-y-preprocesamiento/06-07-seleccion-de-variables/leccion-claude.md). Quedarte con pocas variables, estables y fáciles de explicar.

**Etapa 3. Scorecard de admisión**

- [3.5 Modelos lineales generalizados](../03-estadistica-e-inferencia/03-05-modelos-lineales-generalizados/leccion-claude.md). Por qué la logística es el modelo natural para la PD.
- [7.3 Regresión logística](../07-aprendizaje-automatico/07-03-regresion-logistica/leccion-claude.md). Coeficientes, signos y odds: el modelo base de la PD.
- [7.13 Scorecard de crédito: de la logística al puntaje](../07-aprendizaje-automatico/07-13-scorecard-de-credito-de-la-logistica-al-puntaje/leccion-claude.md). Convertir el modelo en puntos y elegir el corte.
- [6.8 Desbalance de clases](../06-ciencia-de-datos-y-preprocesamiento/06-08-desbalance-de-clases/leccion-claude.md). Cuando hay pocos malos: muestreo, pesos y corrección de la PD.
- [4.10 Inferencia de rechazados y sesgo de selección](../04-inferencia-causal/04-10-inferencia-de-rechazados-y-sesgo-de-seleccion/leccion-claude.md). Qué hacer con los clientes que nunca se aprobaron.

**Etapa 4. Desempeño y explicación**

- [7.1 Sesgo-varianza y validación cruzada](../07-aprendizaje-automatico/07-01-sesgo-varianza-y-validacion-cruzada/leccion-claude.md). Validar sin engañarte con una sola partición.
- [7.9 Métricas de clasificación y regresión](../07-aprendizaje-automatico/07-09-metricas-de-clasificacion-y-regresion/leccion-claude.md). AUC, Gini y KS, y cuánto cuesta cada tipo de error.
- [7.10 Calibración de probabilidades](../07-aprendizaje-automatico/07-10-calibracion-de-probabilidades/leccion-claude.md). Que una PD de 5 % signifique 5 de cada 100.
- [7.6 Gradient Boosting: XGBoost, LightGBM y CatBoost](../07-aprendizaje-automatico/07-06-gradient-boosting-xgboost-lightgbm-y-catboost/leccion-claude.md). El modelo retador: cuánto mejora y cuánto cuesta explicarlo.
- [7.12 Interpretabilidad con SHAP](../07-aprendizaje-automatico/07-12-interpretabilidad-con-shap/leccion-claude.md). Explicar cada decisión a negocio, auditoría y cliente.
- [7.22 Equidad algorítmica y sesgo en modelos](../07-aprendizaje-automatico/07-22-equidad-algoritmica-y-sesgo-en-modelos/leccion-claude.md). Revisar que el modelo no perjudique a un grupo sin motivo.

**Etapa 5. Clientes vigentes y empresas**

- [7.23 Score de comportamiento con variables de uso y pago](../07-aprendizaje-automatico/07-23-score-de-comportamiento-con-variables-de-uso-y-pago/leccion-claude.md). Puntuar cada mes a quien ya es cliente, según cómo usa y paga.
- [7.24 Rating de empresas y carteras con pocos defaults](../07-aprendizaje-automatico/07-24-rating-de-empresas-y-carteras-con-pocos-defaults/leccion-claude.md). Calificar empresas cuando casi no hay defaults de dónde aprender.

**Etapa 6. PD en el tiempo, LGD y EAD**

- [3.9 Kaplan-Meier: supervivencia con datos censurados](../03-estadistica-e-inferencia/03-09-kaplan-meier-supervivencia-con-datos-censurados/leccion-claude.md). La curva de supervivencia: cuándo caen los créditos.
- [3.10 Supervivencia en crédito: Cox y riesgos competitivos](../03-estadistica-e-inferencia/03-10-supervivencia-en-credito-cox-y-riesgos-competitivos/leccion-claude.md). Del momento del default a la PD de por vida, con prepago incluido.
- [7.14 Modelos de LGD y EAD](../07-aprendizaje-automatico/07-14-modelos-de-lgd-y-ead/leccion-claude.md). Cuánto se debe y cuánto se pierde cuando un crédito cae.
- [10.20 Calibración regulatoria: promedio largo, margen y pruebas](../10-calculo-estocastico-y-procesos/10-20-calibracion-regulatoria-promedio-largo-margen-y-pruebas/leccion-claude.md). Del puntaje a una PD que un supervisor acepte.

**Etapa 7. Ciclo y pérdida esperada**

- [9.1 Componentes, estacionariedad y raíz unitaria](../09-series-de-tiempo-y-forecasting/09-01-componentes-estacionariedad-y-raiz-unitaria/leccion-claude.md). Reconocer tendencias antes de relacionar la mora con la economía.
- [9.5 Modelos con variables exógenas](../09-series-de-tiempo-y-forecasting/09-05-modelos-con-variables-exogenas/leccion-claude.md). Usar desempleo, PBI o tasas en el pronóstico.
- [9.11 PD point-in-time, through-the-cycle y escenarios macro](../09-series-de-tiempo-y-forecasting/09-11-pd-point-in-time-through-the-cycle-y-escenarios-macro/leccion-claude.md). Ajustar la PD a cada escenario económico.
- [2.7 Cadenas de Markov](../02-probabilidad/02-07-cadenas-de-markov/leccion-claude.md). Matrices de transición entre tramos de atraso.
- [10.9 Pérdida esperada según NIIF 9](../10-calculo-estocastico-y-procesos/10-09-perdida-esperada-segun-niif-9/leccion-claude.md). Unir PD, LGD y EAD en la provisión por etapas.
- [10.18 Etapas NIIF 9: aumento del riesgo, curvas y ajustes](../10-calculo-estocastico-y-procesos/10-18-etapas-niif-9-aumento-del-riesgo-curvas-y-ajustes/leccion-claude.md). Cuándo un crédito pasa a la etapa 2 y cómo se sustenta un ajuste.
- [10.19 Clasificación del deudor y provisiones en el Perú](../10-calculo-estocastico-y-procesos/10-19-clasificacion-del-deudor-y-provisiones-en-el-peru/leccion-claude.md). Cómo provisiona la norma peruana y qué quiere cambiar.

**Etapa 8. Capital y estrés**

- [10.8 Medidas de riesgo: VaR y CVaR](../10-calculo-estocastico-y-procesos/10-08-medidas-de-riesgo-var-y-cvar/leccion-claude.md). Medir la cola: las pérdidas que la provisión no cubre.
- [10.10 Capital por riesgo de crédito: Vasicek y Basilea](../10-calculo-estocastico-y-procesos/10-10-capital-por-riesgo-de-credito-vasicek-y-basilea/leccion-claude.md). De dónde sale el capital que pide Basilea.
- [10.21 Activos ponderados por riesgo: estándar, IRB y pisos](../10-calculo-estocastico-y-procesos/10-21-activos-ponderados-por-riesgo-estandar-irb-y-pisos/leccion-claude.md). Cuánto capital consume cada exposición, con el método estándar y con IRB.
- [10.23 Concentración, capital económico y límites de cartera](../10-calculo-estocastico-y-procesos/10-23-concentracion-capital-economico-y-limites-de-cartera/leccion-claude.md). Qué pasa cuando pocos deudores o un sector pesan demasiado.
- [10.22 Pruebas de estrés y autoevaluación de capital](../10-calculo-estocastico-y-procesos/10-22-pruebas-de-estres-y-autoevaluacion-de-capital/leccion-claude.md). Si el capital aguanta tres años malos.

**Etapa 9. Decisión de crédito**

- [12.32 Capacidad de pago y sobreendeudamiento](../12-aplicaciones-especializadas/12-32-capacidad-de-pago-y-sobreendeudamiento/leccion-claude.md). Cuánto puede pagar el cliente, contando lo que ya debe.
- [4.3 Experimentos aleatorizados y pruebas A/B](../04-inferencia-causal/04-03-experimentos-aleatorizados-y-pruebas-a-b/leccion-claude.md). Probar una idea al azar antes de aplicarla a todos.
- [12.33 Estrategia de admisión: reglas, campeón y retador](../12-aplicaciones-especializadas/12-33-estrategia-de-admision-reglas-campeon-y-retador/leccion-claude.md). Ordenar reglas, puntaje y excepciones, y mejorarlas con pruebas.
- [12.15 Precio por riesgo, RAROC y estrategia de corte](../12-aplicaciones-especializadas/12-15-precio-por-riesgo-raroc-y-estrategia-de-corte/leccion-claude.md). Poner precio según el riesgo y elegir el corte por valor.
- [12.34 Gestión de líneas: aumentos, reducciones y preaprobados](../12-aplicaciones-especializadas/12-34-gestion-de-lineas-aumentos-reducciones-y-preaprobados/leccion-claude.md). A quién subirle la línea, a quién bajarla y cuánto vale cada cambio.

**Etapa 10. Cartera en marcha**

- [12.35 Seguimiento de cartera, alertas y pronóstico de pérdidas](../12-aplicaciones-especializadas/12-35-seguimiento-de-cartera-alertas-y-pronostico-de-perdidas/leccion-claude.md). Cosechas, tasas de paso, alertas y pérdidas de los próximos 12 meses.
- [12.14 Cobranza y mora temprana](../12-aplicaciones-especializadas/12-14-cobranza-y-mora-temprana/leccion-claude.md). Qué hacer con cada cliente en los primeros días de atraso.
- [4.5 Diferencias en diferencias](../04-inferencia-causal/04-05-diferencias-en-diferencias/leccion-claude.md). Medir un cambio de política cuando no hubo prueba al azar.
- [12.12 Detección de fraude y lavado de activos](../12-aplicaciones-especializadas/12-12-deteccion-de-fraude-y-lavado-de-activos/leccion-claude.md). Separar a quien no puede pagar de quien nunca pensó pagar.

**Etapa 11. Validación, producción y comité**

- [13.8 Monitoreo, drift y reentrenamiento](../13-ingenieria-de-software-y-mlops/13-08-monitoreo-drift-y-reentrenamiento/leccion-claude.md). Detectar cuándo la cartera ya no se parece a la del modelo.
- [13.10 Validación de modelos de crédito: Gini, KS, PSI y backtesting](../13-ingenieria-de-software-y-mlops/13-10-validacion-de-modelos-de-credito-gini-ks-psi-y-backtesti/leccion-claude.md). Discriminación, calibración y estabilidad: las pruebas de un validador.
- [13.9 Gobierno y riesgo de modelos](../13-ingenieria-de-software-y-mlops/13-09-gobierno-y-riesgo-de-modelos/leccion-claude.md). Inventario, documentación y aprobación del modelo.
- [13.5 Despliegue de modelos: API y batch](../13-ingenieria-de-software-y-mlops/13-05-despliegue-de-modelos-api-y-batch/leccion-claude.md). Llevar el modelo a producción, en línea o por lotes.
- [14.11 Agentes de ciencia de datos, generación de código y uso de computadora](../14-agentes-de-ia/14-11-agentes-de-ciencia-de-datos-generacion-de-codigo-y-uso-d/leccion-claude.md). Usar un agente que programa y analiza datos sin creerle todo.
- [14.8 Agentes en banca y en operaciones industriales](../14-agentes-de-ia/14-08-agentes-en-banca-y-en-operaciones-industriales/leccion-claude.md). Dónde sirve un agente en crédito y qué decide una persona.
- [11.7 Comunicación para audiencias ejecutivas](../11-visualizacion-de-datos-y-storytelling/11-07-comunicacion-para-audiencias-ejecutivas/leccion-claude.md). Presentar un resultado a un comité en una página.

## Minería y cemento

De la geología al despacho de cemento: medir bien, unir física con datos y demostrar el ahorro en planta.

Qué se ha hecho en la industria está en [minería y cemento](mineria-y-cemento.md), y qué pide el mercado, en [qué pide el mercado en minería y cemento](mercado-mineria-y-cemento.md).

**Etapa 1. Datos y medición**

- [6.17 Datos de planta: historiador, laboratorio y mantenimiento](../06-ciencia-de-datos-y-preprocesamiento/06-17-datos-de-planta-historiador-laboratorio-y-mantenimiento/leccion-claude.md). Juntar historiador, laboratorio y mantenimiento en una tabla confiable.
- [6.13 SQL para análisis: ventanas, CTE y rendimiento](../06-ciencia-de-datos-y-preprocesamiento/06-13-sql-para-analisis-ventanas-cte-y-rendimiento/leccion-claude.md). Sacar turnos, tonelajes y paradas de la base sin pedir ayuda.
- [13.19 Datos industriales en tiempo real: OPC UA, MQTT y borde](../13-ingenieria-de-software-y-mlops/13-19-datos-industriales-en-tiempo-real-opc-ua-mqtt-y-borde/leccion-claude.md). Del sensor a la nube sin perder ni duplicar datos.
- [12.17 Muestreo de minerales y QA/QC: Gy y variograma](../12-aplicaciones-especializadas/12-17-muestreo-de-minerales-y-qa-qc-gy-y-variograma/leccion-claude.md). Saber cuánto del error viene de la muestra y no del proceso.
- [12.21 Balance metalúrgico y reconciliación de datos](../12-aplicaciones-especializadas/12-21-balance-metalurgico-y-reconciliacion-de-datos/leccion-claude.md). Cerrar el balance de metal y hallar el medidor con sesgo.
- [12.3 Control estadístico de procesos](../12-aplicaciones-especializadas/12-03-control-estadistico-de-procesos/leccion-claude.md). Separar el ruido de un cambio real en la planta.

**Etapa 2. Tableros y centro de control**

- [11.10 Power BI: modelo estrella, relaciones y Power Query](../11-visualizacion-de-datos-y-storytelling/11-10-power-bi-modelo-estrella-relaciones-y-power-query/leccion-claude.md). Un modelo de datos que responde por equipo, turno y material.
- [11.11 DAX: contexto de fila, de filtro y medidas](../11-visualizacion-de-datos-y-storytelling/11-11-dax-contexto-de-fila-de-filtro-y-medidas/leccion-claude.md). Medidas de disponibilidad, ley ponderada y acumulado del mes.
- [12.39 Centro integrado: tiempos, OEE y control por intervalos](../12-aplicaciones-especializadas/12-39-centro-integrado-tiempos-oee-y-control-por-intervalos/leccion-claude.md). Decidir a mitad del turno, cuando todavía se puede recuperar.
- [12.40 Gestión de alarmas: avalanchas, ruido y secuencias](../12-aplicaciones-especializadas/12-40-gestion-de-alarmas-avalanchas-ruido-y-secuencias/leccion-claude.md). Que suene lo que exige una acción y calle lo demás.

**Etapa 3. Geología y plan de mina**

- [12.16 Exploración mineral: mapas de prospectividad](../12-aplicaciones-especializadas/12-16-exploracion-mineral-mapas-de-prospectividad/leccion-claude.md). Dónde perforar primero y con cuánta certeza.
- [12.6 Geometalurgia y modelo de bloques](../12-aplicaciones-especializadas/12-06-geometalurgia-y-modelo-de-bloques/leccion-claude.md). Del sondaje al modelo de bloques: ley, dureza y recuperación.
- [5.8 Procesos gaussianos](../05-metodos-bayesianos/05-08-procesos-gaussianos/leccion-claude.md). La base del kriging: estimar entre puntos con su incertidumbre.
- [12.37 Simulación geoestadística y clasificación de recursos](../12-aplicaciones-especializadas/12-37-simulacion-geoestadistica-y-clasificacion-de-recursos/leccion-claude.md). Cien versiones del yacimiento para saber cuánto riesgo hay.
- [12.36 Control de leyes y reconciliación de la mina a la planta](../12-aplicaciones-especializadas/12-36-control-de-leyes-y-reconciliacion-de-la-mina-a-la-planta/leccion-claude.md). Mineral o desmonte: cuánto cuesta equivocarse y dónde nace el error.
- [1.15 Programación lineal y entera](../01-matematicas-y-analisis/01-15-programacion-lineal-y-entera/leccion-claude.md). Escribir mezclas, turnos y secuencias como un problema con restricciones.
- [12.18 Planeamiento de mina: tajo final, fases y secuencia](../12-aplicaciones-especializadas/12-18-planeamiento-de-mina-tajo-final-fases-y-secuencia/leccion-claude.md). Qué extraer, en qué orden y con cuánto riesgo.

**Etapa 4. Operación de mina**

- [12.19 Perforación, voladura y de la mina al molino](../12-aplicaciones-especializadas/12-19-perforacion-voladura-y-de-la-mina-al-molino/leccion-claude.md). Romper la roca pensando en el molino y no solo en la voladura.
- [12.20 Clasificación de mineral con sensores (ore sorting)](../12-aplicaciones-especializadas/12-20-clasificacion-de-mineral-con-sensores-ore-sorting/leccion-claude.md). Separar el desmonte antes de gastar energía en molerlo.
- [12.7 Optimización de despacho y flota](../12-aplicaciones-especializadas/12-07-optimizacion-de-despacho-y-flota/leccion-claude.md). Asignar camiones a palas sin crear colas.
- [12.31 Telemetría de flota: combustible, neumáticos y autonomía](../12-aplicaciones-especializadas/12-31-telemetria-de-flota-combustible-neumaticos-y-autonomia/leccion-claude.md). Explicar combustible y neumáticos descontando la ruta.
- [12.10 Simulación de eventos discretos y gemelos digitales](../12-aplicaciones-especializadas/12-10-simulacion-de-eventos-discretos-y-gemelos-digitales/leccion-claude.md). Probar cambios en una mina o un despacho simulados.
- [12.38 Minería subterránea: ventilación, ciclos y reingreso](../12-aplicaciones-especializadas/12-38-mineria-subterranea-ventilacion-ciclos-y-reingreso/leccion-claude.md). Aire suficiente, ciclos cortos y volver a entrar sin riesgo.

**Etapa 5. Planta concentradora**

- [12.4 Optimización de molienda y consumo energético](../12-aplicaciones-especializadas/12-04-optimizacion-de-molienda-y-consumo-energetico/leccion-claude.md). Energía por tonelada, carga circulante y dureza del mineral.
- [12.41 Simular el circuito: molienda, ciclones y flotación](../12-aplicaciones-especializadas/12-41-simular-el-circuito-molienda-ciclones-y-flotacion/leccion-claude.md). Probar un cambio en el modelo antes que en el molino.
- [12.22 Flotación: espuma, leyes y recuperación](../12-aplicaciones-especializadas/12-22-flotacion-espuma-leyes-y-recuperacion/leccion-claude.md). Ley contra recuperación: el punto de operación que más vale.
- [12.23 Lixiviación, espesadores y agua](../12-aplicaciones-especializadas/12-23-lixiviacion-espesadores-y-agua/leccion-claude.md). Proyectar la producción de una pila y recuperar agua.
- [12.2 Soft sensors y calidad en línea](../12-aplicaciones-especializadas/12-02-soft-sensors-y-calidad-en-linea/leccion-claude.md). Estimar en minutos lo que el laboratorio tarda horas.

**Etapa 6. Cemento**

- [12.24 Crudo de cemento: LSF, módulos y dosificación](../12-aplicaciones-especializadas/12-24-crudo-de-cemento-lsf-modulos-y-dosificacion/leccion-claude.md). Dosificar caliza, arcilla, arena y hierro para un LSF estable.
- [12.25 Horno de clínker: cal libre, calor y combustibles alternos](../12-aplicaciones-especializadas/12-25-horno-de-clinker-cal-libre-calor-y-combustibles-alternos/leccion-claude.md). Cal libre, calor y combustibles alternos en el horno.
- [12.43 Horno de cemento: anillos, costras y atascos de ciclones](../12-aplicaciones-especializadas/12-43-horno-de-cemento-anillos-costras-y-atascos-de-ciclones/leccion-claude.md). Avisar una costra o un atasco antes de parar el horno.
- [12.5 Predicción de calidad de clínker y cemento](../12-aplicaciones-especializadas/12-05-prediccion-de-calidad-de-clinker-y-cemento/leccion-claude.md). Predecir clínker, finura y resistencia a 28 días.
- [5.9 Optimización bayesiana](../05-metodos-bayesianos/05-09-optimizacion-bayesiana/leccion-claude.md). Elegir el siguiente ensayo cuando cada uno tarda 28 días.
- [12.26 Cementos con menos clínker y mezclas de concreto](../12-aplicaciones-especializadas/12-26-cementos-con-menos-clinker-y-mezclas-de-concreto/leccion-claude.md). Bajar el clínker sin perder resistencia.

**Etapa 7. Modelar, controlar y recomendar**

- [7.6 Gradient Boosting: XGBoost, LightGBM y CatBoost](../07-aprendizaje-automatico/07-06-gradient-boosting-xgboost-lightgbm-y-catboost/leccion-claude.md). El modelo que casi siempre hay que superar con datos de planta.
- [7.12 Interpretabilidad con SHAP](../07-aprendizaje-automatico/07-12-interpretabilidad-con-shap/leccion-claude.md). Decirle al operador por qué, y revisar si tiene sentido físico.
- [8.16 Modelos híbridos: física, datos y redes informadas](../08-aprendizaje-profundo/08-16-modelos-hibridos-fisica-datos-y-redes-informadas/leccion-claude.md). Unir las ecuaciones de la planta con lo que dicen los datos.
- [12.27 Control avanzado: del PID al control predictivo](../12-aplicaciones-especializadas/12-27-control-avanzado-del-pid-al-control-predictivo/leccion-claude.md). Del PID al controlador que anticipa y respeta límites.
- [12.42 Recomendador de consignas: del modelo al operador](../12-aplicaciones-especializadas/12-42-recomendador-de-consignas-del-modelo-al-operador/leccion-claude.md). Pasar de predecir a decir qué mover, sin aprender los vicios del operador.

**Etapa 8. Probar y demostrar el valor**

- [3.6 ANOVA y diseño de experimentos](../03-estadistica-e-inferencia/03-06-anova-y-diseno-de-experimentos/leccion-claude.md). Mover varias variables a la vez y aprender de cada prueba.
- [4.15 Pruebas en planta: encendido, apagado y ahorro real](../04-inferencia-causal/04-15-pruebas-en-planta-encendido-apagado-y-ahorro-real/leccion-claude.md). Demostrar que el ahorro es real y no un mineral más blando.
- [4.5 Diferencias en diferencias](../04-inferencia-causal/04-05-diferencias-en-diferencias/leccion-claude.md). Medir el efecto de un cambio cuando no se pudo sortear.
- [12.47 Caso de negocio en planta: valor, costo y riesgo](../12-aplicaciones-especializadas/12-47-caso-de-negocio-en-planta-valor-costo-y-riesgo/leccion-claude.md). Convertir la mejora en dólares por año y defenderla.
- [11.7 Comunicación para audiencias ejecutivas](../11-visualizacion-de-datos-y-storytelling/11-07-comunicacion-para-audiencias-ejecutivas/leccion-claude.md). Contar el resultado al gerente y al turno.

**Etapa 9. Equipos y mantenimiento**

- [12.1 Mantenimiento predictivo](../12-aplicaciones-especializadas/12-01-mantenimiento-predictivo/leccion-claude.md). Avisar la falla con tiempo para programar la parada.
- [9.14 Análisis espectral y estacionalidad múltiple](../09-series-de-tiempo-y-forecasting/09-14-analisis-espectral-y-estacionalidad-multiple/leccion-claude.md). Leer una vibración en frecuencia.
- [9.10 Detección de anomalías en series](../09-series-de-tiempo-y-forecasting/09-10-deteccion-de-anomalias-en-series/leccion-claude.md). Detectar comportamientos raros sin ejemplos de falla.
- [12.44 Vida útil restante: degradación y cuándo intervenir](../12-aplicaciones-especializadas/12-44-vida-util-restante-degradacion-y-cuando-intervenir/leccion-claude.md). Cuánto le queda a la pieza y en qué parada cambiarla.
- [12.9 Confiabilidad: Weibull, MTBF y análisis RAM](../12-aplicaciones-especializadas/12-09-confiabilidad-weibull-mtbf-y-analisis-ram/leccion-claude.md). Weibull, disponibilidad y cuándo reemplazar.
- [12.45 Causa raíz con datos: eventos y modos de falla](../12-aplicaciones-especializadas/12-45-causa-raiz-con-datos-eventos-y-modos-de-falla/leccion-claude.md). Encontrar la causa y demostrar que la corrección funcionó.
- [12.46 Paradas de planta: ruta crítica, recursos y riesgo](../12-aplicaciones-especializadas/12-46-paradas-de-planta-ruta-critica-recursos-y-riesgo/leccion-claude.md). Prometer una fecha de término que se cumpla.
- [12.11 Inventarios, repuestos y demanda intermitente](../12-aplicaciones-especializadas/12-11-inventarios-repuestos-y-demanda-intermitente/leccion-claude.md). Qué repuestos tener y cuántos.

**Etapa 10. Energía, relaves y seguridad**

- [12.8 Pronóstico de demanda eléctrica y despacho hidrotérmico](../12-aplicaciones-especializadas/12-08-pronostico-de-demanda-electrica-y-despacho-hidrotermico/leccion-claude.md). Pronosticar la demanda y entender el costo de la energía.
- [12.30 Energía y CO2 en planta: medir, pronosticar y reducir](../12-aplicaciones-especializadas/12-30-energia-y-co2-en-planta-medir-pronosticar-y-reducir/leccion-claude.md). Medir el CO₂ y mover carga fuera de la hora punta.
- [12.28 Geotecnia y relaves: taludes, radar e InSAR](../12-aplicaciones-especializadas/12-28-geotecnia-y-relaves-taludes-radar-e-insar/leccion-claude.md). Vigilar taludes y relaves con umbrales que se cumplen.
- [8.5 Redes convolucionales](../08-aprendizaje-profundo/08-05-redes-convolucionales/leccion-claude.md). La base de la visión: filtros que aprenden.
- [8.11 Arquitecturas visuales: ResNet, detección y segmentación](../08-aprendizaje-profundo/08-11-arquitecturas-visuales-resnet-deteccion-y-segmentacion/leccion-claude.md). Detectar objetos y separar regiones en una imagen.
- [12.29 Seguridad operacional: fatiga, EPP y proximidad](../12-aplicaciones-especializadas/12-29-seguridad-operacional-fatiga-epp-y-proximidad/leccion-claude.md). Fatiga, EPP y proximidad sin inundar de alertas.

**Etapa 11. Llevarlo a la planta y escalarlo**

- [13.2 Código limpio, pruebas y empaquetado](../13-ingenieria-de-software-y-mlops/13-02-codigo-limpio-pruebas-y-empaquetado/leccion-claude.md). Código que otra persona pueda revisar, probar y mantener.
- [6.15 Datos masivos con Spark y Delta Lake](../06-ciencia-de-datos-y-preprocesamiento/06-15-datos-masivos-con-spark-y-delta-lake/leccion-claude.md). Años de señales que no entran en una computadora.
- [13.4 Seguimiento de experimentos](../13-ingenieria-de-software-y-mlops/13-04-seguimiento-de-experimentos/leccion-claude.md). Saber qué datos y qué parámetros dieron cada modelo.
- [13.5 Despliegue de modelos: API y batch](../13-ingenieria-de-software-y-mlops/13-05-despliegue-de-modelos-api-y-batch/leccion-claude.md). Poner el modelo al servicio del operador.
- [13.8 Monitoreo, drift y reentrenamiento](../13-ingenieria-de-software-y-mlops/13-08-monitoreo-drift-y-reentrenamiento/leccion-claude.md). Notar cuándo cambió el mineral o el sensor.
- [13.20 Escalar un modelo a muchas plantas y equipos](../13-ingenieria-de-software-y-mlops/13-20-escalar-un-modelo-a-muchas-plantas-y-equipos/leccion-claude.md). Llevar el modelo de una planta a trece sin empezar de cero.
- [14.2 RAG: recuperación y generación aumentada](../14-agentes-de-ia/14-02-rag-recuperacion-y-generacion-aumentada/). Preguntarle a los manuales, los reportes de turno y las órdenes de trabajo.
- [14.8 Agentes en banca y en operaciones industriales](../14-agentes-de-ia/14-08-agentes-en-banca-y-en-operaciones-industriales/leccion-claude.md). Dónde ayuda un agente en mantenimiento y operación.

## Validación de modelos de riesgo

El segundo par de ojos: replicar, poner a prueba los supuestos y escribir hallazgos que se usen.

**Etapa 1. Mandato y datos**

- [13.9 Gobierno y riesgo de modelos](../13-ingenieria-de-software-y-mlops/13-09-gobierno-y-riesgo-de-modelos/leccion-claude.md). Qué modelos hay, quién responde y cuánto exigir a cada uno.
- [6.12 Del problema de negocio a la variable objetivo](../06-ciencia-de-datos-y-preprocesamiento/06-12-del-problema-de-negocio-a-la-variable-objetivo/leccion-claude.md). Comprobar que el modelo responde la pregunta del negocio.
- [6.13 SQL para análisis: ventanas, CTE y rendimiento](../06-ciencia-de-datos-y-preprocesamiento/06-13-sql-para-analisis-ventanas-cte-y-rendimiento/leccion-claude.md). Reconstruir la base desde la fuente.
- [6.2 Calidad de datos y valores faltantes](../06-ciencia-de-datos-y-preprocesamiento/06-02-calidad-de-datos-y-valores-faltantes/leccion-claude.md). Faltantes y valores imposibles que el desarrollo pasó por alto.
- [6.9 Fuga de datos y partición train/valid/test](../06-ciencia-de-datos-y-preprocesamiento/06-09-fuga-de-datos-y-particion-train-valid-test/leccion-claude.md). Buscar fugas antes de mirar el Gini.

**Etapa 2. Réplica**

- [13.17 Réplica independiente y modelo retador](../13-ingenieria-de-software-y-mlops/13-17-replica-independiente-y-modelo-retador/leccion-claude.md). Llegar al mismo número solo con el documento.
- [13.2 Código limpio, pruebas y empaquetado](../13-ingenieria-de-software-y-mlops/13-02-codigo-limpio-pruebas-y-empaquetado/leccion-claude.md). Leer código ajeno y ponerlo a prueba.

**Etapa 3. Pruebas estadísticas**

- [3.3 Pruebas de hipótesis y p-valor](../03-estadistica-e-inferencia/03-03-pruebas-de-hipotesis-y-p-valor/leccion-claude.md). Qué prueba y qué no prueba un p-valor.
- [3.12 Potencia, tamaño de muestra y comparaciones múltiples](../03-estadistica-e-inferencia/03-12-potencia-tamano-de-muestra-y-comparaciones-multiples/leccion-claude.md). Saber si la muestra alcanza para ver el problema.
- [3.7 Bootstrap y remuestreo](../03-estadistica-e-inferencia/03-07-bootstrap-y-remuestreo/leccion-claude.md). Poner un intervalo a cualquier métrica.
- [7.1 Sesgo-varianza y validación cruzada](../07-aprendizaje-automatico/07-01-sesgo-varianza-y-validacion-cruzada/leccion-claude.md). Revisar si la validación cruzada fue honesta.
- [9.6 Validación temporal y backtesting](../09-series-de-tiempo-y-forecasting/09-06-validacion-temporal-y-backtesting/leccion-claude.md). Backtesting con los datos que había en cada fecha.

**Etapa 4. Desempeño**

- [7.9 Métricas de clasificación y regresión](../07-aprendizaje-automatico/07-09-metricas-de-clasificacion-y-regresion/leccion-claude.md). Orden, corte y costo de cada error.
- [7.10 Calibración de probabilidades](../07-aprendizaje-automatico/07-10-calibracion-de-probabilidades/leccion-claude.md). Que la probabilidad diga la verdad por tramo.
- [13.10 Validación de modelos de crédito: Gini, KS, PSI y backtesting](../13-ingenieria-de-software-y-mlops/13-10-validacion-de-modelos-de-credito-gini-ks-psi-y-backtesti/leccion-claude.md). Gini, KS, PSI y binomial, con su intervalo.
- [7.6 Gradient Boosting: XGBoost, LightGBM y CatBoost](../07-aprendizaje-automatico/07-06-gradient-boosting-xgboost-lightgbm-y-catboost/leccion-claude.md). Un retador para medir lo que el modelo deja de ganar.

**Etapa 5. Supuestos y estrés**

- [2.8 Simulación Monte Carlo](../02-probabilidad/02-08-simulacion-monte-carlo/leccion-claude.md). Simular lo que una fórmula no da.
- [9.11 PD point-in-time, through-the-cycle y escenarios macro](../09-series-de-tiempo-y-forecasting/09-11-pd-point-in-time-through-the-cycle-y-escenarios-macro/leccion-claude.md). Revisar los escenarios y su efecto en la PD.
- [10.8 Medidas de riesgo: VaR y CVaR](../10-calculo-estocastico-y-procesos/10-08-medidas-de-riesgo-var-y-cvar/leccion-claude.md). VaR, Expected Shortfall y su backtesting.
- [10.9 Pérdida esperada según NIIF 9](../10-calculo-estocastico-y-procesos/10-09-perdida-esperada-segun-niif-9/leccion-claude.md). Seguir la provisión desde la PD hasta el asiento.
- [10.10 Capital por riesgo de crédito: Vasicek y Basilea](../10-calculo-estocastico-y-procesos/10-10-capital-por-riesgo-de-credito-vasicek-y-basilea/leccion-claude.md). Entender la correlación antes de discutir el capital.
- [10.15 Riesgo de tasa del balance (ALM): ΔEVE, ΔNII y depósitos](../10-calculo-estocastico-y-procesos/10-15-riesgo-de-tasa-del-balance-alm-eve-nii-y-depositos/leccion-claude.md). Poner a prueba depósitos sin vencimiento y prepago.

**Etapa 6. Explicación y equidad**

- [7.12 Interpretabilidad con SHAP](../07-aprendizaje-automatico/07-12-interpretabilidad-con-shap/leccion-claude.md). Pedir razones que un cliente entienda.
- [7.22 Equidad algorítmica y sesgo en modelos](../07-aprendizaje-automatico/07-22-equidad-algoritmica-y-sesgo-en-modelos/leccion-claude.md). Revisar si el modelo perjudica a un grupo sin motivo.

**Etapa 7. Seguimiento e IA**

- [13.8 Monitoreo, drift y reentrenamiento](../13-ingenieria-de-software-y-mlops/13-08-monitoreo-drift-y-reentrenamiento/leccion-claude.md). Decidir qué cambio pide recalibrar y cuál no.
- [14.7 Evaluación y observabilidad de agentes](../14-agentes-de-ia/14-07-evaluacion-y-observabilidad-de-agentes/leccion-claude.md). Medir a un agente como a cualquier modelo.
- [14.5 Validación, bucles de corrección y LLM como juez](../14-agentes-de-ia/14-05-validacion-bucles-de-correccion-y-llm-como-juez/leccion-claude.md). Comprobar respuestas de un modelo de lenguaje.
