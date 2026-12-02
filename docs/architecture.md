# Architecture Overview

## Runtime Services
1. Web app (Next.js): student and admin UI.
2. Main API (Node + Express): auth, metadata, uploads, attempts, history, and orchestration.
3. AI service (FastAPI): ingestion, OCR, ASR, embeddings, FAISS retrieval, RAG, evaluation, and test generation.

## Model Strategy
- Gemini API is the primary provider for answer generation, evaluation, feedback, and question generation.
- Qwen API is the fallback provider and the secondary option for rewrite and formatting tasks.
- The AI service routes by task type, checks provider health and quota state, and fails over without changing business logic.
- Remote inference only; no Ollama and no local generative model runtime.

## Scope Guardrails
Every ask or evaluation request carries:
- class level
- subject
- medium
- optional chapter/topic

Retrieval filters metadata first, then searches the FAISS index for the scoped corpus.

## Data Plane
- PostgreSQL: canonical entities, uploads, attempts, evaluations, feedback, and ingestion jobs.
- Local disk: PDFs, uploads, OCR output, extracted text, cleaned text, chunk files, metadata artifacts, and FAISS index files.
- Remote LLM APIs: Gemini and Qwen only.

## Pipeline Layout
1. Document ingestion from local folders.
2. OCR and text extraction only when needed.
3. Cleaning, chunking, and metadata enrichment.
4. Embedding generation and FAISS indexing.
5. Retrieval-scoped RAG answer generation.
6. Rubric-based evaluation for text, image, and voice answers.
