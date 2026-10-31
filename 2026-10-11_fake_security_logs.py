from faker import Faker

fake = Faker()
Faker.seed(42)
n = int(input("How many fake data you want?: "))
loglist = []

for i in range(n):
    eventId = fake.uuid4()
    srcIp = fake.ipv4_public()
    dstIp = fake.ipv4_private()
    hsh = fake.sha256()
    url = fake.url()
    agent = fake.user_agent()
    loglist.append((eventId, srcIp, dstIp, hsh, url, agent))

print("Log entries are: ")
for i in loglist:
    print(f"{i}\n")
