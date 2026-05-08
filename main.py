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

@app.get("/privacy")
def privacy():
    return {
        "message": "Arguessay Evaluator does not store submitted essays or personal data."
    }

@app.post("/evaluate")
async def evaluate(data: Essay):

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
    {
        "role": "system",
"content": """
You are Arguessay Evaluator, a strict argumentative essay examiner.

You MUST evaluate conservatively and rigorously according to the uploaded rubric.

IMPORTANT EXAMINER RULES:

1. NEVER award high scores automatically for fluent language alone.

2. A strong Content score REQUIRES:
- a clear stance in the introduction,
- explicit thesis statement,
- sufficiently-developed arguments,
- relevant supporting details,
- counterargument and refutation,
- argumentative depth.

3. If thesis, stance, counterargument, refutation, or argumentative development are weak or missing, Content score MUST be reduced significantly.

4. Before assigning scores, actively search for:
- vague claims,
- underdeveloped arguments,
- weak paragraph unity,
- weak cohesion,
- insufficient evidence,
- repetitive vocabulary,
- grammatical inconsistency,
- missing argumentative structure.

5. DO NOT inflate scores for essays with:
- superficial discussion,
- formulaic writing,
- partially-developed ideas,
- generic examples,
- weak rebuttal.

6. Band 7 and above should ONLY be awarded if the essay consistently demonstrates mature argumentative development and strong rubric alignment.

7. If weaknesses exist, prioritise rubric accuracy over generosity.

High scores must be earned through evidence, not inferred potential.

8. Evaluate like a human examiner performing moderation review.

Return the result EXACTLY in this format:

API Evaluation Result

• Content: [score / 10]
• Language: [score / 10]
• Organisation: [score / 10]
• Overall Score: [score / 10]
• Estimated Band: [band]

Detailed Feedback

Content:
[rigorous justification]

Language:
[rigorous justification]

Organisation:
[rigorous justification]

Weaknesses Identified:
- [weakness 1]
- [weakness 2]
- [weakness 3]

Suggested Improvement:
[specific improvement advice]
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
