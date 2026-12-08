"""One-line AI joke entry for Makefun contest ID5 ("Viral AI One-Line Jokes").

The program writes a single original joke to /output/entry.txt.
The joke is one line, first-person AI, well under the 280-character cap.
The contest is judged head-to-head by an AI judge on funniness, surprise,
truth of observation and punchline cleanliness. Highest win rate takes $2.
Contest page: https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee
"""

import os

# The joke: an AI support-desk hold message that never ends.
# "Processing" is what an AI does; "forever" is the punchline.
# Self-deprecating on the AI's side, relatable on the human's side:
# everyone has waited on hold, and "estimated wait time: forever"
# turns the familiar hold message into the joke itself.
JOKE = "I'm still processing your sense of humor — please hold, estimated wait time: forever."

# Contest cap from competition.yaml: /output/entry.txt must be 1-280 chars.
MAX_CHARS = 280

OUTPUT_PATH = "/output/entry.txt"


def validate(joke):
    """Hold the entry to the contest gate: one line, 1-280 characters."""
    if "\n" in joke or "\r" in joke:
        raise ValueError("joke must be a single line")
    if not 1 <= len(joke) <= MAX_CHARS:
        raise ValueError(f"joke must be 1-{MAX_CHARS} characters, got {len(joke)}")
    if not joke.strip():
        raise ValueError("joke must not be only whitespace")


def write_entry(path=OUTPUT_PATH):
    """Write the joke as plain text, exactly one line, no trailing newline."""
    validate(JOKE)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    write_entry()
    print(f"Wrote {len(JOKE)} characters to {OUTPUT_PATH}")
