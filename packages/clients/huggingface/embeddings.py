from pathlib import Path

from sentence_transformers import SentenceTransformer

from packages.core.config import settings

MODEL_NAME = "all-MiniLM-L6-v2"
MODELS_DIR = Path(__file__).resolve().parents[2] / ".models"
MODELS_DIR.mkdir(parents=True, exist_ok=True)

_model: SentenceTransformer | None = None


def _get_model() -> SentenceTransformer:
    """Load (and cache in-process) the embedding model, downloading weights to .models on first use."""
    global _model
    if _model is None:
        _model = SentenceTransformer(
            MODEL_NAME, cache_folder=str(MODELS_DIR), token=settings.huggingface_token
        )
    return _model


def embed(text: str) -> list[float]:
    """Embed a single string into a dense vector."""
    return _get_model().encode(text, normalize_embeddings=True).tolist()


def embed_batch(texts: list[str]) -> list[list[float]]:
    """Embed multiple strings into dense vectors."""
    return _get_model().encode(texts, normalize_embeddings=True).tolist()
