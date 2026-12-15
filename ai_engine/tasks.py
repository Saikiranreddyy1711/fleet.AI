from celery import shared_task
from ai_engine.services.huggingface_service import HuggingFaceService
import logging

logger = logging.getLogger(__name__)

@shared_task
def generate_daily_fleet_brief():
    """
    Background job to generate the Daily AI Fleet Brief.
    """
    logger.info("Executing background task: generate_daily_fleet_brief")
    llm = HuggingFaceService(use_local=False)
    response = llm.generate_response("Generate a daily executive brief based on today's fleet KPIs.")
    
    # In production, this would save to a Report/Brief model
    # and trigger a notification automation.
    logger.info("Daily fleet brief generated successfully.")
    return response

@shared_task
def index_rag_document(document_id):
    """
    Background job to chunk and embed newly uploaded fleet documents.
    """
    logger.info(f"Executing background task: index_rag_document for doc {document_id}")
    # In production, this calls EmbeddingService.build_index()
    return "Document Indexed"
