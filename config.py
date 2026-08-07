import os
from dotenv import load_dotenv

# Override Windows environment variables with .env values
load_dotenv(override=True)

URI = os.getenv("URI")
USERNAME = os.getenv("USERNAME")
PASSWORD = os.getenv("PASSWORD")