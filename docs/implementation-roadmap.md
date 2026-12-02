# Implementation Roadmap

## Phase 1
- Replace local-model assumptions with Gemini/Qwen provider routing.
- Rewrite env, compose, and docs for remote inference and local FAISS storage.
- Keep compatibility shims for the existing API surface.

## Phase 2
- Align the monorepo with the target folder layout.
- Scaffold the Node API modules, AI service modules, and shared packages.
- Add base PostgreSQL schema and local storage conventions.

## Phase 3
- Implement document ingestion from local PDF folders.
- Add OCRmyPDF + Tesseract with Surya fallback.
- Add embeddings and FAISS indexing with metadata sidecars.

## Phase 4
- Implement metadata-filtered RAG with Gemini primary and Qwen fallback.
- Implement rubric-based typed answer evaluation.
- Implement chapter-wise, subject-wise, and topic-wise test generation.

## Phase 5
- Implement handwritten image evaluation and voice evaluation.
- Add progress tracking, weak-topic analytics, and feedback reports.

## Phase 6
- Update Dockerfiles, smoke tests, and deployment notes.
- Add developer setup guidance and sample environment files.
