"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Writes the formula to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
and prints it. Stdlib only; no network, no files read.

The formula packs the four judged elements into the 280-char gate:
hook template (first 2 seconds), caption system, retention beat map
applied to "I Let My AI Farm a Testnet While I Slept", tool chain,
and how the three locks carry across a series.
"""

import os

ENTRY = (
    'HOOK 0-2s: 6am alarm "AI earned while I slept" voice "It moved." '
    "CAPS: word-by-word bold, yellow $, low-center. "
    "BEATS: 0-5 alarm+balance; 5-15 2:00/3:30/5:00; 15-22 failure; "
    '22-30 balance, loop "Tomorrow: sell?" '
    "TOOLS: CapCut+ElevenLabs, 9:16. "
    "SERIES: same locks, new fail daily."
)


def main():
    # Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 280 chars.
    assert 1 <= len(ENTRY) <= 280, "entry outside 1-280 char gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
