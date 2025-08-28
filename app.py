from flask import Flask, request, render_template
from groq import Groq
import os
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()

app = Flask(__name__)
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Ask AI based on mode
def ask_ai(user_input, mode):
    if mode == "answer":
        prompt = f"You are a factual assistant. Answer clearly and concisely:\n{user_input}"
    elif mode == "summarize":
        prompt = f"Summarize the following text in simple words:\n{user_input}"
    elif mode == "create":
        prompt = f"Be creative! Generate a unique response:\n{user_input}"
    else:
        prompt = user_input

    response = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content

# Save feedback
def save_feedback(question, answer, feedback):
    log = {"question": question, "answer": answer, "feedback": feedback}
    with open("feedback_log.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(log) + "\n")

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    user_input = ""
    mode = "answer"
    if request.method == "POST":
        user_input = request.form["user_input"]
        mode = request.form["mode"]
        result = ask_ai(user_input, mode)

        if "feedback" in request.form:  # If feedback submitted
            save_feedback(user_input, result, request.form["feedback"])

    return render_template("index.html", result=result, user_input=user_input, mode=mode)

if __name__ == "__main__":
    import webbrowser
    port = 5000
    webbrowser.open(f"http://127.0.0.1:{port}")
    app.run(debug=True, port=port)

