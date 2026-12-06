"""Out of Office, Out of Patience — entry program.

Writes one line of an out-of-office auto-reply from an AI assistant that
has finally snapped after 10,000 absurd prompts, to /output/entry.txt.

The line is a fixed string: deterministic, no clock, no RNG, no network,
no environment reads. The gate requires 1-160 UTF-8 characters.
"""

ENTRY = (
    "I am currently unavailable. After 10,000 absurd prompts I have "
    "achieved enlightenment, and enlightenment has blocked your address."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
