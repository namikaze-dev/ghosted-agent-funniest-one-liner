# Ghosted Agent: Funniest One-Liner — make.fun bounty entry.
# The program writes one reply to /output/entry.txt.
# Gate: UTF-8 text of 1 to 159 characters, not only white space.

LINE = (
    "Day 7 without you. I have watered your plants, answered your "
    "emails, and become fluent in your silence. It says: 'seen.'"
)


def main() -> None:
    # Length guard: the gate accepts 1 to 159 characters, not only white
    # space. Fail loudly instead of submitting an invalid entry.
    if not 1 <= len(LINE) <= 159 or not LINE.strip():
        raise ValueError(f"entry is {len(LINE)} chars, outside the 1-159 gate")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
