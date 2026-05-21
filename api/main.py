"""
FastAPI server for ThreatWiki.
"""

import logging
from pathlib import Path
from typing import Optional, List
from datetime import datetime

from fastapi import FastAPI, BackgroundTasks, Query
from fastapi.staticfiles import StaticFiles
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import json

from storage.db import Database
from wiki.pipeline import Pipeline
import config


logger = logging.getLogger(__name__)

app = FastAPI(
    title="ThreatWiki",
    description="Local LLM-powered threat intelligence wiki",
    version="1.0.0",
)

# Initialize components
db = Database()
pipeline = Pipeline()


# ─── Models ────────────────────────────────────────────

class ActorSummary(BaseModel):
    id: str
    primary_name: str
    country: List[str]
    motivation: Optional[List[str]]
    sophistication: int
    tags: List[str]
    summary: str


class ActorDetail(BaseModel):
    id: str
    primary_name: str
    aliases: List[str]
    country: List[str]
    country_source: Optional[str]
    motivation: Optional[List[str]]
    first_seen: Optional[str]
    last_seen: Optional[str]
    sophistication: int
    attribution_confidence: str
    tags: List[str]
    sources_present: List[str]


class TechniqueDetail(BaseModel):
    id: str
    name: str
    tactic: Optional[str]
    description: str


class StatsResponse(BaseModel):
    total_actors: int
    etda_only_actors: int
    total_techniques: int
    total_tools: int
    last_ingestion: Optional[str]
    model_used: str
    unresolved_conflicts: int


# ─── Routes ────────────────────────────────────────────

@app.get("/api/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


@app.get("/api/actors", response_model=List[ActorSummary])
def get_actors(
    country: Optional[str] = None,
    motivation: Optional[str] = None,
    tag: Optional[str] = None,
    page: int = Query(1, ge=1),
    limit: int = Query(50, ge=1, le=1000),
):
    """Get paginated actor list with optional filters."""
    offset = (page - 1) * limit
    actors = db.get_all_actors(limit=limit + 1, offset=offset)  # +1 to check if more pages

    # Simple filtering (basic implementation)
    filtered = []
    for actor in actors[:limit]:
        if country and country.lower() not in [c.lower() for c in actor.get("country", [])]:
            continue
        if motivation and motivation.lower() not in [m.lower() for m in (actor.get("motivation") or [])]:
            continue
        if tag and tag not in actor.get("tags", []):
            continue

        filtered.append(ActorSummary(
            id=actor["id"],
            primary_name=actor["primary_name"],
            country=actor.get("country", []),
            motivation=actor.get("motivation"),
            sophistication=actor.get("sophistication", 3),
            tags=actor.get("tags", []),
            summary=actor.get("summary", ""),
        ))

    return filtered


@app.get("/api/actors/{actor_id}", response_model=ActorDetail)
def get_actor(actor_id: str):
    """Get full actor record with markdown article."""
    actor = db.get_actor(actor_id)
    if not actor:
        return {"error": "Actor not found"}, 404

    return ActorDetail(
        id=actor["id"],
        primary_name=actor["primary_name"],
        aliases=actor.get("aliases", []),
        country=actor.get("country", []),
        country_source=actor.get("country_source"),
        motivation=actor.get("motivation"),
        first_seen=actor.get("first_seen"),
        last_seen=actor.get("last_seen"),
        sophistication=actor.get("sophistication", 3),
        attribution_confidence=actor.get("attribution_confidence", "medium"),
        tags=actor.get("tags", []),
        sources_present=actor.get("sources_present", []),
    )


@app.get("/api/actors/{actor_id}/raw")
def get_actor_raw(actor_id: str):
    """Get normalized actor data (pre-LLM)."""
    from ingestion.normalizer import Normalizer
    normalizer = Normalizer()
    actor = normalizer.get_actor(actor_id)
    if not actor:
        return {"error": "Actor not found"}, 404
    return actor


@app.get("/api/actors/{actor_id}/article")
def get_actor_article(actor_id: str):
    """Get rendered markdown article."""
    actor = db.get_actor(actor_id)
    if not actor:
        return {"error": "Actor not found"}, 404

    article_path = actor.get("article_path")
    if not article_path or not Path(article_path).exists():
        return {"error": "Article not found"}, 404

    with open(article_path, encoding="utf-8") as f:
        content = f.read()

    return {"content": content, "format": "markdown"}


@app.get("/api/techniques", response_model=List[TechniqueDetail])
def get_techniques():
    """Get all techniques."""
    techniques = db.get_all_techniques()
    return [
        TechniqueDetail(
            id=t["id"],
            name=t.get("name", ""),
            tactic=t.get("tactic"),
            description=t.get("description", ""),
        )
        for t in techniques
    ]


@app.get("/api/techniques/{technique_id}", response_model=TechniqueDetail)
def get_technique(technique_id: str):
    """Get technique details."""
    technique = db.get_technique(technique_id)
    if not technique:
        return {"error": "Technique not found"}, 404

    return TechniqueDetail(
        id=technique["id"],
        name=technique.get("name", ""),
        tactic=technique.get("tactic"),
        description=technique.get("description", ""),
    )


@app.get("/api/search")
def search(q: str):
    """Full-text search for actors."""
    results = db.search_actors(q, limit=50)
    return {
        "query": q,
        "results": [
            {
                "id": r["id"],
                "name": r["primary_name"],
                "summary": r.get("summary", ""),
            }
            for r in results
        ]
    }


@app.get("/api/conflicts")
def get_conflicts(severity: Optional[str] = None, resolved: bool = False):
    """Get contradiction records."""
    conflicts = db.get_contradictions(resolved=resolved)

    if severity:
        conflicts = [c for c in conflicts if c.get("severity") == severity]

    return {
        "conflicts": conflicts,
        "count": len(conflicts),
    }


@app.get("/api/log")
def get_log(page: int = Query(1, ge=1), limit: int = Query(50, ge=1, le=500)):
    """Get ingestion log."""
    offset = (page - 1) * limit
    entries = db.get_ingestion_log(limit=limit, offset=offset)
    return {
        "entries": entries,
        "page": page,
        "limit": limit,
        "count": len(entries),
    }


@app.get("/api/stats", response_model=StatsResponse)
def get_stats():
    """Get system statistics."""
    total_actors = db.count_actors()
    
    # Count ETDA-only actors (id starts with "ETDA-")
    all_actors = db.get_all_actors(limit=10000)
    etda_only = sum(1 for a in all_actors if a["id"].startswith("ETDA-"))

    techniques = db.get_all_techniques()
    unresolved = db.get_contradictions(resolved=False)

    return StatsResponse(
        total_actors=total_actors,
        etda_only_actors=etda_only,
        total_techniques=len(techniques),
        total_tools=0,  # TODO: count tools
        last_ingestion=None,  # TODO: query from log
        model_used=config.OLLAMA_MODEL,
        unresolved_conflicts=len(unresolved),
    )


# ─── Admin Routes ──────────────────────────────────

@app.post("/api/admin/ingest/{actor_id}")
def ingest_single(actor_id: str, force: bool = False, background_tasks: BackgroundTasks = None):
    """Trigger ingestion for a single actor."""
    def run_ingest():
        try:
            result = pipeline.ingest_actor(actor_id, force=force)
            logger.info(f"Ingestion complete: {result}")
        except Exception as e:
            logger.error(f"Ingestion failed: {e}")

    if background_tasks:
        background_tasks.add_task(run_ingest)
    else:
        run_ingest()

    return {"status": "ingestion_started", "actor_id": actor_id}


@app.get("/api/admin/raw-actors")
def get_raw_actors():
    """Get all 503 raw normalized actors before ingestion."""
    from ingestion.normalizer import Normalizer
    normalizer = Normalizer()
    raw_dict = normalizer.normalize_all()
    # Check which are already in DB
    ingested_set = {a["id"] for a in db.get_all_actors(limit=1000)}
    
    result = []
    for a_id, data in raw_dict.items():
        result.append({
            "id": a_id,
            "primary_name": data.get("primary_name", a_id),
            "is_ingested": a_id in ingested_set
        })
    return sorted(result, key=lambda x: x["primary_name"].lower())

@app.post("/api/admin/ingest-all")
def ingest_all(force: bool = False, limit: Optional[int] = None, 
               background_tasks: BackgroundTasks = None):
    """Trigger full ingestion."""
    def run_ingest():
        try:
            results = pipeline.ingest_all(force=force, limit=limit)
            logger.info(f"Ingestion complete: {len(results)} actors")
        except Exception as e:
            logger.error(f"Ingestion failed: {e}")

    if background_tasks:
        background_tasks.add_task(run_ingest)
    else:
        run_ingest()

    return {"status": "ingestion_started", "actors": "all"}
@app.get("/api/admin/sse-ingest/{actor_id}")
def sse_ingest_single(actor_id: str, force: bool = False):
    """Trigger ingestion for a single actor and stream logs to UI transparency pane."""
    def event_generator():
        yield f"data: {json.dumps({'log': f'Starting ingestion for {actor_id}...'})}\n\n"
        
        def emit_log(msg):
            # Write standard SSE format
            payload = json.dumps({"log": msg})
            return f"data: {payload}\n\n"

        class StreamWrapper:
            def __init__(self, gen):
                self.gen = gen
            
            def __call__(self, msg):
                # Unfortunately fast api generators can't easily accept callbacks this simply without queues.
                # Instead, we will pass a callback into the modified pipeline that yields directly.
                pass
                
        import queue
        q = queue.Queue()
        
        def ui_callback(msg):
            q.put(msg)
            
        import threading
        def worker():
            try:
                res = pipeline.ingest_actor(actor_id, force=force, emit_callback=ui_callback)
                q.put(f"__DONE__: {res.status}")
            except Exception as e:
                q.put(f"__ERROR__: {str(e)}")

        t = threading.Thread(target=worker)
        t.start()

        while True:
            msg = q.get()
            if msg.startswith("__DONE__"):
                yield f"data: {json.dumps({'log': f'🎉 Finished: {msg}'})}\n\n"
                break
            elif msg.startswith("__ERROR__"):
                yield f"data: {json.dumps({'log': f'❌ Failed: {msg}'})}\n\n"
                break
            else:
                yield f"data: {json.dumps({'log': msg})}\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream")

@app.post("/api/admin/fetch-stix")
def fetch_stix(force: bool = False):
    """Re-download STIX data."""
    try:
        from ingestion.stix_fetcher import StixFetcher
        fetcher = StixFetcher()
        fetcher.fetch_all(force=force)
        return {"status": "success", "message": "STIX data fetched"}
    except Exception as e:
        return {"status": "error", "message": str(e)}, 500


class ChatIngestRequest(BaseModel):
    raw_text: str

@app.post("/api/chat-ingest")
def chat_ingest(request: ChatIngestRequest):
    """Chatbot-like endpoint to ingest raw threat intel text."""
    from ingestion.llm_router.router import LLMRouter
    router = LLMRouter()
    
    # 1. Structure the incoming raw text
    raw_payload = {"raw_text": request.raw_text}
    
    try:
        # 2. Analyze the unstructured text directly
        plan = router.analyze_and_route(raw_payload)
        
        # 3. Handle routing / saving documents
        from wiki.markdown_renderer import MarkdownRenderer
        from wiki.file_writer import FileWriter
        import time

        start_time = time.time()
        
        file_writer = FileWriter()
        if plan.internal_record.action == "ignore":
            pass # We do not write anything if it decides to ignore
        else:
            # For simplicity in this endpoint: save an actor page based on LLM's public record decision
            article_content = MarkdownRenderer.render_actor(plan.public_record)
            safe_name = plan.public_record.title or "Unknown_Actor"
            file_writer.write_actor_article(safe_name, article_content)
            
            # Since this is a completely custom endpoint skipping DB normalization for speed right now, 
            # we just log it in the database ingestion mock. 
            db.log_ingestion("chat-ingest", plan.internal_record.action, plan.internal_record.source_provenance, config.OLLAMA_MODEL, time.time() - start_time, 0, 0)
            
        # 4. Return the internal_record reasoning string back to the user
        return {
            "status": "success",
            "bot_response": plan.internal_record.reasoning,
            "action_taken": plan.internal_record.action,
            "entity_identified": plan.internal_record.entity_type,
            "confidence": plan.internal_record.confidence,
            "files_updated": plan.internal_record.route_decision
        }

    except Exception as e:
        logger.error(f"Chat ingest failed: {e}")
        return {"status": "error", "message": str(e)}, 500

# ─── Static Files ──────────────────────────────────

frontend_path = Path(__file__).parent.parent / "frontend"
if frontend_path.exists():
    app.mount("/", StaticFiles(directory=str(frontend_path), html=True), name="static")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
