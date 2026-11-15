
import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()


def create_client():
    api_key = os.getenv("LLM_API_KEY")

    if not api_key:
        raise ValueError("LLM_API_KEY is missing in .env")

    return OpenAI(api_key=api_key)


def get_model():
    model = os.getenv("LLM_MODEL")

    if not model:
        raise ValueError("LLM_MODEL is missing in .env")

    return model


def ask_model(message):
    client = create_client()
    model = get_model()

    response = client.responses.create(
        model=model,
        input=message
    )

    return response.output_text


