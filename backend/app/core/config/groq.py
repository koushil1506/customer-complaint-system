import os
import logging
from typing import Optional
from app.core.config.settings import settings

logger = logging.getLogger(__name__)

class GroqClientManager:
    """Manager for Groq API client with fallback simulation for offline/test environments."""
    
    def __init__(self):
        self.api_key = settings.GROQ_API_KEY or os.getenv("GROQ_API_KEY")
        self._client = None
        self._initialize_client()

    def _initialize_client(self):
        if self.api_key:
            try:
                from groq import Groq
                self._client = Groq(api_key=self.api_key)
                logger.info("Groq API client successfully initialized.")
            except ImportError:
                logger.warning("Groq SDK not installed. Operating in mock mode.")
            except Exception as e:
                logger.warning(f"Could not initialize Groq SDK: {e}. Operating in mock mode.")
        else:
            logger.info("GROQ_API_KEY not configured. Using enterprise AI simulation mode.")

    @property
    def client(self):
        return self._client

    @property
    def is_available(self) -> bool:
        return self._client is not None

groq_manager = GroqClientManager()
