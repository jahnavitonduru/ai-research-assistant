"""Centralized application configuration loaded from environment variables."""

from __future__ import annotations

import os
from pathlib import Path
from typing import List

from dotenv import load_dotenv

load_dotenv()

# ==========================================================
# Paths
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_FOLDER = Path(os.getenv("UPLOAD_FOLDER", BASE_DIR / "uploads"))
VECTOR_STORE_DIR = Path(os.getenv("VECTOR_STORE_DIR", BASE_DIR / "vector_store"))
FAISS_INDEX_PATH = VECTOR_STORE_DIR / "faiss.index"
VECTOR_ARRAY_PATH = VECTOR_STORE_DIR / "vectors.npy"
VECTOR_METADATA_PATH = VECTOR_STORE_DIR / "metadata.json"
VECTOR_MANIFEST_PATH = VECTOR_STORE_DIR / "manifest.json"
APP_DB_PATH = Path(os.getenv("APP_DB_PATH", BASE_DIR / "data_store" / "workspace.db"))
LOG_DIR = Path(os.getenv("LOG_DIR", BASE_DIR / "logs"))

for _dir in (UPLOAD_FOLDER, VECTOR_STORE_DIR, APP_DB_PATH.parent, LOG_DIR):
    _dir.mkdir(parents=True, exist_ok=True)


# ==========================================================
# Application Metadata
# ==========================================================

APP_NAME = os.getenv("APP_NAME", "GenAI Workspace")
APP_VERSION = "2.0.0"
APP_DESCRIPTION = "Enterprise AI Research & Knowledge Platform powered by OpenRouter"
APP_URL = os.getenv("OPENROUTER_SITE_URL", "https://localhost:8501")


# ==========================================================
# OpenRouter Configuration
# ==========================================================

LLM_PROVIDER = "OpenRouter"
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "").strip()
OPENROUTER_BASE_URL = os.getenv(
    "OPENROUTER_BASE_URL",
    "https://openrouter.ai/api/v1",
).rstrip("/")
OPENROUTER_SITE_NAME = os.getenv("OPENROUTER_SITE_NAME", APP_NAME)
OPENROUTER_SITE_URL = APP_URL

LLM_MODEL = os.getenv("LLM_MODEL", "openrouter/free")
FALLBACK_MODELS: List[str] = [
    m.strip()
    for m in os.getenv(
        "FALLBACK_MODELS",
        "meta-llama/llama-3.3-70b-instruct:free,google/gemma-3-27b-it:free,qwen/qwen3-next-80b-a3b-instruct:free",
    ).split(",")
    if m.strip()
]

TEMPERATURE = float(os.getenv("TEMPERATURE", "0.3"))
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "2048"))
TOP_P = float(os.getenv("TOP_P", "0.95"))
REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "60"))
MAX_RETRIES = int(os.getenv("MAX_RETRIES", "2"))

# Curated catalog shown immediately (even before/without live OpenRouter /models fetch)
CURATED_OPENROUTER_MODELS = [
    {"id": "openrouter/free", "name": "OpenRouter Free Router (Auto)", "tier": "Free", "context": 200000},
    {"id": "meta-llama/llama-3.3-70b-instruct:free", "name": "Llama 3.3 70B Instruct (Free)", "tier": "Free", "context": 131072},
    {"id": "google/gemma-3-27b-it:free", "name": "Gemma 3 27B IT (Free)", "tier": "Free", "context": 131072},
    {"id": "qwen/qwen3-next-80b-a3b-instruct:free", "name": "Qwen3 Next 80B Instruct (Free)", "tier": "Free", "context": 262144},
    {"id": "deepseek/deepseek-r1-0528:free", "name": "DeepSeek R1 (Free)", "tier": "Free", "context": 163840},
    {"id": "openai/gpt-4.1-mini", "name": "GPT-4.1 Mini", "tier": "Paid", "context": 1047576},
    {"id": "openai/gpt-4.1", "name": "GPT-4.1", "tier": "Paid", "context": 1047576},
    {"id": "anthropic/claude-3.7-sonnet", "name": "Claude 3.7 Sonnet", "tier": "Paid", "context": 200000},
    {"id": "anthropic/claude-3.5-haiku", "name": "Claude 3.5 Haiku", "tier": "Paid", "context": 200000},
    {"id": "google/gemini-2.5-flash", "name": "Gemini 2.5 Flash (via OpenRouter)", "tier": "Paid", "context": 1048576},
    {"id": "google/gemini-2.5-pro", "name": "Gemini 2.5 Pro (via OpenRouter)", "tier": "Paid", "context": 1048576},
    {"id": "meta-llama/llama-3.3-70b-instruct", "name": "Llama 3.3 70B Instruct", "tier": "Paid", "context": 131072},
    {"id": "deepseek/deepseek-chat-v3-0324", "name": "DeepSeek V3", "tier": "Paid", "context": 163840},
]

CURATED_EMBEDDING_MODELS = [
    {"id": "all-MiniLM-L6-v2", "provider": "sentence-transformers", "dimension": 384},
    {"id": "BAAI/bge-small-en-v1.5", "provider": "sentence-transformers", "dimension": 384},
    {"id": "openai/text-embedding-3-small", "provider": "openrouter", "dimension": 1536},
    {"id": "openai/text-embedding-3-large", "provider": "openrouter", "dimension": 3072},
    {"id": "local-hash-384", "provider": "local-hash", "dimension": 384},
]


# ==========================================================
# Embeddings & Vector Store Configuration
# ==========================================================

EMBEDDING_BACKEND = os.getenv("EMBEDDING_BACKEND", "auto").strip().lower()
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
OPENROUTER_EMBEDDING_MODEL = os.getenv(
    "OPENROUTER_EMBEDDING_MODEL",
    "openai/text-embedding-3-small",
)
EMBEDDING_DIMENSION = int(os.getenv("EMBEDDING_DIMENSION", "384"))

# Automatically uses FAISS IndexFlatIP when faiss-cpu is installed, else exact NumPy cosine similarity.
VECTOR_DATABASE = "FAISS / Cosine Index"
RAG_ARCHITECTURE = "Hybrid RAG (Vector + BM25 + RRF)"


# ==========================================================
# Chunking & Retrieval Configuration
# ==========================================================

CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "800"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "150"))
TOP_K = int(os.getenv("TOP_K", "5"))
RETRIEVAL_MODE = os.getenv("RETRIEVAL_MODE", "hybrid")  # hybrid | vector | bm25
VECTOR_WEIGHT = float(os.getenv("VECTOR_WEIGHT", "0.65"))
MIN_SCORE_THRESHOLD = float(os.getenv("MIN_SCORE_THRESHOLD", "0.0"))
STRICT_GROUNDING = os.getenv("STRICT_GROUNDING", "true").lower() in {"1", "true", "yes"}
MAX_CONTEXT_CHARS = int(os.getenv("MAX_CONTEXT_CHARS", "24000"))
MAX_HISTORY_TURNS = int(os.getenv("MAX_HISTORY_TURNS", "6"))


# ==========================================================
# Upload Security Limits
# ==========================================================

SUPPORTED_FILE_TYPES = ["pdf", "txt", "md", "docx"]
MAX_UPLOAD_SIZE_MB = int(os.getenv("MAX_UPLOAD_SIZE_MB", "50"))
MAX_UPLOAD_SIZE_BYTES = MAX_UPLOAD_SIZE_MB * 1024 * 1024


# ==========================================================
# Default Runtime Settings Schema
# ==========================================================

DEFAULT_SETTINGS = {
    "model": LLM_MODEL,
    "fallback_models": FALLBACK_MODELS,
    "temperature": TEMPERATURE,
    "max_tokens": MAX_TOKENS,
    "top_p": TOP_P,
    "chunk_size": CHUNK_SIZE,
    "chunk_overlap": CHUNK_OVERLAP,
    "top_k": TOP_K,
    "retrieval_mode": RETRIEVAL_MODE,
    "vector_weight": VECTOR_WEIGHT,
    "min_score": MIN_SCORE_THRESHOLD,
    "strict_grounding": STRICT_GROUNDING,
    "embedding_backend": EMBEDDING_BACKEND,
    "embedding_model": EMBEDDING_MODEL,
    "openrouter_embedding_model": OPENROUTER_EMBEDDING_MODEL,
    "max_context_chars": MAX_CONTEXT_CHARS,
    "max_history_turns": MAX_HISTORY_TURNS,
}
