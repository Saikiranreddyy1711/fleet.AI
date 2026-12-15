from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponse
from .services.context_service import ContextService
from .services.huggingface_service import HuggingFaceService
from .services.intent_service import IntentEngine
from .rag.embedding_service import EmbeddingService
from .prompts.system_prompts import build_fleet_query_prompt
import json
import os
import requests

@login_required
def ai_dashboard(request):
    """
    Main AI Intelligence Center Dashboard.
    """
    context = {
        'queries_today': 42,
        'recommendations': 5,
        'high_risk_vehicles': 2,
        'models_active': 3
    }
    return render(request, 'ai_engine/ai_dashboard.html', context)

@login_required
def ai_assistant(request):
    """
    The main Conversational Workspace.
    """
    query = request.GET.get('q', '')
    ai_response = None
    evidence = None
    
    if query:
        # 1. Intent Detection
        intent = IntentEngine.classify(query)
        
        # 2. Context Retrieval (Mocking ID for demonstration)
        context_data = ContextService.get_fleet_summary_context()
        if "maintenance" in query.lower():
            # Example Vehicle Context
            context_data = ContextService.get_vehicle_context("123e4567-e89b-12d3-a456-426614174000")
            
        # 3. RAG Search
        rag_service = EmbeddingService()
        retrieved_docs = rag_service.search(query)
        evidence = retrieved_docs
        
        # 4. Prompt Assembly
        prompt = build_fleet_query_prompt(query, context_data, retrieved_docs)
        
        # 5. LLM Generation
        from .services.groq_service import GroqService
        llm = GroqService()
        ai_response = llm.generate_response(prompt)
        
    context = {
        'query': query,
        'ai_response': ai_response,
        'evidence': evidence
    }
    return render(request, 'ai_engine/ai_assistant.html', context)

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from ai_engine.models import AIConversation, AIMessage
from ai_engine.services.ai.llm_service import LLMService

@csrf_exempt
@login_required
def api_chat(request):
    """
    JSON endpoint for the dynamic RAG chat UI.
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            query = data.get('message', '')
            conversation_id = data.get('conversation_id')
            
            if not query:
                return JsonResponse({'error': 'No message provided'}, status=400)
            
            # Retrieve or create conversation
            if conversation_id:
                try:
                    conversation = AIConversation.objects.get(id=conversation_id, user=request.user)
                except AIConversation.DoesNotExist:
                    conversation = AIConversation.objects.create(
                        user=request.user,
                        title=query[:50] + '...',
                        module='fleet_assistant'
                    )
            else:
                conversation = AIConversation.objects.create(
                    user=request.user,
                    title=query[:50] + '...',
                    module='fleet_assistant'
                )
                
            # Save User Message
            user_msg = AIMessage.objects.create(
                conversation=conversation,
                role=AIMessage.Role.USER,
                content=query
            )
                
            # Process via LLM Service
            result = LLMService.process_message(request.user, str(conversation.id), query)
            ai_response = result.get('text', 'An error occurred.')
            
            # Save AI Message
            ai_msg = AIMessage.objects.create(
                conversation=conversation,
                role=AIMessage.Role.ASSISTANT,
                content=ai_response,
                evidence_metadata={'intent': result.get('intent')}
            )
            
            return JsonResponse({
                'response': ai_response,
                'conversation_id': str(conversation.id),
                'intent': result.get('intent')
            })
        except Exception as e:
            import traceback
            traceback.print_exc()
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Invalid request method'}, status=405)


@login_required
def api_tts(request):
    """
    Generates realistic character speech via ElevenLabs API (Section 15/Voice AI).
    Falls back to HTTP 400 if credentials are not configured.
    """
    from dotenv import load_dotenv
    load_dotenv(override=True)
    
    text = request.GET.get('text', '')
    if not text:
        return JsonResponse({'error': 'No text provided'}, status=400)
        
    api_key = os.environ.get("ELEVENLABS_API_KEY")
    voice_id = os.environ.get("ELEVENLABS_VOICE_ID")
    
    if not api_key or not voice_id:
        # Return 204 No Content instead of 400 — the client did nothing wrong,
        # ElevenLabs simply isn't configured. The audio.onerror handler in the
        # frontend will silently fall back to the browser's Web Speech API.
        return HttpResponse(status=204)
        
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
    
    headers = {
        "Accept": "audio/mpeg",
        "Content-Type": "application/json",
        "xi-api-key": api_key
    }
    
    data = {
        "text": text,
        "model_id": "eleven_monolingual_v1",
        "voice_settings": {
            "stability": 0.45,
            "similarity_boost": 0.8
        }
    }
    
    try:
        response = requests.post(url, json=data, headers=headers, timeout=10)
        if response.status_code == 200:
            return HttpResponse(response.content, content_type="audio/mpeg")
        else:
            try:
                err_detail = response.json()
            except Exception:
                err_detail = response.text
            return JsonResponse({'error': f'ElevenLabs API error: {err_detail}'}, status=response.status_code)
    except Exception as e:
        return JsonResponse({'error': f'TTS request failed: {str(e)}'}, status=500)
