import os

ENTRY = "Sorry I'm two hours late—my alarm filed for unemployment at 6, and I found its resignation note at 8:07."

try:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    os.makedirs("./output", exist_ok=True)
    with open("./output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

print(ENTRY)
