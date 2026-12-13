"""One line to your boss you'd never send.

The moment: a 1:1 moved again and again, then a review that blames
the employee for not communicating.
"""

import os

LINE = (
    "You moved our 1:1 eleven times, then put 'needs to improve "
    "communication' in my review \u2014 I've been communicating all "
    "quarter, just exclusively with your reschedule button."
)


def main() -> None:
    # Gate guard: one line, 1..200 characters, never blank.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
