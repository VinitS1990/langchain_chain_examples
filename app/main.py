from fastapi import FastAPI
from app.api import llmchain_api,serpchain_api,sequentialchain_api

app = FastAPI(title="Langchain with different type of chain examples")

# include routes
app.include_router(llmchain_api.router,prefix="/llmchain")
app.include_router(serpchain_api.router,prefix="/serpchain")
app.include_router(sequentialchain_api.router,prefix="/sequentialchain")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)