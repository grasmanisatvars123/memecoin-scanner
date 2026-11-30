# Paper trading: learning which coins are good (fake money, 3 accounts × EUR 100)

Goal (2026-11-30): take as many trades as possible to learn which coins are NOT rugs. Each account: 5% per trade, up to 10 open. Exits: stop -20% (moved to break-even after +10%), half at +50%, rest at 2x, 60-min time stop.

Updated 2026-11-30 17:18 UTC · night ends 00:00 UTC · start EUR 100 = 1.541 SOL each

| Account | Rules | Balance | Trades | Win rate | Open |
|---|---|---|---|---|---|
| **A All checks, buy now** | buys at the check, only coins passing ALL checks | **EUR 100.00** (1.541 SOL) | 0 | – | 0 |
| **B RugCheck only, buy now** | buys at the check, basic checks only | **EUR 99.52** (1.533 SOL) | 3 | 1/3 = 33% | 1 |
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
| 17:09 | [WIC](https://trade.padre.gg/trade/solana/SUjkdMrMuWBDymt5K58sqRBQzdxmnHdJQmsnQwa52ZR) | BUY NOW | failed: dev wallet has 1000+ transactions (serial launcher | $5.3k | – | open |
| 17:00 | [SI](https://trade.padre.gg/trade/solana/5HGD1W7Z5kShfbdCwuzxwaYz2eBAyKp9A5L8LxNHnU3Z) | BUY NOW | failed: dev wallet has 1000+ transactions (serial launcher | $3.4k | 17:08 break-even stop @ $3.4k | -4% (-0.0032 SOL) |
| 16:51 | [chris](https://trade.padre.gg/trade/solana/GGzVw3jEZPiyeNDfkCa3rjKm2zU4AXSdifFTcrANYBka) | BUY NOW | failed: dev wallet has 1000+ transactions (serial launcher | $5.1k | 16:58 stop @ $4.1k | -23% (-0.0182 SOL) |
| 16:30 | [Nothing](https://trade.padre.gg/trade/solana/476v6bpad6TLSUz2hRh1pWRnpx5f9sKCXxH7MRbzpump) | BUY NOW | failed: ticker already ran 2x before (not OG) | $13.2k | 16:34 50% out at +50% @ $19.8k; 16:54 break-even stop @ $13.2k | +20% (+0.0151 SOL) |

Lessons: none yet

## C Dip entries

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 16:30 | [Nothing](https://trade.padre.gg/trade/solana/476v6bpad6TLSUz2hRh1pWRnpx5f9sKCXxH7MRbzpump) | DIP40 | failed: ticker already ran 2x before (not OG) | $13.2k | 16:30 stop @ $10.6k | -23% (-0.0181 SOL) |

Lessons: none yet

- Earlier test **A Baseline**: 2 trades, 1 wins, balance 1.541 SOL
- Earlier test **B Quick scalp**: 2 trades, 1 wins, balance 1.541 SOL

## Watching for entries

- Nothing (final stretch, deep checks failed) – DIP40
- chris (final stretch, deep checks failed) – dead pool
- SI (final stretch, deep checks failed) – dead pool
- WIC (final stretch, deep checks failed) – waiting (drawdown 59%)
