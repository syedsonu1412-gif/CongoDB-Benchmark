from neo4j import GraphDatabase

# Replace these with your own values
URI = "bolt+s://db-4355a63c.databases.cognodb.com"
USERNAME = "cognodb"
PASSWORD = "7bc3fe5c2a84e06a2c2eaebffa658165"

# Connect to CognoDB
driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)

# Sample graph data
query = """
CREATE (a:Person {name:'Alice', age:25})
CREATE (b:Person {name:'Bob', age:30})
CREATE (c:Person {name:'Charlie', age:28})

CREATE (a)-[:FRIEND]->(b)
CREATE (b)-[:FRIEND]->(c)
CREATE (a)-[:FRIEND]->(c)
"""

try:
    with driver.session() as session:
        session.run(query)
        print("✅ Sample data loaded successfully!")
except Exception as e:
    print("❌ Error while loading data:")
    print(e)
finally:
    driver.close()