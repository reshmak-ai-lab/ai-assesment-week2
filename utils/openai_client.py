# utils/openai_client.py

from openai import OpenAI
from config import Settings

client = OpenAI(api_key=Settings.OPENAI_API_KEY)


def ask_llm(prompt, system_prompt="", temperature=0.2):
    response = client.chat.completions.create(
        model=Settings.OPENAI_MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=temperature
    )

    return response.choices[0].message.content