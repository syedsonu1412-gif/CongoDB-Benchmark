import gzip
import time
from connect import Neo4jConnection

DATASET_FILE = "datasets/wiki-Vote.txt.gz"
BATCH_SIZE = 100

QUERY = """
UNWIND $rows AS row
MERGE (a:Node {id: row.source})
MERGE (b:Node {id: row.target})
MERGE (a)-[:LINKS_TO]->(b)
"""


def get_session():
    db = Neo4jConnection()
    return db, db.get_session()


def load_dataset():

    db, session = get_session()

    rows = []
    count = 0

    print("====================================")
    print("Importing dataset into Neo4j...")
    print("====================================")

    start = time.time()

    try:

        with gzip.open(DATASET_FILE, "rt") as file:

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

                if len(rows) >= BATCH_SIZE:

                    while True:

                        try:
                            session.run(QUERY, rows=rows)
                            count += len(rows)
                            print(f"Imported {count} relationships")
                            rows = []
                            break

                        except Exception:

                            try:
                                session.close()
                                db.close()
                            except:
                                pass

                            time.sleep(2)

                            db, session = get_session()

            if rows:

                while True:

                    try:
                        session.run(QUERY, rows=rows)
                        count += len(rows)
                        print(f"Imported {count} relationships")
                        break

                    except Exception:

                        try:
                            session.close()
                            db.close()
                        except:
                            pass

                        time.sleep(2)

                        db, session = get_session()

    except Exception as e:
        print(e)

    finally:

        end = time.time()

        print("====================================")
        print("Import Finished")
        print("====================================")
        print(f"Relationships : {count}")
        print(f"Time : {end-start:.2f} seconds")

        try:
            session.close()
            db.close()
        except:
            pass


if __name__ == "__main__":
    load_dataset()