"""
Streamlit Frontend: Your ChatGPT Clone
Lecture 4.2: Building a beautiful web interface

This creates a ChatGPT-like interface for your local LLM.
Features:
- Clean, modern UI
- Chat history
- Streaming responses
- Model selection
- Clear chat option
"""

import streamlit as st
import requests
import json

# Configuration
API_BASE_URL = "http://localhost:8000"
DEFAULT_MODEL = "llama3.2:3b"

# Page configuration
st.set_page_config(
    page_title="Local AI Chat",
    page_icon="🤖",
    layout="centered"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .stChatMessage {
        padding: 1rem;
        border-radius: 0.5rem;
    }
    .main {
        padding-top: 2rem;
    }
</style>
""", unsafe_allow_html=True)


# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "model" not in st.session_state:
    st.session_state.model = DEFAULT_MODEL


def check_api_health():
    """Check if the FastAPI backend is running."""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=2)
        return response.status_code == 200
    except:
        return False


def get_available_models():
    """Get list of available models from API."""
    try:
        response = requests.get(f"{API_BASE_URL}/models", timeout=5)
        if response.status_code == 200:
            models = response.json()['models']
            return [model['name'] for model in models]
        return [DEFAULT_MODEL]
    except:
        return [DEFAULT_MODEL]


def send_message(message, model):
    """Send message to API and get streaming response."""
    try:
        # Use streaming endpoint
        response = requests.post(
            f"{API_BASE_URL}/chat/stream",
            json={"message": message, "model": model},
            stream=True,
            timeout=60
        )

        if response.status_code == 200:
            # Process streaming response
            full_response = ""

            for line in response.iter_lines():
                if line:
                    line = line.decode('utf-8')
                    if line.startswith('data: '):
                        data = json.loads(line[6:])

                        if 'content' in data:
                            full_response += data['content']
                            yield data['content']
                        elif 'done' in data:
                            break
                        elif 'error' in data:
                            st.error(f"Error: {data['error']}")
                            break

            return full_response
        else:
            st.error(f"API Error: {response.status_code}")
            return ""

    except requests.exceptions.ConnectionError:
        st.error("Cannot connect to API. Make sure the FastAPI server is running!")
        return ""
    except Exception as e:
        st.error(f"Error: {str(e)}")
        return ""


# App title and sidebar
st.title("🤖 Local AI Chat")
st.caption("Powered by Ollama + FastAPI + Streamlit")

# Sidebar
with st.sidebar:
    st.header("Settings")

    # Check API health
    if check_api_health():
        st.success("✅ API Connected")
    else:
        st.error("❌ API Offline")
        st.info("""
        Start the FastAPI server:
        ```bash
        cd 07-fastapi-backend
        python server.py
        ```
        """)

    # Model selection
    available_models = get_available_models()
    selected_model = st.selectbox(
        "Model",
        available_models,
        index=0 if DEFAULT_MODEL not in available_models
                else available_models.index(DEFAULT_MODEL)
    )
    st.session_state.model = selected_model

    st.markdown("---")

    # Clear chat button
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")

    # Info
    st.markdown("""
    ### About
    This is a local ChatGPT-like interface using:
    - **Ollama** for LLM
    - **FastAPI** backend
    - **Streamlit** frontend

    All running on your machine!
    """)

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("What would you like to know?"):
    # Add user message to history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate and display assistant response
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""

        # Stream the response
        for chunk in send_message(prompt, st.session_state.model):
            full_response += chunk
            message_placeholder.markdown(full_response + "▌")

        message_placeholder.markdown(full_response)

    # Add assistant message to history
    if full_response:
        st.session_state.messages.append({
            "role": "assistant",
            "content": full_response
        })


# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; font-size: 0.8rem;'>
    Made with ❤️ using Ollama, FastAPI, and Streamlit<br>
    100% local • 100% private • 100% free
</div>
""", unsafe_allow_html=True)
