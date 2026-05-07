from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv(override=True)

openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_response(messages, model="gpt-4o-mini"):
    response = openai_client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.7,
        max_tokens=1000
    )
    return response.choices[0].message.content