"""
FastAPI Backend: Wrap Ollama in Your API
Lecture 4.1: Building a production-quality REST API

This creates a web API that other applications can call.
Features:
- RESTful endpoints
- Streaming support
- Error handling
- CORS for web frontends
- Health checks
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
import ollama
import json

# Create FastAPI app
app = FastAPI(
    title="Ollama API",
    description="REST API for Ollama local LLM",
    version="1.0.0"
)

# Enable CORS for web frontends
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configuration
DEFAULT_MODEL = "llama3.2:3b"


# Request/Response models
class ChatRequest(BaseModel):
    message: str
    model: str = DEFAULT_MODEL
    stream: bool = False


class ChatResponse(BaseModel):
    response: str
    model: str


# Root endpoint
@app.get("/")
def read_root():
    """Health check and API info."""
    return {
        "status": "online",
        "service": "Ollama API",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "models": "/models",
            "chat": "/chat (POST)",
        }
    }


# Health check
@app.get("/health")
def health_check():
    """Check if Ollama service is accessible."""
    try:
        models = ollama.list()
        return {
            "status": "healthy",
            "ollama_reachable": True,
            "models_available": len(models['models'])
        }
    except Exception as e:
        raise HTTPException(
            status_code=503,
            detail=f"Ollama service unavailable: {str(e)}"
        )


# List models
@app.get("/models")
def list_models():
    """List all downloaded Ollama models."""
    try:
        models = ollama.list()
        return {
            "models": [
                {
                    "name": model['name'],
                    "size": model.get('size', 'unknown'),
                    "modified": model.get('modified_at', 'unknown')
                }
                for model in models['models']
            ]
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error fetching models: {str(e)}"
        )


# Non-streaming chat
@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """
    Send a message to Ollama and get a response.

    Example:
    ```
    POST /chat
    {
        "message": "Hello!",
        "model": "llama3.2:3b"
    }
    ```
    """
    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    try:
        response = ollama.chat(
            model=request.model,
            messages=[
                {
                    'role': 'user',
                    'content': request.message,
                },
            ],
        )

        return ChatResponse(
            response=response['message']['content'],
            model=response['model']
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error generating response: {str(e)}"
        )


# Streaming chat
@app.post("/chat/stream")
def chat_stream(request: ChatRequest):
    """
    Send a message and get a streaming response.

    This endpoint returns Server-Sent Events (SSE) for real-time streaming.

    Example:
    ```
    POST /chat/stream
    {
        "message": "Tell me a story",
        "model": "llama3.2:3b"
    }
    ```
    """
    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    def generate():
        """Generator function for streaming response."""
        try:
            response = ollama.chat(
                model=request.model,
                messages=[
                    {
                        'role': 'user',
                        'content': request.message,
                    },
                ],
                stream=True,
            )

            for chunk in response:
                content = chunk['message']['content']
                # Send as Server-Sent Event format
                yield f"data: {json.dumps({'content': content})}\n\n"

            # Send done signal
            yield f"data: {json.dumps({'done': True})}\n\n"

        except Exception as e:
            error_msg = f"data: {json.dumps({'error': str(e)})}\n\n"
            yield error_msg

    return StreamingResponse(
        generate(),
        media_type="text/event-stream"
    )


# Summarize text
@app.post("/summarize")
def summarize(text: str, max_length: int = 200):
    """
    Summarize provided text.

    Example:
    ```
    POST /summarize?text=Long%20text%20here&max_length=150
    ```
    """
    if not text.strip():
        raise HTTPException(
            status_code=400,
            detail="Text cannot be empty"
        )

    prompt = f"""Summarize the following text in about {max_length} words.
Be concise but capture the main points.

Text:
{text}

Summary:"""

    try:
        response = ollama.chat(
            model=DEFAULT_MODEL,
            messages=[
                {
                    'role': 'user',
                    'content': prompt,
                },
            ],
        )

        return {
            "summary": response['message']['content'],
            "original_length": len(text.split()),
            "model": response['model']
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error generating summary: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn

    print("=" * 60)
    print("Starting Ollama FastAPI Server")
    print("=" * 60)
    print()
    print("API will be available at:")
    print("  http://localhost:8000")
    print()
    print("Documentation:")
    print("  http://localhost:8000/docs")
    print()
    print("Press Ctrl+C to stop")
    print()

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )
