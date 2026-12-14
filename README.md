# Electrical Estimator — RAG Starter

A local prototype that indexes PDF, TXT and DOCX documents and answers questions using retrieved passages.

## RAG design selected for this MVP

- **Text extraction:** `pypdf` for text-based PDFs, `python-docx` for DOCX, UTF-8 for TXT.
- **Tokenization and chunking:** `tiktoken` (`cl100k_base`) with 450-token chunks and 70-token overlap.
- **Embeddings:** local `sentence-transformers/all-MiniLM-L6-v2` model.
- **Vector store:** persistent local ChromaDB using cosine distance.
- **Retrieval:** dense vector similarity, top-k passages.
- **Answer generation:** optional Groq API. Without a key, the app operates in retrieval-only mode.
- **Citations:** source filename and page number are retained in chunk metadata and shown with retrieved passages.

This is a sensible low-cost baseline, not a final enterprise architecture. The tokenizer is used to control chunk size; it is not necessarily the embedding model's own tokenizer.

## Windows 10 setup

1. Install Python 3.11 (64-bit) from https://www.python.org/downloads/.
2. During installation, tick **Add Python to PATH**.
3. Extract this ZIP.
4. Open Command Prompt in the extracted `electrical-estimator-rag` folder.
5. Create and activate a virtual environment:

   ```bat
   py -3.11 -m venv .venv
   .venv\Scripts\activate
   ```

6. Install dependencies:

   ```bat
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

7. Copy `.env.example` to `.env`. Add a Groq API key if you want generated answers. Keep `.env` private and never upload it to GitHub.
8. Start the app:

   ```bat
   streamlit run app.py
   ```

The first run downloads the embedding model and may take a few minutes. The model runs locally after download.

## Upload to GitHub

1. Create a **private** GitHub repository.
2. Upload the project files and folders, or use Git:

   ```bat
   git init
   git add .
   git commit -m "Initial electrical estimator RAG MVP"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
   git push -u origin main
   ```

3. Confirm `.env`, customer drawings, and the `data/` folder are not in the repository.

## Current limitations — read before relying on it

- Scanned PDFs and drawing images are not OCR-processed yet.
- DWG/DXF geometry, electrical symbol detection, cable route measurement and quantity calculations are not implemented.
- Dense vector retrieval only; no hybrid BM25 retrieval or reranking yet.
- A local Chroma database is for a single-user prototype, not secure multi-tenant SaaS.
- Do not treat generated answers or extracted quantities as approved engineering design. A qualified professional must verify specifications, quantities, ratings, applicable codes and assumptions.

## Next development milestones

1. Add OCR for scanned PDFs and drawing sheets.
2. Add hybrid retrieval (keyword/BM25 + vector) and a reranker; evaluate against a test set of real electrical questions.
3. Add structured extraction for legends, schedules, cable specifications and drawing metadata.
4. Add DWG/DXF processing and deterministic geometry-based quantity calculations.
5. Add user accounts, tenant isolation, encrypted object storage, audit logs, backups and enterprise deployment controls.

## License and dependency checks

Review the licenses and commercial terms of every dependency and model before distributing a closed-source commercial product. In particular, confirm the model's usage terms and the terms of any hosted LLM API. This starter does not grant rights to customer drawings or standards.
