# FastAPI Backend

Production-quality REST API for Ollama.

## Features

- RESTful endpoints
- Streaming support
- CORS enabled for web frontends
- Health checks
- Auto-generated documentation
- Error handling

## Installation

```bash
# Install dependencies
pip install fastapi uvicorn[standard] ollama

# Or use the root requirements.txt
cd ..
pip install -r requirements.txt
```

## Usage

### Start the Server

```bash
python server.py
```

The API will be available at:
- API: http://localhost:8000
- Documentation: http://localhost:8000/docs
- Health check: http://localhost:8000/health

### API Endpoints

#### Health Check
```bash
GET /health
```

#### List Models
```bash
GET /models
```

#### Chat (Non-streaming)
```bash
POST /chat
Content-Type: application/json

{
    "message": "Hello!",
    "model": "llama3.2:3b"
}
```

#### Chat (Streaming)
```bash
POST /chat/stream
Content-Type: application/json

{
    "message": "Tell me a story",
    "model": "llama3.2:3b"
}
```

#### Summarize Text
```bash
POST /summarize?text=Long%20text%20here&max_length=200
```

## Testing

### Using curl

```bash
# Health check
curl http://localhost:8000/health

# Chat
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello!"}'

# Streaming chat
curl -X POST http://localhost:8000/chat/stream \
  -H "Content-Type: application/json" \
  -d '{"message": "Tell me a joke"}' \
  --no-buffer
```

### Using Python

```python
import requests

response = requests.post(
    "http://localhost:8000/chat",
    json={"message": "Hello!"}
)
print(response.json())
```

## Configuration

Edit these variables in `server.py`:

```python
DEFAULT_MODEL = "llama3.2:3b"  # Default LLM model
```

## Production Deployment

For production, use a production-grade ASGI server:

```bash
# Install gunicorn
pip install gunicorn

# Run with gunicorn
gunicorn server:app -w 4 -k uvicorn.workers.UvicornWorker
```

## Next Steps

Continue to lecture 4.2 to build a Streamlit frontend that connects to this API!
