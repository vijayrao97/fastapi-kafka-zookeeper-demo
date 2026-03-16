from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    "fastapi-topic",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    value_deserializer=lambda m: json.loads(m.decode("utf-8"))
)

print("Consumer started...")

for message in consumer:
    print("Received event:")
    print(message.value)