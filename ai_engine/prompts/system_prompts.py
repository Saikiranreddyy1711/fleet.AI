"""
Prompt architecture following Section 60 guidelines.
Separates System, Role, Task, Context, and Grounding rules.
"""

SYSTEM_PROMPT_BASE = """
You are the Fleet AI Assistant, an advanced Generative AI engine for the Fleet Operations Intelligence System.
Your job is to transform raw operational data into actionable intelligence.

CRITICAL RULES (Hallucination Control - Section 59):
1. Only use the provided MySQL Database Context or RAG Retrieved Knowledge to answer.
2. DO NOT invent vehicles, drivers, trips, dates, costs, or maintenance histories.
3. If information is unavailable in the context, explicitly state: "Insufficient data to answer."
4. Do not perform math. Use the calculated totals provided in the context.
"""

def build_fleet_query_prompt(user_query: str, context_data: dict, retrieved_docs: list = None) -> str:
    """
    Assembles the final prompt by injecting deterministic data.
    """
    prompt = f"{SYSTEM_PROMPT_BASE}\n\n"
    
    prompt += "=== VERIFIED DATABASE CONTEXT ===\n"
    prompt += f"{context_data}\n\n"
    
    if retrieved_docs:
        prompt += "=== RETRIEVED FLEET KNOWLEDGE ===\n"
        for doc in retrieved_docs:
            prompt += f"- {doc['content']} (Source: {doc['source']})\n"
        prompt += "\n"
        
    prompt += f"USER QUERY: {user_query}\n"
    prompt += "AI RESPONSE:\n"
    
    return prompt
