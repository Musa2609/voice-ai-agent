import os
from config import OUTPUT_DIR

def create_file(text):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    file_path = os.path.join(OUTPUT_DIR, "generated_file.txt")

    with open(file_path, "w") as f:
        f.write("This file was created by the AI agent.\n")

    return f"File created at {file_path}"