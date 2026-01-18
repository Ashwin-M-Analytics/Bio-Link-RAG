# Bio-Link: Clinical Trial Intelligence Engine 

Bio-Link is a **Retrieval-Augmented Generation (RAG)** system designed to help medical professionals match patients with experimental clinical trials. It uses high-speed vector search and a local LLM to provide privacy-focused medical summaries.

## Key Features
- **Semantic Search:** Uses FAISS and Sentence-Transformers to find trials based on meaning, not just keywords.
- **Local AI Processing:** Integrated with Llama 3.2 via Ollama to ensure data privacy (no data leaves the local machine).
- **Interactive Dashboard:** A clean Streamlit UI for entering patient cases and viewing AI-generated eligibility reports.

## Tech Stack
- **Language:** Python 3
- **RAG Orchestration:** Custom pipeline using FAISS (Vector DB)
- **Model:** Llama 3.2 (1B)
- **Embeddings:** all-MiniLM-L6-v2
- **Frontend:** Streamlit

## Installation & Setup
1. **Clone the repo:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/Bio-Link.git](https://github.com/YOUR_USERNAME/Bio-Link.git)