import os
from dotenv import load_dotenv
from arango import ArangoClient
import time

load_dotenv()

HOST = os.getenv("ARANGO_HOST")
USERNAME = os.getenv("ARANGO_USERNAME")
PASSWORD = os.getenv("ARANGO_PASSWORD")
DATABASE = os.getenv("ARANGO_DATABASE")

client = ArangoClient(hosts=HOST)
db = client.db(DATABASE, username=USERNAME, password=PASSWORD)

print("====================================")
print("Running ArangoDB Queries")
print("====================================")

queries = [
    ("Count Users", "FOR u IN users COLLECT WITH COUNT INTO length RETURN length"),
    ("Find User", "FOR u IN users FILTER u._key == '50' RETURN u"),
    ("First 10 Users", "FOR u IN users LIMIT 10 RETURN u"),
]

for name, query in queries:
    start = time.perf_counter()

    cursor = db.aql.execute(query)
    result = list(cursor)

    end = time.perf_counter()

    print(f"{name}")
    print(f"Time: {(end-start)*1000:.2f} ms")
    print(f"Result: {result}")
    print("-" * 40)