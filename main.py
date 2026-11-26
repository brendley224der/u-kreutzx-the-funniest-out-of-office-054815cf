"""The Funniest Out-of-Office — make.fun entry.

Writes a single line of out-of-office auto-reply text to
/output/entry.txt. Pure standard library only.

The joke, revised: the sender has not handed their inbox to a colleague
but to a total stranger hired off the internet — and the stranger is
already better at the job than they are. The twist lands in the last
clause, and every word earns its place.
"""

import os

# One line, 140 characters or fewer.
LINE = (
    "I'm out until Monday. My inbox is being handled by Gary, "
    "a stranger I hired off the internet, who is already better "
    "at my job than I am."
)


def build_line() -> str:
    """Return the entry text, enforcing the gate's shape rules."""
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"line is {len(text)} chars, must be 1-140")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not be only white space")
    return text


def main() -> None:
    text = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
