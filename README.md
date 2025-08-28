# AI Assistant Development

**Project Type:** Web-based AI Assistant  
**Technologies:** Python (Flask), HTML, CSS, JavaScript, dotenv, OpenAI API (Grok)

---

## Description
This project is a **web-based AI Assistant** that can perform multiple intelligent tasks. Users can interact with the assistant to:

- Answer factual questions (e.g., "What is the capital of France?")  
- Summarize any text or article  
- Generate creative content like stories, poems, or essays  
- Provide advice on various topics  

The assistant is built using **Flask for the backend**, with a clean **HTML/CSS/JS frontend**, and integrates with the **Grok AI API** for intelligent responses.

---

## Features
1. **Answer Questions** – Provides factual answers based on user input.  
2. **Text Summarization** – Summarizes long articles or paragraphs into concise points.  
3. **Creative Content Generation** – Generates stories, poems, and essays.  
4. **Advice** – Gives tips and guidance on specific topics.  

---

## Installation & Setup

1. **Clone the repository**  
   ```bash
   git clone <repository_url>
   cd AI-Assistant-Development
Create a virtual environment

bash
Copy code
python -m venv venv
Activate the virtual environment

Windows: venv\Scripts\activate

Linux/Mac: source venv/bin/activate

Install dependencies

bash
Copy code
pip install -r requirements.txt
Set your API key (for Grok/OpenAI) in a .env file:

ini
Copy code
OPENAI_API_KEY=your_api_key_here
Run the Flask app

bash
Copy code
python app.py
Open your browser and go to:

cpp
Copy code
http://127.0.0.1:5000
Usage
Enter your query or text in the input box.

Select the type of action:

Answer Question

Summarize Text

Generate Content

Advice

Click Submit to get the AI-generated response.

Project Structure
bash
Copy code
AI-Assistant-Development/
│
├── app.py                # Flask backend
├── templates/
│   └── index.html        # Frontend page
├── static/
│   ├── css/              # CSS files
│   └── js/               # JavaScript files
├── .env                  # API keys
├── requirements.txt      # Required libraries
└── README.md
Required Libraries
Flask

openai (Grok)

requests

python-dotenv

Install all dependencies with:

bash
Copy code
pip install -r requirements.txt
License
This project is licensed under MIT License.
