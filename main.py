"""Emit a single cookable sentence for a crisp, molten sandwich.

The line packs the loaf, cheese blend, outer fat, gentle covered
heat, timing, and a final press into one instruction a stranger
could follow without needing any extra explanation.
"""

from pathlib import Path


SANDWICH_LINE = (
    "Pile 60g grated sharp cheddar with 30g mozzarella edge-to-edge "
    "on two 15mm sourdough slices, spread 10g mayo outside each, "
    "cook covered low at 150°C 4 min/side, press 30s, rest 1 min, "
    "cut diagonally."
)
MAX_CHARS = 200
DESTINATION = Path("/output/entry.txt")


def check_line(line: str) -> str:
    """Return the trimmed line after confirming it fits the cap."""
    cleaned = line.strip()
    assert cleaned, "the recipe line must not be blank"
    assert "\n" not in cleaned, "the recipe must stay on one line"
    # One clean sentence: a single full stop, right at the end.
    assert cleaned.endswith(".") and cleaned.count(".") == 1
    assert len(cleaned) <= MAX_CHARS, f"line is {len(cleaned)} chars"
    return cleaned


def emit() -> None:
    """Write the checked sentence to the grader path and echo it."""
    line = check_line(SANDWICH_LINE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    emit()
