import pandas as pd
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

df = pd.read_csv("trials_data.csv")

#Loading a pre-trained "Medical-friendly" model,this model understands English and general science
model = SentenceTransformer('all-MiniLM-L6-v2')

print("Converting medical summaries into numbers (embeddings)...")

embeddings = model.encode(df['Summary'].tolist())

dimension = embeddings.shape[1] 
index = faiss.IndexFlatL2(dimension) # A simple search algorithm
index.add(np.array(embeddings)) 

print("Search Engine Ready!")


query = "Looking for treatments for lung tumors"
query_vector = model.encode([query])


distances, indices = index.search(np.array(query_vector), 3)

print("\n--- TOP MATCHES ---")
for i in indices[0]:
    print(f"Title: {df.iloc[i]['Title']}")      