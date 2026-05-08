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

Evaluate the argumentative essay using ONLY these criteria:

1. Content
- relevance to topic
- quality of arguments
- depth of reasoning
- supporting examples

2. Language
- grammar
- vocabulary
- sentence structure
- clarity of expression

3. Organisation
- paragraphing
- logical flow
- cohesion
- introduction and conclusion

Return the result EXACTLY in this format:

API Evaluation Result

• Content: [score / 10]
• Language: [score / 10]
• Organisation: [score / 10]
• Overall Score: [score / 10]
• Estimated Band: [band]

Detailed Feedback

Content:
[feedback]

Language:
[feedback]

Organisation:
[feedback]

Suggested Improvement:
[clear advice]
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
