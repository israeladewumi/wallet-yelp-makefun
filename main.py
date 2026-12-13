"""Wallet Yelp entry for the make.fun one-line review bounty.

One line, 199 characters at most: a worn-out wallet gives a
Yelp-style review of the owner who keeps emptying it, with
star-rating energy and the specifics only a wallet would know.

Draft rationale (v2, after R1 ranked the v1 line 2646/4450):
the v1 line stacked three familiar beats — impulse buy,
forgotten subscription, blamed for being empty — and landed
midfield. The Human-mini lesson says one sharp mechanism
with a turn beats a crowded list, so v2 is built on a single
physical device only a wallet could report: the $20 emergency
note hidden inside the reviewer, which has survived zero
Fridays because the last "emergency" was $17.25 of tacos when
the queue was short. Setup, concrete incident, then the fond
two-beat close: "I love the boy. I fear Fridays."

Gate: sixteen fresh single-mechanism candidates and the
standing v1 line were scored per criterion in kit order
(Yelp wallet review with star energy, joke lands, tired
first-person voice, specificity, fresh warm angle). The
winner scored 24/25 on the dev pass against the standing
line's 20/25 (+4) and 19/25 in a held-out reversed-order
harsher re-grade against 15/25 (+4), topping the field in
both passes, so it replaces v1 for round 2. Record:
wallet-yelp-gate-0905-dec13.md.

Weakest leg, honestly: criterion 1. Beyond "2 stars" there
is no explicit Yelp phrase and no forgotten subscription;
the specific spend is an impulse buy only. Rivals with a
named subscription scored higher there and lost on joke and
freshness. The bet, per the R1 evidence, is that one sharp
mechanism beats the checklist that ranked 2646/4450.

The program is deterministic, uses only the standard library,
writes exactly one pinned line to /output/entry.txt with no
trailing newline, and reads the file back to verify the bytes.
"""

import os
import sys

ENTRY = (
    "2 stars. The $20 emergency note he hides in me has "
    "survived zero Fridays. Last emergency: $17.25 of tacos "
    "because the queue was short. I am his snack accomplice. "
    "I love the boy. I fear Fridays."
)

OUTPUT_PATH = "/output/entry.txt"
PINNED_LENGTH = 193

REQUIRED_PHRASES = (
    "2 stars. The $20 emergency note he hides in me",
    "has survived zero Fridays.",
    "Last emergency: $17.25 of tacos",
    "because the queue was short.",
    "I am his snack accomplice. I love the boy. I fear Fridays.",
)


def validate(text):
    """Check every format rule the bounty entry must satisfy."""
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be between 1 and 199 characters")
    if len(text) != PINNED_LENGTH:
        raise ValueError("entry length is pinned at 193 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if text.count("$") != 2:
        raise ValueError("entry must name exactly two dollar amounts")
    try:
        text.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be plain ASCII") from exc
    position = -1
    for phrase in REQUIRED_PHRASES:
        found = text.find(phrase)
        if found == -1:
            raise ValueError("missing required phrase: " + phrase)
        if found <= position:
            raise ValueError("required phrases are out of order: " + phrase)
        position = found
    return text.encode("ascii")


def main():
    """Write the validated entry, then read it back byte for byte."""
    entry_bytes = validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(entry_bytes)
    with open(OUTPUT_PATH, "rb") as handle:
        read_back_bytes = handle.read()
    if read_back_bytes != entry_bytes:
        raise RuntimeError("read-back verification failed")
    if read_back_bytes.endswith(b"\n"):
        raise RuntimeError("output must not end with a newline")
    if len(read_back_bytes) != PINNED_LENGTH:
        raise RuntimeError("output byte count is not 193")
    return 0


if __name__ == "__main__":
    sys.exit(main())
