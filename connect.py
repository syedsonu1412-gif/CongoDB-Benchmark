# from neo4j import GraphDatabase

# URI = "bolt+s://db-4355a63c.databases.cognodb.com"
# USERNAME = "cognodb"
# PASSWORD = "7bc3fe5c2a84e06a2c2eaebffa658165"

# driver = GraphDatabase.driver(
#     URI,
#     auth=(USERNAME, PASSWORD)
# )

# try:
#     driver.verify_connectivity()
#     print("✅ Successfully connected to CognoDB!")
# except Exception as e:
#     print("❌ Connection failed!")
#     print(e)
# finally:
#     driver.close()

# from neo4j import GraphDatabase
# from config import URI, USERNAME, PASSWORD

# driver = GraphDatabase.driver(
#     URI,
#     auth=(USERNAME, PASSWORD)
# )

# try:
#     driver.verify_connectivity()
#     print("✅ Successfully connected to CognoDB!")
# except Exception as e:
#     print("❌ Connection failed!")
#     print(e)
# finally:
#     driver.close()
# from config import URI, USERNAME, PASSWORD

# print("URI:", repr(URI))
# print("USERNAME:", repr(USERNAME))
# print("PASSWORD LENGTH:", len(PASSWORD) if PASSWORD else None)
from neo4j import GraphDatabase
from config import URI, USERNAME, PASSWORD

driver = GraphDatabase.driver(
    URI,
    auth=(USERNAME, PASSWORD)
)

try:
    driver.verify_connectivity()
    print("✅ Successfully connected to CognoDB!")
except Exception as e:
    print("❌ Connection failed!")
    print(e)
finally:
    driver.close()