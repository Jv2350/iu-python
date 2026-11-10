# Generate fake cybersecurity event data

from faker import Faker
import random
import hashlib
import uuid

fake = Faker()

protocols = ["TCP", "UDP", "HTTP", "HTTPS", "DNS"]

statuses = ["SUCCESS", "FAILED", "BLOCKED", "SUSPICIOUS"]


def generate_hash():

    data = str(uuid.uuid4()).encode("utf-8")

    return hashlib.sha256(data).hexdigest()


def generate_event():

    event = {
        "event_id": str(uuid.uuid4()),
        "event_no": random.randint(1000, 9999),
        "timestamp": str(fake.date_time_this_year()),
        "source_ip": fake.ipv4(),
        "destination_ip": fake.ipv4(),
        "sha256_hash": generate_hash(),
        "destination_url": fake.url(),
        "user_agent": fake.user_agent(),
        "protocol": random.choice(protocols),
        "status": random.choice(statuses),
    }

    return event


# Generate 10 events

for i in range(10):

    event = generate_event()

    print("\nCybersecurity Event", i + 1)

    for key, value in event.items():

        print(f"{key}: {value}")
