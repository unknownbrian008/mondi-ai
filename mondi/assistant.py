# Assistant Brain

from .voice import speak, listen
from .llm import ask_llm
from .embeddings import store_memory, search_memory
from .commands import handle_command

class MondiAssistant:

    def start(self):

        speak("Hello. I am Mondi. Your offline assistant.")

        while True:

            user_input = listen()

            if user_input == "":
                continue

            if "exit" in user_input:
                speak("Shutting down.")
                break

            cmd = handle_command(user_input)

            if cmd:
                speak(cmd)
                continue

            memories = search_memory(user_input)

            context = f"""
Previous knowledge:
{memories}

User question:
{user_input}
"""

            response = ask_llm(context)

            store_memory(user_input)

            speak(response)
