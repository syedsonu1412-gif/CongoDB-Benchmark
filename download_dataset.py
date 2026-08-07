import os
import requests

# Dataset URL (SNAP CA-HepTh citation network)
DATASET_URL = "https://snap.stanford.edu/data/wiki-Vote.txt.gz"


# Folder where the dataset will be saved
DATASET_FOLDER = "datasets"
DATASET_FILE = os.path.join(DATASET_FOLDER, "wiki-Vote.txt.gz")

# Create datasets folder if it doesn't exist
os.makedirs(DATASET_FOLDER, exist_ok=True)

print("Downloading dataset...")

response = requests.get(DATASET_URL, stream=True)

if response.status_code == 200:
    with open(DATASET_FILE, "wb") as file:
        for chunk in response.iter_content(chunk_size=8192):
            file.write(chunk)

    print("✅ Dataset downloaded successfully!")
    print("Saved at:", DATASET_FILE)
else:
    print("❌ Failed to download dataset.")