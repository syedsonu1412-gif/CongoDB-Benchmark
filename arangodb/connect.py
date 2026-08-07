import os
from dotenv import load_dotenv
from arango import ArangoClient

# Load environment variables
load_dotenv()

HOST = os.getenv("ARANGO_HOST")
USERNAME = os.getenv("ARANGO_USERNAME")
PASSWORD = os.getenv("ARANGO_PASSWORD")
DATABASE = os.getenv("ARANGO_DATABASE")

try:
    print("====================================")
    print("Testing ArangoDB Connection")
    print("====================================")

    # Create client
    client = ArangoClient(hosts=HOST)

    # Connect to _system database
    sys_db = client.db(
        "_system",
        username=USERNAME,
        password=PASSWORD
    )

    # Create benchmark database if it doesn't exist
    if not sys_db.has_database(DATABASE):
        sys_db.create_database(DATABASE)
        print(f"✅ Database '{DATABASE}' created")

    # Connect to benchmark database
    db = client.db(
        DATABASE,
        username=USERNAME,
        password=PASSWORD
    )

    print("✅ Connected to ArangoDB successfully!")

except Exception as e:
    print("====================================")
    print("❌ Connection Failed")
    print(type(e).__name__)
    print(e)