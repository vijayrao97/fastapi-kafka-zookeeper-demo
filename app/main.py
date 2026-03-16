from fastapi import FastAPI
from app.producer import send_message

app = FastAPI()

@app.get("/")
def home():
    return {"message": "FastAPI Kafka Demo"}

@app.post("/send")
def send_event(name: str, message: str):

    event = {
        "name": name,
        "message": message
    }

    send_message(event)

    return {
        "status": "Message sent to Kafka",
        "data": event
    }