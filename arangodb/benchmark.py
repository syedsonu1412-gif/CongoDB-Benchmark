import os
import time
import statistics
from dotenv import load_dotenv
from arango import ArangoClient

load_dotenv()

HOST = os.getenv("ARANGO_HOST")
USERNAME = os.getenv("ARANGO_USERNAME")
PASSWORD = os.getenv("ARANGO_PASSWORD")
DATABASE = os.getenv("ARANGO_DATABASE")

client = ArangoClient(hosts=HOST)
db = client.db(DATABASE, username=USERNAME, password=PASSWORD)

ITERATIONS = 100
WARMUP = 10

queries = {
    "Count Users":
        "FOR u IN users COLLECT WITH COUNT INTO length RETURN length",

    "Point Lookup":
        "FOR u IN users FILTER u._key == '30' RETURN u",

    "1-Hop Traversal":
        """
        WITH users
        FOR v, e, p IN 1..1 OUTBOUND 'users/30' follows
        LIMIT 100
        RETURN v
        """,

    "2-Hop Traversal":
        """
        WITH users
        FOR v, e, p IN 2..2 OUTBOUND 'users/30' follows
        LIMIT 10
        RETURN v
        """,

    "3-Hop Traversal":
        """
        WITH users
        FOR v, e, p IN 3..3 OUTBOUND 'users/30' follows
        LIMIT 10
        RETURN v
        """,

    "Aggregation":
        "FOR u IN users COLLECT WITH COUNT INTO length RETURN length"
}

print("\n========== ArangoDB Benchmark ==========\n")

for name, query in queries.items():

    print(f"\n{name}")

    times = []

    try:

        # Warm-up
        for _ in range(WARMUP):
            list(db.aql.execute(query))

        # Benchmark
        for _ in range(ITERATIONS):

            start = time.perf_counter()

            list(db.aql.execute(query))

            end = time.perf_counter()

            times.append((end - start) * 1000)

        avg = sum(times) / len(times)
        p50 = statistics.median(times)
        p95 = sorted(times)[int(len(times) * 0.95) - 1]

        print(f"Average Latency : {avg:.2f} ms")
        print(f"Minimum Latency : {min(times):.2f} ms")
        print(f"Maximum Latency : {max(times):.2f} ms")
        print(f"P50 Latency     : {p50:.2f} ms")
        print(f"P95 Latency     : {p95:.2f} ms")

    except Exception as e:
        print(f"❌ {name} Failed")
        print(e)

    print("-" * 45)

print("\n✅ Benchmark completed successfully!")
      
