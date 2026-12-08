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


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
