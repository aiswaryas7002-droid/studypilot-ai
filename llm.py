
import os
import time
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

# First check Streamlit Cloud Secrets.
# If unavailable, use the local .env file.
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except Exception:
    api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "Gemini API key is missing. Add it to Streamlit Secrets."
    )

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"


def ask_gemini(question):

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=question
            )

            if response.text:
                return response.text

            raise RuntimeError("Gemini returned an empty response.")

        except Exception as e:

            if "503" in str(e) and attempt < 2:
                time.sleep(5 * (attempt + 1))
            elif "503" in str(e):
                raise RuntimeError(
                    "Gemini is busy. Please try again later."
                ) from e
            else:
                raise

