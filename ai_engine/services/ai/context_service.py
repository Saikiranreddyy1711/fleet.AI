from accounts.models import User
from ai_engine.models import AIConversation, AIMessage
from django.db.models import Count

class ContextService:
    """
    Builds the context object required for the LLM to generate grounded, permission-aware responses.
    """

    @staticmethod
    def build_context(user: User, conversation_id: str, intent_data: dict) -> dict:
        """
        Builds the unified context dictionary.
        """
        # Role and permissions
        context = {
            'user': {
                'id': user.id,
                'name': user.get_full_name() or user.username,
                'role': user.role,
                'is_admin': user.role in ['ADMIN', 'SUPER_ADMIN', 'FLEET_MANAGER', 'DISPATCHER']
            },
            'intent': intent_data,
            'conversation_history': ContextService._get_conversation_history(conversation_id)
        }
        
        return context

    @staticmethod
    def _get_conversation_history(conversation_id: str, limit: int = 5) -> list:
        """
        Fetches the last N messages to provide conversation context.
        """
        if not conversation_id:
            return []
            
        try:
            messages = AIMessage.objects.filter(
                conversation_id=conversation_id
            ).order_by('-timestamp')[:limit]
            
            # Reverse to chronological order
            history = []
            for msg in reversed(messages):
                history.append({
                    'role': msg.role,
                    'content': msg.content
                })
            return history
        except Exception:
            return []
