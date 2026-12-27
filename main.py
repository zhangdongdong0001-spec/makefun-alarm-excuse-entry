# Alarm-clock excuse note entry for make.fun.
import os

ENTRY = (
    "Please excuse him: I rang at 7, he snoozed me nine times like a "
    "slot machine, so I assumed we were both calling in sick."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
