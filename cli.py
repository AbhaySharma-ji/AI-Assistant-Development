from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def ask_ai(prompt, mode):
    if mode == "1":
        system_prompt = f"Answer clearly and concisely: {prompt}"
    elif mode == "2":
        system_prompt = f"Summarize this text: {prompt}"
    elif mode == "3":
        system_prompt = f"Be creative! Generate something fun: {prompt}"
    else:
        return "Invalid choice."

    response = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[{"role": "user", "content": system_prompt}]
    )
    return response.choices[0].message.content

def main():
    while True:
        print("\nWelcome to your AI Assistant!")
        print("1. Answer Questions")
        print("2. Summarize Text")
        print("3. Generate Creative Content")
        print("4. Exit")
        choice = input("Select an option: ")

        if choice == "4":
            print("Goodbye!")
            break

        query = input("Enter your text: ")
        result = ask_ai(query, choice)
        print("\nResult:", result)

if __name__ == "__main__":
    main()
