from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import random

app = FastAPI(title="HireMind AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class InterviewRequest(BaseModel):
    role: str
    company: str
    experience: str

@app.get("/")
def home():
    return {"message": "HireMind AI Backend Running"}

@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
    return {
        "success": True,
        "filename": file.filename,
        "analysis": {
            "strengths": [
                "Strong Python Skills",
                "FastAPI Experience",
                "AI/ML Project Experience"
            ],
            "improvements": [
                "Add deployment projects",
                "Improve system design knowledge"
            ]
        }
    }

@app.post("/generate-interview")
def generate_interview(data: InterviewRequest):

    question_bank = [
        {
            "difficulty": "Easy",
            "question": f"Tell me about yourself and why you want to join {data.company}."
        },
        {
            "difficulty": "Medium",
            "question": "Explain FastAPI and why it is faster than Flask."
        },
        {
            "difficulty": "Medium",
            "question": "What are REST APIs and how does frontend communicate with backend?"
        },
        {
            "difficulty": "Hard",
            "question": "Explain Retrieval-Augmented Generation (RAG)."
        },
        {
            "difficulty": "Hard",
            "question": "How would you optimize context windows in LLM applications?"
        },
        {
            "difficulty": "Hard",
            "question": "How do vector databases like ChromaDB work?"
        },
        {
            "difficulty": "Hard",
            "question": "Design a scalable AI interview platform architecture."
        },
        {
            "difficulty": "Medium",
            "question": "Difference between SQL and NoSQL databases?"
        },
        {
            "difficulty": "Hard",
            "question": "Explain embeddings and semantic search."
        },
        {
            "difficulty": "Easy",
            "question": f"Why are you interested in the {data.role} role?"
        }
    ]

    score = random.randint(75, 96)

    return {
        "success": True,
        "company": data.company,
        "role": data.role,
        "experience": data.experience,
        "score": score,
        "questions": question_bank
    }