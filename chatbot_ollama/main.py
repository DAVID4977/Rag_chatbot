import ollama


def main():
    """
    Main function to run the chatbot.
    """
    # Initialize an empty list to store the conversation history
    messages = []

    print("🚀 Chatbot is ready! Type 'exit' or 'quit' to end the conversation.")
    print("-----------------------------------------------------------------")

    while True:
        # Get user input from the console
        prompt = input("You: ")

        # Check if the user wants to exit
        if prompt.lower() in ["quit", "exit"]:
            print("🤖 Goodbye!")
            break

        # Append the user's message to the history
        messages.append({
            'role': 'user',
            'content': prompt,
        })

        try:
            # Send the entire conversation history to the model
            response = ollama.chat(
                model='qwen2.5vl:7b',
                messages=messages
            )

            # Get the model's response content
            bot_response = response['message']['content']
            print(f"Bot: {bot_response}")

            # Append the model's response to the history
            messages.append({
                'role': 'assistant',
                'content': bot_response,
            })

        except ollama.ResponseError as e:
            print(f"\n[Error]: {e.error}")
            print("Please ensure Ollama is running and the model 'qwen2:7b' is available.")
            # Remove the last user message if the call failed
            messages.pop()
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            break


if __name__ == "__main__":
    main()