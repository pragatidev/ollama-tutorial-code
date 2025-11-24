# Streamlit Frontend

Beautiful ChatGPT-like interface for your local LLM.

## Features

- Clean, modern UI
- Real-time streaming responses
- Chat history
- Model selection
- Clear chat option
- Responsive design

## Prerequisites

**IMPORTANT:** The FastAPI backend must be running!

```bash
# In another terminal, start the backend:
cd ../07-fastapi-backend
python server.py
```

## Installation

```bash
# Install dependencies
pip install streamlit requests

# Or use the root requirements.txt
cd ..
pip install -r requirements.txt
```

## Usage

### Start the App

```bash
streamlit run app.py
```

The app will open automatically in your browser at http://localhost:8501

### How to Use

1. **Check API Status**: Look for "✅ API Connected" in the sidebar
   - If offline, start the FastAPI backend first

2. **Select Model**: Choose from available models in the sidebar

3. **Chat**: Type your message in the input box at the bottom

4. **Clear History**: Click "🗑️ Clear Chat" to start fresh

## Configuration

Edit these variables in `app.py`:

```python
API_BASE_URL = "http://localhost:8000"  # FastAPI backend URL
DEFAULT_MODEL = "llama3.2:3b"           # Default model
```

## Features Explained

### Streaming Responses

The app displays AI responses word-by-word as they're generated, just like ChatGPT:

```python
for chunk in send_message(prompt, model):
    full_response += chunk
    message_placeholder.markdown(full_response + "▌")
```

### Chat History

All messages are stored in Streamlit's session state:

```python
st.session_state.messages.append({
    "role": "user",
    "content": prompt
})
```

### Model Selection

Dynamically fetches available models from the API:

```python
def get_available_models():
    response = requests.get(f"{API_BASE_URL}/models")
    return [model['name'] for model in response.json()['models']]
```

## Customization

### Change Theme

Create `.streamlit/config.toml`:

```toml
[theme]
primaryColor = "#FF4B4B"
backgroundColor = "#0E1117"
secondaryBackgroundColor = "#262730"
textColor = "#FAFAFA"
font = "sans serif"
```

### Add Custom CSS

In `app.py`, modify the CSS in the `st.markdown()` call:

```python
st.markdown("""
<style>
    .stChatMessage {
        padding: 1rem;
        border-radius: 0.5rem;
    }
    /* Add your custom styles here */
</style>
""", unsafe_allow_html=True)
```

## Troubleshooting

### "❌ API Offline"

**Solution:**
```bash
# Start the FastAPI backend in another terminal
cd ../07-fastapi-backend
python server.py
```

### Port Already in Use

**Solution:**
```bash
# Use a different port
streamlit run app.py --server.port 8502
```

### Connection Errors

**Check:**
1. FastAPI backend is running
2. Ollama service is running
3. Model is downloaded: `ollama list`

## Advanced Features (Try Adding These!)

### 1. System Prompts

Add a system prompt input:

```python
system_prompt = st.sidebar.text_area(
    "System Prompt",
    "You are a helpful assistant."
)
```

### 2. Temperature Control

Add temperature slider:

```python
temperature = st.sidebar.slider(
    "Temperature",
    min_value=0.0,
    max_value=2.0,
    value=0.7,
    step=0.1
)
```

### 3. Export Chat

Add export button:

```python
if st.sidebar.button("Export Chat"):
    chat_text = "\n\n".join([
        f"{msg['role']}: {msg['content']}"
        for msg in st.session_state.messages
    ])
    st.sidebar.download_button(
        "Download",
        chat_text,
        "chat_history.txt"
    )
```

## Next Steps

Congratulations! You've built a complete AI application:
- Local LLM (Ollama)
- REST API (FastAPI)
- Web Interface (Streamlit)

Now you can:
- Deploy it to share with others
- Add more features
- Build AI agents (next course!)
- Create your own unique applications

Happy building! 🚀
