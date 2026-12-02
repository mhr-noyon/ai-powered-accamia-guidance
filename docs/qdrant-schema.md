# FAISS Storage Design

## Index Layout
- Primary index: `storage/faiss/education_documents.index`
- Sidecar metadata: `storage/faiss/education_documents.metadata.json`
- Embedding dimension: configurable, default `384`
- Similarity: inner product with normalized vectors

## Chunk Metadata
- `classLevel`
- `subjectId`
- `medium`
- `chapterId`
- `topic`
- `sourceType`
- `bookName`
- `pageNumber`
- `language`
- `sourcePath`

## Retrieval Rule
Filter by class, subject, medium, and chapter/topic before similarity search whenever metadata is available.
