
import json
from pathlib import Path


def save_data(data, filename="data/vectors.json"):

    path = Path(filename)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w") as file:
        json.dump(data, file, indent=4)


def load_data(filename="data/vectors.json"):

    path = Path(filename)

    if not path.exists():
        return {}

    with open(path, "r") as file:
        return json.load(file)
