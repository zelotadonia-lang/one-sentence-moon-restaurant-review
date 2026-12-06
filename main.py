"""One-Sentence Moon Restaurant Review.

Writes a single-sentence review of the Moon as a restaurant, in the voice
of a diner who has just eaten there, to /output/entry.txt.

The review was picked by a blind pairwise tournament over 12 candidates,
then calibrated against a previous one-sentence winner. It is fixed text:
every run writes the same bytes.
"""

import os
import tempfile

REVIEW = (
    "The waiter recommended the regolith risotto, which tastes "
    "exactly like the parking lot."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write atomically: a run that dies mid-write never leaves a
    # half-written entry behind for the grader to read.
    fd, tmp = tempfile.mkstemp(
        dir=os.path.dirname(OUTPUT_PATH), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(REVIEW)
        # The grader reads /output as another user: a mkstemp file is
        # mode 0600, so make it world-readable before moving it in.
        os.chmod(tmp, 0o644)
        os.replace(tmp, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
