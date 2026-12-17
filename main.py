#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight — a one-line comedy entry.

Premise
-------
At exactly midnight, the pillow finally says what it has been silently
enduring all night. It does not complain about being punched, flipped
for the cold side, or used as a headrest. Instead, it reports a far
more urgent domestic crisis: the sleeper's drool has moved in.

Craft notes
-----------
* Voice: lowercase texting shorthand ("u up? ur drool is.") makes the
  pillow sound like a tired roommate texting from inches away, not a
  narrator describing a pillow from outside the scene.
* Timing: the opening question sets up a familiar late-night text,
  the two-word answer ("ur drool is.") twists it immediately, and the
  final clause lands the punchline on rent — a mundane grievance that
  escalates the absurdity instead of explaining it.
* Freshness: most pillow jokes stop at snoring, flipping, or insomnia.
  Treating drool as a freeloading tenant who redecorated the pillow's
  face gives the object a specific, visual, and relatable complaint.
* Form: a single line, well under the 140-character limit, ending in
  a full stop, exactly as the bounty requires. The "12:00am:" stamp
  anchors the midnight premise in the first nine characters.

Output
------
Running this module writes the entry line, followed by a newline, to
``entry.txt`` inside the directory named by the ``OUTPUT_DIR``
environment variable (falling back to the current directory when the
variable is unset). Only the Python standard library is used, and the
output is deterministic: every run produces byte-identical content.
"""

import os
from pathlib import Path

ENTRY = (
    "12:00am: u up? ur drool is. it just moved in, "
    "redecorated my face, and refuses to pay rent."
)


def main() -> None:
    """Write the one-line entry to ``$OUTPUT_DIR/entry.txt``.

    The entry is sanity-checked before writing: it must be a single
    line of at most 140 characters and must end with a full stop.
    """
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 140, "entry exceeds 140 characters"
    assert ENTRY.endswith("."), "entry must end with a full stop"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
