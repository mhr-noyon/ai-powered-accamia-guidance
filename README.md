# Edu AI Platform

Monorepo for an AI-powered education platform for Class 6 to Class 10 students in Bangla Medium and English Medium.

## Stack
- Web: Next.js + React + TypeScript + Tailwind CSS
- Main API: Node.js + Express + TypeScript
- AI Service: Python FastAPI
- Database: PostgreSQL
- Retrieval index: FAISS on local disk
- LLM providers: Gemini API primary, Qwen API fallback
- OCR: OCRmyPDF + Tesseract, Surya fallback
- ASR: faster-whisper

## Architecture
- `apps/web`: student and admin UI
- `apps/api`: REST API, auth, metadata, uploads, attempts, history
- `apps/ai-service`: ingestion, OCR, ASR, embeddings, FAISS, RAG, evaluation, test generation
- `packages/*`: shared types, schemas, UI and config packages
- `storage/`: PDFs, uploads, extracted text, chunks, metadata, and FAISS index files

## Remote Model Policy
- No local generative model runtime
- No Ollama
- Gemini is the default provider for RAG, evaluation, feedback, and test generation
- Qwen is the configured fallback and secondary formatting provider
- Provider routing is task-aware and quota-aware

## Quick Start
1. Copy `.env.example` to `.env`.
2. Install dependencies with `npm install`.
3. Start infrastructure with `docker compose up -d`.
4. Run API with `npm run dev:api`.
5. Run web with `npm run dev:web`.
6. Run the AI service with `uvicorn app.main:app --reload --port 8000` from `services/ai-service`.

## Current Direction
- Phase 1: remote-model architecture, env redesign, docs refresh
- Phase 2: monorepo scaffold alignment and API/AI service base wiring
- Phase 3: ingestion, OCR, embeddings, FAISS retrieval
- Phase 4: RAG, evaluation, and test generation
- Phase 5: image and voice evaluation plus progress tracking
