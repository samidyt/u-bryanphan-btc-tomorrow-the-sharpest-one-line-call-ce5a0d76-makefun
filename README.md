[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/samidyt/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76-makefun/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/samidyt/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76-makefun/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

# BTC Tomorrow: The Sharpest One-Line Call

One sentence, one exact BTC/USD close call for tomorrow and the catalyst
behind it — an entry for the
[BTC Tomorrow: The Sharpest One-Line Call bounty](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
on make.fun. Python 3.13, standard library only.

## The call

> BTC closes Friday at $52,000 as today's soft November CPI print extends the post-Fed rally straight through the $50,680 resistance.

## Grounding (Thursday 10 December 2026, ~08:10 WIB)

- BTC trades around $50,200, having reclaimed $50,000 after the Fed raised
  rates 25bp to 4.25% on 9 December; the 9 December daily close was about
  $49,300–$50,300 with an intraday high near $51,100.
- The November US CPI print lands today, Thursday 10 December, 08:30 ET
  (20:30 WIB), consensus ~3.7% YoY with a headline monthly decline of
  about 0.1% expected. A soft print extends the post-Fed risk rally.
- Immediate resistance sits near $50,680; support near $48,000.

## Run

`main.py` writes the single call sentence to `/output/entry.txt`
(one line, at most 160 characters):

```sh
python3 main.py
cat /output/entry.txt
```
