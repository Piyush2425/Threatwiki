# ThreatWiki

<<<<<<< HEAD
ThreatWiki is a local-first Cyber Threat Intelligence (CTI) knowledge platform focused on:
- Structured intelligence storage
- Relationship graph generation
- Wikipedia-style static intelligence publishing

## Tech Stack
- Python
- PostgreSQL (SQLAlchemy ORM)
- Neo4j
- Markdown generation (Jinja2 templates)
- MkDocs static site generation

## Project Structure
- `data/raw/` immutable source datasets
- `data/processed/` canonical pipeline artifacts
- `data/exports/` graph export artifacts
- `parsers/` source adapters
- `core/` normalization, relationship extraction, pipeline CLI
- `database/postgres/` structured storage
- `database/neo4j/` graph storage
- `wiki/generators/` markdown generation
- `graph/` graph export serialization

## Setup
1. Create virtual environment and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Copy env template:
   ```bash
   cp .env.example .env
   ```
3. Start infrastructure:
   ```bash
   docker compose up -d
   ```

## Pipeline Commands
- Normalize raw datasets:
  ```bash
  python -m core.pipeline normalize
  ```
- Load PostgreSQL:
  ```bash
  python -m core.pipeline load-postgres
  ```
- Load Neo4j:
  ```bash
  python -m core.pipeline load-neo4j
  ```
- Generate wiki markdown:
  ```bash
  python -m core.pipeline generate-wiki
  ```
- Export graph artifacts:
  ```bash
  python -m core.pipeline export-graph
  ```
- Build MkDocs site:
  ```bash
  python -m core.pipeline build-site
  ```

## LLM Adapter (Groq first, provider-agnostic design)
1. Set in `.env`:
   ```bash
   LLM_PROVIDER=groq
   GROQ_API_KEY=your_groq_api_key
   LLM_MODEL=llama-3.1-8b-instant
   ```
   Or Gemini:
   ```bash
   LLM_PROVIDER=gemini
   GEMINI_API_KEY=your_gemini_api_key
   GEMINI_MODEL=gemini-1.5-flash
   ```
2. Run enrichment for top entities:
   ```bash
   python -m core.pipeline enrich --limit 25
   ```
3. Summarize one entity:
   ```bash
   python -m core.pipeline summarize --entity-id alphv-blackcat-gang
   ```
4. Natural-language search:
   ```bash
   python -m core.pipeline nl-search --query "financial ransomware group linked to BlackCat" --top-k 10
   ```

## Not In Scope (v1)
- Chatbot
- RAG
- LLM querying
- Authentication
- Cloud deployment

## Data Rules
- Never modify `data/raw/` files.
- Preserve aliases and references.
- Preserve source provenance for all derived intelligence.
=======
ThreatWiki is an offline threat intelligence wiki that combines MITRE ATT&CK data, APT ETDA profiles, and optional MITRE STIX feeds into a local SQLite-backed knowledge base. It uses a local Ollama model to normalize actor records, generate readable markdown articles, detect contradictions between sources, and keep a searchable wiki on disk.

The project is designed for analysts who want a self-hosted threat intelligence workflow without cloud APIs or external SaaS dependencies. After you place the source JSON files in the data directory, ThreatWiki can ingest actors, build articles, update references, and expose the results through both a command-line interface and a FastAPI server.

## What It Does

ThreatWiki:

- merges MITRE ATT&CK and ETDA actor records using alias matching and normalization
- stores curated actor, technique, software, and contradiction data in SQLite
- generates human-readable markdown pages for actors, techniques, tools, malware, and conflict reports
- detects mismatches between sources and records unresolved contradictions
- exposes search, stats, actor detail, and ingestion endpoints over a REST API
- serves a lightweight static frontend for browsing the wiki locally

## How the Workflow Looks

Raw data files are parsed and normalized, then passed to a local Ollama model for metadata extraction and article generation. The pipeline writes both machine-readable records to SQLite and markdown pages to the `threatwiki_data/` folder.

1. Load MITRE ATT&CK, ETDA, and optional STIX data
2. Normalize and merge actor identities across sources
3. Extract structured metadata with the local LLM
4. Generate the article content for the wiki
5. Update technique and software cross-references
6. Check for contradictions between MITRE and ETDA
7. Save the result to SQLite and the markdown wiki output

## Requirements

- Python 3.9 or newer
- Ollama running locally at `http://localhost:11434`
- Source JSON files placed in `data/`

Required input files:

- `data/mitre_attack_groups.json`
- `data/threat_actor_profiles.json`

Optional cached STIX data is stored in `data/stix_cache/`.

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

### 1. Start Ollama

```bash
ollama serve
```

Pull the model configured in `config.py` if needed:

```bash
ollama pull llama3:8b
```

### 2. Validate the Environment

```bash
python main.py validate
```

This checks that the data files exist and that Ollama is reachable.

### 3. Fetch MITRE STIX Data

```bash
python main.py fetch-stix
```

Use `--force` to ignore the cache and re-download.

### 4. Ingest Actors

```bash
python main.py ingest --all
```

Or ingest a single actor by name or ID:

```bash
python main.py ingest --actor "APT29"
```

Useful options:

- `--force` re-ingests even if a record already exists
- `--limit 10` ingests only the first 10 actors for testing

### 5. Serve the Wiki

```bash
python main.py serve
```

By default this starts the API on `http://localhost:8000` and opens the browser.

## CLI Commands

### `validate`

Checks environment readiness, including Ollama and the required JSON files.

```bash
python main.py validate
```

### `fetch-stix`

Downloads and caches MITRE ATT&CK STIX frameworks.

```bash
python main.py fetch-stix [--force]
```

### `ingest`

Runs the ingestion pipeline for one actor or for the full dataset.

```bash
python main.py ingest --actor "Aggah"
python main.py ingest --all [--force] [--limit 10]
```

### `serve`

Starts the FastAPI application and serves the frontend.

```bash
python main.py serve [--host 0.0.0.0] [--port 8000]
```

### `search`

Searches the SQLite full-text index for actors.

```bash
python main.py search "iranian wiper"
```

### `stats`

Prints local system statistics such as actor count, mapped techniques, and unresolved conflicts.

```bash
python main.py stats
```

### `conflicts`

Lists unresolved contradictions discovered during ingestion.

```bash
python main.py conflicts [--severity high]
```

## API Overview

ThreatWiki exposes a local REST API through FastAPI.

### Actors

- `GET /api/actors` lists paginated actors with optional filters for country, motivation, and tag
- `GET /api/actors/{id}` returns the full actor record
- `GET /api/actors/{id}/article` returns the generated markdown article
- `GET /api/actors/{id}/raw` returns the normalized pre-LLM actor data

### Techniques

- `GET /api/techniques` returns all techniques
- `GET /api/techniques/{id}` returns a single technique record

### Search and Status

- `GET /api/search?q=...` performs full-text actor search
- `GET /api/stats` returns aggregate system statistics
- `GET /api/log` returns the ingestion log
- `GET /api/conflicts` returns unresolved or filtered contradiction records

### Admin Actions

- `POST /api/admin/ingest/{actor_id}` starts ingestion for a single actor
- `POST /api/admin/ingest-all` starts a full ingestion run
- `POST /api/admin/fetch-stix` refreshes the STIX cache

## Configuration

Update `config.py` to change paths, model settings, and cache behavior.

```python
DATA_DIR = "data"
WIKI_DIR = "threatwiki_data"
DB_PATH = "threatwiki.db"

OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_MODEL = "llama3:8b"
EXTRACT_TEMPERATURE = 0.2
ARTICLE_TEMPERATURE = 0.6
STIX_CACHE_TTL_SECS = 86400
MAX_INPUT_CHARS = 24000
```

## Project Structure

```text
ThreatWIKI/
├── data/                     # Input JSON and cached STIX feeds
├── frontend/                 # Single-file local web UI
├── ingestion/                # Parsers, STIX fetcher, normalizer
├── llm/                      # Ollama client, prompts, extractor
├── storage/                  # SQLite schema and database helpers
├── threatwiki_data/          # Generated wiki output
├── wiki/                     # Ingestion pipeline and file writers
├── api/                      # FastAPI application
├── config.py                 # Central configuration
├── main.py                   # CLI entrypoint
└── requirements.txt          # Python dependencies
```

## Output Data

After ingestion, ThreatWiki writes:

- `threatwiki.db` for searchable structured data
- `threatwiki_data/actors/` for actor articles
- `threatwiki_data/techniques/` for technique pages
- `threatwiki_data/tools/` for tool and malware pages
- `threatwiki_data/flags/` for contradiction reports
- `threatwiki_data/log.md` for the ingestion audit trail

## Troubleshooting

### Ollama is not running

Start the local model server first:

```bash
ollama serve
```

### The model is missing

Check installed models:

```bash
ollama list
```

Then pull the one referenced in `config.py`:

```bash
ollama pull llama3:8b
```

### Required data files are missing

Make sure these files exist in `data/`:

- `mitre_attack_groups.json`
- `threat_actor_profiles.json`

### LLM output is not valid JSON

If extraction fails, verify that:

- the Ollama model is available
- the extraction temperature is low enough for structured output
- the input is not being truncated by `MAX_INPUT_CHARS`

## License

Open source. Use it freely and adapt it to your own threat intelligence workflow.
>>>>>>> 765e685b1452edc511263abdca61e2377ba79fc5
#   T h r e a t w i k i  
 #   T h r e a t w i k i  
 #   T h r e a t w i k i  
 