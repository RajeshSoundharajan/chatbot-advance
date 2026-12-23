
from prompts import SYSTEM_PROMPT


class Conversation:

    def __init__(self):
        self.messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]

    def add_message(self, role, content):

        self.messages.append({
            "role": role,
            "content": content
        })

        self.trim_history()

    def trim_history(self):

        # Keep system prompt permanently
        system_message = self.messages[0]

        # Keep only the last 10 conversation messages
        recent_messages = self.messages[1:][-10:]

        self.messages = [system_message] + recent_messages

    def get_history(self):
        return self.messages
