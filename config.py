import os

# Load your OpenRouter API key from environment variable
# Create a .env file or export the variable before running:
#   export OPENROUTER_API_KEY="sk-or-v1-your-key-here"
OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY", "")

if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY environment variable is not set. "
                     "Please set it before running the chatbot.")
