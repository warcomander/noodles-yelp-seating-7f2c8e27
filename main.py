"""One-line Yelp review from a packet of instant noodles.

The packet narrates in first person: promoted to the family table
while the ex is exiled to table 9, two stars for the seating chart.
"""

import os

ENTRY = (
    "★★☆☆☆ At 2:21 a.m. Ana ate me over her sister's wedding seating "
    "chart, moving her ex to table 9 and me to 'family' — two stars: "
    "I'm the only guest she actually wanted there."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 199 or "\n" in ENTRY:
        raise ValueError("entry must be one line of at most 199 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
