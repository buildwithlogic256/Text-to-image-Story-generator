from openai import OpenAI

client = OpenAI(api_key="sk-1234567890abcdef1234567890abcdef12345678")

try:
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": "Testing without env file"}]
    )
    print(response.choices[0].message.content)
except Exception as e:
    print("Error:", str(e))
