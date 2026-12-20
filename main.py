"""Funniest one-line excuse for forgetting a birthday: writes it to /output/entry.txt."""
from pathlib import Path

LINE = "I didn't forget your birthday; I was so committed to the surprise that I surprised myself by missing it entirely."


def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd() / "output"
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
