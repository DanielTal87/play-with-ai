from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.post("/ask")
def ask_question(question: str):
    # In a real application, you would integrate your AI/LLM model here
    # For now, we'll just return a dummy response
    return {"answer": f"You asked: {question}"}
