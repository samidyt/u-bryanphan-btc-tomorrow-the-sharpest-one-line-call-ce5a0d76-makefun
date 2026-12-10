#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single sentence to /output/entry.txt: an exact BTC/USD closing
price for tomorrow (Friday 11 December 2026) and the one macro catalyst
that gets it there.

Grounding, as of Thursday 10 December 2026 (~08:10 WIB):
  * BTC trades around $50,200, having reclaimed $50,000 after the Fed
    raised rates 25bp to 4.25% on 9 December; the 9 December daily close
    was about $49,300-$50,300 with an intraday high near $51,100.
  * The November US CPI print lands today, Thursday 10 December, 08:30 ET
    (20:30 WIB), consensus ~3.7% YoY with a headline monthly decline of
    about 0.1% expected. A soft print extends the post-Fed risk rally.
  * Immediate resistance sits near $50,680; support near $48,000.

Call: a soft November CPI keeps risk-on momentum running, BTC punches
straight through the $50,680 resistance and closes Friday at $52,000.
"""

import os

CALL = (
    "BTC closes Friday at $52,000 as today's soft November CPI print "
    "extends the post-Fed rally straight through the $50,680 resistance."
)


def main() -> None:
    text = CALL.strip()
    assert text, "call must not be empty"
    assert len(text) <= 160, f"call is {len(text)} chars, over the 160 cap"
    assert "\n" not in text, "call must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
