"""Write the three-hundred-forty-second reserve one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "My mortgage broker read your text at closing, told 30 signatures, "
    "and now I'm financed seen."
)


def main():
    assert 1 <= len(LINE) <= 240 and LINE.strip()
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
