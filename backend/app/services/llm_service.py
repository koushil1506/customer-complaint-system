import os
import json
import logging
from typing import Dict, Any, Optional
from jinja2 import Environment, FileSystemLoader, select_autoescape
from app.core.config.settings import settings
from app.core.config.groq import groq_manager

logger = logging.getLogger(__name__)

# Template engine directory setup
PROMPTS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../prompts/v1"))

class LLMService:
    def __init__(self):
        try:
            self.env = Environment(
                loader=FileSystemLoader(PROMPTS_DIR),
                autoescape=select_autoescape(['html', 'xml'])
            )
        except Exception as e:
            logger.warning(f"Could not load Jinja2 environment at {PROMPTS_DIR}: {e}")
            self.env = None

    def render_prompt(self, template_name: str, context: Dict[str, Any]) -> str:
        if self.env:
            template = self.env.get_template(template_name)
            return template.render(**context)
        return json.dumps(context)

    async def call_llm_json(
        self,
        template_name: str,
        context: Dict[str, Any],
        fallback_data: Dict[str, Any],
        model: Optional[str] = None
    ) -> Dict[str, Any]:
        prompt = self.render_prompt(template_name, context)
        target_model = model or settings.DEFAULT_MODEL

        if groq_manager.is_available:
            try:
                response = groq_manager.client.chat.completions.create(
                    model=target_model,
                    messages=[
                        {"role": "system", "content": "You are a specialized AI system for pharmaceutical manufacturing complaint processing. Always respond in valid JSON."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=settings.TEMPERATURE,
                    max_tokens=settings.MAX_TOKENS,
                    response_format={"type": "json_object"}
                )
                raw_text = response.choices[0].message.content
                return self._clean_and_parse_json(raw_text, fallback_data)
            except Exception as e:
                logger.error(f"Groq LLM call failed for {template_name}: {e}. Utilizing fallback mock response.")
                return fallback_data
        else:
            logger.info(f"Groq API not active. Generating simulated response for template '{template_name}'.")
            return fallback_data

    def _clean_and_parse_json(self, raw_text: str, fallback_data: Dict[str, Any]) -> Dict[str, Any]:
        try:
            cleaned = raw_text.strip()
            if cleaned.startswith("```json"):
                cleaned = cleaned[7:]
            if cleaned.endswith("```"):
                cleaned = cleaned[:-3]
            return json.loads(cleaned.strip())
        except Exception as e:
            logger.warning(f"JSON parsing error: {e}. Raw content: {raw_text}")
            return fallback_data

llm_service = LLMService()
