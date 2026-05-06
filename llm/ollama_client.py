"""
Ollama LLM client with retry logic and JSON parsing.
"""

import json
import time
import logging
import re
from typing import Dict, Any

import requests

import config


logger = logging.getLogger(__name__)


class OllamaUnavailableError(Exception):
    """Raised when Ollama is not running or unreachable."""
    pass


class LLMParseError(Exception):
    """Raised when LLM response cannot be parsed as valid JSON."""
    pass


class OllamaClient:
    """Wrapper for Ollama API."""

    def __init__(self, base_url: str = config.OLLAMA_BASE_URL, 
                 model: str = config.OLLAMA_MODEL):
        self.base_url = base_url
        self.model = model
        self.timeout = config.OLLAMA_TIMEOUT
        self.max_retries = config.MAX_RETRIES
        self.retry_backoff = config.RETRY_BACKOFF_SECS

    def generate(self, system: str, user: str, temperature: float) -> str:
        """
        Generate text from Ollama.
        
        Args:
            system: System prompt
            user: User prompt
            temperature: Temperature for generation (0.0-1.0)
            
        Returns:
            Generated text
            
        Raises:
            OllamaUnavailableError: If Ollama is not running
            Exception: On other errors
        """
        prompt = f"{system}\n\n{user}"
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "temperature": temperature,
        }

        for attempt in range(self.max_retries):
            try:
                start_time = time.time()
                response = requests.post(
                    f"{self.base_url}/api/generate",
                    json=payload,
                    timeout=self.timeout,
                )
                duration_ms = (time.time() - start_time) * 1000

                response.raise_for_status()
                result = response.json()
                text = result.get("response", "")

                logger.info(
                    f"LLM call: model={self.model}, "
                    f"input_chars={len(prompt)}, "
                    f"output_chars={len(text)}, "
                    f"duration_ms={duration_ms:.0f}"
                )

                return text

            except requests.exceptions.ConnectionError as e:
                raise OllamaUnavailableError(
                    f"Ollama is not running at {self.base_url}. "
                    f"Start it with: ollama serve\n"
                    f"Then pull a model: ollama pull {self.model}"
                ) from e

            except requests.exceptions.Timeout:
                if attempt < self.max_retries - 1:
                    backoff = self.retry_backoff[attempt]
                    logger.warning(
                        f"LLM call timeout. Retrying in {backoff}s "
                        f"(attempt {attempt + 1}/{self.max_retries})"
                    )
                    time.sleep(backoff)
                else:
                    raise

            except Exception as e:
                if attempt < self.max_retries - 1:
                    backoff = self.retry_backoff[attempt]
                    logger.warning(
                        f"LLM call failed: {e}. Retrying in {backoff}s "
                        f"(attempt {attempt + 1}/{self.max_retries})"
                    )
                    time.sleep(backoff)
                else:
                    raise

        raise RuntimeError("Max retries exceeded")

    def generate_json(self, system: str, user: str) -> Dict[str, Any]:
        """
        Generate and parse JSON from Ollama.
        
        Args:
            system: System prompt
            user: User prompt
            
        Returns:
            Parsed JSON as dict
            
        Raises:
            LLMParseError: If JSON cannot be parsed
            OllamaUnavailableError: If Ollama is unavailable
        """
        response = self.generate(system, user, config.EXTRACT_TEMPERATURE)

        def _extract_json_fragment(text: str) -> str:
            """Extract a JSON fragment from fenced or wrapped LLM output."""
            text = text.strip()

            fenced = re.search(r"```(?:json)?\s*(.*?)\s*```", text, re.DOTALL | re.IGNORECASE)
            if fenced:
                return fenced.group(1).strip()

            first_brace = text.find("{")
            last_brace = text.rfind("}")
            if first_brace != -1 and last_brace != -1 and last_brace > first_brace:
                return text[first_brace:last_brace + 1].strip()

            return text

        # Try to parse as JSON
        try:
            text = _extract_json_fragment(response)
            parsed = json.loads(text)
            logger.info(f"JSON parsed successfully: {len(str(parsed))} chars")
            return parsed

        except json.JSONDecodeError as e:
            logger.warning(f"Failed to parse JSON on first attempt: {e}")

            # Retry once with explicit JSON instruction
            system_retry = system + "\n\nIMPORTANT: Respond ONLY with valid JSON. No markdown. No text."
            response = self.generate(system_retry, user, config.EXTRACT_TEMPERATURE)

            try:
                text = _extract_json_fragment(response)
                parsed = json.loads(text)
                logger.info(f"JSON parsed on retry: {len(str(parsed))} chars")
                return parsed

            except json.JSONDecodeError as e2:
                logger.error(f"Failed to parse JSON on retry. Raw response:\n{response}")
                raise LLMParseError(
                    f"Could not parse LLM response as JSON after {self.max_retries} attempts: {e2}"
                ) from e2

    def check_availability(self) -> bool:
        """Check if Ollama is running and model is available."""
        try:
            response = requests.get(
                f"{self.base_url}/api/tags",
                timeout=5,
            )
            response.raise_for_status()
            tags = response.json()
            
            models = tags.get("models", [])
            model_names = [m.get("name") for m in models]

            if self.model in model_names:
                logger.info(f"Ollama available with model {self.model}")
                return True

            logger.warning(
                f"Model {self.model} not found. Available models: {model_names}"
            )
            return False

        except Exception as e:
            logger.error(f"Ollama unavailable: {e}")
            return False
