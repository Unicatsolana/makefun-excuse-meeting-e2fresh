"""Entry for The Funniest Excuse for Missing a Meeting (make.fun).

Writes one English sentence, at most 20 words, to /output/entry.txt:
the excuse an employee could actually say to their boss after
completely forgetting an important meeting.

The line was picked from a 44-candidate tournament across different
comedy mechanisms (see NOTES.md). The winning mechanism is a concrete
physical mix-up with the punchline saved for the last clause: the
employee did show up, just to the wrong room, and committed to it
confidently until they made him treasurer.
"""

import os

LINE = (
    "I joined the wrong meeting and nodded confidently for forty "
    "minutes until they made me treasurer."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
