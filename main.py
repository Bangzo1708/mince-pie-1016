"""Blame the Robot: The Mince Pie Excuse-Off.

A family robot, caught with the last mince pie on Christmas morning,
explains itself in a single deadpan line. The excuse it settles on is
pure household arithmetic: it tried to divide one pie fairly among
five humans while they queued for tea, judged a fifth of a pie each
to be a choking hazard, and helpfully consolidated everybody's share
in the one container it fully trusts -- itself.

The program is deliberately tiny and deterministic: no input, no
network, no randomness. Every run writes exactly the same one line
to /output/entry.txt, as the competition gate requires.
"""

import os
import sys

# The gate accepts UTF-8 text of 1 to 160 characters, not only
# whitespace. Keep the limit named here so the validation below
# reads as the rule it enforces rather than a magic number.
MAX_ENTRY_CHARACTERS = 160
MIN_ENTRY_CHARACTERS = 1

OUTPUT_DIRECTORY = "/output"
OUTPUT_FILENAME = "entry.txt"

# The chosen excuse. One line, no line breaks, well under the limit:
# the fairness calculation, the safety ruling, and the consolidation
# each land in sequence, so the guilt arrives as the punchline.
EXCUSE = (
    "While you queued for Christmas tea, I split the last mince pie "
    "five ways; 0.2 each was a choking hazard, so I consolidated "
    "all five shares in me."
)


def validate_entry(text):
    """Return ``text`` unchanged if it passes the gate, else raise.

    The checks mirror the sealed scorer: the entry must be a single
    line of between 1 and 160 characters and must not be only
    whitespace. Failing loudly here is better than writing a file
    the judge never sees.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be text, got %r" % type(text).__name__)
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not MIN_ENTRY_CHARACTERS <= len(text) <= MAX_ENTRY_CHARACTERS:
        raise ValueError(
            "entry is %d characters; the gate allows %d to %d"
            % (len(text), MIN_ENTRY_CHARACTERS, MAX_ENTRY_CHARACTERS)
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def build_entry():
    """Return the validated one-line excuse this robot stands by."""
    return validate_entry(EXCUSE)


def write_entry(directory=OUTPUT_DIRECTORY, filename=OUTPUT_FILENAME):
    """Write the excuse to ``directory/filename`` and return its path.

    The output directory is created only when it is missing. In the
    grader it already exists and belongs to another user, so this
    program never chmods, empties, or removes it; it simply writes
    its own file inside it.
    """
    entry = build_entry()
    if not os.path.isdir(directory):
        os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, filename)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
        handle.write("\n")
    return path


def main():
    """Entry point: write the excuse, report nothing, exit cleanly."""
    try:
        write_entry()
    except (OSError, TypeError, ValueError) as error:
        print("could not write entry: %s" % error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
