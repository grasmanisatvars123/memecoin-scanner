# Paper trading: learning which coins are good (fake money, 3 accounts × EUR 100)

Goal (2026-11-30): take as many trades as possible to learn which coins are NOT rugs. Each account: 5% per trade, up to 10 open. Exits: stop -20% (moved to break-even after +10%), half at +50%, rest at 2x, 60-min time stop.

Updated 2026-12-14 18:34 UTC · paper test runs until 2026-12-14 00:00 UTC · start EUR 100 = 1.541 SOL each

| Account | Rules | Balance | Trades | Win rate | Open |
|---|---|---|---|---|---|
| **S Smart wallet bought** | 5% per trade, , basic checks only | **EUR 5.95** (0.092 SOL) | 265 | 71/265 = 27% | 0 |
| **T Trending outside crypto** | 5% per trade, , basic checks only | **EUR 100.00** (1.541 SOL) | 0 | – | 0 |

A, B, C, E: 5% of balance per trade, up to 10 open. D: 15% of balance per trade, up to 3 open (the fixed 0.5 SOL version is archived below). Hard flag = bundle / insiders / dumped / rug signs. Soft flag = serial dev, ticker rerun, DEX paid, same SOL balance, KOL wallets, few holders. Fees + slippage included. C's entries: DIP40 (35-55% pullback, green candle) and FLOOR (floor after a 55-80% nuke).

## S Smart wallet bought

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 05:41 | [AI](https://trade.padre.gg/trade/solana/HGHjMZQbLaZLbbb5rchiug8cMY6fVVjBmpcQZEseC9N4) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle); onl | $3.0k | 06:37:38 time stop 55 min (live) @ $2.2k | -34% (-0.0018 SOL) |
| 05:16 | [Shintaro](https://trade.padre.gg/trade/solana/CvPesVTtnpPN4ZdH7DJva6oFTNZNro4JAJjcAbtcxuWP) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle) | $13.2k | 06:01:19 stop (live) @ $6.4k | -56% (-0.0030 SOL) |
| 05:35 | [ALM](https://trade.padre.gg/trade/solana/Csk6nz4xeFrN5qnt1JQmSoLPtXa41iNfNWg8yn4ddrMz) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $32.2k | 05:45:42 stop (live) @ $15.0k | -57% (-0.0031 SOL) |
| 05:35 | [Memeless](https://trade.padre.gg/trade/solana/LyNiDm5yx3gXuHKSwj1igzkKAULv3ffobnYHnqApump) | LIVE +15s | failed: 8 of top 15 wallets are < 24h old | $8.3k | 05:44:40 stop (live) @ $4.0k | -56% (-0.0030 SOL) |
| 05:42 | [-_-](https://trade.padre.gg/trade/solana/5oaemwgcwqY4U3N31jvinisfv3YSiLr9WY4VyZhopump) | LIVE +15s | failed: fell 27% while being checked | $8.3k | 05:42:44 stop (live) @ $4.0k | -55% (-0.0030 SOL) |
| 05:27 | [bizcoin](https://trade.padre.gg/trade/solana/5NDoyx4qy5dVyTXWerdc18utraVvE9HVCEMamduepump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle); a h | $8.4k | 05:34:28 stop (live) @ $4.0k | -57% (-0.0032 SOL) |
| 05:07 | [BUDGETGIRL](https://trade.padre.gg/trade/solana/9QPyP5MSzvJA88dy7FXwiEC73pK9BJHgP4KPA41pump) | LIVE +15s | failed: a holder has 10.9%; top 10 hold 62%; only 70 holde | $17.2k | 05:12 target +100% @ $34.4k | +87% (+0.0050 SOL) |
| 05:07 | [AGENT](https://trade.padre.gg/trade/solana/C1qBADLer88ASugmRTe9WFvc7Nurf5MCaNVJajerXJcj) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $19.6k | 05:13:45 gap through stop (live) @ $2.8k | -88% (-0.0050 SOL) |
| 05:12 | [FRUG](https://trade.padre.gg/trade/solana/85SzCuiqbJ97X2AT14X158wQU7zH5gsoWe3gA6sovoF6) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $22.8k | 05:13:17 stop (live) @ $11.0k | -55% (-0.0031 SOL) |
| 04:41 | [Shibe](https://trade.padre.gg/trade/solana/9vU7ZPhAoRoxQRhQ4bB3bHLSqVhaHczyAkwvMYaQpump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle) | $8.8k | 04:50:14 target +100% (live) @ $17.6k | +87% (+0.0047 SOL) |
| 04:30 | [Animates](https://trade.padre.gg/trade/solana/6b6bjyRxyeMDhD4emuQ3fosDHw847gd86LpQv32Npump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $47.0k | 04:34:02 stop (live) @ $22.8k | -55% (-0.0030 SOL) |
| 03:40 | [QTC](https://trade.padre.gg/trade/solana/56W42oxfKLkZPMVhNYtnfmsepE9id1YjY57ZhjtEpump) | LIVE +15s | failed: dev holds 10.5%; a holder has 21.4%; top 10 hold 5 | $13.0k | 04:34:23 time stop 55 min (live) @ $18.2k | +31% (+0.0017 SOL) |
| 03:26 | [SANTAHAT](https://trade.padre.gg/trade/solana/8hHW5GqbzQ5TKawSoLKMECfs2mcUZz3fM5eT2iwWpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $1.7k | 04:27 time stop 55 min (no trades since) @ $1.7k | -9% (-0.0005 SOL) |
| 03:26 | [SOLTUM](https://trade.padre.gg/trade/solana/EFhm3BocqHJEviw4cAFJ5HWddZYy1sqpTyMADxMBpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $15.8k | 04:21:56 time stop 55 min (live) @ $14.7k | -13% (-0.0007 SOL) |
| 03:45 | [SpaceX  SI](https://trade.padre.gg/trade/solana/7wPjeuq4nKNFpP3hzaccE7i3dveeniFMGKpdccGupump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $25.7k | 04:03:32 target +100% (live) @ $51.4k | +91% (+0.0052 SOL) |
| 03:40 | [ballhog](https://trade.padre.gg/trade/solana/3zBNGPkWVbWtouhNmRRKrphjH2KQHtxjxuSzsXhbpump) | LIVE +15s | failed: dev holds 10.5%; a holder has 5.2%; top 10 hold 35 | $5.6k | 04:03:21 stop (live) @ $2.6k | -57% (-0.0031 SOL) |
| 03:35 | [SANTAHAT](https://trade.padre.gg/trade/solana/86VR2aCtcTXUsLBQnYrY6PgCT7L3fHYm9g59rN1bpump) | LIVE +15s | failed: dev holds 9.6%; a holder has 5.2%; top 10 hold 34% | $5.1k | 04:03:09 stop (live) @ $2.3k | -59% (-0.0033 SOL) |
| 03:40 | [(.)(.)](https://trade.padre.gg/trade/solana/F3xqhquAvwf4LMgDwYGYDEGwv5fSPs8iQS5qdNGLpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $25.4k | 03:48:45 gap through stop (live) @ $11.2k | -59% (-0.0033 SOL) |
| 03:26 | [Samantha](https://trade.padre.gg/trade/solana/BPyV4gH7Pc8jPDKxe7aszWxcJ2Krg1C3Wp531eA1pump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle) | $12.9k | 03:31 target +100% @ $25.9k | +87% (+0.0049 SOL) |
| 02:31 | [Cichio](https://trade.padre.gg/trade/solana/43ySc6Xa4j4ivogmBSq165662DrS694znjfZVynEpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $1.8k | 03:33 time stop 55 min (no trades since) @ $1.7k | -16% (-0.0009 SOL) |
| 03:11 | [HO-PE](https://trade.padre.gg/trade/solana/Hz6WCHUu5jx63ujxm5o58jWfVwtrcvX2MQeFteynpump) | LIVE +15s | failed: already dumped 64% from its high in the last 15 mi | $2.1k | 03:12:25 stop (live) @ $1.0k | -55% (-0.0033 SOL) |
| 03:11 | [QTC](https://trade.padre.gg/trade/solana/5QYx5DZH2KrzxY4TJ9z7kSxuNNajSUAc4BuAbDwCpump) | LIVE +15s | failed: dev holds 10.4%; a holder has 21.5%; top 10 hold 4 | $22.5k | 03:11:10 gap through stop (live) @ $5.3k | -79% (-0.0048 SOL) |
| 03:05 | [FOMO](https://trade.padre.gg/trade/solana/4ZY2GWL6wzcT9fqEqoTJMjM5ye7KHhUWEVpjcA4Jpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $19.8k | 03:06:44 gap through stop (live) @ $2.3k | -91% (-0.0057 SOL) |
| 02:39 | [SI](https://trade.padre.gg/trade/solana/3KvucwvG6R9pqECBDt2mJJyU1brJzcMAfsGSpi8cpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $19.1k | 02:40:51 target +100% (live) @ $38.3k | +91% (+0.0055 SOL) |
| 02:18 | [ELON BTC](https://trade.padre.gg/trade/solana/HteNPfWzwCvtTXUnPZzt2VmTogYKsZcYQaaZvV38pump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $17.2k | 02:21 stop @ $8.4k | -55% (-0.0034 SOL) |
| 02:15 | [GRINDOOR](https://trade.padre.gg/trade/solana/HJnhmbq85Ut5LEEZjJgQiQ7sJ2NcAtfpC4uoR2AVpump) | LIVE +15s | failed: dev holds 37.3%; only 75 holders | $309.5k | 02:14:36 gap through stop (live) @ $137.2k | -59% (-0.0038 SOL) |
| 01:58 | [ballhog](https://trade.padre.gg/trade/solana/6wTjbjxsrLK7PN4F2xBaLrWjjbK1uEUFpfqnmwB2pump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $6.0k | 02:11:36 stop (live) @ $2.9k | -56% (-0.0039 SOL) |
| 02:02 | [ELON BTC](https://trade.padre.gg/trade/solana/A2sy1CiP9fEM1x6qZnCzUZSyaeBpR9G57a2JLRhZpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $18.6k | 02:06:51 gap through stop (live) @ $0.3k | -100% (-0.0069 SOL) |
| 01:33 | [BRIAN](https://trade.padre.gg/trade/solana/8grc9cv3H27hZSj5WpoDiMAKhSWviRgaJmtpH6a5quFd) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); a h | $15.4k | 01:52:33 stop (live) @ $7.5k | -55% (-0.0038 SOL) |
| 01:37 | [THINKING](https://trade.padre.gg/trade/solana/CJ3aNuQ4uNtJxuvEZmZuJfKoz5SXcG62VBRRPAsMpump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle) | $5.3k | 01:40:47 stop (live) @ $2.5k | -57% (-0.0041 SOL) |
| 01:24 | [QTC](https://trade.padre.gg/trade/solana/3NxutEpmYoV917uyyQaeeqb2JNqNN1aFk3VYEE28pump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 34 | $13.9k | 01:27 target +100% @ $27.8k | +88% (+0.0062 SOL) |
| 01:02 | [BitJesus](https://trade.padre.gg/trade/solana/CcGypbPxD7Q4iMBNjwwsNyLQoMLdZVJyy4kYDqDMpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $203.1k | 01:02:41 stop (live) @ $98.5k | -55% (-0.0039 SOL) |
| 00:41 | [DUE](https://trade.padre.gg/trade/solana/m8CsBfoHgei9aVovLMtLnmxBuNHWvN5QHgQkpEYpump) | LIVE +15s | failed: 11 wallets bought in the launch block (bundle); fi | $19.5k | 00:55:15 stop (live) @ $9.0k | -57% (-0.0047 SOL) |
| 00:46 | [Solvex](https://trade.padre.gg/trade/solana/3msU6EAD8nrfLJe3SHpPFfA2TzDfDK4ECTf11keypump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $23.9k | 00:46:31 stop (live) @ $11.2k | -56% (-0.0044 SOL) |
| 00:11 | [Memejak](https://trade.padre.gg/trade/solana/CT5d3X7dtFitHJjacSFzNHLe6pNeeYWwtzjFLW9Q2QP6) | LIVE +15s | failed: 8 insider-network wallets | $4.5k | 00:46:25 stop (live) @ $2.1k | -56% (-0.0053 SOL) |
| 00:38 | [T3](https://trade.padre.gg/trade/solana/DdakSMS3Mq44P4LzGLvbHH1CGktmQHj8GD9ReWMzpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $125.3k | 00:41:53 stop (live) @ $60.7k | -54% (-0.0044 SOL) |
| 00:37 | [T3](https://trade.padre.gg/trade/solana/A5y7hXoDkvGQyhE3NRd7Y53Mu5foxo2Rv1eMvvAppump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $3.9k | 00:38:20 gap through stop (live) @ $1.4k | -66% (-0.0057 SOL) |
| 00:36 | [T3](https://trade.padre.gg/trade/solana/F9JLk4X5WQmeHnLg8up1PCrqKhr5UgRsbNVEqv6hfzK5) | LIVE +15s | failed: a holder has 11.1%; top 10 hold 57% | $3.3k | 00:37:07 stop (live) @ $1.6k | -54% (-0.0047 SOL) |
| 00:28 | [PayBase](https://trade.padre.gg/trade/solana/HBj5WZTzzJSGSvYrZi3nH1BJDn6t4epdYsqUNP4gpump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle); fir | $11.4k | 00:33:50 stop (live) @ $5.5k | -55% (-0.0049 SOL) |
| 23:58 | [QTC](https://trade.padre.gg/trade/solana/6tyr9VNojJyYJd2h8XbZJQqQTWBttkarXHgzvDU7pump) | LIVE +15s | failed: dev holds 10.7%; a holder has 5.8%; top 10 hold 32 | $22.5k | 00:21:53 target +100% (live) @ $45.0k | +93% (+0.0088 SOL) |
| 00:04 | [Taylor](https://trade.padre.gg/trade/solana/8tDiwK5rsXS6M2KxdPUhUeFJ52uvCmZkoTEXpjE8pD8L) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $22.5k | 00:15:42 gap through stop (live) @ $0.4k | -99% (-0.0094 SOL) |
| 00:00 | [BeastMr](https://trade.padre.gg/trade/solana/3bHdzRNZr1cKmsBeQq92hPh8ui2abN5ayWtGGvcLpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $21.2k | 00:15:17 gap through stop (live) @ $1.0k | -96% (-0.0092 SOL) |
| 23:52 | [BAGMAS](https://trade.padre.gg/trade/solana/AecYA9wFksm1pXLiJoE8C6mHBFnBHh2CCeECZwMPpump) | LIVE +15s | failed: 12 wallets bought in the launch block (bundle); fi | $18.6k | 00:07:54 stop (live) @ $9.0k | -55% (-0.0050 SOL) |
| 00:01 | [BOOM](https://trade.padre.gg/trade/solana/GiBk44VtfLEkMi2TuFaqNinyWAebws7LvVKK6UyQpump) | LIVE +15s | failed: already dumped 58% from its high in the last 15 mi | $5.1k | 00:05:52 target +100% (live) @ $10.2k | +89% (+0.0085 SOL) |
| 00:04 | [SANTAPEPE](https://trade.padre.gg/trade/solana/ES6yxEFnwSY7bB37wwdDVhFQmyJhw39FHYLSoY6ypump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $217.1k | 00:04:57 gap through stop (live) @ $81.4k | -65% (-0.0062 SOL) |
| 23:32 | [JENSEN](https://trade.padre.gg/trade/solana/7ZT417aHKxrv3oiXppxXGZ1sSJ4VCeeFfWD4yKh3pump) | LIVE +15s | failed: a holder has 9.9%; top 10 hold 49% | $22.5k | 23:54:35 target +100% (live) @ $44.9k | +93% (+0.0100 SOL) |
| 23:49 | [◎_◎](https://trade.padre.gg/trade/solana/47dQ6JgMYjmNzR9YL6v8jsh2FJvcca53k5mTGUEppump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $39.8k | 23:51:01 stop (live) @ $19.3k | -54% (-0.0050 SOL) |
| 23:43 | [DILITHIUM](https://trade.padre.gg/trade/solana/6J46fLvSoThyGs9msjMW1Fe4CheSi8jwSfzUcLcNpump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle); fir | $11.8k | 23:47:13 stop (live) @ $5.7k | -55% (-0.0050 SOL) |
| 23:44 | [ARS](https://trade.padre.gg/trade/solana/56733LasX2RKjoS17w9db3WKVF82PAb1DMTgV3HGkvPQ) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $43.4k | 23:44:12 target +100% (live) @ $86.7k | +93% (+0.0084 SOL) |
| 23:38 | [ARS](https://trade.padre.gg/trade/solana/9FTZq95NkvZjGwxDPxTFJrJfCXZ2tARfpiXaLtqN481v) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $67.6k | 23:42:46 stop (live) @ $32.8k | -54% (-0.0058 SOL) |
| 23:29 | [MUSK WOW](https://trade.padre.gg/trade/solana/4Ha9jNS33z1ezcq4ED7aHaaNuEZwCjDUDa7CdrvZpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $23.6k | 23:42:44 gap through stop (live) @ $0.8k | -98% (-0.0105 SOL) |
| 23:20 | [Samsung](https://trade.padre.gg/trade/solana/32M7Y3ER15buy29WR9XiwcoaC7W5jErcgPMmSVipcyuc) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $24.8k | 23:40:58 gap through stop (live) @ $0.8k | -98% (-0.0103 SOL) |
| 23:38 | [ARS](https://trade.padre.gg/trade/solana/3q3eeE9VqgNaUsJzPTyuXS6QEWVi3FVVAZmDM1cQpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $15.6k | 23:39:01 stop (live) @ $7.6k | -54% (-0.0058 SOL) |
| 23:21 | [GTA6 Coin](https://trade.padre.gg/trade/solana/8vRiNzf1woEGb6ozRLWBpv5DiWVintyu6dLGJwtSpump) | LIVE +15s | failed: dev holds 11.2%; a holder has 9.8%; top 10 hold 51 | $23.3k | 23:25:12 stop (live) @ $11.3k | -54% (-0.0057 SOL) |
| 23:03 | [FIGHT](https://trade.padre.gg/trade/solana/7nLtHZK3xoqZLm5MpGxB6bbjuP3yJozGU8BFE6BSpump) | LIVE +15s | failed: dev holds 11.3%; a holder has 21.0%; top 10 hold 3 | $22.3k | 23:22:50 target +100% (live) @ $44.5k | +93% (+0.0106 SOL) |
| 23:12 | [JENSEN](https://trade.padre.gg/trade/solana/7NgsKKc8Sk7jfmvUyL48G1TmYpJJkaESPgtcPPMEpump) | LIVE +15s | failed: a holder has 9.5%; top 10 hold 50% | $23.5k | 23:13:43 stop (live) @ $11.1k | -55% (-0.0059 SOL) |
| 23:03 | [Washington](https://trade.padre.gg/trade/solana/J81mDhSJxr4kQoye67aZ5sDosQgVQXMjbi95CXDUw5eX) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $34.4k | 23:04:31 stop (live) @ $16.7k | -54% (-0.0061 SOL) |
| 22:54 | [washington](https://trade.padre.gg/trade/solana/H5Lv5o6WQ2mb1Km2hyiBYzoRQYXFqe94e1rm4Ju9pump) | LIVE +15s | ok | $60.3k | 23:04:05 stop (live) @ $29.2k | -54% (-0.0056 SOL) |
| 22:57 | [Washington](https://trade.padre.gg/trade/solana/7tAKytCP2uCy4JunrEnkjET1freXopABM7fk3Dgjz3Eu) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $14.1k | 22:57:41 target +100% (live) @ $28.3k | +93% (+0.0101 SOL) |
| 22:54 | [Washington](https://trade.padre.gg/trade/solana/43vt1SjwiUQrcqCS7ypVx4Lysp7vtnVbHiNVECwppump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $28.0k | 22:55:03 target +100% (live) @ $55.9k | +93% (+0.0096 SOL) |
| 22:45 | [QTC](https://trade.padre.gg/trade/solana/3ENavpdkzvFr3zysdV6RkY64kkk8gsvBXYY3XQRmpump) | LIVE +15s | failed: dev holds 9.7%; a holder has 22.0%; top 10 hold 36 | $22.4k | 22:47:04 gap through stop (live) @ $4.4k | -82% (-0.0093 SOL) |
| 22:35 | [Speed](https://trade.padre.gg/trade/solana/pVumwjZFBB1LzqDjaYdtSz8gSvcUAdeAYHCXReW7xhe) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $22.6k | 22:44:35 gap through stop (live) @ $0.5k | -99% (-0.0113 SOL) |
| 22:15 | [SEE ](https://trade.padre.gg/trade/solana/3GkJ7ALaRQNXNia5KgNFvWdGzEndT5j2q463Kx7Dpump) | LIVE +15s | failed: only 77 holders; dev wallet has 1000+ transactions | $8.1k | 22:15:44 stop (live) @ $3.9k | -55% (-0.0064 SOL) |
| 22:07 | [SOLANA](https://trade.padre.gg/trade/solana/7nWa2RdeRgVo2s43AW1CRDZZ7PF9KPPvTvZfbZSr9oJu) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $19.6k | 22:12:04 stop (live) @ $9.5k | -54% (-0.0065 SOL) |
| 21:53 | [AXOLOTL](https://trade.padre.gg/trade/solana/BftctwdVFddZUKLVxbdmnBf8S7v4ctMToLzSYZNHpump) | LIVE +15s | failed: 16 insider-network wallets | $17.2k | 22:10:47 target +100% (live) @ $34.4k | +94% (+0.0122 SOL) |
| 21:59 | [GOV WASTE](https://trade.padre.gg/trade/solana/2wLSMMEYRmG2ZojBsFbH6DGUfMED33u1CUW7WY9fpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $21.5k | 22:09:45 stop (live) @ $10.4k | -54% (-0.0067 SOL) |
| 22:07 | [SOLANA](https://trade.padre.gg/trade/solana/CFPR2thwC1TkgCFJKHZpxrXiWrBVgCWmPUcXmdhspump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $20.6k | 22:07:15 stop (live) @ $10.0k | -54% (-0.0065 SOL) |
| 20:59 | [FKG](https://trade.padre.gg/trade/solana/6Zp4HkYtb1aYGtvXczrFd2soCgdzAaeGrtN4vMbWpump) | LIVE +15s | failed: fell 22% while being checked; a holder has 5.9%; d | $3.2k | 22:01 time stop 55 min (no trades since) @ $1.8k | -47% (-0.0061 SOL) |
| 21:57 | [MOTY](https://trade.padre.gg/trade/solana/2qUpHCqHpzA96zXhiW5zTakztUzGGfAUTQ9CxBMopump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $53.1k | 21:59:35 gap through stop (live) @ $0.7k | -100% (-0.0130 SOL) |
| 20:40 | [Jackson](https://trade.padre.gg/trade/solana/FNSdcac4CS3SVMWo7J98ByVwQY3nRTmEAYbpY4MJpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $19.8k | 20:58:43 target +100% (live) @ $39.7k | +90% (+0.0112 SOL) |
| 20:37 | [bob](https://trade.padre.gg/trade/solana/7JzJtTcUwwaWChZ1FUSGqdjKiFRnPbz8fBr5yrGSpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $9.2k | 20:38:55 stop (live) @ $4.3k | -55% (-0.0071 SOL) |
| 20:32 | [Jackson](https://trade.padre.gg/trade/solana/3CXigm5pEeuvTP1gcaqKrZJdknzpxmBEiTxQLm5Vpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $25.7k | 20:35:49 gap through stop (live) @ $0.1k | -100% (-0.0129 SOL) |
| 20:30 | [QTC](https://trade.padre.gg/trade/solana/A72Fsrqegjcq62amJVC8xSdScucuBT4yPtVThGTknEEd) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $13.7k | 20:33 target +100% @ $27.4k | +94% (+0.0121 SOL) |
| 19:54 | [Pikku](https://trade.padre.gg/trade/solana/4a1LmSyc6jKDSuBscXR637LusJV8iYRY8DXKoGHopump) | LIVE +15s | failed: a holder has 7.1%; top 10 hold 53% | $30.4k | 20:15:06 target +100% (live) @ $60.8k | +93% (+0.0115 SOL) |
| 18:54 | [Blessed](https://trade.padre.gg/trade/solana/342vxsFoAY7ELZhJnp6E4WAP2QLwmnvAd4KigESYMe4U) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle) | $5.1k | 19:49:30 time stop 55 min (live) @ $5.5k | +3% (+0.0004 SOL) |
| 19:42 | [SOL](https://trade.padre.gg/trade/solana/EGUQGc5Vua2aGSC56ecg1TBbMXqtv25jay1x5ib3661x) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle); tic | $10.0k | 19:46:47 stop (live) @ $4.8k | -55% (-0.0069 SOL) |
| 19:18 | [QTC](https://trade.padre.gg/trade/solana/AWN19mNMLiGwFMqDJnkMZmMLWGy9nmmfxDJqwi8QiaXH) | LIVE +15s | failed: RugCheck danger: Single holder ownership; dev hold | $23.1k | 19:25:54 gap through stop (live) @ $0.2k | -100% (-0.0133 SOL) |
| 18:58 | [Quantism](https://trade.padre.gg/trade/solana/Hmz9tt1Qu2QrHFvo1bo5boqKDw8bH9ANwD26iLMEhJi7) | LIVE +15s | failed: a holder has 4.4%; dev wallet has 1000+ transactio | $11.1k | 19:02 target +100% @ $22.2k | +90% (+0.0114 SOL) |
| 17:52 | [CATOSHI](https://trade.padre.gg/trade/solana/C5wGDyBFLfjUxjRwA316VQTjYHWoPW49uNtUDNDupump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $17.4k | 18:47:40 time stop 55 min (live) @ $17.9k | -1% (-0.0001 SOL) |
| 18:40 | [Punch](https://trade.padre.gg/trade/solana/Am822AAh6j2QVpBho4mMsEMPfjjYoewvAkcxGreuUCUt) | LIVE +15s | failed: 8 insider-network wallets | $9.1k | 18:42:50 stop (live) @ $4.4k | -55% (-0.0073 SOL) |
| 18:39 | [SOLCAT](https://trade.padre.gg/trade/solana/6Bz1K67hhZopPghj7oZTxMkWFR3ELzS3uouh73z6pump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $115.5k | 18:41:14 stop (live) @ $54.2k | -55% (-0.0074 SOL) |
| 18:08 | [Pikku](https://trade.padre.gg/trade/solana/7nNyXs3zwEPz8fHTNLRX3WuqpriufvSd4caBmyfTpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $50.0k | 18:11:47 stop (live) @ $24.2k | -54% (-0.0074 SOL) |
| 17:22 | [SANTAHAT](https://trade.padre.gg/trade/solana/4it4auVMDWy5Bf4VhvYPhfV4LERvei5sTmyeKm5fj1Ru) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $139.0k | 17:24:40 stop (live) @ $66.5k | -54% (-0.0077 SOL) |
| 17:17 | [wX](https://trade.padre.gg/trade/solana/CjDv7pWuNa2L6xehoyywDR475SVYXR5mBWXa7cRapump) | LIVE +15s | failed: a holder has 4.0%; top 10 hold 30% | $10.7k | 17:17:27 stop (live) @ $5.1k | -55% (-0.0081 SOL) |
| 17:01 | [Thriller](https://trade.padre.gg/trade/solana/B8gYxJz7xKg5SsBTsTXu14XePpWpwEj7rdP3xzeQpump) | LIVE +15s | failed: 6 insider-network wallets | $16.1k | 17:09:20 gap through stop (live) @ $6.7k | -60% (-0.0091 SOL) |
| 16:57 | [BACKPAY](https://trade.padre.gg/trade/solana/556AxSrC9uSZYw8NXXsoftXdVtVbxf5DfaVc2FTHpump) | LIVE +15s | failed: a holder has 8.2%; only 94 holders | $11.3k | 16:59:30 gap through stop (live) @ $2.5k | -79% (-0.0125 SOL) |
| 15:53 | [Satoshi](https://trade.padre.gg/trade/solana/8t6k2x8L55EqgGMN8R9Hk7Um2Q3wq11ptameiV7gpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $21.5k | 16:51:24 time stop 55 min (live) @ $17.2k | -24% (-0.0042 SOL) |
| 16:00 | [POPPY](https://trade.padre.gg/trade/solana/3bXSExbxSVfsmk1KJzZhM7zgsHxGzrS2ofumeXJUpump) | LIVE +15s | failed: 7 insider-network wallets | $25.5k | 16:12:07 stop (live) @ $11.5k | -56% (-0.0097 SOL) |
| 16:07 | [Button](https://trade.padre.gg/trade/solana/DcYPuVQwdX5wydCRU3uMKTRU9oFuB3aWzpqZr128pump) | LIVE +15s | failed: a holder has 4.7%; top 10 hold 34% | $6.6k | 16:11:43 stop (live) @ $3.2k | -54% (-0.0092 SOL) |
| 15:04 | [STAKE](https://trade.padre.gg/trade/solana/AqBex8aZBTpXjkvxVfPGMgB82f5dzkDPpzFh1meVpump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle) | $2.6k | 16:04 time stop 55 min (no trades since) @ $1.8k | -37% (-0.0060 SOL) |
| 15:57 | [POPPY](https://trade.padre.gg/trade/solana/CCpGbF8sn2uvft7UHJF8DUxp2NvLvd32Zyp6Sxms9fEf) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $12.7k | 15:58:27 stop (live) @ $6.0k | -55% (-0.0097 SOL) |
| 15:42 | [POPPY](https://trade.padre.gg/trade/solana/BX1VgPjXrFqSRLnQYceYqXgMn8SCg1n2iaJGrV5cpump) | LIVE +15s | failed: already dumped 58% from its high in the last 15 mi | $61.6k | 15:44:15 stop (live) @ $28.9k | -55% (-0.0100 SOL) |
| 14:38 | [SpaceXSI](https://trade.padre.gg/trade/solana/E6spPUccfZVigen5b3k2PHmdRL8rrpWi1HGdVVxbpump) | LIVE +15s | failed: a holder has 30.0%; top 10 hold 31%; 6 insider-net | $23.8k | 15:06:54 target +100% (live) @ $47.6k | +94% (+0.0181 SOL) |
| 14:59 | [CelebrityGPT](https://trade.padre.gg/trade/solana/BTujAMUzMBZuHyy2v5Jb9u9qdZWVFcPLht8dfqLupump) | LIVE +15s | failed: a holder has 8.3%; top 10 hold 60%; 12 insider-net | $31.0k | 15:06:34 target +100% (live) @ $61.9k | +94% (+0.0171 SOL) |
| 14:46 | [FIGHT](https://trade.padre.gg/trade/solana/A8APrZSBrq3V2BCr49RddVqtMnRJTTVeDNWPZYNvpump) | LIVE +15s | failed: dev holds 9.6%; a holder has 5.2%; top 10 hold 35% | $6.4k | 15:01:53 gap through stop (live) @ $1.7k | -75% (-0.0141 SOL) |
| 14:59 | [CelebrityGPT](https://trade.padre.gg/trade/solana/YhSc6S2WMJzxniv7LaCLCiZ2SP9AAFDRn8hyW5bdwcU) | LIVE +15s | failed: a holder has 4.5%; top 10 hold 33% | $15.2k | 14:54:48 gap through stop (live) @ $4.2k | -74% (-0.0135 SOL) |
| 14:03 | [MICHAEL](https://trade.padre.gg/trade/solana/9vudqU2GiQ9He2rXaugNtPfhSAEfWsa1mbVPULUXKuhG) | LIVE +15s | failed: already dumped 56% from its high in the last 15 mi | $3.9k | 14:59:12 time stop 55 min (live) @ $2.1k | -49% (-0.0093 SOL) |
| 14:45 | [Solanians](https://trade.padre.gg/trade/solana/HEYcRZszmyRfXskSXrRyGGckAM6LaB6i6hmKixAopump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $25.0k | 14:46:43 stop (live) @ $11.9k | -54% (-0.0101 SOL) |
| 14:25 | [BASALT](https://trade.padre.gg/trade/solana/9AVbjg34nf2h9Kwt56Hr1qBzL6pnAgDZYtgewZ84MsRv) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $32.9k | 14:44:11 stop (live) @ $15.9k | -53% (-0.0105 SOL) |
| 14:27 | [Bollo](https://trade.padre.gg/trade/solana/BLioqXDpDGkYsRhBZCmFtKFpSS2t2iBhU6Xi4rZssYoR) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle) | $6.4k | 14:30:06 stop (live) @ $3.1k | -54% (-0.0106 SOL) |
| 13:35 | [QPERPS](https://trade.padre.gg/trade/solana/E6DSg5Xr7pL3jYPs5TDQtK65Sz1trHrezzxJYyKRpump) | LIVE +15s | failed: a holder has 4.3%; top 10 hold 32%; only 64 holder | $6.2k | 14:30:53 time stop 55 min (live) @ $7.4k | +13% (+0.0024 SOL) |
| 14:12 | [BASALT](https://trade.padre.gg/trade/solana/4iwV7J1nqbG77jPUH5sm6Y8J86JYD3aeK1f9vbFepump) | LIVE +15s | failed: a holder has 4.4%; dev wallet has 1000+ transactio | $5.7k | 14:15:09 target +100% (live) @ $11.4k | +91% (+0.0170 SOL) |
| 12:43 | [FIGHT](https://trade.padre.gg/trade/solana/9a5BQHjAVtu6WvLmQbnHs9Pku12Dp5c9gx9ciWutpump) | LIVE +15s | failed: dev holds 10.5%; a holder has 5.2%; top 10 hold 35 | $6.2k | 13:41:44 time stop 55 min (live) @ $7.0k | +8% (+0.0016 SOL) |
| 13:07 | [守拙](https://trade.padre.gg/trade/solana/5PLNo4DrJrL3wrz9DFbC8Fqpe3aiVMKAMvb2PW6dpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; dev hold | $10.7k | 13:07:56 gap through stop (live) @ $2.0k | -83% (-0.0163 SOL) |
| 12:55 | [Pokos](https://trade.padre.gg/trade/solana/DE7FxwYep9DHMDpu8XpT5KYBBWMDgZZCkYc3Ts55pump) | LIVE +15s | failed: first buyers took 31% of supply (snipe/bundle) | $13.8k | 13:06:44 stop (live) @ $6.7k | -54% (-0.0112 SOL) |
| 12:31 | [Najha](https://trade.padre.gg/trade/solana/72s4UZjoP6qizHXAUvGc5vDA42sA2sYpECT6EqJbJ1Di) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle) | $9.0k | 12:57:09 stop (live) @ $4.3k | -55% (-0.0113 SOL) |
| 11:32 | [EC](https://trade.padre.gg/trade/solana/9YGi5aBdMJrms9Ghqh4VWEXuB5cjXLLVKdptppzypump) | LIVE +15s | failed: 6 top wallets first used in the same 10 min (walle | $3.7k | 12:13:55 stop (live) @ $1.8k | -54% (-0.0131 SOL) |
| 10:59 | [Jai](https://trade.padre.gg/trade/solana/6WL9mR3F75CBfLjdDaVqKbKDSDmxwtyPVr76ogLepM97) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); fir | $3.1k | 11:58 time stop 55 min (no trades since) @ $2.1k | -34% (-0.0089 SOL) |
| 11:48 | [FIGHT](https://trade.padre.gg/trade/solana/CcFZVamxvPSFJTczLAKwk5vTTsgCNTqhMhg2USM8pump) | LIVE +15s | failed: dev holds 11.3%; a holder has 21.3%; top 10 hold 4 | $23.8k | 11:55:01 gap through stop (live) @ $4.3k | -83% (-0.0193 SOL) |
| 11:45 | [Ber](https://trade.padre.gg/trade/solana/8fUbkmDchyXydnwxUrAri4igjyXXrv2Hk8FbvcKMYX7z) | LIVE +15s | failed: 10 wallets bought in the launch block (bundle); fi | $8.3k | 11:54:05 stop (live) @ $4.0k | -54% (-0.0130 SOL) |
| 11:16 | [SpaceX](https://trade.padre.gg/trade/solana/9FyKpzz4MLPMoJuCtvH2aLdtmZuLve7WJgLfwrBYpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $22.9k | 11:44:06 gap through stop (live) @ $9.1k | -61% (-0.0157 SOL) |
| 11:22 | [FIGHT](https://trade.padre.gg/trade/solana/5Y4u844njSYsDRevEz6mKGYcb1tX2d4SgzHAmzj4pump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $6.6k | 11:30:17 stop (live) @ $3.0k | -56% (-0.0139 SOL) |
| 11:10 | [Nihilism](https://trade.padre.gg/trade/solana/CHzjRAZUFPRKYhnpNXsXGAcYqPYNURzcvdEpuPeupump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle) | $3.9k | 11:17:56 stop (live) @ $1.9k | -54% (-0.0142 SOL) |
| 11:07 | [WIKIPEDIA](https://trade.padre.gg/trade/solana/81SkoczVLTLrdxjbJGA6Edjuj6wwbQ11DXMgfYVhpump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle); a h | $13.6k | 11:13:49 stop (live) @ $6.6k | -54% (-0.0142 SOL) |
| 10:57 | [STC](https://trade.padre.gg/trade/solana/7XJGfBVnE9AjSCTLJpC3DtWQJ89kdn4jNfZJxweUpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $5.8k | 10:58:02 stop (live) @ $2.8k | -54% (-0.0146 SOL) |
| 10:36 | [TWEET](https://trade.padre.gg/trade/solana/2sWsi1mDChono7ek5n8YEC5BVU5KYsWtBx5Sm1Mp27mU) | LIVE +15s | failed: top 10 hold 31% | $13.8k | 10:51:50 stop (live) @ $6.5k | -54% (-0.0145 SOL) |
| 10:49 | [pilly](https://trade.padre.gg/trade/solana/G2LdbkAzQoCYFzkLppSYKSmmCgmGVpBPSySw5K3Ppump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); fir | $10.4k | 10:51:31 stop (live) @ $5.0k | -54% (-0.0147 SOL) |
| 10:47 | [STC](https://trade.padre.gg/trade/solana/8XCW715mcA8i4o8a77Tqe5WiLEyGbdC27KXDB7fzpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 34 | $5.6k | 10:49:53 target +100% (live) @ $11.1k | +91% (+0.0255 SOL) |
| 10:47 | [FIGHT](https://trade.padre.gg/trade/solana/btP5WomgfqmFLhUKbvBfybvzTE6BiQXQPMDCsDkpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 20.8%; top 10 hold 5 | $13.8k | 10:48:41 stop (live) @ $6.7k | -54% (-0.0151 SOL) |
| 10:39 | [FIGHT](https://trade.padre.gg/trade/solana/CDSs6LWJzdaSaVaQXVrnTpGcQNTUBMS7W237h9VPpump) | LIVE +15s | failed: dev holds 9.6%; a holder has 5.2%; top 10 hold 35% | $5.4k | 10:41:06 target +100% (live) @ $10.7k | +91% (+0.0243 SOL) |
| 09:23 | [QUACKNAP](https://trade.padre.gg/trade/solana/2o497m5qaYXkpXU1fPP7G4nHa3Fpw2AwefRi8eFQpump) | LIVE +15s | failed: already dumped 56% from its high in the last 15 mi | $2.3k | 10:23 time stop 55 min (no trades since) @ $1.8k | -24% (-0.0071 SOL) |
| 09:25 | [GTA 7 VII](https://trade.padre.gg/trade/solana/6aVcx69CQw2saSDDmAAhQ7BDyZDoW1LzmTGAvPqgWzeQ) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $20.6k | 10:22:14 time stop 55 min (live) @ $15.6k | -28% (-0.0081 SOL) |
| 10:13 | [MRV](https://trade.padre.gg/trade/solana/4Yhv34FoavcLc9xf37YBX1oGCkCm9et3KwruCMezpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $67.7k | 10:20:47 gap through stop (live) @ $29.6k | -58% (-0.0163 SOL) |
| 10:01 | [Sheep](https://trade.padre.gg/trade/solana/5PtLVFvFK77FXkScwMaWY3fp2c5U1kq9jnnn8Xyvpump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); fir | $4.5k | 10:09:11 stop (live) @ $2.2k | -54% (-0.0157 SOL) |
| 09:41 | [Anthropic](https://trade.padre.gg/trade/solana/DCKwoHpSn3yqndDngg7nmK3AdTsn1Umwaz4nCLcVJTKp) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $24.9k | 09:54:09 gap through stop (live) @ $0.5k | -98% (-0.0301 SOL) |
| 08:36 | [PC](https://trade.padre.gg/trade/solana/FVEQgvkva5NXQ7fpZQTB2jYeoKaGHir4sDkf11Popump) | LIVE +15s | failed: dev holds 10.2%; a holder has 5.2%; top 10 hold 35 | $6.0k | 09:31:04 target +100% (live) @ $11.9k | +91% (+0.0288 SOL) |
| 08:54 | [DOOM](https://trade.padre.gg/trade/solana/GyTkD8cFCExDbuBRnnfMPHwumFRv2nCmFmYCQSCppump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; a  | $22.6k | 09:01:58 target +100% (live) @ $45.3k | +95% (+0.0284 SOL) |
| 08:57 | [FOMO](https://trade.padre.gg/trade/solana/EGtKXTBVzueZ3CrzRDHMxSEjKcxMhKqtJisjF4AFpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $24.6k | 09:01:35 gap through stop (live) @ $0.5k | -98% (-0.0287 SOL) |
| 08:54 | [EI](https://trade.padre.gg/trade/solana/87ar6k4G3K2VidSrQD3y2kjCzQwA3dUCXdAYsDay3qqy) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle); Rug | $11.3k | 08:55:42 stop (live) @ $5.5k | -54% (-0.0162 SOL) |
| 08:43 | [MrBeast](https://trade.padre.gg/trade/solana/24LEgicBp8Zt7SneAQLeXz1nH2QPYfUGmUC6K1mqpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $24.3k | 08:47:19 gap through stop (live) @ $0.6k | -98% (-0.0309 SOL) |
| 08:18 | [Shrek](https://trade.padre.gg/trade/solana/CJqZWY8EYQDkXy9xs2TD4t2bodZ6kS18y1eKbxAnpump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); fir | $13.5k | 08:33:37 stop (live) @ $6.5k | -54% (-0.0180 SOL) |
| 08:24 | [STRAWBEARRY](https://trade.padre.gg/trade/solana/2NS5qkj5cZT9Y6gno419H8jxH2HRgy9ANwY6t1CGpump) | LIVE +15s | failed: 14 top wallets first used in the same 10 min (wall | $5.1k | 08:32:40 stop (live) @ $2.5k | -54% (-0.0179 SOL) |
| 08:13 | [PawsAI](https://trade.padre.gg/trade/solana/5BgyP6pRJScKqoMj1xkgPcasURMZ3bnkQ98Yb69Tpump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); fir | $9.0k | 08:14:35 stop (live) @ $4.4k | -54% (-0.0185 SOL) |
| 07:48 | [Struggle](https://trade.padre.gg/trade/solana/FXXsTJdBdT6dzax2p3HgRLRH1nN9JUJE49zfZUr7pump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle); fir | $8.6k | 07:48:14 stop (live) @ $3.9k | -56% (-0.0199 SOL) |
| 07:44 | [Silentmint](https://trade.padre.gg/trade/solana/45vDd8EUd4juxwj47Bc4GpQ18SbtXsy2Qb61Rk2Xpump) | LIVE +15s | failed: 13 wallets bought in the launch block (bundle) | $4.1k | 07:45:54 stop (live) @ $1.9k | -55% (-0.0200 SOL) |
| 06:43 | [WADDLE](https://trade.padre.gg/trade/solana/UkJJJJAd86ANhdMWrkbAdERnt5Byngyu1cP2k8Ppump) | LIVE +15s | failed: 4 top wallets first used in the same 10 min (walle | $18.1k | 07:41:45 time stop 55 min (live) @ $19.7k | +4% (+0.0015 SOL) |
| 07:16 | [FIGHT](https://trade.padre.gg/trade/solana/9gaLcoMGbGL623mEVvpdqMkRDgKsbGWGxnT8WSWLpump) | LIVE +15s | failed: a holder has 12.4%; top 10 hold 46% | $26.3k | 07:38:34 target +100% (live) @ $52.7k | +95% (+0.0314 SOL) |
| 07:22 | [QTC](https://trade.padre.gg/trade/solana/6AZwAM4uDRDsZ1PLUtQ43gzkv18bxACEVYznriWkpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 15.3%; top 10 hold 4 | $18.5k | 07:31 target +100% @ $37.0k | +91% (+0.0301 SOL) |
| 07:30 | [Blip](https://trade.padre.gg/trade/solana/Bk7sKaAJVHRozayJLX6YxXkmdNHezUoTCH4kTgA7pump) | LIVE +15s | failed: a holder has 21.1%; top 10 hold 46% | $24.3k | 07:33:42 gap through stop (live) @ $0.1k | -100% (-0.0330 SOL) |
| 07:09 | [CLAUDIA](https://trade.padre.gg/trade/solana/CaRvLr265ZmNWgV2A4wWwfYgicwx1adRRgLykAfZjxMY) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $24.2k | 07:30:37 target +100% (live) @ $48.5k | +95% (+0.0333 SOL) |
| 06:54 | [GTAVI](https://trade.padre.gg/trade/solana/CMVXfocH2GD6q32ncJU9EnjK37Z78Qgb1VDPD5cTpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $21.6k | 07:13:20 gap through stop (live) @ $1.7k | -93% (-0.0319 SOL) |
| 06:14 | [EVILSMILE](https://trade.padre.gg/trade/solana/4FrvxZBV4auym6s67uZxE22nNavAEGfit7BMxdj7pump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle) | $4.4k | 07:09:36 time stop 55 min (live) @ $3.5k | -24% (-0.0095 SOL) |
| 06:47 | [AMC](https://trade.padre.gg/trade/solana/8mu1DS365i2aqz9K1CaJVWXyp981VoPvTVqTCzbpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 18.3%; top 10 hold 5 | $16.4k | 06:58 target +100% @ $32.7k | +91% (+0.0314 SOL) |
| 06:47 | [NEOST](https://trade.padre.gg/trade/solana/5Rbk1tmdWmK8wkf6VcdPLjJkLy8TAASTiYeiMFmipump) | LIVE +15s | failed: bundle/first-buyer wallets still hold 9% (Terminal | $5.4k | 06:55:53 stop (live) @ $2.6k | -54% (-0.0185 SOL) |
| 06:42 | [JENSEN](https://trade.padre.gg/trade/solana/HUvN69yhjkhd6zfqaBXrhWmJLoVFAnkqktyt6yJhpump) | LIVE +15s | failed: a holder has 10.1%; top 10 hold 52% | $132.4k | 06:43:43 gap through stop (live) @ $26.8k | -81% (-0.0289 SOL) |
| 06:33 | [Moon](https://trade.padre.gg/trade/solana/EukTLLYb38NhQf3GEBwp3vT7J639SsayTxcWJ8Hipump) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle); fir | $8.1k | 06:36:13 gap through stop (live) @ $3.2k | -62% (-0.0231 SOL) |
| 06:26 | [AMC](https://trade.padre.gg/trade/solana/9hiAFrfJs532jYnsiYegJ4vr4VFJAjMVJVej1ryUpump) | LIVE +15s | failed: dev holds 7.3%; a holder has 14.8%; top 10 hold 49 | $15.3k | 06:29:00 stop (live) @ $7.2k | -55% (-0.0212 SOL) |
| 05:28 | [LITBARB](https://trade.padre.gg/trade/solana/CTbVU8Ehsp9mehsp1vMZNr5nEC3XYQxiiuFUtQdfpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $22.0k | 06:23:50 time stop 55 min (live) @ $13.0k | -43% (-0.0189 SOL) |
| 06:06 | [Next](https://trade.padre.gg/trade/solana/24gZCcHgLELkN5WQjxjBpMYcUKpBeUQZrUjJR93Rpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $12.6k | 06:07:40 gap through stop (live) @ $1.7k | -87% (-0.0356 SOL) |
| 04:58 | [DECOY](https://trade.padre.gg/trade/solana/3hGTv6kXhFyG4jE78Ed9EY9EYMCYdZbGPT7r1xecg4jM) | LIVE +15s | ok | $2.6k | 06:00 time stop 55 min (no trades since) @ $1.9k | -32% (-0.0150 SOL) |
| 05:58 | [Next](https://trade.padre.gg/trade/solana/9TveKSrHb17xC8mJA8mh6rdoWBdywRGfGeRPFDn5pump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $6.4k | 05:58:47 gap through stop (live) @ $1.7k | -74% (-0.0321 SOL) |
| 05:36 | [QTC](https://trade.padre.gg/trade/solana/Fk194TgAtMZvMnjXPUZ3K6USxTkzfYtWAJn9njEcpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 17.8%; top 10 hold 4 | $18.1k | 05:38 stop @ $8.8k | -54% (-0.0239 SOL) |
| 05:24 | [ACA](https://trade.padre.gg/trade/solana/8yxChhdMh6s5vQE6d3jePr5CSyAMWzDtPyMz91VBpump) | LIVE +15s | failed: 6 insider-network wallets | $14.4k | 05:24:43 stop (live) @ $7.0k | -54% (-0.0253 SOL) |
| 05:21 | [P ≠ NP](https://trade.padre.gg/trade/solana/6x5SjhZfnE6jBfzvd52WZZ3ANDaW89Sxpe4hnfhHpump) | LIVE +15s | failed: fell 37% while being checked | $4.8k | 05:24:00 gap through stop (live) @ $2.1k | -57% (-0.0270 SOL) |
| 04:46 | [FISHBILL](https://trade.padre.gg/trade/solana/9e3mYNHGRyAkY32n5zN4DEHGHnKMGeRnYWkodo9opump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; a  | $19.6k | 05:17 target +100% @ $39.2k | +91% (+0.0374 SOL) |
| 05:01 | [Miracle](https://trade.padre.gg/trade/solana/7xeTJSZNQVB6oCbGb6UDozfRwiXRbzPs4tQKkLevpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $34.6k | 05:03:32 stop (live) @ $16.8k | -53% (-0.0245 SOL) |
| 03:54 | [d/acc](https://trade.padre.gg/trade/solana/Evi89YtwYCmzvxiWFiyc6nKd1ACB3s5Dy3rgadJWqz5G) | LIVE +15s | failed: fell 22% while being checked | $2.3k | 04:56 time stop 55 min (no trades since) @ $1.8k | -25% (-0.0129 SOL) |
| 04:55 | [Nutti](https://trade.padre.gg/trade/solana/CFr4sdbzUjaj16kbH6Xj1FtdYfFBh31imW9smDUupump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle); a h | $5.7k | 04:55:52 target +100% (live) @ $11.4k | +91% (+0.0411 SOL) |
| 04:34 | [JENSEN](https://trade.padre.gg/trade/solana/F7DdQEcanb4fatGnUquBifVgiE4u8fE6weKApELhpump) | LIVE +15s | failed: dev holds 9.8%; a holder has 9.2%; top 10 hold 45% | $21.4k | 04:50:21 target +100% (live) @ $42.8k | +95% (+0.0404 SOL) |
| 04:34 | [hoss](https://trade.padre.gg/trade/solana/4wxZv2bqMAefXkcFxwP9qpBynC1Ev8hyXuCpTsespump) | LIVE +15s | failed: 10 wallets bought in the launch block (bundle); fi | $22.9k | 04:44 target +100% @ $45.8k | +91% (+0.0388 SOL) |
| 04:26 | [CLAUDIA](https://trade.padre.gg/trade/solana/EVqs2sYaSxErZMQgKpPHVUTGvJCsKFUZFJi4Tw1BRo8Z) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $28.7k | 04:40:38 target +100% (live) @ $57.3k | +95% (+0.0404 SOL) |
| 04:30 | [GTAVI](https://trade.padre.gg/trade/solana/3m4rnyap6pLZagJX4G46qN3SfeNjxqZJ4jbBC2mgpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; dev hold | $23.0k | 04:38:44 gap through stop (live) @ $1.3k | -95% (-0.0402 SOL) |
| 04:32 | [BAROZ](https://trade.padre.gg/trade/solana/6a8JNGxPaz2ChSNvEnwpQK4hB4Sp5Gh68RqajwPepump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; a  | $20.6k | 04:34:58 gap through stop (live) @ $6.5k | -69% (-0.0295 SOL) |
| 04:22 | [AMC](https://trade.padre.gg/trade/solana/9AkJkB9UkW2UUUVLCC4QgCxAdHgRwUQGYgwwMoQUpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 13.0%; top 10 hold 4 | $14.9k | 04:23:17 stop (live) @ $7.2k | -54% (-0.0235 SOL) |
| 04:05 | [SQL](https://trade.padre.gg/trade/solana/793z6SPbHNzWvaKCgQH7ZGJ1JcieEMrv4Bee5tRtcGHe) | LIVE +15s | failed: already dumped 63% from its high in the last 15 mi | $4.3k | 04:18:37 stop (live) @ $2.0k | -56% (-0.0252 SOL) |
| 04:08 | [JENSEN](https://trade.padre.gg/trade/solana/5QZXqGxV5F8MHpvRF6Yy8256qf7chLYJtsQBHPovpump) | LIVE +15s | failed: dev holds 11.2%; a holder has 9.7%; top 10 hold 49 | $23.5k | 04:12:35 gap through stop (live) @ $10.2k | -58% (-0.0267 SOL) |
| 03:46 | [PAWSE](https://trade.padre.gg/trade/solana/6FYgwpYi7zJfft9M4R4xDZXJxB3zZxg7Leio8Z4Cpump) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle) | $19.0k | 04:06:27 stop (live) @ $8.6k | -57% (-0.0286 SOL) |
| 03:44 | [PAWS](https://trade.padre.gg/trade/solana/C7VcXdVyyqMfXfiK6TpCkHLriKQ5jGRX2cXWCxpPpump) | LIVE +15s | failed: 6 top wallets first used in the same 10 min (walle | $6.8k | 04:05:27 target +100% (live) @ $13.6k | +91% (+0.0460 SOL) |
| 04:02 | [Apu](https://trade.padre.gg/trade/solana/AN7XN4haTWVyaNTqquqvUPFvjVfnRCCjuHnB9odtpump) | LIVE +15s | failed: 14 wallets bought in the launch block (bundle); a  | $12.2k | 04:04:22 stop (live) @ $5.9k | -54% (-0.0257 SOL) |
| 03:19 | [KOLFILES](https://trade.padre.gg/trade/solana/8AQaCre5qSeCoAwdGBmwLUrpAeEKS3FinrqBRv5Lpump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle) | $16.6k | 04:03:48 stop (live) @ $8.1k | -54% (-0.0263 SOL) |
| 03:52 | [SQLCARDS](https://trade.padre.gg/trade/solana/Hy35NXN8d9ECzkrKYFZKZTzW1919CwqvkZGvXdYjpump) | LIVE +15s | failed: 17 wallets bought in the launch block (bundle) | $6.4k | 03:59:46 stop (live) @ $3.1k | -54% (-0.0270 SOL) |
| 03:47 | [HPD](https://trade.padre.gg/trade/solana/8w3EpRzBoo7FSrQNThwecmMGAy4XnPc4wMJkcqTpump) | LIVE +15s | failed: a holder has 9.5% | $5.2k | 03:57:35 stop (live) @ $2.5k | -54% (-0.0270 SOL) |
| 02:57 | [LILBOO](https://trade.padre.gg/trade/solana/UTBLWADtnewbbhsnQN22biQ5WHFK7mzXWPTspPgpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $23.8k | 03:51:55 time stop 55 min (live) @ $28.0k | +15% (+0.0072 SOL) |
| 03:34 | [cat](https://trade.padre.gg/trade/solana/HfN6yAGWWoQ31WHFhKhDDbT7vRXX8sPBtpNUaLMxpump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); fir | $6.3k | 03:35:24 stop (live) @ $3.0k | -54% (-0.0265 SOL) |
| 03:31 | [TERELAC](https://trade.padre.gg/trade/solana/3VkxfUKb2nRuTfKxHxg76Cp5LxK2auQJax5pRyvPpump) | LIVE +15s | failed: 6 top wallets first used in the same 10 min (walle | $12.0k | 03:34:47 target +100% (live) @ $24.0k | +91% (+0.0452 SOL) |
| 02:34 | [GATES](https://trade.padre.gg/trade/solana/HZvJ2xA56qj87ER27ZM77fUncsmbevHULC1844Lvpump) | LIVE +15s | failed: 6 insider-network wallets | $13.3k | 03:29:05 time stop 55 min (live) @ $10.2k | -27% (-0.0126 SOL) |
| 03:22 | [HPD](https://trade.padre.gg/trade/solana/H8bXtiB2yxF4ePNaT4k8T61Z5tqGxyCBnH1GEFQrpump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle) | $5.8k | 03:23:29 stop (live) @ $2.8k | -54% (-0.0276 SOL) |
| 03:07 | [PQC-Panic](https://trade.padre.gg/trade/solana/Cn1mz98BrbYz7A3ZGWF7HN68XNKf2xryK2gxjpCTpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $19.1k | 03:21:10 target +100% (live) @ $38.3k | +95% (+0.0480 SOL) |
| 03:07 | [0xB00B5](https://trade.padre.gg/trade/solana/AZjYocLo1SC2gaAXzazLbD1KQSbch5ts6kbPxUFpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $22.6k | 03:08:44 gap through stop (live) @ $10.1k | -57% (-0.0285 SOL) |
| 02:47 | [QTC](https://trade.padre.gg/trade/solana/2CQ1q6p3mkydB6EenFK5qxHVbxMytknrWQnbojm6pump) | LIVE +15s | failed: dev holds 11.2%; a holder has 21.7%; top 10 hold 4 | $24.2k | 03:04:27 target +100% (live) @ $48.5k | +95% (+0.0450 SOL) |
| 02:59 | [SEED](https://trade.padre.gg/trade/solana/Bf1GjDfoG5yh8xXh9sAXhkk4AFJy93HwV5tCtb7Bpump) | LIVE +15s | failed: 7 top wallets first used in the same 10 min (walle | $17.5k | 03:02:18 stop (live) @ $8.5k | -54% (-0.0266 SOL) |
| 02:48 | [Tenmusu](https://trade.padre.gg/trade/solana/7JE5xCdFesgb9o5fda9gyZ9qngGMRLQAJ47abyoMpump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); a h | $5.1k | 02:49:05 target +100% (live) @ $10.2k | +91% (+0.0433 SOL) |
| 02:13 | [BITCOINER](https://trade.padre.gg/trade/solana/BwimdpWYXYF94ZitFjo38PTURnDrnjoyt7HTV4rXpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $220.8k | 02:31:36 stop (live) @ $107.1k | -53% (-0.0292 SOL) |
| 02:05 | [Suki](https://trade.padre.gg/trade/solana/DUwKs6wdi1BzRW5hKogSYpDPtHesLLWVzzR4sKU4pump) | LIVE +15s | failed: a holder has 24.3%; top 10 hold 61% | $63.3k | 02:31:37 gap through stop (live) @ $15.8k | -76% (-0.0421 SOL) |
| 02:06 | [MRV](https://trade.padre.gg/trade/solana/AcyReodKVvVhvVrXs9ecHwnUKRDq3fhxqZyDVAVypump) | LIVE +15s | failed: dev holds 11.2%; a holder has 4.7%; top 10 hold 33 | $23.9k | 02:25:21 stop (live) @ $11.5k | -53% (-0.0295 SOL) |
| 02:13 | [PumpFrog](https://trade.padre.gg/trade/solana/ATSgEAfycVBsUFTZ4ncryqnpphh6WckJnywc8fEKpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $279.1k | 02:15:25 gap through stop (live) @ $125.4k | -56% (-0.0312 SOL) |
| 02:11 | [0xB00B5](https://trade.padre.gg/trade/solana/97fna2V4jJbVmKsTcqNp7nkDaduse94u1R458Lf1pump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle) | $5.7k | 02:14:57 stop (live) @ $2.7k | -54% (-0.0300 SOL) |
| 01:05 | [FIGHT](https://trade.padre.gg/trade/solana/EkUp4WGdk6H91k8n3pcoQbWRAWtbi4iuQen8YN6Lpump) | LIVE +15s | failed: dev holds 9.6%; a holder has 5.2%; top 10 hold 34% | $1.7k | 02:07 time stop 55 min (no trades since) @ $1.7k | -7% (-0.0043 SOL) |
| 01:53 | [Fort Hood](https://trade.padre.gg/trade/solana/45w2GAeCqsexaWgbjaCMAUe8mgRHTxnyyLUK6NEwpump) | LIVE +15s | failed: a holder has 16.5% | $94.6k | 01:59:45 gap through stop (live) @ $42.4k | -56% (-0.0323 SOL) |
| 01:32 | [QTC](https://trade.padre.gg/trade/solana/HJbDaGMLSP7bfbcxod3g5Y2VAxbGY6YCg7WUcBHLpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 24.0%; top 10 hold 4 | $19.1k | 01:40 target +100% @ $38.2k | +92% (+0.0501 SOL) |
| 00:59 | [Thesis](https://trade.padre.gg/trade/solana/2qY1QnGgiV2LUxg4dnUM1ZRAT9rKpRTVjzrpjzY4pump) | LIVE +15s | failed: RugCheck danger: Low Liquidity; a holder has 7.1% | $1.8k | 01:28:13 gap through stop (live) @ $0.5k | -76% (-0.0485 SOL) |
| 01:23 | [SOLAINER](https://trade.padre.gg/trade/solana/BFoNvpA1rmegjk2NmkQSudyPWiqWUYJk2Dcatq5Npump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle) | $5.3k | 01:25:28 stop (live) @ $2.5k | -55% (-0.0321 SOL) |
| 01:14 | [FIGHT](https://trade.padre.gg/trade/solana/8PPu8hp1CTssEJtwF8iL1qX2AZWpDjmcMG81Cydapump) | LIVE +15s | failed: dev holds 11.2%; a holder has 21.9%; top 10 hold 4 | $24.4k | 01:20:43 stop (live) @ $11.8k | -53% (-0.0332 SOL) |
| 00:42 | [LIFT](https://trade.padre.gg/trade/solana/64tHAhLRANfe2YPiq4nRcsgpdP5zG9M7oigxhQ3Hpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $71.8k | 01:19:50 gap through stop (live) @ $22.1k | -70% (-0.0492 SOL) |
| 00:05 | [Tempura](https://trade.padre.gg/trade/solana/2ZV7hTgPb2TURWWqkqtmP1aUNrcgK8x3bCXSdU1jpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $23.2k | 01:00:33 time stop 55 min (live) @ $18.0k | -25% (-0.0174 SOL) |
| 00:50 | [LILPUMP](https://trade.padre.gg/trade/solana/6vUw5SMFvCsXWB59C8u9jREDqptV435XLjnFFkJpump) | LIVE +15s | failed: already dumped 63% from its high in the last 15 mi | $24.1k | 00:54:48 stop (live) @ $11.7k | -53% (-0.0345 SOL) |
| 00:44 | [Clavmas](https://trade.padre.gg/trade/solana/HRkM5uKdaAWgmS4cvWb5hficY5Pi7sSMzgiasf4Cpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; dev hold | $10.2k | 00:45:28 gap through stop (live) @ $1.9k | -82% (-0.0576 SOL) |
| 00:38 | [quant ](https://trade.padre.gg/trade/solana/A1yQmTwNfJ8mPuxiSY31KKor1gD46iUEgdRtXSxbpump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle); a h | $12.9k | 00:45:14 stop (live) @ $6.2k | -54% (-0.0377 SOL) |
| 00:27 | [Clavicular](https://trade.padre.gg/trade/solana/DF5jRgFuGt7mXWbJjZMqJFsCfcgRRBSYcRoKaZSCpump) | LIVE +15s | failed: a holder has 10.0% | $7.0k | 00:29:15 stop (live) @ $3.4k | -54% (-0.0398 SOL) |
| 00:23 | [ENU](https://trade.padre.gg/trade/solana/6qTsWYkqYzSrGWMbErpqUazrPv6GqL2i38nfih98pump) | LIVE +15s | failed: first buyers took 24% of supply (snipe/bundle) | $8.3k | 00:28:53 stop (live) @ $4.0k | -54% (-0.0398 SOL) |
| 00:13 | [.ass](https://trade.padre.gg/trade/solana/F9ZDgrLkYuFPbb4XEj87VrtjdwZf5WNpNH3NG2zVpump) | LIVE +15s | failed: 9 insider-network wallets | $24.2k | 00:20:02 target +100% (live) @ $48.4k | +95% (+0.0676 SOL) |
| 23:36 | [Suki](https://trade.padre.gg/trade/solana/3dNUmxtnkBe9NfUy8Nky1zVGL7vpAVZvdVWrSdVApump) | LIVE +15s | failed: dev holds 10.6%; a holder has 21.2%; top 10 hold 3 | $22.7k | 23:47:16 gap through stop (live) @ $0.7k | -97% (-0.0746 SOL) |
| 23:37 | [QAURA](https://trade.padre.gg/trade/solana/9UZVhssVEckj7BHx7H7AW1W3godJgW8eU3Kd4Ygnpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $232.8k | 23:39:51 stop (live) @ $112.5k | -53% (-0.0405 SOL) |
| 23:19 | [MSX](https://trade.padre.gg/trade/solana/MSXTrUa1BRrs38HnF9dFkbRmKxFDZ4T7E2iYcLUtqeS) | LIVE +15s | failed: dev holds 5.0%; a holder has 4.5% | $6.2k | 23:19:34 target +100% (live) @ $12.5k | +95% (+0.0698 SOL) |
| 23:18 | [Method](https://trade.padre.gg/trade/solana/CsDcpDpdMMqeYv4qpHBFRBVsyw73JtkC1mNryj2epump) | LIVE +15s | failed: 20 wallets bought in the launch block (bundle) | $7.2k | 23:18:44 stop (live) @ $3.5k | -54% (-0.0403 SOL) |
| 22:45 | [WORTHLESS](https://trade.padre.gg/trade/solana/2oRgkQZrKyfxfgmKdqMVURgrC8d96jEz1JxZPtiUpump) | LIVE +15s | failed: bundle/first-buyer wallets still hold 7% (Terminal | $5.1k | 22:52 target +100% @ $10.2k | +92% (+0.0659 SOL) |
| 22:36 | [275X](https://trade.padre.gg/trade/solana/C1inoKDb7FW5ZtCUfsunGrkY1ZS4UZuf8RVR2LZpzgR2) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $23.2k | 22:37:55 stop (live) @ $10.4k | -56% (-0.0415 SOL) |
| 22:12 | [Tesla](https://trade.padre.gg/trade/solana/3jAiQ3k7HNv79L3fjRQYkm8Gwk7nPhzVcxqGDYefpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $23.2k | 22:28:12 target +100% (live) @ $46.3k | +95% (+0.0661 SOL) |
| 22:07 | [Singularity](https://trade.padre.gg/trade/solana/C3wCv3NwTTLW9czPXgQWEC8DuhYvtwfQTzduxTkppump) | LIVE +15s | failed: ticker already ran 2x before (not OG); bundle not  | $48.5k | 22:15:35 target +100% (live) @ $97.1k | +95% (+0.0631 SOL) |
| 22:14 | [Cockroach](https://trade.padre.gg/trade/solana/GypF641gjmrUcpq7yUscUpqNQa1UVP6fJ8aYAttQiGmT) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $16.9k | 22:15:11 stop (live) @ $8.2k | -53% (-0.0365 SOL) |
| 21:32 | [Tesla Throne](https://trade.padre.gg/trade/solana/F5pyxdpZJGbnkGdaf4JNUPKaLhJxg2M36NDn2exCpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $31.6k | 22:09:47 target +100% (live) @ $63.1k | +95% (+0.0620 SOL) |
| 21:53 | [WBTC](https://trade.padre.gg/trade/solana/Ci1i2Sx7Ep96iDc8KmxmVe3BDooEiHf7MnbdwvbTpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $279.7k | 21:54:12 gap through stop (live) @ $115.3k | -60% (-0.0408 SOL) |
| 21:20 | [Xwrapped](https://trade.padre.gg/trade/solana/2yYvgZ11XdPeGh19ePknFqC9jC65978Z1LVqcF7hpump) | LIVE +15s | ok | $8.4k | 21:41:27 target +100% (live) @ $16.8k | +92% (+0.0647 SOL) |
| 21:28 | [s/acc](https://trade.padre.gg/trade/solana/3emTFwvSzn8EQ2SyjBUFNteSvsoSBiXXQHTrAJWwpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $27.9k | 21:31:23 stop (live) @ $13.5k | -53% (-0.0362 SOL) |
| 21:31 | [Schrodingers](https://trade.padre.gg/trade/solana/9kmSFZe6Ut4z4ieX4oTdL5FWKjxWJEHQstx7MuwGpump) | LIVE +15s | failed: a holder has 10.0% | $6.4k | 21:30:35 stop (live) @ $3.1k | -54% (-0.0368 SOL) |
| 20:48 | [huang](https://trade.padre.gg/trade/solana/AYg4UseSZMR6id5hHy6KHRY7NicBvLh7X4tKRzpypump) | LIVE +15s | failed: dev holds 10.6%; a holder has 21.7%; top 10 hold 4 | $24.6k | 21:28:02 stop (live) @ $11.7k | -54% (-0.0397 SOL) |
| 20:59 | [Houseshare](https://trade.padre.gg/trade/solana/7QUQmPxBi4FkoRJELZUbn58bZ1MEbRuJakb3HCyqpump) | LIVE +15s | failed: a holder has 10.0% | $20.0k | 20:59:28 stop (live) @ $9.6k | -53% (-0.0386 SOL) |
| 19:56 | [FROGGY](https://trade.padre.gg/trade/solana/DEdc4XS2natiKg8A2C2e7Rh1e17EdVCFEQkHi5NApump) | LIVE +15s | failed: a holder has 4.3%; dev wallet has 1000+ transactio | $2.8k | 20:53:29 time stop 55 min (live) @ $1.8k | -39% (-0.0305 SOL) |
| 20:45 | [DOOM](https://trade.padre.gg/trade/solana/ENJWvWhje5rgKTpuQQZQq1zQG8QKVmr7mWbZSH6npump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $18.6k | 20:47:37 target +100% (live) @ $37.1k | +95% (+0.0674 SOL) |
| 20:40 | [huang](https://trade.padre.gg/trade/solana/31DEw4g3UXP9du5AMPZSXW9EQfDdBdhMudzxNTytpump) | LIVE +15s | failed: dev holds 11.2%; a holder has 21.2%; top 10 hold 4 | $26.9k | 20:43:27 gap through stop (live) @ $4.7k | -83% (-0.0613 SOL) |
| 20:28 | [ZRADAR](https://trade.padre.gg/trade/solana/DcVTJyH8hCpdKkh8Yuk9vX6BVbZvr4DTfC1dQiExpump) | LIVE +15s | failed: 19 wallets bought in the launch block (bundle) | $12.3k | 20:37:20 stop (live) @ $6.0k | -54% (-0.0406 SOL) |
| 20:03 | [huang](https://trade.padre.gg/trade/solana/6tpxejZ7jThmt6pPNxQqDcfjUBu29KrW42cgPyP6pump) | LIVE +15s | failed: dev holds 11.2%; a holder has 21.6%; top 10 hold 4 | $24.2k | 20:19:49 gap through stop (live) @ $3.2k | -87% (-0.0676 SOL) |
| 19:53 | [SpaceX](https://trade.padre.gg/trade/solana/7p6PgjaFWtKWYJuPESep66ik1jngrLarRQYCGAwKpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $22.4k | 20:20:00 target +100% (live) @ $44.9k | +95% (+0.0746 SOL) |
| 20:07 | [ai/dec](https://trade.padre.gg/trade/solana/95bfX2adsrL1g3CXcr64Dgwm9oVMzJkZRKcMUf3rpump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle) | $20.5k | 20:12 stop @ $10.0k | -54% (-0.0415 SOL) |
| 18:58 | [HASHGATE](https://trade.padre.gg/trade/solana/FqipVXYc4HDL6ZsHZ69G1JQnHAs2q9sXW4DFLaUcpump) | LIVE +15s | failed: already dumped 62% from its high in the last 15 mi | $2.0k | 19:59 time stop 55 min (no trades since) @ $1.7k | -17% (-0.0123 SOL) |
| 19:39 | [maxxxing](https://trade.padre.gg/trade/solana/4EtuAKxrk6qbJnmHDc2YAHchLMwjxFtKMfTJS4DaRTjq) | LIVE +15s | failed: RugCheck danger: Single holder ownership; dev hold | $53.3k | 19:40:05 target +100% (live) @ $106.6k | +95% (+0.0712 SOL) |
| 19:35 | [GAYTES](https://trade.padre.gg/trade/solana/5Xpr5skwZWb49hV1apwPtGzTVWn3YL7sb1Gbrnkspump) | LIVE +15s | failed: a holder has 6.5%; top 10 hold 31% | $8.6k | 19:38:13 target +100% (live) @ $17.2k | +92% (+0.0654 SOL) |
| 19:19 | [Clavicular](https://trade.padre.gg/trade/solana/9KaZzfhaLxa1TyS3Bj9A47tc8pK93XJySEwtSxBtBsb3) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $52.9k | 19:27:52 target +100% (live) @ $105.7k | +95% (+0.0668 SOL) |
| 19:25 | [Tolean](https://trade.padre.gg/trade/solana/7onpTdBZTq6JTe6VnXaEe84xdqfhZphbCDphsYo5orYz) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $14.0k | 19:25:46 stop (live) @ $6.8k | -53% (-0.0368 SOL) |
| 19:20 | [Zanara](https://trade.padre.gg/trade/solana/HRCqjmrfZwg76rJZG6WPgHCSpPYV9o5M793MzrwdSArJ) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $9.7k | 19:24:06 stop (live) @ $4.7k | -53% (-0.0359 SOL) |
| 18:50 | [QTC](https://trade.padre.gg/trade/solana/7dYdQB5gwVu6SC7VGVMJoQ3rS9BDEppsFCD5J9pQpump) | LIVE +15s | failed: dev holds 7.4%; a holder has 23.5%; top 10 hold 44 | $24.6k | 19:20:48 target +100% (live) @ $49.3k | +95% (+0.0687 SOL) |
| 19:18 | [MOG](https://trade.padre.gg/trade/solana/QkRjbY4jsb8XykcYn79w2RAwc1U1x4MR2A7EoAhouda) | LIVE +15s | failed: fell 25% while being checked; ticker already ran 2 | $6.1k | 19:20:11 stop (live) @ $2.9k | -54% (-0.0376 SOL) |
| 19:10 | [Clavicular](https://trade.padre.gg/trade/solana/Fh5VuDt3fX4bjkJkx5tL2662vEMdYyYHVQFSLAW62EZB) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle) | $3.9k | 19:14:16 stop (live) @ $1.9k | -54% (-0.0386 SOL) |
| 18:21 | [Elon TRUE](https://trade.padre.gg/trade/solana/3oGMRKP1s3AaRkndBNgQZv5RCDLkmv7n9rE6DWjXpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $22.3k | 18:44 target +100% @ $44.6k | +95% (+0.0673 SOL) |
| 18:23 | [Optus](https://trade.padre.gg/trade/solana/5EbnoAFtBB3qHc41hxu1XKHKiVeh5G5AdwnfUFS8pump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle); Rug | $10.6k | 18:26:17 stop (live) @ $5.2k | -54% (-0.0378 SOL) |
| 18:10 | [PushCoin](https://trade.padre.gg/trade/solana/7tFCQKaRTBfP2Fx824udboQeibJEQ8pbPyYNjGjdpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $277.6k | 18:10:05 gap through stop (live) @ $114.1k | -60% (-0.0436 SOL) |
| 17:58 | [PQC](https://trade.padre.gg/trade/solana/DoHoFUfQsY5tKdeiPQhbeLit64WXoxNsvmhcB4Ctpump) | LIVE +15s | failed: already dumped 66% from its high in the last 15 mi | $84.1k | 18:00:42 stop (live) @ $40.8k | -53% (-0.0394 SOL) |
| 17:47 | [MRV](https://trade.padre.gg/trade/solana/HmUMW2KuZ6XxQP9qGmKeVj2JGEYkyi2jRyMGkNZtpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $6.7k | 17:56:25 stop (live) @ $3.2k | -54% (-0.0435 SOL) |
| 17:48 | [HMaxing](https://trade.padre.gg/trade/solana/C7W1XJY3CzJwdhWZvFQRZqVURVaPnVyYH4i52Qf9pump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; dev hold | $10.1k | 17:50:28 gap through stop (live) @ $2.0k | -81% (-0.0653 SOL) |
| 16:51 | [MPC](https://trade.padre.gg/trade/solana/7cUv9J5N7CV3587EKqxADzBYE4M4x6AazpuT7v7tpump) | LIVE +15s | failed: dev holds 11.2%; a holder has 18.7%; top 10 hold 4 | $24.7k | 17:46:18 time stop 55 min (live) @ $27.6k | +9% (+0.0082 SOL) |
| 17:41 | [Washington](https://trade.padre.gg/trade/solana/DK5XELbryz684piv7n67b54Dv4kSC4vDdeY65j8k6qTu) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle) | $9.9k | 17:45:16 stop (live) @ $4.6k | -55% (-0.0453 SOL) |
| 17:39 | [Jesus](https://trade.padre.gg/trade/solana/CSH7CWtvUEMZXU1pVdCULEKYz7qAKXknX7A64xdGpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $6.2k | 17:40:47 gap through stop (live) @ $2.7k | -58% (-0.0493 SOL) |
| 17:31 | [Hare](https://trade.padre.gg/trade/solana/FTJZpjFx8nxoDmvz89woKZrnTFksyK4z1NmyyNZLpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $22.6k | 17:34:36 target +100% (live) @ $45.2k | +95% (+0.0769 SOL) |
| 17:12 | [Jesus](https://trade.padre.gg/trade/solana/FKAT3vXHpG8hNS2PzLYLNhyMmSGNXf2RPTiHV7VMpump) | LIVE +15s | failed: dev holds 8.2%; a holder has 5.2%; top 10 hold 35% | $5.8k | 17:14:31 stop (live) @ $2.7k | -56% (-0.0463 SOL) |
| 16:35 | [VAULT](https://trade.padre.gg/trade/solana/PqNvkyyBpX9dFxExuMP9uytvE3yoCuor9fixVrPpump) | LIVE +15s | failed: a holder has 6.0%; top 10 hold 32% | $5.9k | 17:08:17 stop (live) @ $2.9k | -54% (-0.0428 SOL) |
| 16:44 | [QTC](https://trade.padre.gg/trade/solana/9mZnHBeYtjaCwD3PfW8Gsbk3SLcCqj3RM8SQMG18pump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $6.6k | 16:56:25 stop (live) @ $3.0k | -56% (-0.0465 SOL) |
| 16:30 | [GTA 6](https://trade.padre.gg/trade/solana/9Hjfji65gE8U668Ns9GUyZ697GpRnnW91ZqpiGNZpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $24.4k | 16:45:49 target +100% (live) @ $48.8k | +95% (+0.0763 SOL) |
| 16:16 | [PANIC](https://trade.padre.gg/trade/solana/AnrjMvnU8YJF1eNQ61v6ttWyhrewbD8KuWADUczGpump) | LIVE +15s | failed: a holder has 34.2%; top 10 hold 71% | $20.6k | 16:41 target +100% @ $41.3k | +95% (+0.0729 SOL) |
| 16:24 | [ZRO](https://trade.padre.gg/trade/solana/GruHV1Xuigt3ayeXsBRR16MaFPhHLc3rC9QL299gpump) | LIVE +15s | failed: 5 top wallets first used in the same 10 min (walle | $2.4k | 16:29:27 target +100% (live) @ $4.7k | +92% (+0.0701 SOL) |
| 15:39 | [Jesus](https://trade.padre.gg/trade/solana/38MrAv5fqokgdkEjhnMRaPVPPZJT7acopFnHQnwnpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 21.9%; top 10 hold 5 | $12.8k | 15:44:15 stop (live) @ $6.0k | -55% (-0.0446 SOL) |
| 15:31 | [BUFFETT](https://trade.padre.gg/trade/solana/EAJQzsbVu2gkPpe7FEwNMTbmZCmDfTDZF8W8HZsApump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 34 | $18.9k | 15:35 stop @ $9.2k | -54% (-0.0433 SOL) |
| 15:25 | [BUNKERS](https://trade.padre.gg/trade/solana/67hY6Q24XwKcZxY3dnTNyCRnHJVzkJqCk8fYGxEHpump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle); fir | $12.6k | 15:29:38 stop (live) @ $6.1k | -54% (-0.0445 SOL) |
| 15:19 | [QTC](https://trade.padre.gg/trade/solana/5qPwtG9ott27cCrihw2Z4oFe427q7rMQEVLiXfjKpump) | LIVE +15s | failed: dev holds 11.2%; a holder has 21.7%; top 10 hold 5 | $22.3k | 15:20:18 gap through stop (live) @ $6.0k | -74% (-0.0636 SOL) |
| 15:00 | [P=NIS](https://trade.padre.gg/trade/solana/BuqG88GdK21pmCrAQkQnp42iqtSujNMjLqMoQtgQpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.1%; top 10 hold 36 | $18.1k | 15:10 stop @ $8.8k | -54% (-0.0475 SOL) |
| 14:46 | [QTC](https://trade.padre.gg/trade/solana/HJQopoakmp739JJi8Yxoy5gV1YEXo4LChwv4okyzpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $6.5k | 14:46:54 stop (live) @ $3.1k | -55% (-0.0500 SOL) |
| 14:07 | [QBRO](https://trade.padre.gg/trade/solana/HbracREvysCA9ooiZUfBHfQr1gQm5ZVC9DjhiRx3tkXZ) | LIVE +15s | failed: RugCheck danger: Single holder ownership; dev hold | $32.2k | 14:43:32 target +100% (live) @ $64.4k | +95% (+0.0799 SOL) |
| 13:42 | [GLOOP](https://trade.padre.gg/trade/solana/DQgUXpSMaBRUFYR68HQT2v1dhALrevDerPq8W18Qpump) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle) | $5.8k | 14:36:59 target +100% (live) @ $11.6k | +92% (+0.0774 SOL) |
| 14:29 | [MINER](https://trade.padre.gg/trade/solana/5AYMFBZwmVES9e3zZXxm7EcAy7fUeK8qQ7kWECWTpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $18.5k | 14:29:14 stop (live) @ $9.0k | -53% (-0.0450 SOL) |
| 14:08 | [Orion](https://trade.padre.gg/trade/solana/5tKa8eRJwZGdjjYV9z3X7yETyARwNF37iw8xqMwFpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $20.5k | 14:17:57 target +100% (live) @ $41.0k | +95% (+0.0798 SOL) |
| 13:42 | [CHUDDHA](https://trade.padre.gg/trade/solana/BxQhXQ7cZNyjfEedgV8qBBbUqWY7jN77xfBQvjMApump) | LIVE +15s | failed: 4 top wallets first used in the same 10 min (walle | $9.3k | 14:12:50 stop (live) @ $4.5k | -54% (-0.0452 SOL) |
| 14:03 | [zebi](https://trade.padre.gg/trade/solana/6crHeTt3XZ6vYf6w8qVrdgt93xZhoezHbUMSexpFpump) | LIVE +15s | failed: already dumped 61% from its high in the last 15 mi | $3.6k | 14:04:43 stop (live) @ $1.7k | -54% (-0.0461 SOL) |
| 13:50 | [bobby](https://trade.padre.gg/trade/solana/CwC78DRUtuvASVh8KJ81suwZfkciAFpm5PsKb9aipump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $10.5k | 13:59:03 stop (live) @ $4.9k | -55% (-0.0461 SOL) |
| 13:45 | [NVIDIA](https://trade.padre.gg/trade/solana/C3wPXv8dBto4DuwPmPgWi3hveY9KHgwZSfJt33sMpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $22.2k | 13:57 target +100% @ $44.4k | +95% (+0.0804 SOL) |
| 13:27 | [QCat](https://trade.padre.gg/trade/solana/4p8Kh4eXTzCJc2fEFneRFCqsAJJNYBCH3PpqPujdpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; dev hold | $6.3k | 13:37:00 target +100% (live) @ $12.6k | +92% (+0.0707 SOL) |
| 13:28 | [FLY](https://trade.padre.gg/trade/solana/BYzzswhCGPdxyJxNSLKi1Ek11XFC7tzzpxaHgMZRkMvN) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $21.6k | 13:33:55 target +100% (live) @ $43.1k | +95% (+0.0736 SOL) |

Lessons: none yet

## T Trending outside crypto

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| – | no trades yet | | | | | |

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
- Earlier test **M2 15+ buyers + money in**: 374 trades, 170 wins, balance 0.446 SOL

## Watching for entries

- SINGULARITY (migrated, deep checks failed) – not checked yet
- Solchy (migrated, deep checks failed) – not checked yet
- SANTA (migrated, deep checks failed) – not checked yet
- HIGHER (migrated, deep checks failed) – not checked yet
- WIF (final stretch, deep checks failed) – not checked yet
- UP (final stretch, deep checks failed) – not checked yet
- SANTA (final stretch, deep checks failed) – not checked yet
- QSWOPE (final stretch, deep checks failed) – not checked yet
- ORDILINK (migrated, deep checks failed) – not checked yet
- AMC (final stretch, deep checks failed) – not checked yet
- CALLING (migrated, deep checks failed) – not checked yet
- GARLIC (migrated, deep checks failed) – not checked yet
- TWO (migrated, deep checks failed) – not checked yet
- Solchy (migrated, deep checks failed) – not checked yet
- AMC (final stretch, deep checks failed) – not checked yet
- QTC (final stretch, deep checks failed) – not checked yet
- GCAT (final stretch, deep checks failed) – not checked yet
- STORM (final stretch, deep checks failed) – not checked yet
- CLAV (final stretch, deep checks failed) – not checked yet
- gent (final stretch, deep checks failed) – not checked yet
- MULTIPAIL (final stretch, deep checks failed) – not checked yet
- HOTD0G (migrated, deep checks failed) – not checked yet
- USOV (migrated, deep checks failed) – not checked yet
- BROKCAT (migrated, deep checks failed) – not checked yet
- AURA (migrated, deep checks failed) – not checked yet
- 복심이 (final stretch, deep checks failed) – not checked yet
- MALMI (final stretch, deep checks failed) – not checked yet
- LEECH (migrated, deep checks failed) – not checked yet
- JR (final stretch, deep checks failed) – not checked yet
- BC (final stretch, deep checks failed) – not checked yet
- UNCENSORED (final stretch, deep checks ok) – not checked yet
- MI (migrated, deep checks failed) – not checked yet
- TradeCat (final stretch, deep checks failed) – not checked yet
- IQE (final stretch, deep checks ok) – not checked yet
- WEIGHTS (migrated, deep checks failed) – not checked yet
- MONKE (final stretch, deep checks failed) – not checked yet
- CHIP (migrated, deep checks failed) – not checked yet
- MONKE (final stretch, deep checks failed) – not checked yet
- BitBalls (migrated, deep checks failed) – not checked yet
- qSOL (final stretch, deep checks ok) – not checked yet
- FOBO (final stretch, deep checks failed) – not checked yet
- QTC (final stretch, deep checks failed) – not checked yet
- Orechy (final stretch, deep checks failed) – not checked yet
- mog (final stretch, deep checks failed) – not checked yet
- CALL (final stretch, deep checks failed) – not checked yet
- PROPER (final stretch, deep checks failed) – not checked yet
- ADDICTOOOR (final stretch, deep checks ok) – not checked yet
- chat (final stretch, deep checks failed) – not checked yet
- POE2 (migrated, deep checks failed) – not checked yet
- yuBot (migrated, deep checks failed) – not checked yet
- ADDICTOOOR (final stretch, deep checks failed) – not checked yet
- もへうさ (migrated, deep checks failed) – not checked yet
- LANE (migrated, deep checks failed) – not checked yet
- ALIVE (final stretch, deep checks failed) – not checked yet
- ABTC (final stretch, deep checks failed) – not checked yet
- Peek (final stretch, deep checks failed) – not checked yet
- calling (final stretch, deep checks failed) – not checked yet
- CROWLEY (final stretch, deep checks failed) – not checked yet
- FLIPR (final stretch, deep checks failed) – not checked yet
- inu (migrated, deep checks failed) – not checked yet
- WEIGHTS (migrated, deep checks failed) – not checked yet
- yuBot (final stretch, deep checks failed) – not checked yet
- Rolls³ (final stretch, deep checks failed) – not checked yet
- GEM (final stretch, deep checks ok) – not checked yet
- UPDUCK (migrated, deep checks failed) – not checked yet
- clawtun (final stretch, deep checks failed) – not checked yet
- Waah (final stretch, deep checks failed) – not checked yet
- BITPACK (final stretch, deep checks failed) – not checked yet
- Skydive (final stretch, deep checks failed) – not checked yet
- Hamunigiri (migrated, deep checks failed) – not checked yet
- cock (final stretch, deep checks failed) – not checked yet
- DORAL G20 (final stretch, deep checks failed) – not checked yet
- catastrophe (final stretch, deep checks failed) – not checked yet
- DISNEY DREAM (migrated, deep checks failed) – not checked yet
- cock (migrated, deep checks failed) – not checked yet
- PUNCH (migrated, deep checks failed) – not checked yet
- HODL (final stretch, deep checks failed) – not checked yet
- Vault (final stretch, deep checks ok) – not checked yet
- ZZZZ (final stretch, deep checks ok) – not checked yet
- ADA (final stretch, deep checks failed) – not checked yet
- PUNCH (migrated, deep checks failed) – not checked yet
- Shitcoiners (migrated, deep checks failed) – not checked yet
- BROK (final stretch, deep checks failed) – not checked yet
- MR (final stretch, deep checks ok) – not checked yet
