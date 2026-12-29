"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

# The keys speak for themselves: one sentence, no appeals.
EXCUSE = (
    "After a whole shift being sat on in your back pocket, we quit on "
    "the kitchen counter, and the latch promoted it to a full lockout."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
