from neo4j import GraphDatabase

URI = "bolt+s://db-4355a63c.databases.cognodb.com"
USERNAME = "cognodb"
PASSWORD = "7bc3fe5c2a84e06a2c2eaebffa658165"

driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)

query = """
MATCH (p:Person)
RETURN p.name AS name, p.age AS age
"""

try:
    with driver.session() as session:
        result = session.run(query)

        print("People in Database:")
        print("-------------------")

        for record in result:
            print(f"Name: {record['name']}, Age: {record['age']}")

except Exception as e:
    print("Error:", e)

finally:
    driver.close()