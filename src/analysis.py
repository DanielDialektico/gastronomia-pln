import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from collections import Counter
import ast

def analyze_reviews(input_file, output_stats_csv, charts_dir):
    # Check if input file exists
    if not os.path.exists(input_file):
        print(f"Input file not found: {input_file}")
        return

    # Load data
    try:
        df = pd.read_csv(input_file, encoding='utf-8-sig')
    except Exception as e:
        print(f"Error reading CSV: {e}")
        return

    # Ensure output directories exist
    os.makedirs(charts_dir, exist_ok=True)
    os.makedirs(os.path.dirname(output_stats_csv), exist_ok=True)

    # --- 1. Average Rank per Country ---
    avg_rank = df.groupby('country')['rank'].mean().sort_values()
    
    # Save chart
    plt.figure(figsize=(10, 6))
    sns.barplot(x=avg_rank.index, y=avg_rank.values, palette='viridis', hue=avg_rank.index, legend=False)
    plt.title('Ranking Promedio por País (Menor es mejor)')
    plt.ylabel('Ranking Promedio')
    plt.xlabel('País')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(charts_dir, 'average_rank.png'))
    plt.close()

    # --- 2. Top 5 Words & Dishes per Country ---
    
    country_stats = []

    # Get unique countries
    countries = df['country'].unique()

    for country in countries:
        country_data = df[df['country'] == country]
        
        # Reasons analysis
        all_reasons_text = " ".join(country_data['reasons'].fillna("").astype(str))
        words = all_reasons_text.split()
        # Filter out empty strings
        words = [w for w in words if w.strip()]
        top_words = Counter(words).most_common(5)
        
        # Dishes analysis
        # Dishes in CSV are strings like "dish1, dish2". Split by comma.
        all_dishes_text = ",".join(country_data['dishes'].fillna("").astype(str))
        dishes = [d.strip() for d in all_dishes_text.split(',') if d.strip()]
        top_dishes = Counter(dishes).most_common(5)
        
        # Append to stats list
        country_stats.append({
            'country': country,
            'average_rank': avg_rank[country],
            'top_5_words': top_words,
            'top_5_dishes': top_dishes
        })

        # Generate Top Words Chart
        if top_words:
            words_df = pd.DataFrame(top_words, columns=['Word', 'Count'])
            plt.figure(figsize=(8, 4))
            sns.barplot(data=words_df, x='Count', y='Word', palette='Blues_d', hue='Word', legend=False)
            plt.title(f'Top 5 Palabras en Reseñas: {country}')
            plt.tight_layout()
            plt.savefig(os.path.join(charts_dir, f'{country}_top_words.png'))
            plt.close()

        # Generate Top Dishes Chart
        if top_dishes:
            dishes_df = pd.DataFrame(top_dishes, columns=['Dish', 'Count'])
            plt.figure(figsize=(8, 4))
            sns.barplot(data=dishes_df, x='Count', y='Dish', palette='Reds_d', hue='Dish', legend=False)
            plt.title(f'Top 5 Platillos: {country}')
            plt.tight_layout()
            plt.savefig(os.path.join(charts_dir, f'{country}_top_dishes.png'))
            plt.close()

    # --- 3. Save Aggregated Stats CSV ---
    stats_df = pd.DataFrame(country_stats)
    
    # Reorder columns
    stats_df = stats_df[['country', 'average_rank', 'top_5_words', 'top_5_dishes']]
    
    # Sort by average rank
    stats_df = stats_df.sort_values('average_rank')
    
    try:
        stats_df.to_csv(output_stats_csv, index=False, encoding='utf-8-sig')
        print(f"Successfully created stats CSV: {output_stats_csv}")
    except Exception as e:
        print(f"Error writing stats CSV: {e}")

if __name__ == "__main__":
    pass
