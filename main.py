"""make.fun program/v1 entry: one regretted line said out loud in a room."""
from pathlib import Path

# Gate (RULES verbatim): /output/entry.txt UTF-8, 1-140 chars, one line.
# Revised after RED run + cold read: laptop-return detail makes
# what-happened and what-speaker-wanted visible (criterion 2, first
# differing); drop the written echo ", fired"; pivot last, shorter, spoken.
LINE = 'Four interviewers stared. Laptop due back, why leave: "Promoted— sorry— fired."'


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
