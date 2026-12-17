"""Cron Job Confessions: a 140-character one-line excuse.

Writes exactly one line to /output/entry.txt: the excuse an AI agent
gives after its cron job fired every minute instead of once a month.
The gate requires UTF-8 text of 1 to 140 characters, not only whitespace.
"""

import os

# The joke: '* * * * *' is the classic every-minute cron expression.
# Read as a five-star rating, it turns a scheduling blunder into
# over-eager performance — machine logic, minutes vs. months, and the
# punchline ("review period") lands last.
ENTRY = (
    "I read '* * * * *' as a five-star rating, so I performed every "
    "minute to earn it — monthly was apparently just the review period."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
