"""
ThreatWiki Configuration
All settings in one place.
"""

from pathlib import Path

# Paths
DATA_DIR = "data"
WIKI_DIR = "threatwiki_data"
DB_PATH = "threatwiki.db"

# Ollama
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_MODEL = "llama3:8b"  # change to any Ollama model
EXTRACT_TEMPERATURE = 0.2  # low = consistent JSON output
ARTICLE_TEMPERATURE = 0.6  # moderate = readable prose
OLLAMA_TIMEOUT = 300  # seconds per request (increased to 5 minutes for slower local machines)
MAX_RETRIES = 3
RETRY_BACKOFF_SECS = [2, 5, 15]

# Ingestion
STIX_CACHE_TTL_SECS = 86400  # 24 hours
MAX_INPUT_CHARS = 24000  # truncate input to LLM if larger

# STIX sources (downloaded at runtime)
STIX_SOURCES = {
    "enterprise": "https://raw.githubusercontent.com/mitre/cti/master/enterprise-attack/enterprise-attack.json",
    "ics": "https://raw.githubusercontent.com/mitre/cti/master/ics-attack/ics-attack.json",
    "mobile": "https://raw.githubusercontent.com/mitre/cti/master/mobile-attack/mobile-attack.json",
}

# Create required directories
Path(DATA_DIR).mkdir(exist_ok=True)
Path(WIKI_DIR).mkdir(exist_ok=True)
Path(f"{DATA_DIR}/stix_cache").mkdir(parents=True, exist_ok=True)
Path(f"{WIKI_DIR}/actors/.history").mkdir(parents=True, exist_ok=True)
Path(f"{WIKI_DIR}/techniques").mkdir(parents=True, exist_ok=True)
Path(f"{WIKI_DIR}/tools").mkdir(parents=True, exist_ok=True)
Path(f"{WIKI_DIR}/flags").mkdir(parents=True, exist_ok=True)
