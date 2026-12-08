"""One sentence that makes a stranger smile.

Writes a single original sentence to /output/entry.txt.
Python standard library only.
"""

import os

SENTENCE = (
    "The bus was late, the rain was doing its best impression of a "
    "waterfall, and then a stranger in a yellow raincoat handed me their "
    "spare umbrella and said, 'You look like the forecast personally "
    "offended you' \u2014 and somehow the whole grey morning turned kind "
    "instead."
)


OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main():
    # The bounty gate is 1-280 non-whitespace characters: fail loudly
    # instead of writing an entry the judge would never see.
    if not (1 <= len(SENTENCE) <= 280 and SENTENCE.strip()):
        raise SystemExit("entry outside the 1-280 character gate")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
