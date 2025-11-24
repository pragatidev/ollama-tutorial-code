# Ollama Tutorial: Setup Local LLM + Python API Integration

Complete code repository for the Ollama Tutorial course. Learn to run powerful AI models locally and build production-ready applications.

## Course Overview

This repository contains all code examples from the course, organized by lecture:

1. **Installation** - Get Ollama running on your system
2. **First Chat** - Basic terminal chatbot
3. **Python Setup** - Professional development environment
4. **First API Call** - Connect to Ollama with Python
5. **Streaming Responses** - Real-time streaming for better UX
6. **Document Summarizer** - Complete project with file handling
7. **FastAPI Backend** - Production-quality REST API
8. **Streamlit Frontend** - Beautiful ChatGPT-like web interface

## Prerequisites

- **Python 3.11+** (Python 3.12 recommended)
- **8GB RAM minimum** (16GB recommended for larger models)
- **10GB free disk space** for models
- **Windows, macOS, or Linux**

## Quick Start

### 1. Install Ollama

**Windows/macOS:**
```bash
# Download from https://ollama.com/download
# Run the installer
```

**Linux:**
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

**Verify installation:**
```bash
ollama --version
```

### 2. Download Llama 3.2 Model

```bash
# Download the 3B parameter model (2GB)
ollama pull llama3.2:3b

# Verify it's downloaded
ollama list
```

### 3. Clone This Repository

```bash
git clone https://github.com/pragatidev/ollama-tutorial-code.git
cd ollama-tutorial-code
```

### 4. Set Up Python Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 5. Configure Environment (Optional)

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env if you need custom settings
```

## Running the Projects

Each folder contains a complete, runnable project. Navigate to any folder and follow its README.

### Example: Run the Streaming Chat

```bash
cd 05-streaming-responses
python streaming_chat.py
```

### Example: Run the FastAPI Backend

```bash
cd 07-fastapi-backend
uvicorn server:app --reload
```

### Example: Run the Streamlit Frontend

```bash
cd 08-streamlit-frontend
streamlit run app.py
```

## Project Structure

```
ollama-tutorial-code/
├── 01-installation/        # Installation guides
├── 02-first-chat/           # Basic terminal chat
├── 03-python-setup/         # Environment setup
├── 04-first-api-call/       # Simple API call
├── 05-streaming-responses/  # Streaming implementation
├── 06-document-summarizer/  # Complete project
├── 07-fastapi-backend/      # REST API server
└── 08-streamlit-frontend/   # Web UI
```

## Troubleshooting

### Ollama Not Found

**Error:** `ollama: command not found`

**Solution:**
- Restart your terminal after installation
- On Windows, add Ollama to your PATH
- Verify installation: `ollama --version`

### Model Download Fails

**Error:** Network timeout or connection refused

**Solution:**
```bash
# Check Ollama is running
ollama serve

# In another terminal, try pulling again
ollama pull llama3.2:3b
```

### Python Import Errors

**Error:** `ModuleNotFoundError: No module named 'ollama'`

**Solution:**
```bash
# Ensure virtual environment is activated
# Windows:
venv\Scripts\activate

# Install dependencies again
pip install -r requirements.txt
```

### API Connection Refused

**Error:** `ConnectionRefusedError: [Errno 111] Connection refused`

**Solution:**
```bash
# Start Ollama service
ollama serve

# Or on Windows, ensure Ollama app is running
```

## System Requirements

### Minimum
- **CPU:** Modern multi-core processor
- **RAM:** 8GB
- **Storage:** 10GB free
- **Internet:** For model downloads only

### Recommended
- **CPU:** Modern multi-core processor (Apple Silicon recommended)
- **RAM:** 16GB+
- **Storage:** 20GB+ free
- **GPU:** Optional, but improves performance

## Model Information

### Llama 3.2 3B
- **Size:** 2GB
- **Parameters:** 3 billion
- **Context:** 128K tokens
- **Speed:** Fast on CPU
- **Quality:** Excellent for general tasks

### Alternative Models

```bash
# Smaller (faster, less capable)
ollama pull phi3:mini        # 2.3GB

# Larger (slower, more capable)
ollama pull llama3.2:latest  # 4.9GB
ollama pull mistral:latest   # 4.1GB
```

## Additional Resources

- **Ollama Documentation:** https://ollama.com/docs
- **FastAPI Documentation:** https://fastapi.tiangolo.com
- **Streamlit Documentation:** https://docs.streamlit.io
- **Course Videos:** [Link to course]

## Contributing

Found an issue or want to improve something? Feel free to:
1. Open an issue
2. Submit a pull request
3. Suggest improvements

## License

MIT License - Feel free to use this code for learning and building your own projects!

## Support

If you need help:
1. Check the troubleshooting section above
2. Review the video lectures
3. Open an issue on GitHub
4. Join our community [Link]

---

**Happy Learning!** 🚀

Built with ❤️ for the AI developer community
