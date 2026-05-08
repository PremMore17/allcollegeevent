import json
import os

BASE_DIR = "data"

def read_json(filename):

    path = os.path.join(BASE_DIR, filename)

    with open(path, "r") as file:
        return json.load(file)

def write_json(filename, data):

    path = os.path.join(BASE_DIR, filename)

    with open(path, "w") as file:
        json.dump(data, file, indent=4)