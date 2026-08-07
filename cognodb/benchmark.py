import time
import statistics
from connect import CognoDBConnection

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

print("\n========== CognoDB Benchmark ==========\n")

db = CognoDBConnection()
session = db.get_session()

for name, query in queries.items():

    print(f"\n{name}")

    times = []

    try:

        # Warm-up
        for _ in range(WARMUP):
            list(session.run(query))

        # Benchmark
        for _ in range(ITERATIONS):

            start = time.perf_counter()

            result = session.run(query)
            list(result)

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

        session.close()
        db.close()

        db = CognoDBConnection()
        session = db.get_session()

    print("-" * 45)

session.close()
db.close()

print("\n✅ Benchmark completed successfully!")