import json
import csv
import os

def process_reviews(input_dir, output_file):
    """
    Reads JSON files from input_dir, extracts review data,
    flattens the 'dishes' list to a string, and writes to a CSV file.
    """
    
    # Define CSV headers
    headers = ['ai_name', 'rank', 'country', 'reasons', 'dishes']
    
    # List to store all extracted rows
    all_rows = []

    # Iterate over all files in the input directory
    for filename in os.listdir(input_dir):
        if filename.endswith(".json"):
            filepath = os.path.join(input_dir, filename)
            
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    
                    ai_name = data.get('ai_name', 'Unknown')
                    rankings = data.get('ranking', [])
                    
                    for item in rankings:
                        rank = item.get('rank')
                        country = item.get('country')
                        reasons = item.get('reasons')
                        dishes_list = item.get('dishes', [])
                        
                        # Flatten dishes list to string
                        if isinstance(dishes_list, list):
                            dishes_str = ", ".join(dishes_list)
                        else:
                            dishes_str = str(dishes_list)
                            
                        row = {
                            'ai_name': ai_name,
                            'rank': rank,
                            'country': country,
                            'reasons': reasons,
                            'dishes': dishes_str
                        }
                        
                        all_rows.append(row)
                        
            except Exception as e:
                print(f"Error processing file {filename}: {e}")

    # Write to CSV
    try:
        with open(output_file, 'w', newline='', encoding='utf-8-sig') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=headers)
            writer.writeheader()
            writer.writerows(all_rows)
        print(f"Successfully created {output_file}")
    except Exception as e:
        print(f"Error writing to CSV: {e}")

if __name__ == "__main__":
    # This block allows testing the module independently if needed,
    # though main.py will be the primary entry point.
    pass
