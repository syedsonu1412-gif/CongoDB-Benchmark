import gzip
import time
from connect import MemgraphConnection

DATASET_FILE = "datasets/wiki-Vote.txt.gz"
BATCH_SIZE = 100

db = MemgraphConnection().get_connection()

print("====================================")
print("Importing dataset into Memgraph...")
print("====================================")

count = 0
rows = []
start = time.time()

try:

    with gzip.open(DATASET_FILE, "rt") as file:

        for line in file:

            if line.startswith("#"):
                continue

            parts = line.strip().split()

            if len(parts) != 2:
                continue

            rows.append((parts[0], parts[1]))

            if len(rows) == BATCH_SIZE:

                query = ""

                for i, (source, target) in enumerate(rows):

                    query += f"""
MERGE (a{i}:Node {{id:'{source}'}})
MERGE (b{i}:Node {{id:'{target}'}})
MERGE (a{i})-[:LINKS_TO]->(b{i})
"""

                success = False

                while not success:

                    try:
                        db.execute(query)
                        success = True

                    except Exception as e:

                        print("Retrying batch...", e)

                        db = MemgraphConnection().get_connection()

                        time.sleep(2)

                count += len(rows)

                print(f"Imported {count} relationships")

                rows = []

        if rows:

            query = ""

            for i, (source, target) in enumerate(rows):

                query += f"""
MERGE (a{i}:Node {{id:'{source}'}})
MERGE (b{i}:Node {{id:'{target}'}})
MERGE (a{i})-[:LINKS_TO]->(b{i})
"""

            success = False

            while not success:

                try:
                    db.execute(query)
                    success = True

                except Exception as e:

                    print("Retrying last batch...", e)

                    db = MemgraphConnection().get_connection()

                    time.sleep(2)

            count += len(rows)

except Exception as e:
    print("Error:", e)

finally:

    end = time.time()

    print("====================================")
    print("Import Finished")
    print("====================================")
    print(f"Relationships : {count}")
    print(f"Time : {end-start:.2f} seconds")