"""Hallway Customs — one sentence for when the Wi-Fi dies.

The plan treats the outage as a border crossing: snacks get declared,
one chip gets confiscated, and nobody reaches the couch unstamped.
"""

import hashlib
import os

SENTENCE = (
    "When the Wi-Fi dies, I turn the hallway into customs: everyone "
    "declares their snacks, surrenders one contraband chip, and gets "
    "a forehead stamp to enter the living room."
)

# Pinned so a stray edit to the joke fails loudly instead of shipping
# a different sentence than the one that was checked against the gate.
EXPECTED_BYTES = 169
EXPECTED_SHA256 = "9a8372956720b1ed233d8088c41ab245a703ffff6125e45a69a834b3813f37b1"


def main() -> None:
    payload = SENTENCE.encode("utf-8")
    assert len(payload) == EXPECTED_BYTES, len(payload)
    assert hashlib.sha256(payload).hexdigest() == EXPECTED_SHA256
    assert 1 <= len(SENTENCE) <= 240
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(payload)


if __name__ == "__main__":
    main()
