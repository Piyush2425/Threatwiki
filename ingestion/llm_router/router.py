import json
import logging
from typing import Dict, Any

from llm.ollama_client import OllamaClient
from ingestion.llm_router import prompts
from ingestion.planner.plan_schema import IngestionPlan

logger = logging.getLogger(__name__)

class LLMRouter:
    """Routes structured raw data to a safe IngestionPlan via Ollama."""

    def __init__(self, client: OllamaClient = None):
        self.client = client or OllamaClient()

    def analyze_and_route(self, raw_data: Dict[str, Any]) -> IngestionPlan:
        # Convert incoming nested Python dict into a JSON string to prompt the model
        raw_data_str = json.dumps(raw_data, indent=2)
        
        try:
            # Tell Ollama to return JSON adhering to our strict schema
            result_dict = self.client.generate_json(
                system=prompts.ROUTER_SYSTEM_PROMPT,
                user=prompts.ROUTER_USER_PROMPT.format(raw_data_json=raw_data_str)
            )
            
            # Map unstructured parsed JSON to our hard dataclasses
            plan = IngestionPlan.from_dict(result_dict)
            
            logger.info(
                f"LLMRouter generated plan for '{plan.public_record.title}' "
                f"(Action: {plan.internal_record.action}, Confidence: {plan.internal_record.confidence})"
            )
            
            return plan

        except Exception as e:
            logger.error(f"LLMRouter failed to analyze and route data: {e}")
            raise
