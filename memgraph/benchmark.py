import os
import time
import statistics
from dotenv import load_dotenv
from gqlalchemy import Memgraph

load_dotenv()

HOST = "3.70.198.39"
PORT = 7687
USERNAME = "syedsonu1412@gmail.com"
PASSWORD = os.getenv("MEMGRAPH_PASSWORD")


def connect():
    return Memgraph(
        host=HOST,
        port=PORT,
        username=USERNAME,
        password=PASSWORD,
        encrypted=True
    )


db = connect()

ITERATIONS = 100
WARMUP = 10

queries = {
    "Count Nodes":
        "MATCH (n:Node) RETURN count(n) AS total",

    "Point Lookup":
        "MATCH (n:Node {id:'30'}) RETURN n",

    "1-Hop Traversal":
        """
        MATCH (n:Node {id:'30'})-[:LINKS_TO]->(m)
        RETURN m
        LIMIT 100
        """,

    "2-Hop Traversal":
        """
        MATCH (n:Node)
        WITH n LIMIT 1
        MATCH (n)-[:LINKS_TO]->(x)
        WITH x LIMIT 5
        MATCH (x)-[:LINKS_TO]->(m)
        RETURN m
        LIMIT 10
        """,

    "3-Hop Traversal":
        """
        MATCH (n:Node)
        WITH n LIMIT 1
        MATCH (n)-[:LINKS_TO]->(x)
        WITH x LIMIT 3
        MATCH (x)-[:LINKS_TO]->(y)
        WITH y LIMIT 3
        MATCH (y)-[:LINKS_TO]->(m)
        RETURN m
        LIMIT 10
        """,

    "Aggregation":
        "MATCH (n:Node) RETURN count(n) AS total"
}

print("\n========== Memgraph Benchmark ==========\n")

for name, query in queries.items():

    print(f"\n{name}")

    success = False

    for attempt in range(3):

        try:

            db = connect()

            # Warm-up
            for _ in range(WARMUP):
                list(db.execute_and_fetch(query))

            times = []

            # Benchmark
            for _ in range(ITERATIONS):

                start = time.perf_counter()

                list(db.execute_and_fetch(query))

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

            success = True
            break

        except Exception as e:

            print(f"Attempt {attempt + 1} failed.")

            if attempt < 2:
                print("Reconnecting...")
                time.sleep(2)
            else:
                print(f"❌ {name} Failed")
                print(e)

    print("-" * 45)

print("\n✅ Benchmark completed successfully!")