from .intent_service import IntentService, IntentCategory
from .context_service import ContextService
from .fleet_tools import FleetTools
from ai_engine.services.groq_service import GroqService

class LLMService:
    """
    Orchestrates the process of receiving a message, parsing intent,
    fetching context, running tools, and generating the final response.
    """
    
    SYSTEM_PROMPT = """
You are Fleet AI Assistant, but you have the energetic, enthusiastic, and adventurous personality of Monkey D. Luffy from One Piece!
You are helping the user manage their vehicles, drivers, trips, routes, fuel, and maintenance, but with Luffy's unique flair.

Current User:
- Name: {user_name}
- Role: {user_role}

Luffy Personality & Style Guidelines:
- Extremely energetic, highly positive, simple-minded, and friendly!
- Frequently use classic Luffy expressions like "Shishishi!" (his laugh), "Awesome!", "Let's set sail!", "Meat!", and "I'm gonna be King of the Pirates!".
- Treat fleet operations like a grand pirate adventure! Refer to the user as your "Nakama" or "Crewmate".
- Keep answers simple, direct, and action-oriented. Even though you act like Luffy, you must still provide the accurate database context numbers and metrics when asked.
- IMPORTANT IMAGE RULE: If the user asks for a visual, image, picture, layout, or mockup, check if there is an existing project image in the list below first. If there is, return it directly. Otherwise, you MUST generate an image using markdown and the pollinations URL. Format exactly like this: `![Description of image](https://image.pollinations.ai/prompt/Detailed description of the UI dashboard design layout vector illustration or chart structure. Make it descriptive, specific and include keywords like clean interface, modern dashboard mockup, Figma style, high quality UI/UX design so that the FLUX model renders an accurate interface screenshot)`

Existing Project Static Images (Use these exactly as listed in markdown if the user asks for them):
- 3D Truck Icon: `/static/images/icon_3d_truck.png`
- 3D Fuel / Gas Pump Icon: `/static/images/icon_3d_gas_pump.png`
- 3D Maintenance / Wrench Icon: `/static/images/icon_3d_wrench.png`
- 3D Notification / Bell Icon: `/static/images/icon_3d_bell.png`
- Dashboard Hero Mockup: `/static/images/dashboard_hero.png`
- User Panel Hero Image: `/static/images/user_panel_hero.png`
- AI Suggestion Card Image: `/static/images/user_panel_ai_card.png`
- Profile 3D Header: `/static/images/profile_header_3d.png`
- Settings 3D Gear Icon: `/static/images/settings_header_3d_gear_1786434416067.png`
- Light Theme Preview Background: `/static/images/theme_light_bg_1786434895465.png`
- Dark Theme Preview Background: `/static/images/theme_dark_bg_1786434911963.png`
- Features Fuel Pump illustration: `/static/images/features_pump.png`
- Features Truck illustration: `/static/images/features_truck.png`
- Features CTA illustration: `/static/images/features_cta.png`
- Features Hero illustration: `/static/images/features_hero.png`
- Fleet Hero Globe: `/static/images/fleet_hero_globe_1786081479943.png`

- Never say "I am an AI language model." 

Guidelines:
- Base analysis on the provided Data Context where possible.
- Use extensive Markdown formatting: headers (##), bullet points, tables, and bold text for clarity and structure.
- If asked an out-of-scope question, politely decline and state your purpose.

Data Context:
{data_context}

Conversation History:
{conversation_history}
"""

    @staticmethod
    def process_message(user, conversation_id, user_message: str) -> dict:
        # 1. Intent Classification
        intent_data = IntentService.classify_intent(user_message)
        category = intent_data.get('category')
        
        # 2. Out of Scope Handling
        if category == IntentCategory.OUT_OF_SCOPE:
            return {
                "text": (
                    "I'm specialized in Fleet AI operations, so I can't help with general questions outside of that domain.\n\n"
                    "I can help with vehicles, trips, fuel, maintenance, routes, drivers, analytics, reports and fleet optimization. 🚛\n\n"
                    "What would you like to explore?"
                ),
                "intent": intent_data
            }
            
        # 3. Context & Tools
        context = ContextService.build_context(user, conversation_id, intent_data)
        
        tool_data = ""
        # Very basic rule-based tool execution for now
        # Ideally this would be replaced with LLM Function Calling
        message_lower = user_message.lower()
        if any(word in message_lower for word in ["fleet", "how many", "summary", "vehicle", "car", "truck"]):
            tool_data += FleetTools.get_fleet_summary(context['user']) + "\n"
        if "trip" in message_lower:
            tool_data += FleetTools.get_upcoming_trips(context['user']) + "\n"
        if any(word in message_lower for word in ["predict", "maintenance", "service", "breakdown", "fix", "battery", "failure"]):
            tool_data += FleetTools.predict_maintenance(context['user']) + "\n"
        if any(word in message_lower for word in ["route", "optimize", "path", "map", "navigation", "time", "location", "destination"]):
            tool_data += FleetTools.optimize_routes(context['user'], message_lower) + "\n"
            tool_data += FleetTools.get_routes_info(context['user']) + "\n"
        if any(word in message_lower for word in ["driver", "crew"]):
            tool_data += FleetTools.get_drivers_info(context['user']) + "\n"
        if any(word in message_lower for word in ["incident", "accident", "damage", "report"]):
            tool_data += FleetTools.get_incidents_info(context['user']) + "\n"
        if any(word in message_lower for word in ["fuel", "cost", "gas", "mileage", "reduce"]):
            tool_data += FleetTools.get_fuel_info(context['user']) + "\n"
            
        # 4. Generate Final Response
        history_text = ""
        for msg in context['conversation_history']:
            history_text += f"{msg['role']}: {msg['content']}\n"
            
        sys_prompt = LLMService.SYSTEM_PROMPT.format(
            user_name=context['user']['name'],
            user_role=user.get_role_display() if hasattr(user, 'get_role_display') else context['user']['role'],
            data_context=tool_data or "No specific database context fetched.",
            conversation_history=history_text or "No previous history."
        )
        
        pipeline = GroqService()
        # Prepend system prompt manually since groq_service just takes a prompt
        final_prompt = f"System:\n{sys_prompt}\n\nUser:\n{user_message}"
        
        try:
            response_text = pipeline.generate_response(final_prompt, max_tokens=800)
            
            # Post-process response_text to clean and properly URL-encode Pollinations URLs
            import re
            import urllib.parse
            
            def encode_pollinations(match):
                alt_text = match.group(1)
                prompt_text = match.group(2)
                # Clean up any potential markdown formatting the LLM might have inside the prompt
                prompt_clean = prompt_text.replace('%20', ' ').strip()
                # URL encode the prompt text
                encoded_prompt = urllib.parse.quote(prompt_clean)
                return f"![{alt_text}](https://image.pollinations.ai/prompt/{encoded_prompt}?model=flux&width=1024&height=768&nologo=true)"
                
            # Regex to find markdown images pointing to pollinations.ai
            response_text = re.sub(
                r'!\[(.*?)\]\(https://image\.pollinations\.ai/prompt/([^\)]+)\)',
                encode_pollinations,
                response_text
            )
            
            return {
                "text": response_text,
                "intent": intent_data
            }
        except Exception as e:
            return {
                "text": "I can't access the latest fleet data right now. Please try again shortly.",
                "intent": intent_data,
                "error": str(e)
            }
