"""The unsent text message entry.

A single sentence built around one concrete object — a wrench with
a handwritten label — because the ache of an unsent text usually
hides inside an ordinary moment: fixing something, wanting to brag,
and realizing the person you would have called is the message itself.
"""

import os

MESSAGE = (
    "Hey Dad, I fixed the sink today with the wrench you labeled "
    "'good one' and I stood there holding it for a minute because "
    "I didn't know who to call to brag to."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as out:
        out.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
