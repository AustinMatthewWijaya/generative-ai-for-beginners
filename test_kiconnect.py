import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("KICONNECT_API_KEY"),
    base_url=os.getenv("KICONNECT_BASE_URL")
)

response = client.chat.completions.create(
    model="qwen-qwen3-8-27b",
    messages=[
        {"role": "user", "content": "Explain what an API is in simple terms."}
    ]
)

print(response.choices[0].message.content)