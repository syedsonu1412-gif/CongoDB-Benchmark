from neo4j import GraphDatabase
from dotenv import load_dotenv
import os

load_dotenv()

URI = os.getenv("NEO4J_URI")
USERNAME = os.getenv("NEO4J_USERNAME")
PASSWORD = os.getenv("NEO4J_PASSWORD")

print("URI:", URI)
print("USERNAME:", USERNAME)
print("PASSWORD:", PASSWORD[:5] + "*****" if PASSWORD else None)


class Neo4jConnection:

    def __init__(self):
        self.driver = GraphDatabase.driver(
            URI,
            auth=(USERNAME, PASSWORD)
        )

    def verify(self):
        try:
            self.driver.verify_connectivity()
            print("✅ Connected to Neo4j Aura")
        except Exception as e:
            print("❌ Connection Failed")
            print(e)

    # 👇 Add this method
    def get_session(self):
        return self.driver.session(database="d92f62c2")

    def close(self):
        self.driver.close()


if __name__ == "__main__":
    db = Neo4jConnection()
    db.verify()
    db.close()