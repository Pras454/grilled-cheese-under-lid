"""One-Line Recipe for the Perfect Grilled Cheese Sandwich."""

import os

LINE = (
    "Spread mayo on the outside of 2cm sourdough, fill with 40g sharp "
    "cheddar, 30g Gruyere and a whisper of Dijon, then grill low "
    "4 minutes a side under a lid and rest 1 minute."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.strip() == LINE and "\n" not in LINE
    assert LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
