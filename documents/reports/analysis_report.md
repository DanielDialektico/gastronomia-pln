# Reporte de Análisis y Visualización

## Descripción de la Tarea
En esta fase, se realizó un análisis estadístico sobre los datos procesados (`reviews_processed.csv`) para obtener insights sobre las preferencias de las IAs respecto a las gastronomías mundiales.

## Metodología
Se utilizó un script de Python (`src/analysis.py`) con las librerías `pandas`, `matplotlib` y `seaborn` para:
1.  Agrupar las reseñas por país.
2.  Calcular el **ranking promedio** (menor es mejor).
3.  Determinar las **5 palabras más frecuentes** en las razones expuestas por las IAs (filtrando por adjetivos y frases clave).
4.  Determinar los **5 platillos más mencionados** por país (unificando variantes).

## Resultados Generados

### 1. Ranking General
Comparativa del ranking promedio de cada país.
### 3. Análisis Detallado

#### Ranking General
![Ranking Promedio](../charts/average_rank.png)

China e Italia encabezan las preferencias con los rankings promedio más bajos (mejor valorados). La consistencia en el "Top 1" y "Top 2" para China sugiere un consenso fuerte sobre su supremacía técnica y diversidad.

**Posible Mejora**:
Incluir la desviación estándar en la gráfica para ver qué tanto disienten las IAs entre sí.

---

#### China
![China Top Words](../charts/China_top_words.png)

Destacan términos como "regional", "diverso" y "incomparable". Esto refuerza la idea de una cocina vasta y heterogénea.

**Mejora de Pipeline**: Palabras como "inmenso" o "incomparable" podrían considerarse *stopwords* de dominio si queremos enfocarnos solo en descriptores de sabor o técnica, aunque aquí denotan magnitud.

![China Top Dishes](../charts/China_top_dishes.png)

El "Pato Pekín" es el líder indiscutible tras la unificación de variantes. Los "dim sum" siguen de cerca.

---

#### Francia
![Francia Top Words](../charts/Francia_top_words.png)

"Patrimonio_cultural_inmaterial" y "codificado" resaltan el estatus institucional de la cocina francesa. "Occidental" indica su rol como base culinaria de occidente.

**Mejora de Pipeline**: "Internacional" es muy genérico; podría filtrarse para dar paso a adjetivos más específicos como "técnico" o "refinado".

![Francia Top Dishes](../charts/Francia_top_dishes.png)

El croissant y el coq au vin dominan claramente. La repetición de clásicos sugiere un canon muy establecido.

---

#### India
![India Top Words](../charts/India_top_words.png)

"Cotidiano" y "callejero" sugieren una cocina muy viva y accesible. "Gran_diversidad_culinaria" aparece como frase unida correctamente.

![India Top Dishes](../charts/India_top_dishes.png)

El Biryani y el pollo al curry lideran. La lista es consistente con la imagen global de la cocina india.

---

#### Italia
![Italia Top Words](../charts/Italia_top_words.png)

"Alta_calidad" y "regional" son los descriptores clave. La IAs valoran el producto y el origen.

![Italia Top Dishes](../charts/Italia_top_dishes.png)

La unificación de "Pizza Napoletana" (10 menciones) muestra que es el plato más mencionado globalmente en este dataset. El Tiramisú es el postre rey.

---

#### Japón
![Japón Top Words](../charts/Japón_top_words.png)

"Cultural", "único" y "ligado" (probablemente a la naturaleza/estaciones). Refleja una percepción de cocina con identidad fuerte y distinta.

![Japón Top Dishes](../charts/Japón_top_dishes.png)

Ramen y Tempura empatan en la cima, superando incluso al Sushi en algunas menciones específicas si no se agruparan tipos de sushi.

**Mejora de Pipeline**: Verificar si "sushi" y "sushi sashimi" deberían unificarse o mantenerse separados (actualmente separados).

---

#### México
![México Top Words](../charts/México_top_words.png)

Similar a Francia, aparece "patrimonio_cultural_inmaterial". "Culinario" y "cultural" dominan, enfatizando su importancia social más allá del sabor.

![México Top Dishes](../charts/México_top_dishes.png)

Tacos al pastor y Pozole encabezan la lista. La variedad de platillos es alta.

---

#### Perú
![Perú Top Words](../charts/Perú_top_words.png)

Es el único país donde el origen de las influencias ("español", "africano", "asiático") domina el top de palabras. Esto valida perfectamente su identidad como cocina fusión.

![Perú Top Dishes](../charts/Perú_top_dishes.png)

El Ceviche es el plato bandera, pero hay un empate técnico entre varios otros, mostrando una diversidad balanceada en el top 5.

---

#### Tailandia
![Tailandia Top Words](../charts/Tailandia_top_words.png)

A diferencia de los demás, aquí dominan los sabores directos: "ácido", "salado", "picante". Es la cocina mejor definida por su perfil sensorial en el NLP.

![Tailandia Top Dishes](../charts/Tailandia_top_dishes.png)

El Pad Thai es el líder absoluto, seguido por el Tom Yum.
