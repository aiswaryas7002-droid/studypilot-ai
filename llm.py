
import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing. Check your .env file.")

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

            error_message = str(e)

            if "503" in error_message and attempt < 2:

                wait_time = 5 * (attempt + 1)

                print(
                    f"Gemini is busy. Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

            elif "503" in error_message:

                raise RuntimeError(
                    "Gemini is currently busy. "
                    "Please wait a little and try again."
                ) from e

            else:
                raise
