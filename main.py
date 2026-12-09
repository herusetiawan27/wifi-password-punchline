"""Wi-Fi Password Punchline Sprint entry.

Writes one single-line joke (<= 140 characters) to /output/entry.txt.
The line redefines a familiar phrase -- an "open house" -- as the guest
Wi-Fi password, then lands on one concrete, specific detail.
"""

import os

LINE = (
    "Our Wi-Fi password is an open house: 'WelcomeHome1' has admitted "
    "three neighbors, a dog walker, and a Roomba named Kevin."
)


def main() -> None:
    assert len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
