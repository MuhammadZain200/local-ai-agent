import ollama


class LocalLLM:
    def __init__(self, model_name="mistral:latest"):
        self.model_name = model_name
        self.messages = []  # This stores conversation history

    def chat(self, user_input):
        # Add user message to history
        self.messages.append({"role": "user", "content": user_input})

        # Send full conversation to model
        response = ollama.chat(
            model=self.model_name,
            messages=self.messages
        )

        # Get AI response
        ai_message = response["message"]["content"]

        # Add AI response to history
        self.messages.append({"role": "assistant", "content": ai_message})

        return ai_message
