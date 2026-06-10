import os

import gradio as gr
from google import genai
from google.genai import types
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))


def get_text(content):
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return content[0].get("text", "") if isinstance(content[0], dict) else str(content[0])
    return str(content)


def generate_chatbot(chatbot: list) -> list:
    formatted_chatbot = []
    if len(chatbot) == 0:
        return formatted_chatbot
    for msg in chatbot:
        role = "user" if msg["role"] == "user" else "model"
        formatted_chatbot.append(
            types.Content(role=role, parts=[types.Part(text=get_text(msg["content"]))])
        )
    return formatted_chatbot


def handle_user_query(msg: str, chatbot: list) -> list:
    chatbot.append({"role": "user", "content": msg})
    return '', chatbot


def handle_gemini_response(chatbot: list) -> list:
    query = get_text(chatbot[-1]["content"])
    formatted_chatbot = generate_chatbot(chatbot[:-1])
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=formatted_chatbot + [types.Content(role="user", parts=[types.Part(text=query)])]
    )
    chatbot.append({"role": "assistant", "content": response.text})
    return chatbot

load_dotenv(find_dotenv())
print("API KEY:", os.getenv('GEMINI_API_KEY'))  # add this line

with gr.Blocks() as demo:
    chatbot = gr.Chatbot(
        label='Chat with Gemini',
    )
    msg = gr.Textbox()
    clear = gr.ClearButton([msg, chatbot])
    msg.submit(
        handle_user_query,
        [msg, chatbot],
        [msg, chatbot]
    ).then(
        handle_gemini_response,
        [chatbot],
        [chatbot]
    )

demo.queue()