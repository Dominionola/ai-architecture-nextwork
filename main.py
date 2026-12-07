# Monolithic version before the refactor
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from google import genai

# Load the local key before creating the Gemini client
load_dotenv()

# Set up the app, Gemini client, and constants
app = FastAPI(title="AI Architecture Demo")
client = genai.Client()
MODEL_ID = "gemini-3.8-flash"
SYSTEM_CONTEXT = "You are a helpful assistant. Respond concisely."

# Define the request and response shapes
class QuestionRequest(BaseModel):
    question: str

class AnswerResponse(BaseModel):
    answer: str

# Health check endpoint
@app.get("/health")
async def health():
    return {"status": "healthy"}

# Ask endpoint: builds a prompt, calls Gemini, returns the answer
@app.post("/ask", response_model=AnswerResponse)
async def ask(request: QuestionRequest):
    prompt = f"{SYSTEM_CONTEXT}\n\nUser question: {request.question}"
    response = await client.aio.models.generate_content(
        model=MODEL_ID,
        contents=prompt,
    )
    return AnswerResponse(answer=response.text)