# Install Libraries
!pip -q install google-genai gradio

import os
import gradio as gr
from google import genai


# ==============================
# Gemini API Key
# ==============================
# Set your API key as an environment variable
# Example:
# os.environ["GEMINI_API_KEY"] = "YOUR_API_KEY"

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable is not set.")

client = genai.Client(api_key=api_key)


# ==============================
# AI Code Review Function
# ==============================
def review_code(code):

    prompt = f"""
    Review this Python code.

    Provide:
    1. Summary
    2. Bugs
    3. Performance Improvements
    4. Code Style
    5. Security Issues
    6. Improved Code
    7. Rating out of 10

    Code:
    {code}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text


# ==============================
# Gradio Interface
# ==============================
demo = gr.Interface(
    fn=review_code,

    inputs=gr.Textbox(
        label="Code",
        lines=15,
        placeholder="Paste your Python code here..."
    ),

    outputs=gr.Markdown(),

    title="💻 AI Code Reviewer (Gemini)",

    description=(
        "Paste your Python code below and Gemini "
        "will analyze and review it."
    )
)


# Launch App
demo.launch()
