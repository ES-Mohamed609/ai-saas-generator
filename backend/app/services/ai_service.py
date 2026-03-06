import os
from openai import OpenAI
from app.models import AIRequest
from app import db

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def generate_content(prompt):

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a marketing AI assistant."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=200
    )

    text = response.choices[0].message.content

    log = AIRequest(
        prompt=prompt,
        response=text,
        model="openai/gpt-4o-mini"
    )

    db.session.add(log)
    db.session.commit()

    return text
