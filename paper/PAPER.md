# Paper trading: learning which coins are good (fake money, 3 accounts × EUR 100)

Goal (2026-11-30): take as many trades as possible to learn which coins are NOT rugs. Each account: 5% per trade, up to 10 open. Exits: stop -20% (moved to break-even after +10%), half at +50%, rest at 2x, 60-min time stop.

Updated 2026-12-03 23:45 UTC · paper test runs until 2026-12-14 00:00 UTC · start EUR 100 = 1.541 SOL each

| Account | Rules | Balance | Trades | Win rate | Open |
|---|---|---|---|---|---|
| **M2 15+ buyers + money in** | 5% per trade, , basic checks only | **EUR 102.75** (1.583 SOL) | 28 | 15/28 = 54% | 2 |

A, B, C, E: 5% of balance per trade, up to 10 open. D: 15% of balance per trade, up to 3 open (the fixed 0.5 SOL version is archived below). Hard flag = bundle / insiders / dumped / rug signs. Soft flag = serial dev, ticker rerun, DEX paid, same SOL balance, KOL wallets, few holders. Fees + slippage included. C's entries: DIP40 (35-55% pullback, green candle) and FLOOR (floor after a 55-80% nuke).

## M2 15+ buyers + money in

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 23:41 | [hope](https://trade.padre.gg/trade/solana/7ci5TAxFHDWfJemQWsdFKuZybNddCZMFWLt92kWCpump) | LIVE +15s | failed: 11 wallets bought in the launch block (bundle) | $15.3k | – | open |
| 23:07 | [BUFFVAULT](https://trade.padre.gg/trade/solana/AXprSUbByX6KNqa647ugbyRoYnaKCYKJHtCYL1mwpump) | LIVE +15s | failed: a holder has 4.7%; top 10 hold 33% | $31.1k | – | open |
| 23:32 | [FIGHT](https://trade.padre.gg/trade/solana/Fgt84pbtLod74CLunYkDuLcfnaw9czgf84mA3NrCpump) | LIVE +15s | failed: dev holds 10.2%; a holder has 14.4%; top 10 hold 4 | $26.6k | 23:43:47 target +60% (live) @ $42.5k | +56% (+0.0423 SOL) |
| 23:32 | [if](https://trade.padre.gg/trade/solana/ATuWye4upRvNBUmF5KM9CpMGrNKTgVbcXq8FeFHupump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $35.1k | 23:38:44 target +60% (live) @ $56.2k | +56% (+0.0423 SOL) |
| 23:15 | [QLESS](https://trade.padre.gg/trade/solana/7btVUeGQPnyLwFNkEpb7iiRffK9iXcmNGrmK5HKNpump) | LIVE +15s | failed: dev holds 78.1%; a holder has 6.1%; only 53 holder | $273.7k | 23:27:13 target +60% (live) @ $437.9k | +56% (+0.0422 SOL) |
| 23:08 | [SI](https://trade.padre.gg/trade/solana/9UXw3sXsMBjrwZXbNLaa76tqqCNfkFDTDkvATxuJpump) | LIVE +15s | failed: a holder has 7.5%; top 10 hold 35% | $21.7k | 23:09 target +60% @ $34.6k | +53% (+0.0411 SOL) |
| 23:19 | [SQL](https://trade.padre.gg/trade/solana/FnDuXhz3dhFRKvjXWWB2QrFY2o91rZnfq38JCbSQLANA) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $3.7k | 23:19:54 stop (live) @ $1.8k | -53% (-0.0385 SOL) |
| 22:52 | [Tinfoil](https://trade.padre.gg/trade/solana/ArFtgnMitw7zpQhSVuNhRueCPAiy7bpbNsQmoRDMpump) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle) | $8.4k | 23:14:57 stop (live) @ $4.1k | -54% (-0.0445 SOL) |
| 23:11 | [MAGICCAT](https://trade.padre.gg/trade/solana/CMdDuTRwynVakfFRekHS5Ecu1X6UCnUhqX9MuHh5pump) | LIVE +15s | failed: dev holds 11.2%; a holder has 6.5%; top 10 hold 41 | $14.6k | 23:14:36 stop (live) @ $7.0k | -53% (-0.0411 SOL) |
| 22:59 | [SELLCANO](https://trade.padre.gg/trade/solana/D5E6Ve1SGvpBpAt14y4ys8iXHerjKtiYYiQjfp9tpump) | LIVE +15s | failed: a holder has 10.6%; top 10 hold 39%; 9 insider-net | $30.5k | 23:07:25 stop (live) @ $14.7k | -53% (-0.0419 SOL) |
| 22:51 | [SI](https://trade.padre.gg/trade/solana/6V1A7vpT5ZD7Jv7AeSGsWQvKpLBvxboBXDckz2aqpump) | LIVE +15s | failed: a holder has 7.1%; top 10 hold 40% | $38.9k | 22:57:25 gap through stop (live) @ $2.5k | -94% (-0.0758 SOL) |
| 22:44 | [MAGICCAT](https://trade.padre.gg/trade/solana/2QBibKuQxZd2ekEeTnEQWpsUMXhUbprtJA5GvmjApump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $29.1k | 22:51:54 target +60% (live) @ $46.6k | +56% (+0.0443 SOL) |
| 22:41 | [WORSE](https://trade.padre.gg/trade/solana/GvLRoNNDpR5D8BnQtbJEQgYuqj46hPa9hD6RxFndpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $18.1k | 22:45:37 target +60% (live) @ $29.0k | +56% (+0.0431 SOL) |
| 22:40 | [WORSE](https://trade.padre.gg/trade/solana/7nrMnNUatrnxP86jh7cUW74RV9S4k1KSyWTevjJtpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $51.0k | 22:43:15 target +60% (live) @ $81.5k | +56% (+0.0431 SOL) |
| 22:32 | [PQL](https://trade.padre.gg/trade/solana/5kzMYps1QqG8mxEZNG5AM7sn1HYAedcdvLjPvwH5pump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle) | $7.5k | 22:35:19 stop (live) @ $3.6k | -53% (-0.0414 SOL) |
| 22:09 | [ELON](https://trade.padre.gg/trade/solana/23TD9AQSZfjGwwQgoCjF6tqUouDDEYGqCTMgao2npump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $30.0k | 22:18:12 target +60% (live) @ $47.9k | +56% (+0.0430 SOL) |
| 21:49 | [RSABOSS](https://trade.padre.gg/trade/solana/998Tg16WQRimYXs5s7VevAUAJBJ2j8TJJkg2LyqJpump) | LIVE +15s | failed: a holder has 7.4%; top 10 hold 47% | $29.4k | 22:02:34 target +60% (live) @ $47.0k | +56% (+0.0407 SOL) |
| 21:58 | [QCOIN](https://trade.padre.gg/trade/solana/EZ7te6HMyT2SfirjjvoeEgmFenFKvjQxWRwr8DUzpump) | LIVE +15s | failed: 10 insider-network wallets | $21.1k | 22:00:51 stop (live) @ $10.2k | -54% (-0.0410 SOL) |
| 21:48 | [BULLISH](https://trade.padre.gg/trade/solana/HqbUu8RXuS3zDQwdNGJMEEyyoK6ooJoi82SyoDPJpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $26.6k | 21:53:22 target +60% (live) @ $42.5k | +56% (+0.0407 SOL) |
| 21:48 | [RETARDMAXXING](https://trade.padre.gg/trade/solana/4KapidyJjA2tqeP1sh1ftSrEQtErtLLJJqXWP686pump) | LIVE +15s | failed: a holder has 4.0%; 10 insider-network wallets | $28.7k | 21:50:24 target +60% (live) @ $45.9k | +56% (+0.0407 SOL) |
| 21:44 | [2F1D](https://trade.padre.gg/trade/solana/2f1dJYq55v4eaPUFU9zcfS8473LsuBx4TEgrzysULhJv) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle) | $12.4k | 21:47:18 stop (live) @ $6.0k | -54% (-0.0399 SOL) |
| 21:19 | [HEAROOR](https://trade.padre.gg/trade/solana/6hGjpHrLKF6SpbqZwRXP4nqeMLt7519CSrhW1KAJpump) | LIVE +15s | failed: a holder has 6.2%; top 10 hold 41% | $30.8k | 21:21:32 stop (live) @ $14.5k | -54% (-0.0412 SOL) |
| 21:12 | [DELL](https://trade.padre.gg/trade/solana/85hrTH5tPvGx19zGUznr6EyZJZC5banKp2Ax4t76pump) | LIVE +15s | failed: a holder has 8.0%; top 10 hold 38% | $20.9k | 21:15:29 gap through stop (live) @ $9.1k | -58% (-0.0453 SOL) |
| 21:05 | [PqSC](https://trade.padre.gg/trade/solana/HAid3YxhGS6tLgvSWQyVRiyA1jrz1H47PUaVnLtHpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $49.9k | 21:10:39 stop (live) @ $23.6k | -54% (-0.0436 SOL) |
| 20:44 | [Lucy](https://trade.padre.gg/trade/solana/J3YGucjN813yWeCER9FNKZhy8yLstFhitMn8CbAgpump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle); Rug | $13.4k | 20:56:18 stop (live) @ $6.4k | -54% (-0.0427 SOL) |
| 20:52 | [PQS](https://trade.padre.gg/trade/solana/3Fy1Knj7uppPGQRUWxQeZdTHSH3uWT1K9X6BnWrPpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $320.1k | 20:52:02 gap through stop (live) @ $102.3k | -69% (-0.0591 SOL) |
| 20:44 | [QSOL](https://trade.padre.gg/trade/solana/3eJnqLAhnDXzt8dowTKuDzoUfPRsL5mUgt43eqZHpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $20.8k | 20:49:45 target +60% (live) @ $33.2k | +56% (+0.0446 SOL) |
| 20:34 | [QPAD](https://trade.padre.gg/trade/solana/8GG8S9iVQtjSzTjzNNjq72pKwTkfj19swVf7AiNHpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $28.9k | 20:48:12 target +60% (live) @ $46.3k | +56% (+0.0447 SOL) |
| 20:28 | [JH-Hearing](https://trade.padre.gg/trade/solana/148WULbiLkgMj5Jufs6FhN47x2APMRwzPE86aiZkpump) | LIVE +15s | failed: a holder has 5.4%; top 10 hold 33% | $26.5k | 20:45:35 target +60% (live) @ $42.4k | +56% (+0.0434 SOL) |
| 20:28 | [ClownFlare](https://trade.padre.gg/trade/solana/US89L73nrFbfssorTF8Yon9ZxKh5dzBY1WSwgMopump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $25.0k | 20:33:13 target +60% (live) @ $40.0k | +56% (+0.0434 SOL) |

Lessons: none yet

- Earlier test **A Baseline**: 2 trades, 1 wins, balance 1.541 SOL
- Earlier test **B Quick scalp**: 2 trades, 1 wins, balance 1.541 SOL
- Earlier test **D Setuh size (0.5 SOL)**: 2 trades, 0 wins, balance 1.131 SOL
- Earlier test **D Setuh size, safe coins (0.5 SOL)**: 14 trades, 1 wins, balance -0.080 SOL
- Earlier test **A All checks, buy now**: 20 trades, 3 wins, balance 1.266 SOL
- Earlier test **B RugCheck only, buy now**: 150 trades, 23 wins, balance 0.486 SOL
- Earlier test **C Dip entries**: 26 trades, 3 wins, balance 1.261 SOL
- Earlier test **E Meta riders**: 1 trades, 0 wins, balance 1.524 SOL
- Earlier test **D Bigger size, safe coins (15%)**: 23 trades, 5 wins, balance 0.860 SOL
- Earlier test **F Breakout entries**: 11 trades, 2 wins, balance 1.445 SOL
- Earlier test **G Wait 10 min entries**: 19 trades, 2 wins, balance 1.349 SOL
- Earlier test **H Migrated, buy at check**: 130 trades, 25 wins, balance 0.546 SOL
- Earlier test **I Migrated, wait 10 min**: 68 trades, 21 wins, balance 1.176 SOL
- Earlier test **J Migrated + own X profile**: 38 trades, 10 wins, balance 1.228 SOL
- Earlier test **L Out when buyers dry up**: 83 trades, 19 wins, balance 0.885 SOL
- Earlier test **K Stop -50%, out at +60%**: 451 trades, 154 wins, balance 0.076 SOL
- Earlier test **M K + money flowing in**: 112 trades, 57 wins, balance 1.519 SOL

## Watching for entries

- QCOIN (final stretch, deep checks failed) – not checked yet
- CRYPTOGRAPHY (migrated, deep checks failed) – not checked yet
- PVE (migrated, deep checks failed) – not checked yet
- TIMA (final stretch, deep checks failed) – not checked yet
- ZCOIN (final stretch, deep checks failed) – not checked yet
- ZCOIN (final stretch, deep checks failed) – not checked yet
- CRYPTOGRAPHY (final stretch, deep checks failed) – not checked yet
- Anthropic (final stretch, deep checks failed) – not checked yet
- OPCAT (migrated, deep checks failed) – not checked yet
- Hoverboard (migrated, deep checks failed) – not checked yet
- Rise (final stretch, deep checks failed) – not checked yet
- FALQ (final stretch, deep checks failed) – not checked yet
- HAPPENS (final stretch, deep checks failed) – not checked yet
- Anthropic (final stretch, deep checks failed) – not checked yet
- MARCUS (final stretch, deep checks ok) – not checked yet
- QBTC (final stretch, deep checks failed) – not checked yet
- PQL (migrated, deep checks failed) – not checked yet
- Anthropic (final stretch, deep checks failed) – not checked yet
- ZOD (final stretch, deep checks failed) – not checked yet
- FLOKIMAS (final stretch, deep checks failed) – not checked yet
- FIGHT (migrated, deep checks failed) – not checked yet
- FIGHT (final stretch, deep checks failed) – not checked yet
- *** (final stretch, deep checks failed) – not checked yet
- PQBVault (final stretch, deep checks ok) – not checked yet
- WORSE (migrated, deep checks failed) – not checked yet
- MIC (final stretch, deep checks failed) – not checked yet
- WORSE (migrated, deep checks failed) – not checked yet
- MagicCat (final stretch, deep checks failed) – not checked yet
- MIC (final stretch, deep checks ok) – not checked yet
- MIC (final stretch, deep checks failed) – not checked yet
- ACR (migrated, deep checks failed) – not checked yet
- MAGICCAT (migrated, deep checks failed) – not checked yet
- PPRX (migrated, deep checks failed) – not checked yet
- HashCash (final stretch, deep checks failed) – not checked yet
- FINE (migrated, deep checks failed) – not checked yet
- GETPAID (migrated, deep checks failed) – not checked yet
- ZCOIN (final stretch, deep checks failed) – not checked yet
- ZCOIN (final stretch, deep checks failed) – not checked yet
- SCARCITY (final stretch, deep checks failed) – not checked yet
- SI (migrated, deep checks failed) – not checked yet
- Tinfoil (final stretch, deep checks failed) – not checked yet
- MrBeast (migrated, deep checks failed) – not checked yet
- qOMPUTE (migrated, deep checks failed) – not checked yet
- SC (final stretch, deep checks failed) – not checked yet
- SI (final stretch, deep checks failed) – not checked yet
- SELLCANO (migrated, deep checks failed) – not checked yet
- MagiCat (migrated, deep checks failed) – not checked yet
- Schrödinger (final stretch, deep checks failed) – not checked yet
- Endora (final stretch, deep checks failed) – not checked yet
- PQM (final stretch, deep checks failed) – not checked yet
- UNPAIR (final stretch, deep checks failed) – not checked yet
- QDOGE (final stretch, deep checks failed) – not checked yet
- BUFFVAULT (migrated, deep checks failed) – not checked yet
- FOVEA (migrated, deep checks failed) – not checked yet
- postq (final stretch, deep checks failed) – not checked yet
- s/acc (final stretch, deep checks failed) – not checked yet
- SI (final stretch, deep checks failed) – not checked yet
- HOPE (migrated, deep checks failed) – not checked yet
- qOMPUTE (migrated, deep checks failed) – not checked yet
- MAGICCAT (migrated, deep checks failed) – not checked yet
- ACR (migrated, deep checks failed) – not checked yet
- #D11947 (final stretch, deep checks failed) – not checked yet
- Valigator (final stretch, deep checks failed) – not checked yet
- QLESS (migrated, deep checks failed) – not checked yet
- s/acc (final stretch, deep checks failed) – not checked yet
- s/acc (final stretch, deep checks failed) – not checked yet
- CATHOLDEM (migrated, deep checks failed) – not checked yet
- SQL (migrated, deep checks failed) – not checked yet
- BBNC (final stretch, deep checks failed) – not checked yet
- Gemini (final stretch, deep checks failed) – not checked yet
- JAKEY (final stretch, deep checks failed) – not checked yet
- grunt (final stretch, deep checks failed) – not checked yet
- FIGHT (final stretch, deep checks failed) – not checked yet
- FIGHT (migrated, deep checks failed) – not checked yet
- if (migrated, deep checks failed) – not checked yet
- PQPAD (final stretch, deep checks failed) – not checked yet
- WUDOLPH (migrated, deep checks failed) – not checked yet
- STJUDE (final stretch, deep checks failed) – not checked yet
- hope (final stretch, deep checks failed) – not checked yet
- USFF (migrated, deep checks failed) – not checked yet
- Gigapump (final stretch, deep checks failed) – not checked yet
- Gemini (final stretch, deep checks failed) – not checked yet
- Gemini (final stretch, deep checks failed) – not checked yet
- QUBIX (final stretch, deep checks failed) – not checked yet
- OPTIMIST (final stretch, deep checks failed) – not checked yet
