# FastAPI + Kafka + ZooKeeper POC

A simple Proof of Concept demonstrating how to integrate **FastAPI** with **Apache Kafka** and **Apache ZooKeeper** for basic event streaming.

This project shows how a **FastAPI application can produce events to Kafka**, while a **consumer service reads and processes those events in real time**.

---

# Architecture

```
Client
   │
   ▼
FastAPI API
   │
   ▼
Kafka Producer  --->  Kafka Topic  --->  Kafka Consumer
                         │
                         ▼
                     ZooKeeper
```

**Flow**

1. Client sends request to FastAPI API.
2. Async FastAPI sends the event to Async Kafka using a producer.
3. Kafka stores the event inside a topic.
4. Consumer reads the event from the topic.
5. Consumer processes or prints the message.

---

# Project Structure

```
fastapi-kafka-demo/
│
├── app/
│   ├── main.py
│   ├── producer.py
│   └── consumer.py
│
├── requirements.txt
└── README.md
```

---

# Prerequisites

Make sure the following are installed on your system:

* Python 3.9+
* Apache Kafka
* Apache ZooKeeper
* pip

---

# Install Python Dependencies

Install required libraries.

```bash
pip install -r requirements.txt
```

requirements.txt

```
fastapi
uvicorn
kafka-python
```

---

# Start ZooKeeper

Navigate to your Kafka installation directory and run:

```bash
bin/zookeeper-server-start.sh config/zookeeper.properties
```

ZooKeeper is required for managing Kafka brokers.

---

# Start Kafka Server

In a new terminal start the Kafka broker.

```bash
bin/kafka-server-start.sh config/server.properties
```

---

# Create Kafka Topic

Create a topic where events will be published.

```bash
bin/kafka-topics.sh \
--create \
--topic fastapi-topic \
--bootstrap-server localhost:9092 \
--partitions 1 \
--replication-factor 1
```

Verify topic creation:

```bash
bin/kafka-topics.sh --list --bootstrap-server localhost:9092
```

---

# Run Kafka Consumer

Start the consumer that listens for events.

```bash
python app/consumer.py
```

Expected output:

```
Consumer started...
```

When a message arrives it will print the event.

---

# Run FastAPI Application

Start the API server.

```bash
uvicorn app.main:app --reload
```

Open the API documentation:

```
http://127.0.0.1:8000/docs
```

---

# Send Event to Kafka

Use the API endpoint.

```
POST /send
```

Example request parameters:

```
name = Vijay
message = Hello Kafka
```

Response:

```
{
  "status": "Message sent to Kafka",
  "data": {
    "name": "Vijay",
    "message": "Hello Kafka"
  }
}
```

---

# Consumer Output

The consumer terminal will display:

```
Received event:
{'name': 'Vijay', 'message': 'Hello Kafka'}
```

---

# Key Components

### FastAPI

Provides a REST API for receiving events.

### Kafka Producer

Publishes events to Kafka topics.

### Kafka Topic

Acts as a distributed event queue.

### Kafka Consumer

Reads events from the topic.

### ZooKeeper

Manages Kafka cluster coordination.

---

# Use Cases

This architecture is commonly used in:

* Event-driven microservices
* Data pipelines
* Real-time analytics
* Logging systems
* Streaming platforms

---

# Future Improvements

Possible enhancements for this project:

* Add **Docker Compose** for Kafka and ZooKeeper
* Use **Async Kafka clients**
* Add **multiple consumers**
* Implement **event processing logic**
* Add **database integration**
* Build a **stream processing pipeline**

---

# Run Order Summary

Start services in this order:

1. ZooKeeper
2. Kafka Broker
3. Kafka Consumer
4. FastAPI Application

Then send events using the API.

---

# Conclusion

This project demonstrates a minimal integration of **FastAPI with Kafka for event streaming**. It provides a simple foundation for building scalable, event-driven systems.
