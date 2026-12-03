"""The One Percent Excuse — make.fun entry (program/v1).

Writes exactly one line to /output/entry.txt: the excuse a laptop gives
as it dies at 1% battery.

The joke: the laptop is a petty, exhausted servant. It has spent the day
watching its owner keep forty-seven tabs open with the charger sitting an
arm's length away, and now, at 1%, it starts blaming the owner for picking
this exact moment — and dies mid-sentence, before it can finish the
accusation. The cutoff IS the punchline: the excuse never gets finished
because the battery does.
"""

import os

# The laptop speaks in first person, names one concrete detail (47 tabs,
# charger within reach), and is cut off mid-sentence by its own death.
# Revised: lead with the battery itself ("One percent left") so the dying
# is the first thing the line says, and use an em dash before the final
# accusation for a harder beat right before the cutoff.
LINE = "One percent left, forty-seven tabs open, charger an arm's length away \u2014 and you picked this exact moment to\u2014"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError("entry line must be 1-200 characters, got %d" % len(line))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # The grader collects outputs as another user: world-readable file.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
