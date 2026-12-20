"""Funniest one-line alarm clock review (at most 140 characters)."""

import os

LINE = (
    "It glows smugly all night, screams at 6:30, and its snooze button "
    "sells me my own sleep back in nine-minute installments — five stars."
)


def main() -> None:
    assert len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
