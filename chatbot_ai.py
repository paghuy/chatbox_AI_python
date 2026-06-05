from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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"
)

response = client.chat.completions.create(
    model="openai/gpt-3.5-turbo",
    messages=[
        {
            "role": "system",
            "content": "Bạn là chatbot AI chuyên tư vấn xe máy Honda tại Việt Nam."
        },
        {
            "role": "user",
            "content": "Tôi là sinh viên nên mua xe gì?"
        }
    ]
)

print(response.choices[0].message.content)