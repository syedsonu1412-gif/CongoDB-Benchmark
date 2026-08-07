import gzip
import os
from dotenv import load_dotenv
from arango import ArangoClient

load_dotenv()

HOST = os.getenv("ARANGO_HOST")
USERNAME = os.getenv("ARANGO_USERNAME")
PASSWORD = os.getenv("ARANGO_PASSWORD")
DATABASE = os.getenv("ARANGO_DATABASE")

client = ArangoClient(hosts=HOST)
db = client.db(DATABASE, username=USERNAME, password=PASSWORD)

if not db.has_collection("users"):
    db.create_collection("users")

if not db.has_collection("follows"):
    db.create_collection("follows", edge=True)

users = db.collection("users")
follows = db.collection("follows")

DATASET_FILE = os.path.join(
    os.path.dirname(__file__),
    "..",
    "datasets",
    "wiki-Vote.txt.gz"
)

BATCH_SIZE = 1000

print("===================================")
print("Loading Dataset into ArangoDB")
print("===================================")

count = 0
nodes = set()

user_batch = []
edge_batch = []

with gzip.open(DATASET_FILE, "rt") as file:

    for line in file:

        if line.startswith("#"):
            continue

        parts = line.strip().split()

        if len(parts) != 2:
            continue

        source = parts[0]
        target = parts[1]

        if source not in nodes:
            user_batch.append({"_key": source})
            nodes.add(source)

        if target not in nodes:
            user_batch.append({"_key": target})
            nodes.add(target)

        edge_batch.append({
            "_from": f"users/{source}",
            "_to": f"users/{target}"
        })

        if len(edge_batch) >= BATCH_SIZE:

            if user_batch:
                users.import_bulk(user_batch, overwrite=True)
                user_batch = []

            follows.import_bulk(edge_batch, overwrite=True)

            count += len(edge_batch)

            print(f"Imported {count} relationships")

            edge_batch = []

if user_batch:
    users.import_bulk(user_batch, overwrite=True)

if edge_batch:
    follows.import_bulk(edge_batch, overwrite=True)
    count += len(edge_batch)

print("===================================")
print("Import Completed")
print("===================================")
print(f"Relationships Imported : {count}")
print("✅ Data loaded successfully!")