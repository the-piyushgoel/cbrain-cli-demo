import json

MOCK_PATH = "data/mock.json"

def load_mock():
    with open(MOCK_PATH, "r") as f:
        return json.load(f)

def get_files():
    data = load_mock()
    return data["files"]

def get_jobs():
    data = load_mock()
    return data["jobs"]