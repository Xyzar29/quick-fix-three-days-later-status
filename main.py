"""Write the one-line status update for the Quick Fix, Three Days Later bounty."""

import os

STATUS = (
    "Day 3 update: the 10-minute date fix is done! \U0001f389 It only took "
    "rewriting auth, billing, and the calendar \u2014 the button shows Tuesday "
    "now, and every invoice since 2019 is due on Tuesday."
)


def main() -> None:
    # The gate allows 1-280 characters; fail loudly rather than ship a dud.
    assert 1 <= len(STATUS) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(STATUS + "\n")


if __name__ == "__main__":
    main()
