"""Write one loading screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: Buy spinach for the person you plan to be on Monday; "
    "by Thursday you will throw out spinach for the person you are."
)


def main() -> None:
    # Gate guard: 1-160 UTF-8 chars, one sentence of at most 25 words.
    assert 1 <= len(TIP) <= 160
    assert len(TIP.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TIP)


if __name__ == "__main__":
    main()
