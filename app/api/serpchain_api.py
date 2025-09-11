from fastapi import APIRouter
from pydantic import BaseModel
from app.services.serpchain_service import search_results

router = APIRouter()

# Request schema
class PromptRequest(BaseModel):
    prompt: str

@router.post("/search")
def search(request: PromptRequest):
    """API endpoint to run search through Serpchain"""
    result = search_results(request.prompt)
    return {"prompt": request.prompt, "answer": result}