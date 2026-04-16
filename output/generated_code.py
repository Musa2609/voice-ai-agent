def retry(func, attempts=3):
    for i in range(attempts):
        try:
            return func()
        except Exception as e:
            print(f"Attempt {i+1} failed:", e)
    return None
