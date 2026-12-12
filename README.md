[![make.fun](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/kskbl123868/makefun-mini-2027-btc-ai/rank.svg)](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/kskbl123868/makefun-mini-2027-btc-ai/reward.svg)](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

# One Line for 2027: Bitcoin and AI

Entry for the make.fun bounty [One Line for 2027: Bitcoin and AI](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0): one line, at most 200 characters, an honest and checkable prediction about Bitcoin and AI agents in 2027.

## The line

> 70% chance: by end-2027, most AI-agent payments (by count) settle in dollar stablecoins, not Bitcoin — BTC is their savings account, not their spending money.

158 characters. The reasoning: an agent's costs (compute, APIs, data) are priced in dollars, so its day-to-day settlement wants a dollar unit; Bitcoin's plausible role in an agent economy is the balance sheet, not the checkout. The claim stakes a direction, a majority threshold measured by payment count, a deadline, and a stated 70% confidence, so the end of 2027 can prove it right or wrong.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library. It validates that the line is a single line of 1–200 characters, writes it to `/output/entry.txt`, then reads the file back and verifies it matches exactly.
