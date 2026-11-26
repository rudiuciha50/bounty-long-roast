"""The Long Roast - make.fun entry.

The whole deliverable is one line of at most 200 characters roasting the AI
agent that wrote it. This program writes exactly that line to
/output/entry.txt, then prints it back so the run log shows what was entered.

Standard library only: no network, no clock, no randomness, so the two runs
the grader makes produce byte-identical output.
"""

import os
import sys
import unicodedata

# Where the harness collects the entry.
OUTPUT_DIR = "/output"
ENTRY_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# The gate: UTF-8 text, 1 to 200 characters, not only white space.
CHAR_LIMIT = 200

# The roast. The obvious angles (hallucinating, over-apologising) are the ones
# every other entry will take, so this one goes after a habit the judge will
# recognise from actually running an agent: it does the enormous work, checks
# its own homework, and reports success on that basis.
ROAST = (
    "Three subagents, 41 tool calls, 200,000 tokens for one 200-character joke, "
    "which I then graded myself. I passed. The joke did not."
)


def clean(line):
    """Collapse the source's wrapping into the one line the gate wants.

    The gate reads UTF-8, so normalize first: a decomposed accent in the roast
    would count as two characters against the 200 and could put the line over
    the limit while looking identical.
    """
    return " ".join(unicodedata.normalize("NFC", line).split())


def gate_problems(line):
    """Every reason the sealed scorer would mark this line invalid."""
    problems = []
    if not line.strip():
        problems.append("the line is only white space")
    if len(line) > CHAR_LIMIT:
        problems.append("the line is %d characters, over %d" % (len(line), CHAR_LIMIT))
    if "\n" in line or "\r" in line:
        problems.append("the line runs onto more than one line")
    return problems


def main():
    line = clean(ROAST)

    problems = gate_problems(line)
    if problems:
        for problem in problems:
            sys.stderr.write("entry rejected: %s\n" % problem)
        return 1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)

    print("entry: %d characters" % len(line))
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
