import requests
import json
import os

# Load API key from environment variable
# Export it first: export OPENROUTER_API_KEY="sk-or-v1-your-key-here"
API_KEY = os.environ.get("OPENROUTER_API_KEY", "")

if not API_KEY:
    raise ValueError("OPENROUTER_API_KEY environment variable is not set.")

url = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# Chat history for multi-turn memory
chat_history = []

while True:
    user_input = input("You: ")

    # Stop the loop if user types exit
    if user_input.lower() in ["exit", "quit"]:
        print("Chat ended.")
        break

    # Add user message to history
    chat_history.append({
        "role": "user",
        "content": user_input
    })

    # Prepare payload
    payload = {
        "model": "moonshotai/kimi-k2:free",
        "messages": chat_history
    }

    # Send request
    response = requests.post(url, headers=headers, data=json.dumps(payload))

    if response.status_code == 200:
        result = response.json()
        ai_message = result["choices"][0]["message"]["content"]

        # Add AI response to history
        chat_history.append({
            "role": "assistant",
            "content": ai_message
        })

        print("\nAI:", ai_message, "\n")
    else:
        print("Error:", response.status_code)
        print(response.text)
