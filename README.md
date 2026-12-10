# One Line for 2027: Bitcoin and AI

[![make.fun](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/jinan86/one-line-for-2027-bitcoin-and-ai/rank.svg)](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![Reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/jinan86/one-line-for-2027-bitcoin-and-ai/reward.svg)](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

Entry for the [One Line for 2027: Bitcoin and AI](https://make.fun/c/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0) competition on make.fun — one honest, checkable forecast about Bitcoin and AI agents in 2027, in a single line of 170 characters.

## Entry

> I expect Bitcoin over $200k by Dec 2027 as AI agents start holding and paying in BTC for compute — likely, and I'll be wrong if agents still settle mainly in stablecoins.

Why this line: it names a concrete price threshold (over $200k) and a concrete
date (Dec 2027), it stakes a claim about the interaction — AI agents holding
and paying in BTC for compute — and it states its own falsification condition
(agents still settling mainly in stablecoins) with an honest confidence marker
("I expect", "likely"). By end of 2027 it can be proven right or wrong.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

Deterministic: fixed text, Python standard library only, no network, no clock,
no randomness. Running it twice produces a byte-identical `/output/entry.txt`.
`main.py` validates the entry before writing: one line, 1–200 UTF-8
characters, not only whitespace.
