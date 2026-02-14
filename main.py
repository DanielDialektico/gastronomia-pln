import os
import sys

# Add the project root to sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.data_processing import process_reviews
from src.nlp_processing import generate_processed_csv
from src.analysis import analyze_reviews

def main():
    # Define paths
    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_dir = os.path.join(base_dir, 'documents', 'reviews')
    output_dir = os.path.join(base_dir, 'documents', 'tables')
    charts_dir = os.path.join(base_dir, 'documents', 'charts')
    
    reviews_csv = os.path.join(output_dir, 'reviews.csv')
    processed_csv = os.path.join(output_dir, 'reviews_processed.csv')
    stats_csv = os.path.join(output_dir, 'country_stats.csv')
    
    # Ensure output directories exist
    os.makedirs(output_dir, exist_ok=True)
    os.makedirs(charts_dir, exist_ok=True)
    
    print(f"Project Base: {base_dir}")
    
    # Step 1: Process JSON to Raw CSV
    print("\n--- Step 1: JSON to Raw CSV ---")
    process_reviews(input_dir, reviews_csv)
    
    # Step 2: NLP Preprocessing
    print("\n--- Step 2: NLP Preprocessing ---")
    generate_processed_csv(reviews_csv, processed_csv)
    
    # Step 3: Analysis and Visualization
    print("\n--- Step 3: Analysis and Visualization ---")
    analyze_reviews(processed_csv, stats_csv, charts_dir)
    
    print("\nPipeline complete.")

if __name__ == "__main__":
    main()
