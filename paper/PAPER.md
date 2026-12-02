# Paper trading: learning which coins are good (fake money, 3 accounts × EUR 100)

Goal (2026-11-30): take as many trades as possible to learn which coins are NOT rugs. Each account: 5% per trade, up to 10 open. Exits: stop -20% (moved to break-even after +10%), half at +50%, rest at 2x, 60-min time stop.

Updated 2026-12-02 19:48 UTC · paper test runs until 2026-12-14 00:00 UTC · start EUR 100 = 1.541 SOL each

| Account | Rules | Balance | Trades | Win rate | Open |
|---|---|---|---|---|---|
| **K Stop -50%, out at +60%** | 5% per trade, , basic checks only | **EUR 99.47** (1.533 SOL) | 14 | 7/14 = 50% | 10 |
| **L Out when buyers dry up** | 5% per trade, , basic checks only | **EUR 85.80** (1.322 SOL) | 25 | 5/25 = 20% | 3 |

A, B, C, E: 5% of balance per trade, up to 10 open. D: 15% of balance per trade, up to 3 open (the fixed 0.5 SOL version is archived below). Hard flag = bundle / insiders / dumped / rug signs. Soft flag = serial dev, ticker rerun, DEX paid, same SOL balance, KOL wallets, few holders. Fees + slippage included. C's entries: DIP40 (35-55% pullback, green candle) and FLOOR (floor after a 55-80% nuke).

## K Stop -50%, out at +60%

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 19:42 | [MOTION](https://trade.padre.gg/trade/solana/DsWfGqkBQGHiHPqrkC297Ka85xod5BCvehDAzdRspump) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle); onl | $3.4k | – | open |
| 19:42 | [PETRYK](https://trade.padre.gg/trade/solana/AseVqQ62HPueTVkigi8WZdNSWADQ7HjWMg5zg7gUpump) | LIVE +15s | failed: fell 64% while being checked; already dumped 72% f | $2.2k | – | open |
| 19:38 | [RSI](https://trade.padre.gg/trade/solana/8M24kuBqSAD2jHUrAE3JCeX6FkYVssjw8humpfBHpump) | LIVE +15s | failed: dev holds 11.3%; a holder has 18.4%; top 10 hold 3 | $26.0k | – | open |
| 19:33 | [ECHO](https://trade.padre.gg/trade/solana/5D3Vz1foz2akjdPHCA2MLGW13pUJXXf2srtmrit4pump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $13.9k | – | open |
| 19:23 | [DEVOTED](https://trade.padre.gg/trade/solana/66GNrd8tEJGWqhBzcebxsVc1nsPy6xz9vHh3C4Xzpump) | LIVE +15s | failed: a holder has 6.9%; top 10 hold 49%; only 32 holder | $19.4k | – | open |
| 19:09 | [JOVIE](https://trade.padre.gg/trade/solana/BD5jM1N89sjfk9uLCsEtTqCPu1RZeraPvMwHLQVXpump) | LIVE +15s | failed: already dumped 63% from its high in the last 15 mi | $2.3k | – | open |
| 19:08 | [Beast](https://trade.padre.gg/trade/solana/7LWoQrSvcX8iuYY5CCfxVYmajFFAxT76ipGDCX1ywVD6) | LIVE +15s | failed: already dumped 67% from its high in the last 15 mi | $2.3k | – | open |
| 18:54 | [PUMPKIT](https://trade.padre.gg/trade/solana/2YRdRcjbPxhZiLDesUBhkmUrUwdc73M4yeQktmtSpump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle); fir | $3.8k | – | open |
| 18:49 | [rape](https://trade.padre.gg/trade/solana/AQby65jyMUE8CrD1ux6vpn2kkRPjDvrqMWQTcrw4pump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); onl | $4.3k | – | open |
| 18:49 | [GROKAMI](https://trade.padre.gg/trade/solana/36nHamNUn94fs8akMRTHvFMhHCgrdXLsvGYsLug7pump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle) | $5.5k | – | open |
| 19:38 | [crossbow](https://trade.padre.gg/trade/solana/DbAj6ByDgSxYMi6Dw8kgCQw1LvuFgTQtzjoURTNFpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $35.4k | 19:40:49 target +60% (live) @ $56.7k | +56% (+0.0432 SOL) |
| 19:29 | [ai](https://trade.padre.gg/trade/solana/BGuHKop2DGSKKdxUG36cZdVEj9mx6tFJFtrkLiUspump) | LIVE +15s | failed: first buyers took 25% of supply (snipe/bundle) | $14.4k | 19:40:11 stop (live) @ $7.0k | -54% (-0.0400 SOL) |
| 19:01 | [Twin](https://trade.padre.gg/trade/solana/3bbBrABKVLsjBRTTbE5WkjiMHJCunutK9FWwzcP8AX9h) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle); a h | $3.7k | 19:36:12 target +60% (live) @ $6.0k | +53% (+0.0386 SOL) |
| 18:58 | [RETARDMAXXING](https://trade.padre.gg/trade/solana/EaMjuSVDYRoXeocmns1NDts9P2X8CKk4N7AeQSpFpump) | LIVE +15s | ok | $8.4k | 19:33:52 stop (live) @ $4.1k | -54% (-0.0390 SOL) |
| 18:54 | [SPLPerp](https://trade.padre.gg/trade/solana/FUU45D2zEkGznGkr7bhP2ReiyeLgiHTwTi1YMmjwperp) | LIVE +15s | failed: bundle/first-buyer wallets still hold 7% (Terminal | $8.0k | 19:29:51 target +60% (live) @ $12.7k | +53% (+0.0398 SOL) |
| 19:08 | [HOLD](https://trade.padre.gg/trade/solana/9Kt91JdPFEMywBf5TrxqAmqNb41GftJKca2vf9Lqpump) | LIVE +15s | failed: already dumped 57% from its high in the last 15 mi | $8.0k | 19:26:34 stop (live) @ $3.9k | -54% (-0.0400 SOL) |
| 18:49 | [BABY](https://trade.padre.gg/trade/solana/CsA7gTz36A25EjLjSdZ9MRoeA3RFY19BjhJ95d3fwbUi) | LIVE +15s | failed: already dumped 76% from its high in the last 15 mi | $9.5k | 19:13:22 target +60% (live) @ $15.3k | +53% (+0.0411 SOL) |
| 18:50 | [Nike](https://trade.padre.gg/trade/solana/AZJFPJ4AKPeX89dauFqSK6ghPdQMhz48z1kmo2mpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; dev hold | $21.2k | 18:59 target +60% @ $34.0k | +53% (+0.0410 SOL) |
| 19:04 | [TOY](https://trade.padre.gg/trade/solana/51ornwFWNXxgXe8o2vUaVA2iGBnnJeh13xWjWayRpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $12.8k | 19:05:36 stop (live) @ $6.2k | -53% (-0.0393 SOL) |
| 19:01 | [Freddie](https://trade.padre.gg/trade/solana/c3SxrVJZiEMiLSYXDXjwy3GFknohwBUnnXj4oeepump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $29.6k | 19:03:55 target +60% (live) @ $47.4k | +56% (+0.0421 SOL) |
| 19:01 | [casino](https://trade.padre.gg/trade/solana/AHGVygLFAEzxP41wXGLj8P2mRcdwNYNoHm4pSVCypump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $0.9k | 19:01:01 gap through stop (live) @ $0.3k | -63% (-0.0472 SOL) |
| 18:49 | [Gemini](https://trade.padre.gg/trade/solana/3UqJMSGgS9VHWEiArfFaFTob9u73L1J9AyXFZPnypump) | LIVE +15s | failed: a holder has 36.7%; top 10 hold 38% | $28.2k | 18:59:39 target +60% (live) @ $45.1k | +56% (+0.0433 SOL) |
| 18:54 | [charitypump](https://trade.padre.gg/trade/solana/9RDrQtW5Sit8F5QwXL627cbQhVSydMmbmj1epg1oYBed) | LIVE +15s | failed: fell 33% while being checked; DEX paid early / at  | $10.9k | 18:55:55 stop (live) @ $5.3k | -54% (-0.0412 SOL) |
| 18:49 | [Wareville](https://trade.padre.gg/trade/solana/2MxFszg1RkLZnyf7eegyJFAZwEhudL4TyEQnpknZpump) | LIVE +15s | failed: a holder has 5.2%; top 10 hold 30%; only 79 holder | $9.4k | 18:54:34 stop (live) @ $4.5k | -54% (-0.0417 SOL) |

Lessons: none yet

## L Out when buyers dry up

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 19:38 | [RSI](https://trade.padre.gg/trade/solana/8M24kuBqSAD2jHUrAE3JCeX6FkYVssjw8humpfBHpump) | LIVE +15s | failed: dev holds 11.3%; a holder has 18.4%; top 10 hold 3 | $26.0k | – | open |
| 19:38 | [crossbow](https://trade.padre.gg/trade/solana/DbAj6ByDgSxYMi6Dw8kgCQw1LvuFgTQtzjoURTNFpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $35.4k | – | open |
| 19:26 | [BFT's Legacy](https://trade.padre.gg/trade/solana/BmBMyZaqD94Y9WC9H1AJjw1J8dKFbp86vxr3neHGpump) | LIVE +15s | failed: a holder has 5.3%; top 10 hold 32% | $25.3k | – | open |
| 19:42 | [MOTION](https://trade.padre.gg/trade/solana/DsWfGqkBQGHiHPqrkC297Ka85xod5BCvehDAzdRspump) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle); onl | $3.4k | 19:43:57 buyers dried up (<8 in 60 s, live) @ $3.4k | -3% (-0.0018 SOL) |
| 19:42 | [PETRYK](https://trade.padre.gg/trade/solana/AseVqQ62HPueTVkigi8WZdNSWADQ7HjWMg5zg7gUpump) | LIVE +15s | failed: fell 64% while being checked; already dumped 72% f | $2.2k | 19:43:36 buyers dried up (<8 in 60 s, live) @ $2.1k | -7% (-0.0048 SOL) |
| 19:42 | [***](https://trade.padre.gg/trade/solana/8RFVg1Z5qnAPwbSgwWkvkLF4bvW6c81W7H1WrmjYpump) | LIVE +15s | failed: dev holds 6.9% | $8.0k | 19:43:20 buyers dried up (<8 in 60 s, live) @ $8.9k | +6% (+0.0040 SOL) |
| 19:33 | [ECHO](https://trade.padre.gg/trade/solana/5D3Vz1foz2akjdPHCA2MLGW13pUJXXf2srtmrit4pump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $13.9k | 19:40:12 buyers dried up (<8 in 60 s, live) @ $13.9k | -2% (-0.0015 SOL) |
| 19:29 | [ai](https://trade.padre.gg/trade/solana/BGuHKop2DGSKKdxUG36cZdVEj9mx6tFJFtrkLiUspump) | LIVE +15s | failed: first buyers took 25% of supply (snipe/bundle) | $14.4k | 19:35:11 buyers dried up (<8 in 60 s, live) @ $11.8k | -21% (-0.0144 SOL) |
| 19:23 | [DEVOTED](https://trade.padre.gg/trade/solana/66GNrd8tEJGWqhBzcebxsVc1nsPy6xz9vHh3C4Xzpump) | LIVE +15s | failed: a holder has 6.9%; top 10 hold 49%; only 32 holder | $19.4k | 19:33:54 buyers dried up (<8 in 60 s, live) @ $19.0k | -6% (-0.0043 SOL) |
| 19:26 | [Loopy](https://trade.padre.gg/trade/solana/H1tMK1GA3eeffrVtXv5oArFuJRKg4SrtJcLLjbaJpump) | LIVE +15s | failed: 10 top wallets first used in the same 10 min (wall | $8.1k | 19:27:12 buyers dried up (<8 in 60 s, live) @ $8.7k | +2% (+0.0015 SOL) |
| 19:08 | [HOLD](https://trade.padre.gg/trade/solana/9Kt91JdPFEMywBf5TrxqAmqNb41GftJKca2vf9Lqpump) | LIVE +15s | failed: already dumped 57% from its high in the last 15 mi | $8.0k | 19:17:12 buyers dried up (<8 in 60 s, live) @ $6.3k | -24% (-0.0154 SOL) |
| 18:49 | [Gemini](https://trade.padre.gg/trade/solana/3UqJMSGgS9VHWEiArfFaFTob9u73L1J9AyXFZPnypump) | LIVE +15s | failed: a holder has 36.7%; top 10 hold 38% | $28.2k | 19:17:06 buyers dried up (<8 in 60 s, live) @ $61.8k | +115% (+0.0881 SOL) |
| 19:09 | [JOVIE](https://trade.padre.gg/trade/solana/BD5jM1N89sjfk9uLCsEtTqCPu1RZeraPvMwHLQVXpump) | LIVE +15s | failed: already dumped 63% from its high in the last 15 mi | $2.3k | 19:13:08 buyers dried up (<8 in 60 s, live) @ $2.2k | -7% (-0.0046 SOL) |
| 19:09 | [USOI](https://trade.padre.gg/trade/solana/ykxo6TEoYXLMduGwyY8mT6SjGkfnwFnBZVmsUdWpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $909.73M | 19:12:01 buyers dried up (<8 in 60 s, live) @ $882.84M | -5% (-0.0034 SOL) |
| 19:08 | [Beast](https://trade.padre.gg/trade/solana/7LWoQrSvcX8iuYY5CCfxVYmajFFAxT76ipGDCX1ywVD6) | LIVE +15s | failed: already dumped 67% from its high in the last 15 mi | $2.3k | 19:09:45 buyers dried up (<8 in 60 s, live) @ $2.2k | -7% (-0.0048 SOL) |
| 19:04 | [TOY](https://trade.padre.gg/trade/solana/51ornwFWNXxgXe8o2vUaVA2iGBnnJeh13xWjWayRpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $12.8k | 19:05:36 stop (live) @ $6.2k | -53% (-0.0358 SOL) |
| 19:01 | [Freddie](https://trade.padre.gg/trade/solana/c3SxrVJZiEMiLSYXDXjwy3GFknohwBUnnXj4oeepump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $29.6k | 19:04:54 stop (live) @ $14.1k | -53% (-0.0374 SOL) |
| 19:01 | [Twin](https://trade.padre.gg/trade/solana/3bbBrABKVLsjBRTTbE5WkjiMHJCunutK9FWwzcP8AX9h) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle); a h | $3.7k | 19:03:07 buyers dried up (<8 in 60 s, live) @ $4.0k | +3% (+0.0022 SOL) |
| 19:01 | [casino](https://trade.padre.gg/trade/solana/AHGVygLFAEzxP41wXGLj8P2mRcdwNYNoHm4pSVCypump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $0.9k | 19:01:01 gap through stop (live) @ $0.3k | -63% (-0.0442 SOL) |
| 18:58 | [RETARDMAXXING](https://trade.padre.gg/trade/solana/EaMjuSVDYRoXeocmns1NDts9P2X8CKk4N7AeQSpFpump) | LIVE +15s | ok | $8.4k | 18:58:44 buyers dried up (<8 in 60 s, live) @ $7.8k | -11% (-0.0078 SOL) |
| 18:54 | [SPLPerp](https://trade.padre.gg/trade/solana/FUU45D2zEkGznGkr7bhP2ReiyeLgiHTwTi1YMmjwperp) | LIVE +15s | failed: bundle/first-buyer wallets still hold 7% (Terminal | $8.0k | 18:56:58 buyers dried up (<8 in 60 s, live) @ $6.1k | -27% (-0.0198 SOL) |
| 18:54 | [charitypump](https://trade.padre.gg/trade/solana/9RDrQtW5Sit8F5QwXL627cbQhVSydMmbmj1epg1oYBed) | LIVE +15s | failed: fell 33% while being checked; DEX paid early / at  | $10.9k | 18:55:55 stop (live) @ $5.3k | -54% (-0.0407 SOL) |
| 18:54 | [PUMPKIT](https://trade.padre.gg/trade/solana/2YRdRcjbPxhZiLDesUBhkmUrUwdc73M4yeQktmtSpump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle); fir | $3.8k | 18:55:44 buyers dried up (<8 in 60 s, live) @ $3.4k | -14% (-0.0107 SOL) |
| 18:49 | [Wareville](https://trade.padre.gg/trade/solana/2MxFszg1RkLZnyf7eegyJFAZwEhudL4TyEQnpknZpump) | LIVE +15s | failed: a holder has 5.2%; top 10 hold 30%; only 79 holder | $9.4k | 18:54:34 stop (live) @ $4.5k | -54% (-0.0417 SOL) |
| 18:50 | [Nike](https://trade.padre.gg/trade/solana/AZJFPJ4AKPeX89dauFqSK6ghPdQMhz48z1kmo2mpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; dev hold | $21.2k | 18:51:29 buyers dried up (<8 in 60 s, live) @ $20.6k | -7% (-0.0054 SOL) |
| 18:49 | [BABY](https://trade.padre.gg/trade/solana/CsA7gTz36A25EjLjSdZ9MRoeA3RFY19BjhJ95d3fwbUi) | LIVE +15s | failed: already dumped 76% from its high in the last 15 mi | $9.5k | 18:50:22 buyers dried up (<8 in 60 s, live) @ $7.9k | -20% (-0.0157 SOL) |
| 18:49 | [rape](https://trade.padre.gg/trade/solana/AQby65jyMUE8CrD1ux6vpn2kkRPjDvrqMWQTcrw4pump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); onl | $4.3k | 18:49:59 buyers dried up (<8 in 60 s, live) @ $4.1k | -8% (-0.0065 SOL) |
| 18:49 | [GROKAMI](https://trade.padre.gg/trade/solana/36nHamNUn94fs8akMRTHvFMhHCgrdXLsvGYsLug7pump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle) | $5.5k | 18:49:53 buyers dried up (<8 in 60 s, live) @ $6.2k | +9% (+0.0073 SOL) |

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
- Earlier test **H Migrated, buy at check**: 136 trades, 25 wins, balance 0.260 SOL
- Earlier test **I Migrated, wait 10 min**: 70 trades, 21 wins, balance 1.106 SOL
- Earlier test **J Migrated + own X profile**: 39 trades, 10 wins, balance 1.148 SOL

## Watching for entries

- GROKAMI (migrated, deep checks failed) – not checked yet
- PQ (final stretch, deep checks failed) – not checked yet
- 2027 (final stretch, deep checks failed) – not checked yet
- GROKAMI (migrated, deep checks failed) – not checked yet
- Mmmmm (migrated, deep checks failed) – not checked yet
- DOGULA (migrated, deep checks failed) – not checked yet
- GROKAMI (migrated, deep checks failed) – not checked yet
- SpaceX (migrated, deep checks failed) – not checked yet
- HEYCLAUDIA (migrated, deep checks failed) – not checked yet
- RIPWB (migrated, deep checks failed) – not checked yet
- AMI (migrated, deep checks failed) – not checked yet
- PQC (final stretch, deep checks failed) – not checked yet
- 中国猫 (final stretch, deep checks failed) – not checked yet
- JOB (migrated, deep checks failed) – not checked yet
- GROKAMI (final stretch, deep checks failed) – not checked yet
- GROKAMI (final stretch, deep checks failed) – not checked yet
- rape (final stretch, deep checks failed) – not checked yet
- BABY (final stretch, deep checks failed) – not checked yet
- GROKAMI (final stretch, deep checks failed) – not checked yet
- Nike (final stretch, deep checks failed) – not checked yet
- Wareville (final stretch, deep checks failed) – not checked yet
- Gemini (migrated, deep checks failed) – not checked yet
- GORK (final stretch, deep checks failed) – not checked yet
- SPLPerp (final stretch, deep checks failed) – not checked yet
- PUMPKIT (final stretch, deep checks failed) – not checked yet
- charitypump (final stretch, deep checks failed) – not checked yet
- RETARDMAXXING (final stretch, deep checks ok) – not checked yet
- casino (migrated, deep checks failed) – not checked yet
- Twin (final stretch, deep checks failed) – not checked yet
- Freddie (migrated, deep checks failed) – not checked yet
- BFT's Legacy (final stretch, deep checks failed) – not checked yet
- TOY (migrated, deep checks failed) – not checked yet
- HOLD (final stretch, deep checks failed) – not checked yet
- JOVIE (final stretch, deep checks failed) – not checked yet
- USOI (migrated, deep checks failed) – not checked yet
- Beast (final stretch, deep checks failed) – not checked yet
- DEVOTED (final stretch, deep checks failed) – not checked yet
- Loopy (final stretch, deep checks failed) – not checked yet
- BFT's Legacy (migrated, deep checks failed) – not checked yet
- ai (final stretch, deep checks failed) – not checked yet
- BFT's Legacy (final stretch, deep checks failed) – not checked yet
- ECHO (migrated, deep checks failed) – not checked yet
- crossbow (migrated, deep checks failed) – not checked yet
- RSI (migrated, deep checks failed) – not checked yet
- PETRYK (final stretch, deep checks failed) – not checked yet
- MOTION (final stretch, deep checks failed) – not checked yet
- *** (final stretch, deep checks failed) – not checked yet
