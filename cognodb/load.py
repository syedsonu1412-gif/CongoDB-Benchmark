import gzip
import os
import time
from connect import CognoDBConnection

BATCH_SIZE = 100

DATASET_FILE = os.path.join(
    os.path.dirname(__file__),
    "..",
    "datasets",
    "wiki-Vote.txt.gz"
)

QUERY = """
UNWIND $rows AS row
MERGE (a:Node {id: row.source})
MERGE (b:Node {id: row.target})
MERGE (a)-[:LINKS_TO]->(b)
"""


def get_session():
    db = CognoDBConnection()
    return db, db.get_session()


def load_dataset():

    db, session = get_session()

    rows = []
    count = 0

    print("===================================")
    print("Loading Dataset into CognoDB")
    print("===================================")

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

                if len(rows) == BATCH_SIZE:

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

        end = time.time()

        print("===================================")
        print("Import Completed")
        print("===================================")
        print(f"Relationships Imported : {count}")
        print(f"Time Taken : {end-start:.2f} seconds")

    finally:
        try:
            session.close()
            db.close()
        except:
            pass


if __name__ == "__main__":
    load_dataset()