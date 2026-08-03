import json
import os

FILE_NAME = "data/medicines.json"

def load_medicines():
    # If the file doesn't exist yet, start with an empty list
    if not os.path.exists(FILE_NAME):
        return []
    try:
        file = open(FILE_NAME, "r")
        data = json.load(file)
        file.close()
        return data
    except:
        # If the file is empty or broken, start fresh instead of crashing
        return []

def save_medicines(medicine_list):
    if not os.path.exists("data"):
        os.makedirs("data")
    file = open(FILE_NAME, "w")
    json.dump(medicine_list, file, indent=4)
    file.close()