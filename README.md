# ThreatWiki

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
