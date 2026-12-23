
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from conversation import Conversation
from template import (
    explain_concept,
    quiz_me,
    summarize_topic
)   
from prompts import SYSTEM_PROMPT

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("API key not found")

client = genai.Client(api_key=API_KEY)
MODEL = "gemini-3.5-flash-lite"

conversation = Conversation()


def ask_llm(messages):
    contents = []

    for msg in messages[1:]:
        role = "model" if msg["role"] == "assistant" else msg["role"]
        contents.append(
            types.Content(
                role=role,
                parts=[types.Part.from_text(text=msg["content"])]
            )
        )
    response = client.models.generate_content(
        model=MODEL,
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.7
        )
    )

    return response.text


def main():
    print("\nSTUDYBUDDY AI")
    print("/explain /quiz /summary /history /exit")

    while True:
        user_input = input("\nYou: ").strip()

        if not user_input:
            continue

        if user_input == "/exit":
            break

        if user_input == "/history":
            for msg in conversation.get_history()[1:]:
                print(msg["role"], ":", msg["content"])
            continue

        if user_input.startswith("/explain "):
            prompt = explain_concept(user_input[9:])

        elif user_input.startswith("/quiz "):
            prompt = quiz_me(user_input[6:], 5)

        elif user_input.startswith("/summary "):
            prompt = summarize_topic(user_input[9:])

        else:
            prompt = user_input

        try:
            conversation.add_message("user", prompt)
            answer = ask_llm(conversation.get_history())
            conversation.add_message("assistant", answer)
            print("\nStudyBuddy:", answer)

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
