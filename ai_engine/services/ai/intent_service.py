import json
import logging
from ai_engine.services.groq_service import GroqService

logger = logging.getLogger(__name__)

class IntentCategory:
    GENERAL_CONVERSATION = 'GENERAL_CONVERSATION'
    FLEET_DOMAIN = 'FLEET_DOMAIN'
    OUT_OF_SCOPE = 'OUT_OF_SCOPE'
    AMBIGUOUS = 'AMBIGUOUS'
    SYSTEM_HELP = 'SYSTEM_HELP'

class IntentService:
    """
    Service responsible for classifying user messages into structured intents using LLM.
    """
    
    INTENT_PROMPT = """
You are an intent classification engine for a Fleet Management platform.
Analyze the user's message and classify it into exactly one of the following CATEGORIES and sub-INTENTS.

CATEGORIES:
- GENERAL_CONVERSATION: Greetings, thanks, goodbyes, casual chat (e.g., "Hi", "How are you?").
- FLEET_DOMAIN: Anything related to vehicles, drivers, trips, routes, fuel, maintenance, reports, analytics, predicting/forecasting (e.g., "Show my trucks", "Why is fuel cost high?", "Generate report").
- OUT_OF_SCOPE: Questions completely unrelated to fleet management or general chat (e.g., "What is the capital of France?", "Write a python game").
- AMBIGUOUS: The request is too vague to understand (e.g., "Show me", "Do it").
- SYSTEM_HELP: Asking what the chatbot can do or how to use the system.

If FLEET_DOMAIN, also extract the specific INTENT from: 
VEHICLES, DRIVERS, TRIPS, ROUTES, FUEL, MAINTENANCE, EXPENSES, COMPLIANCE, ANALYTICS, FORECASTING, REPORTS, DOCUMENT_QUERY.

Output ONLY valid JSON in this exact format:
{{
    "category": "CATEGORY_NAME",
    "intent": "INTENT_NAME_OR_NULL"
}}

User Message: "{user_message}"
"""

    @staticmethod
    def classify_intent(user_message: str) -> dict:
        """
        Calls the LLM to semantically classify the user message.
        """
        pipeline = GroqService()
        prompt = IntentService.INTENT_PROMPT.format(user_message=user_message)
        
        try:
            # Generate classification
            response_text = pipeline.generate_response(prompt, max_tokens=150)
            
            # Clean response text just in case LLM added markdown wrappers
            response_text = response_text.replace('```json', '').replace('```', '').strip()
            
            result = json.loads(response_text)
            return {
                'category': result.get('category', IntentCategory.AMBIGUOUS),
                'intent': result.get('intent')
            }
        except Exception as e:
            logger.error(f"Failed to classify intent: {e}")
            # Fallback
            return {
                'category': IntentCategory.FLEET_DOMAIN,
                'intent': 'UNKNOWN'
            }
