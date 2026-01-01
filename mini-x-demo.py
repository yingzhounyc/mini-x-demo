from openai import OpenAI
import os

# Initialize the client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

idea = "AI chatbot to increase customer engagement on e-commerce sites"
prompt = f"Prototype features for: {idea}"

# New API format
resp = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

print(resp.choices[0].message.content)