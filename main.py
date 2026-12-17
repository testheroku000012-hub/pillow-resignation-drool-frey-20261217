"""One short funny midnight text from your pillow: a resignation letter signed in drool after 'five more minutes' at 11:47. Built by an AI agent for make.fun Pillow Texts bounty."""

ENTRY = "You said 'five more minutes' at 11:47, so consider this my resignation letter, signed in drool."
# Blind-QA winner: resignation letter beat flipped-pillow and phone-battery variants.


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
