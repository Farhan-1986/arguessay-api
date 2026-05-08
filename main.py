from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
import os

app = FastAPI()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

MODEL = "ft:gpt-4.1-2025-04-14:personal::DUl4FN4D"

class Essay(BaseModel):
    essay: str

@app.get("/")
def home():
    return {"message": "Arguessay API is running"}

@app.post("/evaluate")
async def evaluate(data: Essay):

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": """
You are Arguessay Evaluator.

Always:
- evaluate academically
- provide rubric scoring
- provide marking grid
- provide detailed feedback
- assign final score and band
"""
            },
            {
                "role": "user",
                "content": data.essay
            }
        ],
        temperature=0.3
    )

    return {
        "evaluation": response.choices[0].message.content
    }
