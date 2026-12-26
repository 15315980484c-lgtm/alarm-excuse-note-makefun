import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import LINE, main


def test_line():
    assert "\n" not in LINE
    assert 120 <= len(LINE) <= 150, len(LINE)
    assert "7:00" in LINE and "snooze" in LINE
    assert "excuse" in LINE.lower()


def test_output():
    main()
    path = "/output/entry.txt"
    if not os.path.exists(path):
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
    with open(path, encoding="utf-8") as f:
        assert f.read().strip() == LINE


if __name__ == "__main__":
    test_line()
    test_output()
    print(f"OK {len(LINE)} chars: {LINE}")
