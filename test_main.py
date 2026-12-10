import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
ENTRY = Path("/output/entry.txt")
FINAL = 'Four interviewers stared. Laptop due back, why leave: "Promoted— sorry— fired."'
BAR = 'Four interviewers stared. Why\'d I leave, they asked: "Promoted— sorry— fired, fired."'


def run_main():
    subprocess.run([sys.executable, str(ROOT / "main.py")], check=True, cwd=ROOT)
    return ENTRY.read_bytes()


def test_gate_is_one_line_1_to_140_chars():
    text = run_main().decode("utf-8")
    assert text == FINAL
    assert 1 <= len(text) <= 140, len(text)
    assert "\n" not in text and "\r" not in text
    assert text.strip() == text


def test_quoted_speech_regret_and_pivot_last():
    text = ENTRY.read_text(encoding="utf-8")
    m = re.search(r'"[^"]{3,}"', text)
    assert m, "direct speech quote required"
    quote = m.group(0)
    assert re.search(r"\bfired\b", quote, re.I)
    assert re.search(r"\bsorry\b", quote, re.I), "regret legible inside the quote"
    assert text.endswith('fired."'), "pivot word last, nothing after it"
    assert text.count('"') == 2


def test_deterministic_and_differs_from_bar():
    a, b = run_main(), run_main()
    assert a == b
    assert a.decode() != BAR


def test_main_imports_no_network():
    source = (ROOT / "main.py").read_text(encoding="utf-8")
    for banned in ("socket", "urllib", "requests", "http"):
        assert banned not in source


if __name__ == "__main__":
    test_gate_is_one_line_1_to_140_chars(); print("PASS gate")
    test_quoted_speech_regret_and_pivot_last(); print("PASS speech/regret/pivot")
    test_deterministic_and_differs_from_bar(); print("PASS deterministic")
    test_main_imports_no_network(); print("PASS no-network")
