import pandas as pd
import faiss
import numpy as np
import ollama
from sentence_transformers import SentenceTransformer

print("🔗 Loading Bio-Link Engine...")
df = pd.read_csv("trials_data.csv")
model = SentenceTransformer('all-MiniLM-L6-v2')

embeddings = model.encode(df['Summary'].tolist())
index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(np.array(embeddings).astype('float32'))

def search_and_analyze(patient_query):
    print(f"🔍 Searching for trials matching: '{patient_query}'")
    query_vector = model.encode([patient_query])
    distances, indices = index.search(np.array(query_vector).astype('float32'), 1)
    
    match_idx = indices[0][0]
    trial_title = df.iloc[match_idx]['Title']
    trial_summary = df.iloc[match_idx]['Summary']

    print("🧠 AI is analyzing the match...")
    prompt = f"""
    You are a professional Medical Research Assistant. 
    Below is a clinical trial found for a patient case.
    
    PATIENT CASE: {patient_query}
    
    CLINICAL TRIAL:
    Title: {trial_title}
    Summary: {trial_summary}
    
    INSTRUCTIONS: 
    1. Briefly state if this trial is a good match.
    2. List 2-3 key requirements for the patient.
    3. Keep it professional and under 100 words.
    """
    
    response = ollama.generate(model='llama3.2:1b', prompt=prompt)
    return response['response']

case = "65 year old male with advanced lung cancer and EGFR mutation"
analysis = search_and_analyze(case)

print("\n" + "="*30)
print("🩺 DOCTOR'S REPORT")
print("="*30)
print(analysis)