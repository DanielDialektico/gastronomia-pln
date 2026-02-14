# Reporte de Transformación de Datos

## Descripción de la Tarea
El objetivo de este paso fue unificar la información contenida en múltiples archivos JSON de reseñas gastronómicas generadas por distintas IAs en un único archivo CSV.

## Proceso Realizado
1.  **Lectura de Datos**: Se iteró sobre todos los archivos `.json` en el directorio `documents/reviews`.
2.  **Extracción de Información**: De cada archivo, se extrajeron los campos:
    *   `ai_name`
    *   `ranking` (lista de diccionarios)
3.  **Procesamiento de Rankings**: Para cada elemento del ranking, se obtuvieron:
    *   `rank`
    *   `country`
    *   `reasons`
    *   `dishes`
4.  **Transformación de Estructuras**: La lista de platillos (`dishes`) se convirtió en una cadena de texto separada por comas para mantener la estructura legible dentro de una celda CSV, conservando la información original tal cual.
5.  **Generación de CSV**: Se compiló toda la información en un archivo `documents/tables/reviews.csv` con las columnas: `ai_name`, `rank`, `country`, `reasons`, `dishes`.
    *   **Nota de Codificación**: Se utilizó la codificación `utf-8-sig` (UTF-8 con BOM) para asegurar que caracteres especiales como acentos y ñ se visualicen correctamente en Excel.

## Resultado
Se generó exitosamente el archivo `reviews.csv` conteniendo todas las reseñas procesadas sin pérdida de información.
