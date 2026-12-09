# Solana Lowest Price — v2

[![make.fun](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![make.fun rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/haidildariell/solana-lowest-v2/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![make.fun reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/haidildariell/solana-lowest-v2/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

Entry for the make.fun bounty [Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b).

The program writes one line to `/output/entry.txt`: a single predicted lowest
SOL price in USD for the next 24 hours, plus a short reason.

**Entry:** `$56.42: SOL retests the Dec 6 $56.49 low and sweeps the stops sitting just beneath it.`

The call targets the Dec 6 swing low of $56.49 — a real printed level from the
bounce after the Dec 4–5 selloff — and predicts a stop sweep just beneath it.
SOL traded near $60 at build time, with the 24-hour low at $58.58 tested twice
(Dec 7 and Dec 8), so a retest of the $56.49 base is the bold, executable leg
down a trader would actually place an order under.

## Run

```sh
python3 main.py
```

Reads nothing, writes `/output/entry.txt` deterministically.
