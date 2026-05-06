# ThreatWiki

**Open-source, local-LLM-powered threat intelligence wiki.**

Clone this repo, place your MITRE ATT&CK and APT ETDA JSON files, run one command, and browse a professional threat intelligence wiki—entirely offline, no APIs required.

## Features

- **Automated Intelligence Fusion**: Merges MITRE ATT&CK and APT ETDA data with zero-config alias matching
- **Local LLM Processing**: Runs Ollama models locally (no cloud APIs, no data exfiltration)
- **Human-Readable Output**: Generates Wikipedia-style markdown articles with source attribution
- **Full-Text Search**: SQLite FTS5 search across all actors and techniques
- **Contradiction Detection**: Identifies and reports conflicts between data sources
- **RESTful API**: Browse and search via JSON API
- **Single-File Frontend**: Vanilla JS + HTML for offline browsing

## Quick Start

### 1. Prerequisites

- **Python 3.9+**
- **Ollama** (https://ollama.ai) — `ollama serve` must be running
- **Data files** (place in `data/` directory):
  - `mitre_attack_groups.json` — Download from MITRE CTI
  - `threat_actor_profiles.json` — Download from APT ETDA

### 2. Install

```bash
pip install -r requirements.txt
```

### 3. Validate Environment

```bash
python main.py validate
```

You should see:
- ✓ Ollama running at http://localhost:11434
- ✓ Model available (e.g., llama3.1:8b)
- ✓ Data files present

### 4. Download STIX (Optional)

```bash
python main.py fetch-stix
```

Caches MITRE STIX for 24 hours.

### 5. Ingest All Actors

```bash
python main.py ingest --all
```

Or ingest a single actor:

```bash
python main.py ingest --actor "APT29"
```

### 6. Browse the Wiki

```bash
python main.py serve
```

Opens http://localhost:8000 in your browser.

## CLI Commands

### validate
Check environment readiness. Verifies Ollama, model availability, and data files.

```bash
python main.py validate
```

### fetch-stix
Download MITRE STIX frameworks (enterprise, ICS, mobile).

```bash
python main.py fetch-stix [--force]
```

### ingest
Ingest threat actors into the wiki.

```bash
python main.py ingest --actor "Aggah" [--force]
python main.py ingest --all [--force] [--limit 10]
```

### serve
Start the FastAPI server + frontend.

```bash
python main.py serve [--host 0.0.0.0] [--port 8000]
```

### search
Full-text search actors.

```bash
python main.py search "iranian wiper"
```

### stats
Display system statistics.

```bash
python main.py stats
```

### conflicts
List unresolved contradictions.

```bash
python main.py conflicts [--severity high]
```

## API Endpoints

### Actors

- `GET /api/actors` — List actors (paginated, filterable)
- `GET /api/actors/{id}` — Full actor record
- `GET /api/actors/{id}/article` — Rendered markdown article
- `GET /api/actors/{id}/raw` — Normalized JSON before LLM

### Techniques

- `GET /api/techniques` — All techniques
- `GET /api/techniques/{id}` — Technique details

### Search & Stats

- `GET /api/search?q=...` — Full-text search
- `GET /api/stats` — System statistics
- `GET /api/log` — Ingestion log
- `GET /api/conflicts` — Contradictions

### Admin

- `POST /api/admin/ingest/{actor_id}` — Ingest one actor
- `POST /api/admin/ingest-all` — Full ingestion
- `POST /api/admin/fetch-stix` — Re-download STIX

## Configuration

Edit `config.py` to customize:

```python
OLLAMA_BASE_URL      = "http://localhost:11434"
OLLAMA_MODEL         = "llama3.1:8b"      # Change to any Ollama model
EXTRACT_TEMPERATURE  = 0.2                # Low = consistent JSON
ARTICLE_TEMPERATURE  = 0.6                # Moderate = readable prose
STIX_CACHE_TTL_SECS  = 86400             # 24 hours
MAX_INPUT_CHARS      = 24000             # Truncate large inputs
```

## Project Structure

```
threatwiki/
├── data/                           # Input data (gitignored)
│   ├── mitre_attack_groups.json
│   ├── threat_actor_profiles.json
│   └── stix_cache/                # Auto-downloaded STIX
│
├── threatwiki_data/                # Output wiki (can be committed)
│   ├── actors/                    # One .md per actor
│   ├── techniques/                # One .md per technique
│   ├── tools/                     # One .md per tool/malware
│   ├── flags/                     # Contradiction reports
│   ├── index.md                   # Master index
│   └── log.md                     # Audit trail
│
├── storage/                        # Database layer
│   ├── db.py                      # SQLite CRUD
│   └── schema.sql
│
├── ingestion/                      # Data parsers
│   ├── mitre_parser.py
│   ├── etda_parser.py
│   ├── stix_fetcher.py
│   └── normalizer.py              # Merges all sources
│
├── llm/                            # LLM integration
│   ├── ollama_client.py           # Ollama API wrapper
│   ├── prompts.py                 # Prompt templates
│   └── extractor.py               # Runs LLM, parses responses
│
├── wiki/                           # Pipeline & output
│   ├── pipeline.py                # 7-step ingestion
│   ├── file_writer.py             # Atomic file writes
│   ├── updater.py                 # Updates cross-references
│   └── conflict_checker.py        # Detects contradictions
│
├── api/                            # FastAPI app
│   ├── main.py
│   └── routes/
│
├── frontend/                       # Single-file web UI
│   └── index.html
│
├── config.py                       # All settings
├── main.py                         # CLI entrypoint
├── requirements.txt
└── README.md
```

## Data Flow

```
Raw JSON files
    ↓
Python parsers (MITRE, ETDA, STIX)
    ↓
normalizer.py (merge + alias matching)
    ↓
Ollama (extract metadata + generate articles)
    ↓
Two outputs:
├─ threatwiki.db (SQLite for search/API)
└─ threatwiki_data/ (human-readable wiki)
```

## Key Concepts

### Normalizer Output

The normalizer merges all sources into a unified dict per actor:

```json
{
  "primary_name": "APT29",
  "group_id": "G0016",
  "aliases": ["Cozy Bear", "APT-C-39"],
  "country": ["Russia"],
  "country_source": "MITRE",
  "motivation": ["Espionage"],
  "first_seen": "2008",
  "last_seen": "2024",
  "techniques": [...],
  "malware": [...],
  "tools": [...],
  "references": [...],
  "sources_present": ["MITRE", "ETDA", "STIX"]
}
```

### Alias Matching

Actors are matched across sources by:
1. Normalizing names (lowercase, remove spaces/punctuation)
2. Matching against primary names + aliases
3. Case/punctuation-insensitive

ETDA-only actors get synthetic group IDs: `ETDA-{uuid[:8]}`

### 7-Step Pipeline

Each actor is processed through:

1. **Read** — Load normalized data from all sources
2. **Extract Metadata** — LLM extracts structured fields (JSON)
3. **Write Article** — LLM generates markdown article
4. **Update References** — Updates technique/tool pages
5. **Check Contradictions** — LLM detects source conflicts
6. **Update Index** — Adds/updates master table
7. **Log** — Appends entry to audit trail

## Troubleshooting

### "Ollama is not running"

```bash
ollama serve
# In another terminal:
ollama pull llama3.1:8b
```

### "Model llama3.1:8b not found"

Pull the model:
```bash
ollama pull llama3.1:8b
```

Or change config.py to use an available model:
```bash
ollama list
```

### "MITRE data file not found"

Place `mitre_attack_groups.json` in the `data/` directory. Download from:
https://github.com/mitre/cti/blob/master/enterprise-attack/enterprise-attack.json

### JSON parsing errors

The LLM is returning non-JSON. Check:
- Model is available and loaded: `ollama list`
- Temperature is low (0.2 for JSON)
- Input is not truncated: check `config.MAX_INPUT_CHARS`

## License

Open source — use freely.

## Contributing

Improvements welcome! Areas for enhancement:

- [ ] More robust NER for country detection
- [ ] Web UI for contradiction resolution
- [ ] Bulk import of custom threat data
- [ ] Export to MISP/ATT&CK formats
- [ ] GraphQL API for relationships
- [ ] Container support (Docker/OCI)

## References

- [MITRE ATT&CK Framework](https://attack.mitre.org)
- [APT ETDA Database](https://apt.etda.or.th)
- [Ollama](https://ollama.ai)
- [STIX 2.1](https://oasis-open.github.io/cti-documentation/)

---

**ThreatWiki v1.0** — Professional threat intelligence, offline and free.
#   T h r e a t W I K I  
 