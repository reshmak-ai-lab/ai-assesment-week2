import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def get_client():
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise RuntimeError(
            "OPENAI_API_KEY is not configured. "
            "Please add it to your .env file."
        )

    return OpenAI(api_key=api_key)


def ask_llm(
    prompt,
    model="gpt-4.1-mini",
    system_prompt=None,
    temperature=0.7
):
    """
    Send a prompt to the OpenAI model.

    Parameters:
        prompt: User prompt.
        model: OpenAI model name.
        system_prompt: Optional system-level instructions.
        temperature: Sampling temperature.

    Returns:
        Model response as a string.
    """

    client = get_client()

    messages = []

    if system_prompt:
        messages.append(
            {
                "role": "system",
                "content": system_prompt
            }
        )

    messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
    )

    return response.choices[0].message.content