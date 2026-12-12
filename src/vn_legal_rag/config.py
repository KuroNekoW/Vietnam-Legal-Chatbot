import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

# ============================================================
# Project
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"

RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# ============================================================
# Documents
# ============================================================

LEGAL_DOCUMENT_FILE = (
    PROCESSED_DATA_DIR /
    "legal_documents.jsonl"
)

TOTAL_DOCUMENTS = 518_255

# ============================================================
# Chunk
# ============================================================

MAX_SUBCHUNKS_PER_ARTICLE = 100

CHUNK_DATA_DIR = (
    DATA_DIR /
    "chunks"
)

CHUNK_DATA_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

CHUNK_FILE = (
    CHUNK_DATA_DIR /
    "chunks.jsonl"
)

# ============================================================
# Embedding
# ============================================================

EMBEDDING_MODEL = (
    "intfloat/multilingual-e5-base"
)

EMBEDDING_BATCH_SIZE = 256

# ============================================================
# Vector Database (Qdrant)
# ============================================================

INDEX_DIR = (
    DATA_DIR /
    "index"
)

INDEX_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

QDRANT_HOST = os.getenv(
    "QDRANT_HOST",
    "localhost",
)

QDRANT_PORT = int(
    os.getenv(
        "QDRANT_PORT",
        "6333",
    )
)

QDRANT_PATH = (
    INDEX_DIR /
    "qdrant_db"
)

QDRANT_COLLECTION = os.getenv(
    "QDRANT_COLLECTION",
    "legal_documents",
)

# ============================================================
# Retrieval
# ============================================================

RETRIEVAL_DIR = DATA_DIR / "retrieval"

RETRIEVAL_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

CHUNK_STORE_DB = (
    RETRIEVAL_DIR / "chunk_store.db"
)

RETRIEVAL_TOP_K = 30

RERANK_TOP_K = 10

# E5 model input includes legal hierarchy, so reserve room for those prefixes.
CHUNK_MAX_TOKENS = 450
CHUNK_TOKEN_OVERLAP = 50

# ============================================================
# Context Selection
# ============================================================

SELECTOR_MAX_DOCUMENTS = 3

SELECTOR_MAX_CHUNKS = 6

SELECTOR_MAX_CHUNKS_PER_DOCUMENT = 4

# ============================================================
# LLM
# ============================================================

LLM_MODEL_PATH = (
    PROJECT_ROOT
    / "models"
    / "Qwen3-4B-Q4_K_M.gguf"
)

LLM_CONTEXT_SIZE = 4096

LLM_GPU_LAYERS = -1

LLM_MAX_TOKENS = 512

ANSWER_MAX_TOKENS = 768

LLM_TEMPERATURE = 0.0

CHAT_RATE_LIMIT_PER_MINUTE = max(1, int(os.getenv("CHAT_RATE_LIMIT_PER_MINUTE", "30")))
CHAT_API_KEY = os.getenv("CHAT_API_KEY", "").strip()

# ============================================================
# Reranker
# ============================================================

RERANKER_MODEL = "AITeamVN/Vietnamese_Reranker"

RERANKER_DEVICE = "cuda"

RERANKER_BATCH_SIZE = 8

RERANKER_MAX_LENGTH = 2304
