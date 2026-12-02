from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import faiss
import numpy as np


@dataclass
class FaissStore:
    index_dir: Path
    dimension: int = 384
    index_name: str = "education_documents"
    metadata: list[dict[str, Any]] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.index_dir.mkdir(parents=True, exist_ok=True)
        self.index_path = self.index_dir / f"{self.index_name}.index"
        self.metadata_path = self.index_dir / f"{self.index_name}.metadata.json"
        if self.index_path.exists():
            self.index = faiss.read_index(str(self.index_path))
        else:
            self.index = faiss.IndexFlatIP(self.dimension)

    def persist(self) -> None:
        faiss.write_index(self.index, str(self.index_path))

    def add(self, vectors: np.ndarray, items: list[dict[str, Any]]) -> None:
        if vectors.dtype != np.float32:
            vectors = vectors.astype(np.float32)
        faiss.normalize_L2(vectors)
        self.index.add(vectors)
        self.metadata.extend(items)
        self.persist()

    def search(self, vector: np.ndarray, top_k: int = 5) -> list[dict[str, Any]]:
        if vector.dtype != np.float32:
            vector = vector.astype(np.float32)
        faiss.normalize_L2(vector)
        scores, indexes = self.index.search(vector, top_k)
        results: list[dict[str, Any]] = []
        for score, idx in zip(scores[0], indexes[0]):
            if idx < 0 or idx >= len(self.metadata):
                continue
            result = dict(self.metadata[idx])
            result["score"] = float(score)
            results.append(result)
        return results