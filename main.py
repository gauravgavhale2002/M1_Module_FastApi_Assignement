import time
import os
from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = FastAPI(title="M1 Multi-Task Text Utility")

class QuestionRequest(BaseModel):
    question: str

@app.post("/ask")
def ask_question(req: QuestionRequest):
    start_time = time.time()

    response = client.responses.create(
        model=os.getenv("OPENAI_MODEL"),
        input=req.question
    )

    answer = response.output_text
    tokens = response.usage.total_tokens
    latency_ms = int((time.time() - start_time) * 1000)

    estimated_cost = round(tokens * 0.000002, 6)

    return {
        "answer": answer,
        "confidence": 0.85,
        "recommended_actions": [
            "Guide user with reset steps",
            "Escalate if issue persists"
        ],
        "metrics": {
            "latency_ms": latency_ms,
            "tokens_used": tokens,
            "estimated_cost_usd": estimated_cost
        }
    }
