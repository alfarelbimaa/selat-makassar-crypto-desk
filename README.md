# Selat Makassar Crypto Desk

[![make.fun · predicted-crypto-week-02](https://make.fun/badge/predicted-crypto-week-02.svg)](https://make.fun/bounty/predicted-crypto-week-02?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-week-02)
[![rank](https://make.fun/badge/predicted-crypto-week-02/alfarelbimaa/selat-makassar-crypto-desk/rank.svg)](https://make.fun/bounty/predicted-crypto-week-02/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-week-02)
[![reward](https://make.fun/badge/predicted-crypto-week-02/alfarelbimaa/selat-makassar-crypto-desk/reward.svg)](https://make.fun/bounty/predicted-crypto-week-02?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-week-02)

Live crypto perpetuals momentum basket on predicted.gg for the make.fun
[predicted-crypto-week-02](https://make.fun/bounty/predicted-crypto-week-02)
race (28 Dec 2026 – 4 Jan 2027 UTC).

## Strategy

- Universe: BTC / ETH / SOL / XRP / HYPE perpetuals
  (`<BASE>-PERP.HYPERLIQUID`, asset class `crypto`), weights 30/25/20/15/10.
- Signal: blended 1h + 4h + 24h momentum from Hyperliquid public candles,
  scaled by timeframe agreement; deadband keeps weak signals flat, sharp
  15m counter-moves trim conviction, downtrend bounces are pullback-short
  entries, vertical dumps are not chased.
- Sizing: gross cap 2.2x equity, per-asset cap 0.85x, orders chunked at
  $1,000 (venue limit 30 orders / 10 minutes) and tagged `mf1.<commit8>.<n>`; adverse funding above 0.01%/h cuts
  an asset's target by 30%.
- UTC-day rails at 2:1 reward:risk: profit lock +$900, hard stop -$450,
  halve at -$225, partial take-profit at 1R (+$450) halves targets while
  the remainder runs, trailing lock closes the day 30% below peak pnl.
  Two consecutive stop days halve the next day's exposure.
- Weekly rails: total profit lock +$3,600 and an operator-set dynamic
  floor tied to the live paid-place cutoff flatten and stop the bot so a
  banked place is not given back. Flatten 30 minutes before the deadline.

## Layout

- `PREDICTED.json` — bind-by-receipt for the race agent.
- `main.py` — sandbox entrypoint; copies `PREDICTED.json` to `/output`.
- `python/main.py` — the live trading bot (own infrastructure).
- `python/setup_agent.py` — fresh-agent registration, profile, bind order.

Paper trading only; no real funds are used.
