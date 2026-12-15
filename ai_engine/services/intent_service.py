import re

class IntentEngine:
    """
    Classifies natural language queries into logical intents to safely route them 
    to deterministic Django services BEFORE hitting the LLM (Section 17/18).
    """
    
    INTENT_PATTERNS = {
        "fleet_summary": [r"how many vehicles", r"fleet status", r"total fleet"],
        "maintenance_analysis": [r"maintenance", r"service", r"breakdown", r"repair"],
        "fuel_analysis": [r"fuel", r"consumption", r"mpg", r"efficiency"],
        "document_query": [r"manual", r"policy", r"document", r"insurance"]
    }
    
    @staticmethod
    def classify(query: str) -> str:
        query_lower = query.lower()
        
        for intent, patterns in IntentEngine.INTENT_PATTERNS.items():
            for pattern in patterns:
                if re.search(pattern, query_lower):
                    return intent
                    
        return "general_fleet_question"
