# import os
# import time
# from dotenv import load_dotenv
# from gqlalchemy import Memgraph

# load_dotenv()

# HOST = "3.70.198.39"
# PORT = 7687
# USERNAME = "syedsonu1412@gmail.com"
# PASSWORD = os.getenv("MEMGRAPH_PASSWORD")

# db = Memgraph(
#     host=HOST,
#     port=PORT,
#     username=USERNAME,
#     password=PASSWORD,
#     encrypted=True
# )

# queries = {
#     "Count Nodes": "MATCH (n:Node) RETURN count(n) AS total",
#     "Find One Node": "MATCH (n:Node) RETURN n LIMIT 1",
#     "First 10 Nodes": "MATCH (n:Node) RETURN n LIMIT 10"
# }

# print("\n========== Memgraph Benchmark ==========\n")

# for name, query in queries.items():
#     times = []

#     for i in range(10):
#         start = time.perf_counter()

#         result = list(db.execute_and_fetch(query))

#         end = time.perf_counter()

#         times.append((end - start) * 1000)

#     print(f"{name}")
#     print(f"Average Latency : {sum(times)/len(times):.2f} ms")
#     print(f"Minimum Latency : {min(times):.2f} ms")
#     print(f"Maximum Latency : {max(times):.2f} ms")
#     print("-" * 40)

# print("✅ Benchmark completed successfully!")
import os
from dotenv import load_dotenv
from gqlalchemy import Memgraph

load_dotenv()

HOST = "3.70.198.39"
PORT = 7687
USERNAME = "syedsonu1412@gmail.com"
PASSWORD = os.getenv("MEMGRAPH_PASSWORD")


class MemgraphConnection:

    def __init__(self):
        self.db = Memgraph(
            host=HOST,
            port=PORT,
            username=USERNAME,
            password=PASSWORD,
            encrypted=True
        )

    def get_connection(self):
        return self.db

    def verify(self):
        try:
            list(self.db.execute_and_fetch("RETURN 1"))
            print("✅ Connected to Memgraph")
        except Exception as e:
            print("❌ Connection Failed")
            print(e)


if __name__ == "__main__":
    db = MemgraphConnection()
    db.verify()