# Paper trading: learning which coins are good (fake money, 3 accounts × EUR 100)

Goal (2026-11-30): take as many trades as possible to learn which coins are NOT rugs. Each account: 5% per trade, up to 10 open. Exits: stop -20% (moved to break-even after +10%), half at +50%, rest at 2x, 60-min time stop.

Updated 2026-11-30 18:01 UTC · night ends 00:00 UTC · start EUR 100 = 1.541 SOL each

| Account | Rules | Balance | Trades | Win rate | Open |
|---|---|---|---|---|---|
| **A All checks, buy now** | buys at the check, only coins passing ALL checks | **EUR 100.00** (1.541 SOL) | 0 | – | 0 |
| **B RugCheck only, buy now** | buys at the check, basic checks only | **EUR 99.85** (1.539 SOL) | 7 | 3/7 = 43% | 0 |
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
| 17:54 | [ANIMAL](https://trade.padre.gg/trade/solana/GjnkTkki55i5cYrMT1g6u525n8Fm8sevMpNj9rC11Dn6) | BUY NOW | failed: dev wallet has 1000+ transactions (serial launcher | $7.9k | 17:56 50% out at +50% @ $11.9k; 17:57 break-even stop @ $7.9k | +20% (+0.0156 SOL) |
| 17:50 | [McFlurry](https://trade.padre.gg/trade/solana/ALm6Zj57W6MTQB3DzcdkFD1rdRVHsp7vDfAY7Xs7WwNu) | BUY NOW | failed: dev wallet has 1000+ transactions (serial launcher | $11.1k | 17:51 stop @ $8.9k | -23% (-0.0186 SOL) |
| 17:50 | [PQC](https://trade.padre.gg/trade/solana/AYDbu4oEVpw4m4anwHaK4ybdzC9cnb9tznsKiZkN23QU) | BUY NOW | failed: ticker already ran 2x before (not OG) | $29.6k | 17:51 gap through stop @ $13.5k | -56% (-0.0449 SOL) |
| 17:09 | [WIC](https://trade.padre.gg/trade/solana/SUjkdMrMuWBDymt5K58sqRBQzdxmnHdJQmsnQwa52ZR) | BUY NOW | failed: dev wallet has 1000+ transactions (serial launcher | $5.3k | 17:24 50% out at +50% @ $8.0k; 17:32 target 2x @ $10.7k | +68% (+0.0519 SOL) |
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

- chris (final stretch, deep checks failed) – dead pool
- SI (final stretch, deep checks failed) – dead pool
- WIC (final stretch, deep checks failed) – waiting (drawdown 67%)
- PQC (final stretch, deep checks failed) – waiting (drawdown 90%)
- McFlurry (final stretch, deep checks failed) – waiting (drawdown 61%)
- ANIMAL (final stretch, deep checks failed) – waiting (drawdown 82%)
