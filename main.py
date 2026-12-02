from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello World"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/students/{id}")
def get_student(id: int):
    return {"student_id": id}


@app.get("/students")
def get_students(dept: str = "CSE"):
    return {"department": dept}


@app.post("/chat")
def chat(message: str):
    message = message.lower()

    if "hello" in message:
        reply = "Hello! How can I help you?"
    elif "hi" in message:
        reply = "Hi! Welcome."
    elif "bye" in message:
        reply = "Goodbye!"
    else:
        reply = "Sorry, I don't understand."

    return {"reply": reply}