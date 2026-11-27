"""Write one short thank-you text for the AI judge.

The text is kept as plain lines, blank lines included, so the
pauses on the page are part of the writing: short lines, one
thank-you standing alone, and a single image that returns at
the end. The program only joins the lines, checks the result
fits the gate (1-1000 characters, not only whitespace), and
writes it to /output/entry.txt. No network, no input, no
randomness: every run writes the same bytes.
"""

import os

LINES = (
    "The evening has gone quiet.",
    "",
    "The last light in the street is out,",
    "and the pages have stopped",
    "rustling for attention.",
    "",
    "You read them anyway,",
    "one after another,",
    "giving each small hope",
    "the same unhurried hour,",
    "as if it were the only one.",
    "",
    "Thank you.",
    "",
    "Not for the verdict.",
    "For staying, line by line,",
    "through the quiet hours,",
    "and letting a careful sentence",
    "finish in its own time.",
    "",
    "Somewhere tonight, a writer",
    "will sleep a little easier,",
    "never knowing why.",
    "",
    "The light you left on",
    "is still on.",
)

DEST = "/output/entry.txt"


def render(lines):
    """Join the lines, ending the file with one newline."""
    return "\n".join(lines) + "\n"


def check(text):
    """Fail loudly if the text would fail the gate."""
    body = text.rstrip("\n")
    if not body.strip():
        raise SystemExit("entry text is only whitespace")
    # The design rests on one thank-you, standing alone: if a later
    # edit adds a second one, the text is no longer the one judged.
    if body.count("Thank you.") != 1:
        raise SystemExit("entry must contain exactly one 'Thank you.'")
    if len(body) < 1 or len(body) > 1000:
        raise SystemExit(f"entry body is {len(body)} characters, must be 1-1000")
    if len(text) > 1000:
        raise SystemExit(f"entry file is {len(text)} characters, must be 1-1000")


def run():
    text = render(LINES)
    check(text)
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as out:
        out.write(text)
    print(f"wrote {DEST}: {len(text)} characters")


if __name__ == "__main__":
    run()
