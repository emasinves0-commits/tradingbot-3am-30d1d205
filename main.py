import os

LINE = '03:00 | 14 trades. P&L: -$4,200. Sold last NVDA at 2:47 to a bot named "Gary" in a sub-1K Discord. Gary is happy.'


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
