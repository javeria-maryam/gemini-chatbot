# Gemini Chatbot

A chatbot built with Google Gemini API and Gradio UI, served via FastAPI.

## Features
- Chat with Google Gemini AI
- Clean Gradio interface
- FastAPI backend

## Setup

1. Clone the repository
2. Create a virtual environment

python -m venv venv
venv\Scripts\activate
3. Install dependencies
pip install -r requirements.txt
4. Create a `.env` file and add your Gemini API key
GEMINI_API_KEY=your_api_key_here
5. Run the app
uvicorn run:app --reload
6. Open browser at `http://127.0.0.1:8000/gradio`

