#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
an exact BTC/USD closing price for tomorrow plus the single catalyst behind
it. Pure Python standard library; no network, no input files.

Grounding (built 2026-12-10 ~08:52 WIB): BTC/USD live at ~$48,950
(Binance.US $48,947.13, Coinbase $48,966.41, Kraken last $48,955.30),
24h range $46,800-$51,078, after the early-December capitulation wick to
~$43,000. The call: dip buyers defend the $48,000 breakout and reclaim
the $50,000 round number tomorrow.
"""

import os

CALL = (
    "BTC closes tomorrow at $50,150 as dip buyers defend the $48,000 "
    "breakout and reclaim $50,000 after the $43,000 capitulation wick."
)


def main():
    text = CALL.strip()
    assert 1 <= len(text) <= 160, f"call is {len(text)} chars, must be 1-160"
    assert "\n" not in text and "\r" not in text, "call must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
