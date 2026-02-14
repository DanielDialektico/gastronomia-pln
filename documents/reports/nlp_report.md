# Reporte de Preprocesamiento NLP

## Descripción de la Tarea
El objetivo de esta fase fue generar una nueva tabla (`reviews_processed.csv`) a partir de los datos originales, aplicando técnicas de Procesamiento de Lenguaje Natural (NLP) para limpiar y normalizar el texto de las reseñas (`reasons`) y los platillos (`dishes`).

## Proceso Realizado

1.  **Carga de Modelos y Librerías**:
    *   Se utilizó la librería **Spacy** con el modelo `es_core_news_sm` para el procesamiento en español.
    *   Se utilizó **NLTK** para la lista de stopwords (palabras vacías) en español.

2.  **Definición de Términos Compuestos (Unificación)**:
    *   Se creó un diccionario de términos compuestos para evitar que conceptos clave sean separados durante la tokenización.
    *   Ejemplos de unificación:
        *   "alta calidad" -> `alta_calidad`
        *   "pizza napolitana" / "pizza napoletana" -> `pizza_napoletana`
        *   "tacos al pastor" -> `tacos_al_pastor`
        *   "patrimonio cultural inmaterial" -> `patrimonio_cultural_inmaterial`

3.  **Pipeline de Preprocesamiento**:
    Para cada texto (razones y platillos individuales) se aplicaron los siguientes pasos en orden:
    1.  **Normalización**: Conversión a minúsculas y eliminación de espacios extra.
    2.  **Manejo de Compuestos**: Reemplazo de las variantes definidas por su forma unificada (con guiones bajos).
    3.  **Tokenización**: División del texto en unidades (tokens) utilizando Spacy, protegiendo los términos compuestos.
    4.  **Filtrado**: Eliminación de:
        *   Signos de puntuación.
        *   Stopwords (artículos, preposiciones, etc., ej: "de", "la", "y").
    5.  **Extracción de Frases (Phrase Merging)**:
        *   Se implementó un algoritmo para detectar y unir pares de **Sustantivo + Adjetivo** (ej: "identidad cultural" -> `identidad_cultural`) y **Adjetivo + Sustantivo** (ej: "fuerte identidad" -> `fuerte_identidad`).
        *   Objetivo: Capturar conceptos completos en lugar de palabras aisladas que pierden significado (como "fuerte" o "alto").

    6.  **Limpieza Adicional y Filtrado Estricto**:
        *   **Eliminación de "Wok"**: Se aseguró la eliminación explícita del término "wok".
        *   **Filtrado por Categoría Gramatical**: Para las razones, se conservaron únicamente:
            *   **Adjetivos** (ej: "diverso", "milenaria").
            *   **Frases compuestas** previamente detectadas (ej: "identidad_cultural").
            *   Se eliminaron sustantivos aislados y otros términos no descriptivos.
        *   **Unificación**: Se unificaron variantes de platillos (ej: `pato pequinés` y `pato pekín` -> `pato_pekin`).

    7.  **Lematización y Corrección**:
        *   Obtención de la forma base (lema) de cada palabra.
        *   **Protección de Términos**: Se implementó una lógica personalizada para evitar que Spacy lematice incorrectamente ciertos términos gastronómicos o compuestos.

4.  **Procesamiento de Platillos (`dishes`)**:
    *   Se respetó la separación original por comas para mantener cada platillo como una unidad.
    *   Cada platillo fue procesado individualmente, asegurando que nombres propios de platillos conocidos se mantengan íntegros mediante el diccionario de excepciones.
    *   Ejemplo: "Tacos al pastor" -> `tacos_al_pastor`. "Pozole" -> `pozole`.

## Resultado
Se generó el archivo `documents/tables/reviews_processed.csv` con la misma estructura que el original pero con los campos `reasons` y `dishes` transformados.

### Ejemplo de Transformación
*   **Original**: "Gran diversidad regional, fuerte identidad cultural..."
*   **Procesado**: "gran_diversidad regional fuerte identidad cultural..." (tokenizado y sin stopwords)

*   **Platillo Original**: "Pizza Napolitana"
*   **Platillo Procesado**: "pizza_napoletana"
