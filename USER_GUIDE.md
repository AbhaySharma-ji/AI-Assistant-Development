# User Guide for AI Assistant Project

## Overview
This project is an AI-powered assistant that can answer questions, summarize text, and generate creative content. It provides both a web interface and a command-line interface (CLI).

## Requirements
To run this project, you need:

- Python 3.8 or higher
- The following Python packages (see `requirements.txt`):
  - flask
  - openai
  - python-dotenv
  - groq (install with `pip install groq`)

## Setup Instructions

1. **Clone or Download the Project**
   - Place all files in a directory on your computer.

2. **Install Python Packages**
   - Open a terminal in the project directory and run:
     ```
     pip install -r requirements.txt
     pip install groq
     ```

3. **Set Up Environment Variables**
   - Create a `.env` file in the project directory with your Groq API key:
     ```
     GROQ_API_KEY=your_groq_api_key_here
     ```
   - (Replace `your_groq_api_key_here` with your actual key.)

## Running the Web App

- Run the following command in your terminal:
  ```
  python app.py
  ```
- Your browser will open at [http://127.0.0.1:5000](http://127.0.0.1:5000)
- Use the interface to ask questions, summarize, or create content.

## Using the CLI

- Run the following command in your terminal:
  ```
  python cli.py
  ```
- Follow the prompts to interact with the AI assistant from the command line.

## Feedback Logging
- All feedback is saved in `feedback_log.jsonl` for future analysis.

## Notes
- Make sure your internet connection is active.
- The Groq API key is required for the assistant to function.
- For any issues, check your `.env` file and package installations.
