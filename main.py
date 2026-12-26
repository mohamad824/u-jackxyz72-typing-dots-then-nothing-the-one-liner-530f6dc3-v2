import os

line = "The typing dots danced like a weather forecast that got cancelled; my cold noodles congealed, and the silence said everything."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(line)
    # no trailing newline
