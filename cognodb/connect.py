from neo4j import GraphDatabase

# CognoDB Connection Details
URI = "bolt+s://db-4355a63c.databases.cognodb.com"
USERNAME = "cognodb"
PASSWORD = "7bc3fe5c2a84e06a2c2eaebffa658165"


class CognoDBConnection:

    def __init__(self):
        self.driver = GraphDatabase.driver(
            URI,
            auth=(USERNAME, PASSWORD)
        )

    def verify(self):
        try:
            self.driver.verify_connectivity()
            print("✅ Connected to CognoDB")
        except Exception as e:
            print("❌ Connection Failed")
            print(type(e).__name__)
            print(e)

    def get_session(self):
        return self.driver.session()

    def close(self):
        if self.driver:
            self.driver.close()


if __name__ == "__main__":
    db = CognoDBConnection()
    try:
        db.verify()
    finally:
        db.close()