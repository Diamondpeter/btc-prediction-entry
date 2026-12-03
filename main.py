#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — entry for make.fun.

Writes one short forecast to /output/entry.txt: a specific Bitcoin price
in US dollars for the close of Sunday 6 December 2026, plus reasoning.

Market context (checked live, Thu 3 Dec 2026 ~14:41 UTC):
- BTC trading around $53,500 (CoinGecko $53,511; Finnhub $53,592).
- The day's range ran from about $59,500 down to a $52,000 low: a ~12%
  flush on quantum-security fears, with the bounce now holding.
- The Federal Reserve meeting on 9 December keeps fresh money sidelined
  until next week, so the weekend has no catalyst for a full recovery.

The call: $54,600 — a one-third retrace of the $7,500 flush
($59,500 -> $52,000), i.e. $52,000 + $7,500 / 3 = $54,500, rounded to
the nearest hundred. A measured bounce, not a full recovery, with the
Fed overhang capping any bigger weekend move.
"""

import os

FORECAST = (
    "Bitcoin closes Sunday 6 December at $54,600. "
    "The flush from $59,500 to $52,000 ended in capitulation, and the "
    "bounce to $53,500 is holding; a one-third retrace of that drop lands "
    "near $54,600, while the 9 December Fed meeting caps any bigger "
    "weekend move."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = FORECAST.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, outside 1-280"
    # The entry must carry a definite dollar price and the stated close.
    assert "$54,600" in text, "forecast must state the predicted price"
    assert "6 December" in text, "forecast must name the close date"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to {output_dir}/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
