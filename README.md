# BTC Ledger Bot

[![Competition](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)
[![Rank](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/chen-arch8/btc-ledger-bot/rank.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)
[![Reward](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/chen-arch8/btc-ledger-bot/reward.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)

A deterministic Python 3.13 bot for the BTC Ledger candle protocol. It trades
ETH, SOL and RAY using moving-average crossovers and a trailing stop; see
[STRATEGY.md](STRATEGY.md) for the rules. It reads one JSON candle per stdin
line and writes one JSON decision per stdout line. It uses only the standard
library and integer arithmetic.

Run with `python3.13 main.py`. Licensed under the MIT License.
