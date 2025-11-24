# Professional Python Setup

Lecture 3.2: Setting up a professional Python development environment for Ollama projects.

## Prerequisites

- Python 3.11 or higher installed
- pip (comes with Python)
- Terminal/Command Prompt access

## Step 1: Verify Python Installation

```bash
# Check Python version
python --version
# or
python3 --version

# Should show Python 3.11.x or higher
```

If Python is not installed or version is too old:
- **Windows:** Download from https://python.org
- **macOS:** `brew install python@3.12`
- **Linux:** `sudo apt install python3.12` (Ubuntu/Debian)

## Step 2: Create Project Directory

```bash
# Create and navigate to project directory
mkdir my-ollama-project
cd my-ollama-project
```

## Step 3: Create Virtual Environment

Why use virtual environments?
- Isolate project dependencies
- Avoid version conflicts
- Keep global Python clean

```bash
# Create virtual environment
python -m venv venv

# Activate it:
# Windows:
venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

## Step 4: Install Ollama Python Client

```bash
# Upgrade pip first
pip install --upgrade pip

# Install ollama
pip install ollama

# Verify installation
pip show ollama
```

## Step 5: Create requirements.txt

```bash
# Save installed packages
pip freeze > requirements.txt
```

Your `requirements.txt` should look like:
```
ollama>=0.1.0
```

## Step 6: Test Your Setup

Create a test file `test_ollama.py`:

```python
import ollama

print("Ollama Python client installed successfully!")
print(f"Version: {ollama.__version__}")

# Test connection
try:
    models = ollama.list()
    print(f"\nAvailable models: {len(models['models'])}")
    for model in models['models']:
        print(f"  - {model['name']}")
except Exception as e:
    print(f"Error connecting to Ollama: {e}")
    print("Make sure Ollama service is running!")
```

Run it:
```bash
python test_ollama.py
```

## Step 7: IDE Setup (Optional but Recommended)

### VS Code

1. Install VS Code: https://code.visualstudio.com
2. Install Python extension
3. Open your project folder
4. Select your virtual environment:
   - Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac)
   - Type "Python: Select Interpreter"
   - Choose the one from your `venv` folder

### PyCharm

1. Open your project
2. Go to Settings → Project → Python Interpreter
3. Click the gear icon → Add
4. Choose "Existing environment"
5. Select `venv/Scripts/python.exe` (Windows) or `venv/bin/python` (Mac/Linux)

## Project Structure Best Practices

```
my-ollama-project/
├── venv/                 # Virtual environment (don't commit)
├── .env                  # Environment variables (don't commit)
├── .gitignore           # Git ignore file
├── requirements.txt      # Dependencies
├── README.md            # Project documentation
└── src/                 # Your code
    ├── __init__.py
    └── main.py
```

## Creating .gitignore

```bash
# Create .gitignore
cat > .gitignore << EOF
# Virtual environment
venv/
env/
ENV/

# Environment variables
.env

# Python
__pycache__/
*.py[cod]
*$py.class
*.so

# IDE
.vscode/
.idea/
*.swp

# OS
.DS_Store
Thumbs.db
EOF
```

## Creating .env for Configuration

```bash
# Create .env file
cat > .env << EOF
OLLAMA_HOST=http://localhost:11434
OLLAMA_MODEL=llama3.2:3b
EOF
```

Load environment variables in your code:

```python
import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_HOST = os.getenv('OLLAMA_HOST', 'http://localhost:11434')
OLLAMA_MODEL = os.getenv('OLLAMA_MODEL', 'llama3.2:3b')
```

## Common Issues

### "python: command not found"

Try `python3` instead of `python`:
```bash
python3 --version
python3 -m venv venv
```

### Virtual Environment Not Activating

**Windows PowerShell:**
```powershell
# Enable script execution
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then activate
venv\Scripts\Activate.ps1
```

**Git Bash on Windows:**
```bash
source venv/Scripts/activate
```

### pip Install Fails

```bash
# Update pip
python -m pip install --upgrade pip

# If still fails, try with --user flag
pip install --user ollama
```

## Deactivating Virtual Environment

When done working:
```bash
deactivate
```

## Recreating Environment

If you need to start fresh:

```bash
# Deactivate if active
deactivate

# Remove old environment
rm -rf venv  # or rmdir /s venv on Windows

# Create new one
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

## Next Steps

You now have a professional Python setup!

Continue to lecture 3.3: Your First API Call

In the next lecture, you'll make your first programmatic call to Ollama.
