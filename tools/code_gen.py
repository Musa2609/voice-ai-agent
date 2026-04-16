import os
from config import OUTPUT_DIR

def write_code(text):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    code = """def retry(func, attempts=3):
    for i in range(attempts):
        try:
            return func()
        except Exception as e:
            print(f"Attempt {i+1} failed:", e)
    return None
"""

    file_path = os.path.join(OUTPUT_DIR, "generated_code.py")

    with open(file_path, "w") as f:
        f.write(code)

    return f"Code written to {file_path}"