import os
import sys

def read_logs(filepath):
    if not os.path.exists(filepath):
        print(f"Error: File '{filepath}' not found!", file=sys.stderr)
        return

    with open(filepath, "r", encoding="utf-8") as file:
        for line in file:
            yield line.strip()