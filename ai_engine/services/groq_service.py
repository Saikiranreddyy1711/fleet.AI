import os
import logging
from groq import Groq
from dotenv import load_dotenv
from pathlib import Path

logger = logging.getLogger(__name__)

# Find the base directory (fleet)
BASE_DIR = Path(__file__).resolve().parent.parent.parent
env_path = BASE_DIR / '.env'

class GroqService:
    """
    Service for interacting with the Groq API.
    """
    def __init__(self, model_name="openai/gpt-oss-120b"):
        # Ensure .env is loaded on every instantiation
        load_dotenv(dotenv_path=env_path, override=True)
        
        # The user mentioned GET_API_KEY in their prompt, so we support it as a fallback
        api_key = os.environ.get("GET_API_KEY") or os.environ.get("GROQ_API_KEY")
        if not api_key:
            logger.warning("No Groq API Key found in environment variables (GET_API_KEY or GROQ_API_KEY).")
            
        self.client = Groq(api_key=api_key) if api_key else None
        self.model_name = model_name

    def generate_response(self, prompt: str, max_tokens=1024, temperature=0.7) -> str:
        if not self.client:
            return "API Key is missing. Please configure your Groq API key in the .env file."
            
        try:
            logger.info(f"Generating LLM response using Groq model {self.model_name}")
            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are FleetAI, an intelligent fleet management assistant. You analyze fleet data and provide concise, helpful answers. Format your responses with markdown."
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                model=self.model_name,
                temperature=temperature,
                max_tokens=max_tokens,
            )
            return chat_completion.choices[0].message.content
        except Exception as e:
            logger.error(f"Groq API Error: {e}")
            return f"I encountered an error connecting to the AI service: {str(e)}"
