from aiokafka import AIOKafkaProducer
import asyncio
import json

producer = AIOKafkaProducer(
    bootstrap_servers="localhost:9092"
)

async def send_message(message):

    await producer.start()

    try:
        await producer.send_and_wait(
            "fastapi-topic",
            json.dumps(message).encode()
        )
    finally:
        await producer.stop()