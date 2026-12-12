import os

import gradio as gr
from openai import AuthenticationError, BadRequestError

from chat_service import create_groq_client, get_assistant_response

try:
    import spaces
except ImportError:
    spaces = None


def respond(message, history, api_key):
    key = (api_key or os.getenv("GROQ_API_KEY", "")).strip()
    if not key:
        return "Enter your Groq API key, or configure GROQ_API_KEY in Space secrets."

    messages = [*history, {"role": "user", "content": message}]

    try:
        client = create_groq_client(key)
        return get_assistant_response(client, messages)
    except AuthenticationError:
        return "Authentication failed. Check that your Groq API key is valid."
    except BadRequestError as error:
        return f"Groq rejected the request: {error.message}"
    except Exception as error:
        return f"Request failed: {type(error).__name__}"


if spaces is not None:
    respond = spaces.GPU(respond)


demo = gr.ChatInterface(
    fn=respond,
    title="Context-Aware Python Tutor Chatbot",
    description="Ask questions about Python and get simple, practical answers.",
    additional_inputs=gr.Textbox(
        label="Groq API Key",
        type="password",
        placeholder="Enter your key or configure a Space secret",
    ),
)


if __name__ == "__main__":
    demo.launch()
