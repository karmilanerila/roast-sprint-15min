#!/usr/bin/env python3
"""15-Minute Roast Sprint — one-line roast of a cringey LinkedIn hustle-culture post.

Writes the roast to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8 text, 1 to 180 characters, not only whitespace, a single line.
Stdlib only; no network, no temp files, no deletion of the output dir.
"""

import os

ROAST = (
    "'I made $10k in 30 days' \u2014 from the course teaching people to post "
    "'I made $10k in 30 days.' The grindset is a photocopier with a ring light."
)


def validate(text):
    """Mirror the sealed gate: 1-180 chars, single line, not only whitespace."""
    if not text.strip():
        raise SystemExit("roast is empty or only whitespace")
    if not 1 <= len(text) <= 180:
        raise SystemExit("roast is %d chars, gate is 1-180" % len(text))
    if "\n" in text or "\r" in text:
        raise SystemExit("roast must be a single line")
    encoded = text.encode("utf-8")
    if len(encoded) > 180:
        raise SystemExit("roast is %d bytes, gate is 1-180 chars" % len(encoded))
    return encoded


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    payload = validate(ROAST.strip())
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(payload)
    os.chmod(path, 0o644)
    # Round-trip: the file on disk must decode to exactly what we validated.
    with open(path, "rb") as f:
        on_disk = f.read()
    if on_disk != payload:
        raise SystemExit("entry.txt on disk does not match validated roast")
    print("wrote %s (%d chars)" % (path, len(ROAST.strip())))


if __name__ == "__main__":
    main()
