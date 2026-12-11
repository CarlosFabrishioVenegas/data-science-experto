# Plataforma de estudio

`index.html` es la plataforma Data Science Experto en un solo archivo. El chat, los gráficos, la práctica y el guardado en la cuenta funcionan al abrirla como artefacto en claude.ai.

## Cambios

- v27 · Los enlaces externos (cuadernos, LinkedIn, GitHub, Colab) se abren como enlaces simples, que es lo que admite el visor de la app; botón «Copiar enlace» junto al cuaderno como respaldo.
- v26 · El prompt de la teoría HTML vuelve al formato del ejemplo de Fabrishio (página en un bloque de código, interactivos, lógica verificable, contenido en orden y formato), con título explícito y el color de cada ámbito; entre 3 481 y 3 589 caracteres.
- v25 · Vuelve el prompt que funcionaba: «Crear un sitio web interactivo y dashboard explicativo…», en lenguaje natural (unos 2 200 caracteres), con las seis secciones de cero a experto y el color del ámbito. Los sitios de NotebookLM conservan su diseño propio; la plataforma solo les pone el color del ámbito y una franja con el título del tema. Botón de pantalla completa.
- v24 · El prompt de la teoría HTML empieza con la orden de crear el archivo en Studio desde el chat (hasta 3 973 caracteres). La carga acepta también el archivo de texto si NotebookLM no genera .html.
- v23 · El prompt de la teoría HTML se lanza desde Studio («Informes» → «Crea el tuyo») y mide entre 3 834 y 3 943 caracteres según el tema, con más detalle por nivel. Cada prompt indica en qué parte de Studio se pega.
- v22 · Prompts de NotebookLM que caben en su cuadro de instrucciones: el de la teoría HTML pasa de unos 8 000 a menos de 2 900 caracteres (la plataforma aplica el diseño y el color del ámbito al mostrarlo o descargarlo). Los seis prompts siguen la misma ruta de cero a experto (niveles N0 a N5) y muestran cuántos caracteres tienen.
- v21 · Las correcciones al cuaderno ya no se marcan: Claude corrige en silencio y solo agrega una «Aclaración» cuando hay una contradicción real. Lecciones de nivel experto (supuestos y diagnóstico, comparación con alternativas, preguntas de entrevista) y «Ruta para dominar el tema» con los seis materiales. Tablas en las lecciones. Diseño adaptado a celular, tablet y laptop, incluida la teoría HTML de NotebookLM.
- v20 · Sexto prompt de NotebookLM por tema: infografía en boceto (sketchnote) muy detallada, con estilo y estructura fijos para toda la serie y el color de cada ámbito.
- v19 · Quinto prompt de NotebookLM por tema: resumen en audio para estudiar escuchando, con las indicaciones de formato, idioma y duración.
- v18 · Modo investigación: el informe de NotebookLM ya no se muestra tal cual. Claude lo verifica, corrige, reescribe y formatea (se lanza solo al abrir el tema); el original queda plegado debajo. Las fórmulas en LaTeX se muestran con símbolos legibles y el lote de lecciones incluye los temas que solo tenían el informe sin revisar.
- v17 · Al reescribir con Claude primero se enseña todo lo del cuaderno y se señalan sus vacíos y correcciones con marcas visibles, más un prompt para pedir a NotebookLM que los cubra. Botón final para terminar el tema y preparar el post de LinkedIn, con el texto ya cargado en el enlace. Tabla de diagnóstico de la vista en Ajustes.
- v16 · Carga de archivos: la teoría .html y el informe .md o .txt de NotebookLM se pueden cargar desde el dispositivo, además de pegarlos. El resumen y la lección unen el material del cuaderno (informe y teoría HTML), la guía de hiperparámetros cuando aplica y la investigación propia de Claude, marcando correcciones y el origen de cada parte.
- v15 · Diseño único para la teoría en HTML de todos los cuadernos, con el color de cada ámbito en hexadecimal: el prompt trae la hoja de estilo y la estructura obligatorias, y la plataforma aplica el mismo diseño al mostrar y descargar, incluso a páginas ya hechas. El h1 siempre muestra el título del tema.
- v14 · La teoría en HTML lleva explícitamente el título del tema: el prompt lo exige en el <title> y el <h1>, la plataforma lo asegura al mostrarla y descargarla, y el archivo se llama como la carpeta del tema.
- v13 · Teoría interactiva en HTML: el prompt pide simulaciones, calculadora, desarrollo paso a paso, cuestionario y al menos 8 comprobaciones automáticas; la plataforma ejecuta la página aislada, muestra sus errores de JavaScript y sus comprobaciones, y Claude audita la lógica y puede devolverla corregida, con opción de deshacer.
- v12 · Cuarto prompt de NotebookLM por tema: la teoría como página HTML autocontenida, que se pega en la plataforma, se lee en la pestaña Leer y se descarga o sube como teoria-notebooklm.html.
- v11 · Laboratorios a pedido: Claude escribe un experimento a partir de una frase, la plataforma lo prueba aislado en un worker con cada control en sus extremos, pide correcciones si falla y lo guarda en el ámbito elegido. Corrige las barras de 15 experimentos que se veían recortadas.
- v10 · Guía de hiperparámetros (Venegas, 2026) integrada: 96 fichas navegables y enlazadas a los experimentos; hiperparámetros interactivos en árbol, Random Forest, k vecinos, k-means, red neuronal, modelos lineales, SVM y convolución; experimentos nuevos de XGBoost, LightGBM, AdaBoost, regresión logística, PCA, redes recurrentes y Transformer.
- v9 · Laboratorio con 61 experimentos: una ficha de supuestos e hiperparámetros por modelo, experimentos para Ridge, Lasso, Naive Bayes, Random Forest, Gradient Boosting, SVM con kernel, DBSCAN, clustering jerárquico, mezcla de gaussianas y calibración; preprocesamiento a fondo; Probabilidad y Estadística completas.
- v8 · Laboratorio con 27 experimentos en los 14 ámbitos, con explicación guiada en cada uno; refuerzo en Ciencia de Datos, Aprendizaje Automático y Aprendizaje Profundo.
- v7 · Laboratorio interactivo (vectores, regresión lineal con R², regresión logística), interruptor de modo claro u oscuro, curiosidades por tema y dos lecciones escritas.
- v6 · Vista Inicio con la ruta de estudio y las tarjetas de los 14 ámbitos; corrección de desborde en móvil.
- v5 · Informe de NotebookLM del tema 1.1 importado y legible en la plataforma, modelos Opus 5.5 y Sonnet 5.5 por tipo de tarea, y escritura en lote de las lecciones de un ámbito.
- v4 · Pestaña Leer con la lección dentro de la plataforma, ámbitos reordenados según los 14 cuadernos de NotebookLM, enlace a cada cuaderno y lista de sus 278 fuentes.
- v3 · Práctica con tarjetas y quiz, color por ámbito, racha de estudio, anillo de avance y navegación entre temas.
- v2 · Diseño estilo Apple.
- v1 · Malla de 14 ámbitos, prompts de NotebookLM, chat, gráficos, resumen, LinkedIn y repositorio.
