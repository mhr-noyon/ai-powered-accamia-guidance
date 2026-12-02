from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    ai_port: int = 8000
    storage_dir: str = "./storage"
    source_docs_dir: str = "./storage/source-docs"
    processed_dir: str = "./storage/processed"
    uploads_dir: str = "./storage/uploads"
    faiss_index_dir: str = "./storage/faiss"
    gemini_api_key: str = ""
    gemini_base_url: str = "https://generativelanguage.googleapis.com/v1beta"
    gemini_model: str = "gemini-2.0-flash"
    qwen_api_key: str = ""
    qwen_base_url: str = "https://dashscope.aliyuncs.com/compatible-mode/v1"
    qwen_model: str = "qwen-turbo"
    llm_routing_policy: str = "gemini_primary"
    llm_request_timeout_seconds: int = 45
    llm_max_retries: int = 2
    gemini_daily_quota: int = 100
    qwen_daily_quota: int = 100
    embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    whisper_model: str = "small"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
