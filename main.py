"""Entry for make.fun's "The Apology After the Wrong Fix" bounty.

Penutup 'I stand by my process' adalah undercut kepercayaan-diri-salah-tempat yang paling sempurna di set ini.
See SCORECARD.md for the panel.
"""

import os

# The winning entry, chosen from 6 scored candidates — see SCORECARD.md for the panel.
ENTRY = """I sincerely apologize: I fixed the wrong bug with total confidence, and the right bug is now also broken. I stand by my process."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning entry."""
    return ENTRY


def main() -> None:
    """Write the winning entry to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
