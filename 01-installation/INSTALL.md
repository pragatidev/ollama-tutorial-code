# Ollama Installation Guide

Complete installation instructions for Windows, macOS, and Linux.

## Windows Installation

### Step 1: Download Ollama

1. Visit https://ollama.com/download
2. Click "Download for Windows"
3. Run the installer (`OllamaSetup.exe`)

### Step 2: Verify Installation

Open Command Prompt or PowerShell:

```bash
ollama --version
```

You should see something like: `ollama version 0.1.x`

### Step 3: Start Ollama Service

Ollama runs as a background service on Windows. It should start automatically after installation.

To manually start:
- Search for "Ollama" in Start Menu
- Click the Ollama icon

### Step 4: Download Your First Model

```bash
ollama pull llama3.2:3b
```

This downloads the Llama 3.2 3B model (2GB). It may take a few minutes depending on your internet speed.

### Step 5: Test It

```bash
ollama run llama3.2:3b
```

Type a message and press Enter. Type `/bye` to exit.

## macOS Installation

### Step 1: Download Ollama

1. Visit https://ollama.com/download
2. Click "Download for Mac"
3. Open the downloaded `.dmg` file
4. Drag Ollama to Applications folder

### Step 2: Launch Ollama

- Open Ollama from Applications
- Or use Spotlight (Cmd+Space) and type "Ollama"

### Step 3: Verify Installation

Open Terminal:

```bash
ollama --version
```

### Step 4: Download Model

```bash
ollama pull llama3.2:3b
```

### Step 5: Test It

```bash
ollama run llama3.2:3b
```

## Linux Installation

### Ubuntu/Debian

```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Verify installation
ollama --version

# Download model
ollama pull llama3.2:3b

# Test it
ollama run llama3.2:3b
```

### Fedora/RHEL

```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Start service
sudo systemctl start ollama

# Enable on boot
sudo systemctl enable ollama

# Verify
ollama --version

# Download model
ollama pull llama3.2:3b
```

## Docker Installation (All Platforms)

If you prefer Docker:

```bash
# Pull Ollama Docker image
docker pull ollama/ollama

# Run Ollama container
docker run -d -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama

# Download model
docker exec -it ollama ollama pull llama3.2:3b

# Test it
docker exec -it ollama ollama run llama3.2:3b
```

## Common Issues

### "ollama: command not found"

**Windows:**
- Restart your terminal/PowerShell
- Check if Ollama is in PATH: `where ollama`
- Reinstall if needed

**macOS/Linux:**
- Restart your terminal
- Add to PATH: `export PATH=$PATH:/usr/local/bin`
- Verify installation location: `which ollama`

### Model Download Fails

```bash
# Check if Ollama service is running
ollama serve

# In another terminal, try pulling again
ollama pull llama3.2:3b

# If still fails, check your internet connection
```

### Port 11434 Already in Use

```bash
# Find process using port 11434
# Windows:
netstat -ano | findstr :11434

# macOS/Linux:
lsof -i :11434

# Kill the process or use a different port
OLLAMA_HOST=0.0.0.0:11435 ollama serve
```

## Recommended Models

### For Learning (Course Default)
```bash
ollama pull llama3.2:3b      # 2GB, fast, great quality
```

### Alternatives

**Smaller/Faster:**
```bash
ollama pull phi3:mini         # 2.3GB
ollama pull gemma2:2b        # 1.6GB
```

**Larger/Better:**
```bash
ollama pull llama3.2:latest   # 4.9GB
ollama pull mistral:latest    # 4.1GB
ollama pull codellama:latest  # 3.8GB (best for code)
```

## Verifying Installation

Run this checklist:

```bash
# 1. Check version
ollama --version

# 2. List downloaded models
ollama list

# 3. Check service status
# Windows: Check if Ollama app is running
# Linux: sudo systemctl status ollama

# 4. Test API
curl http://localhost:11434/api/generate -d '{
  "model": "llama3.2:3b",
  "prompt": "Hello!",
  "stream": false
}'
```

All working? You're ready for the next lecture! 🚀

## Next Steps

Continue to lecture 2.2: Your First AI Chat

In the next lecture, you'll learn to:
- Chat with the model in your terminal
- Use basic Ollama commands
- Understand streaming responses
