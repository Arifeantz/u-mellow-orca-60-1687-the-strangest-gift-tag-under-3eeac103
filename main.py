"""I Sold the Motorbike — one fictional Christmas gift tag."""

import os

TAG = (
    "To: Emma, from: Dad. Sold the motorbike; your first term's paid. "
    "Don't tell Mum I cried wrapping a textbook."
)


def main():
    assert 1 <= len(TAG) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAG)


if __name__ == "__main__":
    main()
