"""
Central configuration for RoastMyResume.ai.
All values are overridable via environment variables so the same code
runs unchanged in dev, Docker, or a hosted environment.
"""
import os


def _bool(env_val: str, default: bool) -> bool:
    if env_val is None:
        return default
    return env_val.strip().lower() in ("1", "true", "yes", "on")


# ---- LLM backend ----
# "ollama" -> local model via Ollama (good for local dev, needs Ollama running)
# "groq"   -> hosted API, free tier, works from anywhere (good for deployment)
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama")

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_TEMPERATURE = float(os.getenv("OLLAMA_TEMPERATURE", "0.7"))

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
GROQ_TEMPERATURE = float(os.getenv("GROQ_TEMPERATURE", "0.7"))

# ---- Limits ----
MAX_RESUME_CHARS = int(os.getenv("MAX_RESUME_CHARS", "7000"))
MAX_JD_CHARS = int(os.getenv("MAX_JD_CHARS", "6000"))
MAX_PDF_SIZE_MB = float(os.getenv("MAX_PDF_SIZE_MB", "5"))

# ---- Server ----
SERVER_NAME = os.getenv("SERVER_NAME", "0.0.0.0")
SERVER_PORT = int(os.getenv("SERVER_PORT", "7860"))
SHARE = _bool(os.getenv("GRADIO_SHARE"), False)
CONCURRENCY_LIMIT = int(os.getenv("CONCURRENCY_LIMIT", "3"))
