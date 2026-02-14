import spacy
from spacy.symbols import ORTH
from spacy.matcher import Matcher
import nltk
from nltk.corpus import stopwords
import re
import csv
import os

# Download stopwords if not present
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

# 1. Regex replacements for compounds (Manual Unification)
COMPOUNDS = {
    r'\balta calidad\b': 'alta_calidad',
    r'\bpizza napolitana\b': 'pizza_napoletana',
    r'\bpizza napoletana\b': 'pizza_napoletana',
    r'\bpizza napolés\b': 'pizza_napoletana',
    r'\bgran diversidad\b': 'gran_diversidad',
    r'\bpatrimonio cultural inmaterial\b': 'patrimonio_cultural_inmaterial',
    r'\bcochinita pibil\b': 'cochinita_pibil',
    r'\btacos al pastor\b': 'tacos_al_pastor',
    r'\bchiles en nogada\b': 'chiles_en_nogada',
    r'\bboeuf bourguignon\b': 'boeuf_bourguignon',
    r'\bcoq au vin\b': 'coq_au_vin',
    r'\bpad thai\b': 'pad_thai',
    r'\btom yum\b': 'tom_yum',
    r'\bcurry verde\b': 'curry_verde',
    r'\bsom tam\b': 'som_tam',
    r'\bdim sum\b': 'dim_sum',
    r'\bhot pot\b': 'hot_pot',
    r'\bmapo tofu\b': 'mapo_tofu',
    r'pato\s+.*?pequ\S*': 'pato_pekin',
    r'pato\s+.*?pek\S*': 'pato_pekin',
    r'pato\s+.*?asado\S*': 'pato_pekin',
    r'\bpizza\b': 'pizza_napoletana',
    r'\blasaña\b': 'lasaña',
    r'\blasañar\b': 'lasaña',
}

# 2. Custom Lemmas
CUSTOM_LEMMAS = {
    'lasaña': 'lasaña',
    'lasañar': 'lasaña',
    'pizza': 'pizza_napoletana',
    'alta_calidad': 'alta_calidad',
    'pizza_napoletana': 'pizza_napoletana',
    'gran_diversidad': 'gran_diversidad',
    'patrimonio_cultural_inmaterial': 'patrimonio_cultural_inmaterial',
    'cochinita_pibil': 'cochinita_pibil',
    'tacos_al_pastor': 'tacos_al_pastor',
    'chiles_en_nogada': 'chiles_en_nogada',
    'boeuf_bourguignon': 'boeuf_bourguignon',
    'coq_au_vin': 'coq_au_vin',
    'pad_thai': 'pad_thai',
    'tom_yum': 'tom_yum',
    'curry_verde': 'curry_verde',
    'som_tam': 'som_tam',
    'dim_sum': 'dim_sum',
    'hot_pot': 'hot_pot',
    'mapo_tofu': 'mapo_tofu',
    'pato_pekin': 'pato_pekin',
    'mole': 'mole',
    'pozole': 'pozole',
    'tamales': 'tamal', 
    'ramen': 'ramen',
    'sushi': 'sushi',
    'tempura': 'tempura',
    'wagyu': 'wagyu',
    'kaiseki': 'kaiseki',
    'okonomiyaki': 'okonomiyaki',
    'ceviche': 'ceviche'
}

# Specific removal words - ensure 'wok' is here
REMOVE_WORDS = {'wok', 'pais', 'país'}

def load_model():
    try:
        nlp = spacy.load("es_core_news_sm")
        special_cases = set(COMPOUNDS.values())
        for case in special_cases:
            nlp.tokenizer.add_special_case(case, [{ORTH: case}])
        return nlp
    except OSError:
        return None

def normalize_text(text):
    if not isinstance(text, str):
        return ""
    return text.lower().strip()

def handle_compounds_and_variants(text):
    sorted_patterns = sorted(COMPOUNDS.items(), key=lambda x: len(x[0]), reverse=True)
    for pattern, replacement in sorted_patterns:
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    return text

def preprocess_text(text, nlp, is_reason=False):
    if not text:
        return []

    text = normalize_text(text)
    text = handle_compounds_and_variants(text)
    
    doc = nlp(text)
    
    # Apply phrase merging ONLY for reasons
    if is_reason:
        matcher = Matcher(nlp.vocab)
        pattern1 = [{'POS': 'NOUN'}, {'POS': 'ADJ'}]
        pattern2 = [{'POS': 'ADJ'}, {'POS': 'NOUN'}]
        matcher.add("NOUN_PHRASE", [pattern1, pattern2])
        matches = matcher(doc)
        
        from spacy.util import filter_spans
        spans = [doc[start:end] for _, start, end in matches]
        spans = filter_spans(spans)
        
        with doc.retokenize() as retokenizer:
            for span in spans:
                retokenizer.merge(span, attrs={'LEMMA': span.text.replace(" ", "_")})

    stop_words = set(stopwords.words('spanish'))
    
    tokens = []
    for token in doc:
        # 1. Skip punctuation/space
        if token.is_punct or token.is_space:
            continue
            
        # 2. Skip removal words (wok)
        if token.text in REMOVE_WORDS or token.lemma_ in REMOVE_WORDS:
            continue
            
        # 3. Skip stopwords
        if token.text in stop_words:
            continue

        # 4. Filter by POS if reasoning (Strict Adjective/Phrase Policy)
        if is_reason:
            # Keep if merged phrase (has underscore)
            is_merged = '_' in token.text
            # Keep if POS is ADJ
            is_adj = token.pos_ == 'ADJ'
            
            if not (is_merged or is_adj):
                continue

        # Custom Lemmatization
        if token.text in CUSTOM_LEMMAS:
            lemma = CUSTOM_LEMMAS[token.text]
        else:
            lemma = token.lemma_
        
        tokens.append(lemma)
        
    return tokens

def process_dishes(dishes_str, nlp):
    if not dishes_str or not isinstance(dishes_str, str):
        return []
    raw_dishes = dishes_str.split(',')
    processed_dishes = []
    for dish in raw_dishes:
        cleaned_tokens = preprocess_text(dish, nlp, is_reason=False)
        if cleaned_tokens:
            processed_dishes.append(" ".join(cleaned_tokens))
    return processed_dishes

def generate_processed_csv(input_file, output_file):
    nlp = load_model()
    if not nlp:
        print("Model not loaded.")
        return

    processed_rows = []
    try:
        with open(input_file, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            for row in reader:
                reasons = row.get('reasons', '')
                processed_reasons_tokens = preprocess_text(reasons, nlp, is_reason=True)
                row['reasons'] = " ".join(processed_reasons_tokens)
                
                dishes_str = row.get('dishes', '')
                processed_dishes_list = process_dishes(dishes_str, nlp)
                row['dishes'] = ", ".join(processed_dishes_list)
                
                processed_rows.append(row)
    except FileNotFoundError:
        print(f"Input file not found: {input_file}")
        return

    headers = ['ai_name', 'rank', 'country', 'reasons', 'dishes']
    try:
        with open(output_file, 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            writer.writerows(processed_rows)
        print(f"Successfully created processed CSV: {output_file}")
    except Exception as e:
        print(f"Error writing processed CSV: {e}")

if __name__ == "__main__":
    pass
