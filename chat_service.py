from openai import OpenAI


SYSTEM_PROMPT = (
    "You are a helpful Python instructor. "
    "Use simple English and practical examples. "
    "Keep the complete response within 100 words."
)


def create_groq_client(api_key: str) -> OpenAI:
    return OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1",
    )


def get_assistant_response(client: OpenAI, messages: list[dict[str, str]]) -> str:
    api_messages = [
        {"role": message["role"], "content": message["content"]}
        for message in messages
    ]
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            *api_messages,
        ],
        temperature=0.2,
    )
    answer = response.choices[0].message.content
    if not answer or not answer.strip():
        raise ValueError("No response received.")
    return answer
