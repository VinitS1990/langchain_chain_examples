from fastapi import APIRouter
from pydantic import BaseModel
from app.services.sequentialchain_service import search_results

router = APIRouter()

# Request schema
class PromptRequest(BaseModel):
    prompt: str

@router.post("/search")
def search(request: PromptRequest):
    """API endpoint to run search through Sequntialchain"""
    result = search_results(request.prompt)
    return {"prompt": request.prompt, "blog_title": result.blog_title, "blog_summary":result.blog_summary}