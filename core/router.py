class CommandRouter:

    def route(self, command):
        command = command.lower().strip()

        if command in ["exit", "quit", "shutdown"]:
            return "exit"

        if command.startswith("remember "):
            return "memory"

        if command.startswith("open "):
            return "application"

        if command.startswith("search "):
            return "web"

        return "chat"
