from faker import Faker
from datetime import datetime
import random

protocols = ["TCP", "UDP", "ICMP", "HTTP", "SSH", "FTP"]
status = ["Detected", "Blocked", "In Progress"]


fake = Faker()
Faker.seed(42)
random.seed(42)

n = int(input("How many fake data you want?: "))
loglist = []

for i in range(n):
    timestamp = fake.date_time_between(start_date="-30d", end_date="now")
    protocol = random.choice(protocols)
    action = random.choice(status)
    eventId = fake.uuid4()
    srcIp = fake.ipv4_public()
    dstIp = fake.ipv4_private()
    hsh = fake.sha256()
    url = fake.url()
    # agent = fake.user_agent()
    loglist.append((eventId, srcIp, dstIp, hsh, url))

print("Log entries are: ")
for element in loglist:
    print(element)
