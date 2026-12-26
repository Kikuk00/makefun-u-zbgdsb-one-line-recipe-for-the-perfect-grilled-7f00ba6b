import os

ENTRY = (
    "Pile 60g grated sharp cheddar + 30g mozzarella to the edges of two "
    "15mm sourdough slices, spread 10g mayo outside each, cook covered "
    "on low (150°C) 4 min/side, press 30s, rest 1 min, cut diagonally."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
