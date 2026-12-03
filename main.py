import os
import sys

LINE = "Your third paragraph had 14 commas and zero full stops, so I answered k to give your thumb a rest."

def main():
    if not 1 <= len(LINE) <= 280:
        print(f"gate failed: line is {len(LINE)} chars, must be 1-280", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0

if __name__ == "__main__":
    sys.exit(main())
