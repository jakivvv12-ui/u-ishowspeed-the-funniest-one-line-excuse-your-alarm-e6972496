import os

LINE = (
    "I rang at 7:00. You snoozed me nine times, then threw me across the room. "
    "At some point a clock just respects a man's clearly stated wishes."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
