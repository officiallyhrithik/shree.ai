from datetime import datetime

from core.memory import Memory
from core.router import CommandRouter


class ShreeBrain:

    def __init__(self):
        self.name = "SHREE"
        self.memory = Memory()
        self.router = CommandRouter()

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

        if command_type == "application":
            return "Application control module is ready to be connected."

        if command_type == "web":
            return "Web search module is ready to be connected."

        if "hello" in message.lower():
            return "Hello. I am SHREE AI. How can I assist you?"

        if "who are you" in message.lower():
            return (
                "I am SHREE AI, your personal intelligent assistant."
            )

        if "time" in message.lower():
            current_time = datetime.now().strftime("%I:%M %p")
            return f"The current time is {current_time}."

        return (
            "I understand your request. "
            "My advanced AI model will handle this task."
        )
