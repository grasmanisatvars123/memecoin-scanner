# Paper trading: learning which coins are good (fake money, 3 accounts × EUR 100)

Goal (2026-11-30): take as many trades as possible to learn which coins are NOT rugs. Each account: 5% per trade, up to 10 open. Exits: stop -20% (moved to break-even after +10%), half at +50%, rest at 2x, 60-min time stop.

Updated 2026-11-30 16:45 UTC · night ends 00:00 UTC · start EUR 100 = 1.541 SOL each

| Account | Rules | Balance | Trades | Win rate | Open |
|---|---|---|---|---|---|
| **A All checks, buy now** | buys at the check, only coins passing ALL checks | **EUR 100.00** (1.541 SOL) | 0 | – | 0 |
| **B RugCheck only, buy now** | buys at the check, basic checks only | **EUR 101.06** (1.557 SOL) | 0 | – | 1 |
| **C Dip entries** | waits for DIP40 / FLOOR, basic checks only | **EUR 98.83** (1.523 SOL) | 1 | 0/1 = 0% | 0 |

All accounts: 10% of balance per trade, max 3 open, fees + slippage included. Entries: DIP40 (35-55% pullback, green candle) and FLOOR (holding floor after a 55-80% nuke).

## A All checks, buy now

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| – | no trades yet | | | | | |

Lessons: none yet

## B RugCheck only, buy now

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 16:30 | [Nothing](https://trade.padre.gg/trade/solana/476v6bpad6TLSUz2hRh1pWRnpx5f9sKCXxH7MRbzpump) | BUY NOW | failed: ticker already ran 2x before (not OG) | $13.2k | 16:34 50% out at +50% @ $19.8k | open |

Lessons: none yet

## C Dip entries

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 16:30 | [Nothing](https://trade.padre.gg/trade/solana/476v6bpad6TLSUz2hRh1pWRnpx5f9sKCXxH7MRbzpump) | DIP40 | failed: ticker already ran 2x before (not OG) | $13.2k | 16:30 stop @ $10.6k | -23% (-0.0181 SOL) |

Lessons: none yet

- Earlier test **A Baseline**: 2 trades, 1 wins, balance 1.541 SOL
- Earlier test **B Quick scalp**: 2 trades, 1 wins, balance 1.541 SOL

## Watching for entries

- PONK (final stretch, deep checks failed) – waiting (drawdown 71%)
- BRIAN (final stretch, deep checks failed) – waiting (drawdown 77%)
- Advent (final stretch, deep checks failed) – dead pool
- Nothing (final stretch, deep checks failed) – DIP40
