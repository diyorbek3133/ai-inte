from openai import OpenAI
from django.conf import settings
from groq import Groq

client = Groq(api_key=settings.OPENAI_API_KEY)

def ask_gpt(prompt: str) -> str:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ],
        max_tokens=1000,
    )
    return response.choices[0].message.content