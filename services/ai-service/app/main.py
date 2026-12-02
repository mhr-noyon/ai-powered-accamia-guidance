from fastapi import FastAPI

from app.api.routes.asr import router as asr_router
from app.api.routes.embeddings import router as embeddings_router
from app.api.routes.evaluation import router as evaluation_router
from app.api.routes.health import router as health_router
from app.api.routes.ingestion import router as ingestion_router
from app.api.routes.ocr import router as ocr_router
from app.api.routes.rag import router as rag_router
from app.api.routes.test_generation import router as test_generation_router

app = FastAPI(title="BD Edu AI Service", version="0.1.0")


app.include_router(health_router)
app.include_router(ingestion_router)
app.include_router(embeddings_router)
app.include_router(rag_router)
app.include_router(evaluation_router)
app.include_router(ocr_router)
app.include_router(asr_router)
app.include_router(test_generation_router)
