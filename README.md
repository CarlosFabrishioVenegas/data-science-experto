# Data Science Experto

Repositorio de estudio de Fabrishio · Ciencia de Datos: 14 ámbitos, de matemáticas a agentes de IA, con foco en industria (minería y cemento) y banca.

## Qué hay en cada carpeta de tema

| Archivo | Contenido |
|---|---|
| `practica.ipynb` | Proyecto completo y resuelto del tema: cada sección con su título en Markdown, la explicación paso a paso en HTML y el código que la resuelve, verificado en Python; usa un dataset público de Kaggle cuando hay uno adecuado (con respaldo si Kaggle no está disponible) |
| `informe-notebooklm.md` | Informe generado en NotebookLM a partir de las fuentes |
| `NN-KK-tema.html` (mismo nombre que la carpeta del tema) | Teoría interactiva del tema, con el título del tema en la página (página web con simulaciones y comprobaciones), generada en NotebookLM y revisada con Claude |
| `infografia-notebooklm.png` | Infografía hecha en NotebookLM; si Claude completó sus vacíos, la versión completa |
| `leccion-claude.md` | Lección del tema reescrita y verificada por Claude a partir del informe |
| `infografia-claude.png` | Infografía hecha con Claude a partir del informe, la teoría HTML y su investigación |
| `resumen-claude.md` | Artículo para el equipo (4 a 5 páginas) redactado con Claude, con referencias |
| `linkedin.html` | Documento completo del post de LinkedIn, con ambas infografías |
| `graficos/` | Gráficos exportados desde la plataforma |

En la pestaña Repositorio de la plataforma, cada botón «Descargar» guarda el archivo con el nombre exacto de esta tabla.

Ruta de un tema: `NN-ambito/NN-KK-tema/`, por ejemplo `07-aprendizaje-automatico/07-05-random-forest/`.

## Ámbitos

El orden y los nombres siguen los 14 cuadernos de NotebookLM.

La [malla completa](guia/malla-completa.md) reúne los 261 temas con su alcance, lo que se debe poder hacer al terminar, una práctica y el error más común.

[Las cuatro especializaciones](guia/especializaciones.md) dan el orden de estudio de Agentes, Risk Analytics, Minería y cemento, y Validación de modelos de riesgo, con enlace a cada lección.

[Qué pide el mercado en riesgo de crédito](guia/risk-analytics.md) compara 33 anuncios de empleo con la lista de Risk Analytics y dice qué tema cubre cada pedido. [Qué pide el mercado en minería y cemento](guia/mercado-mineria-y-cemento.md) hace lo mismo con 37.

[Ciencia de datos en minería y cemento](guia/mineria-y-cemento.md) resume qué se ha hecho en la industria, con la fuente de cada caso, y qué estudiar para trabajar en eso.

| N.º | Ámbito | Temas | Fuentes en NotebookLM |
|---|---|---|---|
| 01 | [Matemáticas y Análisis](01-matematicas-y-analisis/) | 16 | [34](01-matematicas-y-analisis/fuentes.md) |
| 02 | [Probabilidad](02-probabilidad/) | 11 | [16](02-probabilidad/fuentes.md) |
| 03 | [Estadística e Inferencia](03-estadistica-e-inferencia/) | 14 | [16](03-estadistica-e-inferencia/fuentes.md) |
| 04 | [Inferencia Causal](04-inferencia-causal/) | 15 | [7](04-inferencia-causal/fuentes.md) |
| 05 | [Métodos Bayesianos](05-metodos-bayesianos/) | 14 | [17](05-metodos-bayesianos/fuentes.md) |
| 06 | [Ciencia de Datos y Preprocesamiento](06-ciencia-de-datos-y-preprocesamiento/) | 18 | [27](06-ciencia-de-datos-y-preprocesamiento/fuentes.md) |
| 07 | [Aprendizaje Automático](07-aprendizaje-automatico/) | 24 | [15](07-aprendizaje-automatico/fuentes.md) |
| 08 | [Aprendizaje Profundo](08-aprendizaje-profundo/) | 16 | [18](08-aprendizaje-profundo/fuentes.md) |
| 09 | [Series de Tiempo y Forecasting](09-series-de-tiempo-y-forecasting/) | 15 | [30](09-series-de-tiempo-y-forecasting/fuentes.md) |
| 10 | [Cálculo Estocástico y Procesos](10-calculo-estocastico-y-procesos/) | 23 | [24](10-calculo-estocastico-y-procesos/fuentes.md) |
| 11 | [Visualización de Datos y Storytelling](11-visualizacion-de-datos-y-storytelling/) | 11 | [38](11-visualizacion-de-datos-y-storytelling/fuentes.md) |
| 12 | [Aplicaciones Especializadas](12-aplicaciones-especializadas/) | 47 | [10](12-aplicaciones-especializadas/fuentes.md) |
| 13 | [Ingeniería de Software y MLOps](13-ingenieria-de-software-y-mlops/) | 20 | [10](13-ingenieria-de-software-y-mlops/fuentes.md) |
| 14 | [Agentes de IA](14-agentes-de-ia/) | 17 | [20](14-agentes-de-ia/fuentes.md) |

## Colores por ámbito

La plataforma y la teoría en HTML de cada tema usan el mismo color por ámbito: acento, versión oscura para textos y botones, y versión clara para fondos.

| N.º | Ámbito | Acento | Texto | Fondo |
|---|---|---|---|---|
| 01 | Matemáticas y Análisis | `#0a84ff` | `#06498c` | `#e2f0ff` |
| 02 | Probabilidad | `#5e5ce6` | `#34337f` | `#ecebfc` |
| 03 | Estadística e Inferencia | `#bf5af2` | `#693285` | `#f7ebfd` |
| 04 | Inferencia Causal | `#ff375f` | `#8c1e34` | `#ffe7ec` |
| 05 | Métodos Bayesianos | `#ff453a` | `#8c2620` | `#ffe9e7` |
| 06 | Ciencia de Datos y Preprocesamiento | `#ff9f0a` | `#8c5706` | `#fff3e2` |
| 07 | Aprendizaje Automático | `#e6b800` | `#7f6500` | `#fcf6e0` |
| 08 | Aprendizaje Profundo | `#30d158` | `#1a7330` | `#e6f9eb` |
| 09 | Series de Tiempo y Forecasting | `#2bb8a8` | `#18655c` | `#e6f6f5` |
| 10 | Cálculo Estocástico y Procesos | `#40c8e0` | `#236e7b` | `#e8f8fb` |
| 11 | Visualización de Datos y Storytelling | `#3aa0e8` | `#205880` | `#e7f4fc` |
| 12 | Aplicaciones Especializadas | `#ac8e68` | `#5f4e39` | `#f5f1ed` |
| 13 | Ingeniería de Software y MLOps | `#7d7aff` | `#45438c` | `#efefff` |
| 14 | Agentes de IA | `#ff6482` | `#8c3748` | `#ffecf0` |

## Cómo se usa

1. Estudia el tema en la plataforma y genera el informe en NotebookLM.
2. Copia `plantillas/practica.ipynb` a la carpeta del tema y resuélvelo.
3. Sube informe, resumen e infografías con los nombres de la tabla.
4. Publica en LinkedIn (martes y viernes) enlazando la carpeta del tema.
