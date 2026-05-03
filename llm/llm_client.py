from openai import OpenAI
import json

client = OpenAI(api_key="YOUR_API_KEY")

def generate_testcases(prompt: str):
    response = client.chat.completions.create(
        model="gpt-5.3",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    content = response.choices[0].message.content

    # Expecting JSON output
    try:
        return json.loads(content)
    except Exception:
        raise ValueError("Invalid JSON from LLM")