![alt text](https://dialektico.com/wp-content/uploads/2023/03/MiniLogoW4.png)

# Análisis de Gastronomía Global con NLP

Este proyecto realiza un análisis de Procesamiento de Lenguaje Natural (NLP) sobre las opiniones de 10 Inteligencias Artificiales avanzadas (LLMs) respecto a cuáles son las mejores gastronomías del mundo.

## Objetivo
Identificar consensos, patrones y diferencias en cómo las IAs evalúan las cocinas globales basándose en criterios como diversidad, influencia, técnica e identidad cultural.

## Prompt Utilizado
A todas las IAs se les realizó la misma pregunta en inglés. El prompt completo se encuentra en:
[documents/prompt.txt](documents/prompt.txt)

## IAs Evaluadas
Se recopilaron respuestas de los siguientes modelos:
1.  Claude Sonnet 4.5
2.  Deepseek V3.1
3.  Gemini 3 Pro
4.  GLM 4.5
5.  GPT 5.2
6.  Grok 4
7.  Kimi K2
8.  Llama 4
9.  Mistral Medium 3.1
10. Qwen 3 Max

## Metodología
El pipeline de análisis consta de los siguientes pasos:

1.  **Recolección de Datos**: Las respuestas se capturaron en formato JSON.
2.  **Procesamiento de Datos (`src/data_processing.py`)**: Conversión de JSON a un CSV estructurado (`reviews.csv`). (Ver [Reporte de Transformación](documents/reports/transformation_report.md))
3.  **Preprocesamiento NLP (`src/nlp_processing.py`)**: (Ver [Reporte de NLP](documents/reports/nlp_report.md))
    *   **Normalización**: Limpieza de texto y caracteres especiales.
    *   **Extracción de Frases**: Detección de pares Sustantivo+Adjetivo (ej: `identidad_cultural`) para capturar contexto.
    *   **Filtrado Estricto**: Eliminación de palabras vacías y términos no descriptivos (ej: "wok"), conservando solo adjetivos y frases clave en las razones.
    *   **Unificación de Entidades**: Estandarización de variantes de platillos (ej: `Pato Pekín` unificado desde múltiples formas como "pato laqueado" o "pato pequinés"; `Pizza Napoletana` unificada desde "pizza").
4.  **Análisis y Visualización (`src/analysis.py`)**:
    *   Cálculo de ranking promedio por país.
    *   Conteo de frecuencias de palabras clave en las razones.
    *   Conteo de platillos más icónicos por país.

## Resultados
Los resultados detallados, incluyendo gráficas y estadísticas, se encuentran en:
*   **Reporte Completo**: [documents/reports/analysis_report.md](documents/reports/analysis_report.md)
*   **Datos Procesados**: `documents/tables/country_stats.csv`

## Ejecución Local

Para reproducir el análisis en tu máquina local:

1.  **Requisitos**: Python 3.x instalado.

2.  **Configurar Entorno Virtual** (Opcional pero recomendado):
    ```bash
    python -m venv venv
    # En Windows:
    .\venv\Scripts\activate
    # En Mac/Linux:
    source venv/bin/activate
    ```

3.  **Instalar Dependencias**:
    ```bash
    pip install -r requirements.txt
    python -m spacy download es_core_news_sm
    ```

4.  **Ejecutar Pipeline**:
    ```bash
    python main.py
    ```
    Esto ejecutará todos los pasos secuencialmente: procesamiento de datos, NLP y generación de reportes/gráficas.

Para más proyectos de ciencia de datos: [www.dialektico.com](https://www.dialektico.com)