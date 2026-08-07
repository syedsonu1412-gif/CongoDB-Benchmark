import gzip
import time
from neo4j import GraphDatabase
from config import URI, USERNAME, PASSWORD

# Connect to CognoDB
driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)
DATASET_FILE = "datasets/wiki-Vote.txt.gz"
BATCH_SIZE = 500

query = """
UNWIND $rows AS row
MERGE (a:Paper {id: row.source})
MERGE (b:Paper {id: row.target})
MERGE (a)-[:CITES]->(b)
"""

rows = []
count = 0

print("====================================")
print("Importing dataset into CognoDB...")
print("====================================")

start = time.time()

try:
    with gzip.open(DATASET_FILE, "rt") as file:
        with driver.session() as session:

            for line in file:

                if line.startswith("#"):
                    continue

                parts = line.strip().split()

                if len(parts) != 2:
                    continue

                rows.append({
                    "source": parts[0],
                    "target": parts[1]
                })

                if len(rows) == BATCH_SIZE:
                    session.run(query, rows=rows)
                    count += len(rows)
                    print(f"Imported {count} relationships")
                    rows = []

            # Import remaining rows
            if rows:
                session.run(query, rows=rows)
                count += len(rows)

except Exception as e:
    print(f"Error during import: {e}")
finally:
    end = time.time()

    print("====================================")
    print("Import Finished Successfully")
    print("====================================")
    print(f"Total Relationships : {count}")
    print(f"Time Taken : {end-start:.2f} seconds")

    driver.close()