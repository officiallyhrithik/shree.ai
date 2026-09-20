from openai import OpenAI

from core.config import AI_API_KEY, AI_MODEL
from core.memory import Memory
from core.router import CommandRouter


class ShreeBrain:

    def __init__(self):
        self.name = "SHREE"
        self.memory = Memory()
        self.router = CommandRouter()

        if not AI_API_KEY:
            raise ValueError(
                "AI_API_KEY is missing. Add it to your local .env file."
            )

        self.client = OpenAI(api_key=AI_API_KEY)

    def respond(self, message):

        command_type = self.router.route(message)

        if command_type == "exit":
            return "Goodbye. SHREE is going offline."

        if command_type == "memory":
            content = message[9:].strip()

            if "=" in content:
                key, value = content.split("=", 1)
                self.memory.remember(key.strip(), value.strip())
                return f"I'll remember that {key.strip()} is {value.strip()}."

            return "Use this format: remember name = value"

        response = self.client.responses.create(
            model=AI_MODEL,
            instructions=(
                "You are SHREE AI, a helpful personal AI assistant. "
                "Be clear, concise and useful. "
                "Do not claim to have performed an action unless you actually did it."
            ),
            input=message
        )

        return response.output_text
