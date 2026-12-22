import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

# Read API key from Streamlit Cloud Secrets
# or local .env file
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except (KeyError, FileNotFoundError):
    api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "Gemini API key is missing. Check Streamlit Secrets."
    )

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"


def ask_gemini(question):
    response = client.models.generate_content(
        model=MODEL,
        contents=question
    )
    return response.text
