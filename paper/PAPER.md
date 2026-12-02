# Paper trading: learning which coins are good (fake money, 3 accounts × EUR 100)

Goal (2026-11-30): take as many trades as possible to learn which coins are NOT rugs. Each account: 5% per trade, up to 10 open. Exits: stop -20% (moved to break-even after +10%), half at +50%, rest at 2x, 60-min time stop.

Updated 2026-12-02 22:21 UTC · paper test runs until 2026-12-14 00:00 UTC · start EUR 100 = 1.541 SOL each

| Account | Rules | Balance | Trades | Win rate | Open |
|---|---|---|---|---|---|
| **K Stop -50%, out at +60%** | 5% per trade, , basic checks only | **EUR 65.96** (1.016 SOL) | 72 | 27/72 = 38% | 6 |
| **L Out when buyers dry up** | 5% per trade, , basic checks only | **EUR 49.86** (0.768 SOL) | 82 | 15/82 = 18% | 4 |

A, B, C, E: 5% of balance per trade, up to 10 open. D: 15% of balance per trade, up to 3 open (the fixed 0.5 SOL version is archived below). Hard flag = bundle / insiders / dumped / rug signs. Soft flag = serial dev, ticker rerun, DEX paid, same SOL balance, KOL wallets, few holders. Fees + slippage included. C's entries: DIP40 (35-55% pullback, green candle) and FLOOR (floor after a 55-80% nuke).

## K Stop -50%, out at +60%

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 22:17 | [JEW](https://trade.padre.gg/trade/solana/3P8K5aRGn43ZkTRzoPRTrdZxw7N9n75q5tUNAEUVpump) | LIVE +15s | failed: a holder has 11.5%; top 10 hold 68%; 9 insider-net | $25.0k | – | open |
| 21:59 | [Term](https://trade.padre.gg/trade/solana/termZV4rJCKzrsK6bTqt64NaGsbyYzeK7jVdskFHeWw) | LIVE +15s | failed: already dumped 51% from its high in the last 15 mi | $6.6k | – | open |
| 21:55 | [Bitcoin D](https://trade.padre.gg/trade/solana/2Etw2aRsEK5CuErWXaS4kuEVScnCxQSWdDB1ogA1pump) | LIVE +15s | failed: dev holds 19.4%; a holder has 15.2%; only 26 holde | $10.0k | – | open |
| 21:52 | [Nika](https://trade.padre.gg/trade/solana/3cqUjSXhWgEWW9uXfQrBvrsbxJ9jP8DZVtmf4yCppump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle) | $3.0k | – | open |
| 21:31 | [Claude AI](https://trade.padre.gg/trade/solana/TZVg6LzGzU1Xn2RCsEprSFrJzSrvPgTnTUmfLompump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $33.8k | – | open |
| 21:22 | [PE](https://trade.padre.gg/trade/solana/88qREndBXMdySAoEgR8RWNA4CBgMJfheVLQ34HKgpump) | LIVE +15s | failed: a holder has 8.6%; only 47 holders | $3.0k | – | open |
| 22:04 | [BUFFETT](https://trade.padre.gg/trade/solana/8w3TAFF2bJDztKnU6zP2cwxbjX7hn8SuQBLD76npump) | LIVE +15s | failed: a holder has 6.9%; top 10 hold 45% | $24.8k | 22:20:46 target +60% (live) @ $39.7k | +56% (+0.0264 SOL) |
| 22:11 | [JEW](https://trade.padre.gg/trade/solana/7zQJq9wkH76egyhpdvVgPXbGqSHvb8jcemNhHkDTpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $33.4k | 22:18:01 target +60% (live) @ $53.4k | +56% (+0.0263 SOL) |
| 22:14 | [GELT](https://trade.padre.gg/trade/solana/217VjZCf23aRwGpVZwD5g1rWQki5Fdq2EfNERiBRpump) | LIVE +15s | failed: 10 wallets bought in the launch block (bundle) | $6.4k | 22:14:41 stop (live) @ $3.1k | -54% (-0.0259 SOL) |
| 22:14 | [LIBSOL](https://trade.padre.gg/trade/solana/CMWLpk6KXNiAcrrnEtb7zVr4hAx2pzgso7sEbrdSpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $62.5k | 22:14:41 target +60% (live) @ $100.1k | +56% (+0.0271 SOL) |
| 22:04 | [WHALE](https://trade.padre.gg/trade/solana/EiKEKtkhe4pg2nKSWKyFgo9WDRHJkjBXR5F51xiRpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $27.1k | 22:12:39 target +60% (live) @ $43.3k | +56% (+0.0263 SOL) |
| 21:03 | [HAMSTER](https://trade.padre.gg/trade/solana/4Vn6Y9AxHkr4ENC8mjQcysiBDJZkUXtap81e1mo5pump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); fir | $2.1k | 22:04 time stop 55 min (no trades since) @ $2.1k | -8% (-0.0044 SOL) |
| 22:01 | [Shekel](https://trade.padre.gg/trade/solana/8ynqhTVtdsa88LpPTiXejth8NsZRqYuciyCh8MW1pump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $92.7k | 22:03:01 target +60% (live) @ $148.4k | +56% (+0.0257 SOL) |
| 21:52 | [Warren](https://trade.padre.gg/trade/solana/pJBA2AruNzZgqkeh6J11N5mZms6z6bytsjbosjdpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $19.0k | 21:58:42 target +60% (live) @ $30.4k | +56% (+0.0257 SOL) |
| 21:52 | [GYATT](https://trade.padre.gg/trade/solana/9XBNeCb7Xx8Yr9CykB2dZDpr84Cs8TefvU8CZKgTpump) | LIVE +15s | failed: already dumped 79% from its high in the last 15 mi | $5.3k | 21:53:46 stop (live) @ $2.6k | -53% (-0.0242 SOL) |
| 21:47 | [ALON](https://trade.padre.gg/trade/solana/tMYB3sY7MqajAJJvaQ1p1Bv8zGUksbnCqidPqsJpump) | LIVE +15s | failed: a holder has 6.9%; top 10 hold 50% | $20.6k | 21:50:36 target +60% (live) @ $33.0k | +56% (+0.0250 SOL) |
| 21:34 | [>_](https://trade.padre.gg/trade/solana/3tKTt2ShKB8upphjk5MXYsoTvhRN7RC47KzA3uzEpump) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle) | $6.3k | 21:44:18 target +60% (live) @ $10.1k | +53% (+0.0237 SOL) |
| 21:06 | [frub](https://trade.padre.gg/trade/solana/28Q17C9Wihha8s2HBs8A8ggyR8kGXMZGzaKR8KEfpump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); Rug | $7.2k | 21:43:47 stop (live) @ $3.5k | -54% (-0.0301 SOL) |
| 21:40 | [BUFFETT](https://trade.padre.gg/trade/solana/99jrUR7Ts6LNn6RL6qujHoPMncbN1ryorDmiRCwhpump) | LIVE +15s | failed: a holder has 5.6%; top 10 hold 34% | $28.4k | 21:43:21 target +60% (live) @ $45.4k | +56% (+0.0257 SOL) |
| 21:37 | [COTY](https://trade.padre.gg/trade/solana/BbqEgmYhqLMMFU4koZ2SG4wQoofQkbsawLTwoYvPpump) | LIVE +15s | failed: a holder has 6.4%; only 64 holders; dev wallet has | $11.6k | 21:42:04 stop (live) @ $5.6k | -54% (-0.0240 SOL) |
| 21:31 | [Forge](https://trade.padre.gg/trade/solana/3UVpoMHoRefnytKiDE6TbLNaFZojEa62e7TP3twHpump) | LIVE +15s | failed: a holder has 6.6%; top 10 hold 54% | $194.4k | 21:42:02 stop (live) @ $93.3k | -53% (-0.0238 SOL) |
| 21:34 | [ICON](https://trade.padre.gg/trade/solana/4QV4jpUDoHAEMnXQ1L9N8LzdaXxUoQhh49t8c4adpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $26.4k | 21:37:56 target +60% (live) @ $42.3k | +56% (+0.0251 SOL) |
| 21:27 | [LEADER](https://trade.padre.gg/trade/solana/4VBeu6vbTNxwjkJxZni2jj2nZEmWbFtV3PJJs6qkpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $30.7k | 21:32:38 target +60% (live) @ $49.1k | +56% (+0.0258 SOL) |
| 21:28 | [Pumpers](https://trade.padre.gg/trade/solana/As681m9PKogiK9qw1ToWj53b4JpUYPFtF625jxHmpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $18.7k | 21:32:11 stop (live) @ $9.1k | -53% (-0.0243 SOL) |
| 21:20 | [LEAN](https://trade.padre.gg/trade/solana/LEANkAgR1udvU4U8nqPCncEwKgZzQvjpNbKsYx4GbVf) | LIVE +15s | failed: bundle/first-buyer wallets still hold 6% (Terminal | $20.9k | 21:28:45 stop (live) @ $10.1k | -54% (-0.0276 SOL) |
| 21:21 | [LEADER](https://trade.padre.gg/trade/solana/FKScHTHWT3oyACrCgFqQJoG743UqFvNzEA2iF9k3pump) | LIVE +15s | failed: a holder has 12.9%; top 10 hold 47% | $24.0k | 21:23:09 stop (live) @ $11.5k | -53% (-0.0266 SOL) |
| 21:21 | [Forge](https://trade.padre.gg/trade/solana/HAQNqDveyz6VvFuHSAeZbYMs9X7AXFEgDaegSYmwpump) | LIVE +15s | failed: a holder has 7.5%; top 10 hold 46%; only 36 holder | $24.9k | 21:21:35 gap through stop (live) @ $0.5k | -98% (-0.0505 SOL) |
| 21:20 | [vibe](https://trade.padre.gg/trade/solana/3HjmPpaDmaXzKq7CMGhoqQA6PB4UDUPuarRPw1kapump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $8.1k | 21:20:59 gap through stop (live) @ $3.6k | -57% (-0.0295 SOL) |
| 20:17 | [UJI](https://trade.padre.gg/trade/solana/A95iDxx7HUkNVDGhgJvoGJPok8YnjupUt3dAU1bQpump) | LIVE +15s | failed: already dumped 58% from its high in the last 15 mi | $3.0k | 21:18 time stop 55 min (no trades since) @ $2.3k | -26% (-0.0191 SOL) |
| 21:12 | [VIBESHIFT](https://trade.padre.gg/trade/solana/DKGcWFy4ZnQCDPTWELJv187NLBP3n7jZE8AFg3UCpump) | LIVE +15s | failed: already dumped 82% from its high in the last 15 mi | $0.3k | 21:16 target +60% @ $0.5k | +56% (+0.0297 SOL) |
| 21:14 | [Forge](https://trade.padre.gg/trade/solana/FF2VDBkM61ahMspg7CCMsq5f3ZC4PCqpHvLakixQpump) | LIVE +15s | failed: 15 insider-network wallets | $41.8k | 21:16:43 gap through stop (live) @ $17.5k | -59% (-0.0311 SOL) |
| 20:17 | [LARS](https://trade.padre.gg/trade/solana/5e2hpqN2TiEp6Fdd1SM3L7bBTvYWsuE2otQe3c2Upump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); fir | $2.3k | 21:12:50 time stop 55 min (live) @ $2.0k | -14% (-0.0108 SOL) |
| 20:15 | [pеrp](https://trade.padre.gg/trade/solana/EbA4biEGFP46zzjNcbgwxq466optBcmgAYoAbWWppump) | LIVE +15s | failed: already dumped 61% from its high in the last 15 mi | $2.9k | 21:10:35 time stop 55 min (live) @ $2.4k | -19% (-0.0144 SOL) |
| 21:04 | [XLH](https://trade.padre.gg/trade/solana/EECZmhMks3qMNx9WYJbt1DoD1yPkVBpAbdSC8xGBpump) | LIVE +15s | failed: 14 wallets bought in the launch block (bundle); fi | $8.0k | 21:09:05 stop (live) @ $3.7k | -56% (-0.0324 SOL) |
| 20:08 | [MAIN](https://trade.padre.gg/trade/solana/7p2AdaeYUwuMVpfZUW9gXZCtqnZrqMFTLTiSRHampump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle) | $3.3k | 21:09 time stop 55 min (no trades since) @ $2.2k | -36% (-0.0275 SOL) |
| 21:06 | [WINTER](https://trade.padre.gg/trade/solana/DDkkpvWLbCwR79LRrp9QXC7EaJ2jrAs7BXWBqm1bpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $10.9k | 21:08:53 gap through stop (live) @ $4.6k | -59% (-0.0343 SOL) |
| 20:21 | [RETARDMAXXING](https://trade.padre.gg/trade/solana/8GH4L4xibuqk7KAe5CSv9spiwVktPRjKcwAHwCffpump) | LIVE +15s | failed: 8 insider-network wallets | $4.4k | 21:07:14 target +60% (live) @ $7.1k | +53% (+0.0397 SOL) |
| 21:06 | [vibe](https://trade.padre.gg/trade/solana/6PfDidEC6gy6FH5UoA9RXPiFz92GAkeKkyNzQfwNpump) | LIVE +15s | failed: 44 insider-network wallets | $28.2k | 21:06:09 gap through stop (live) @ $12.4k | -57% (-0.0330 SOL) |
| 21:01 | [-](https://trade.padre.gg/trade/solana/AAPGjvWBLH7LwStW9c32U7JwYaqLvaiUJwH1n2STpump) | LIVE +15s | failed: already dumped 81% from its high in the last 15 mi | $5.2k | 21:03:18 stop (live) @ $2.5k | -54% (-0.0318 SOL) |
| 20:57 | [Bono](https://trade.padre.gg/trade/solana/DQG5U4L2NCooK2yQGPRugcbJf3QgBnZmzAu99angpump) | LIVE +15s | failed: 45 insider-network wallets | $25.6k | 20:57:57 stop (live) @ $12.0k | -54% (-0.0331 SOL) |
| 20:50 | [Bono](https://trade.padre.gg/trade/solana/5sBkTaxU9xyg584cTf4FXp8MCMV4Kppta5ZwC3gapump) | LIVE +15s | failed: RugCheck danger: Low Liquidity; 134 insider-networ | $0.6k | 20:51:56 target +60% (live) @ $1.0k | +56% (+0.0334 SOL) |
| 20:36 | [Creavia](https://trade.padre.gg/trade/solana/4aXJfaSTASeMJ2Hj4KyJGsaNHRJKciZu3fY5xqUTpump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); fir | $14.4k | 20:50:25 gap through stop (live) @ $2.3k | -85% (-0.0567 SOL) |
| 20:42 | [SNOWFALL](https://trade.padre.gg/trade/solana/22QLkaa8ojmW2gq681VTAAeVKPMHwk4w56CVzXCNpump) | LIVE +15s | failed: 8 insider-network wallets | $12.3k | 20:47:31 stop (live) @ $5.8k | -54% (-0.0359 SOL) |
| 20:42 | [fomo](https://trade.padre.gg/trade/solana/hpVD9fza6p6FhEk4rGSDRiUQoQ7PJGNbumzi472pump) | LIVE +15s | failed: dev holds 5.7%; a holder has 39.0%; top 10 hold 43 | $8.5k | 20:44:24 gap through stop (live) @ $3.8k | -57% (-0.0378 SOL) |
| 19:42 | [MOTION](https://trade.padre.gg/trade/solana/DsWfGqkBQGHiHPqrkC297Ka85xod5BCvehDAzdRspump) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle); onl | $3.4k | 20:41:41 time stop 55 min (live) @ $2.3k | -35% (-0.0266 SOL) |
| 19:42 | [PETRYK](https://trade.padre.gg/trade/solana/AseVqQ62HPueTVkigi8WZdNSWADQ7HjWMg5zg7gUpump) | LIVE +15s | failed: fell 64% while being checked; already dumped 72% f | $2.2k | 20:40:43 time stop 55 min (live) @ $2.0k | -11% (-0.0084 SOL) |
| 20:40 | [Spiral](https://trade.padre.gg/trade/solana/Gqrk2mNcYZfzGdqeB1cyhCmcuLGj5eUj48DggbKKpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; dev hold | $16.4k | 20:39:45 gap through stop (live) @ $2.1k | -88% (-0.0603 SOL) |
| 20:32 | [MrBeast](https://trade.padre.gg/trade/solana/E6v1gXPxGpzJbTbc5ryyj1wBMC9vyFSD8UN3ssbMpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $27.1k | 20:39:42 target +60% (live) @ $43.4k | +56% (+0.0385 SOL) |
| 20:15 | [GTA6 Coin](https://trade.padre.gg/trade/solana/CcdubwKjXt7YnLKUq8d2mAgqtVzEoPQ5J4Fq2YBupump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $27.4k | 20:38:41 target +60% (live) @ $43.9k | +56% (+0.0421 SOL) |
| 20:32 | [CHINKBEAM](https://trade.padre.gg/trade/solana/8kCvPH8hM7egtVnANvciPcydWRDU9Vi5GdZg6epqpump) | LIVE +15s | failed: a holder has 4.9%; top 10 hold 32% | $13.7k | 20:33:03 stop (live) @ $6.6k | -54% (-0.0367 SOL) |
| 20:17 | [Thalie ](https://trade.padre.gg/trade/solana/353bt7pFK2NCyPRR3XAYkdXPFPak3JtqvPu8hLQhpump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle); fir | $6.7k | 20:30:28 stop (live) @ $3.2k | -54% (-0.0402 SOL) |
| 20:26 | [Milo](https://trade.padre.gg/trade/solana/6PXL6UCkw2QXkE8Y4e6ViFfgUhqZDFnjs5vAAZGnpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $27.8k | 20:28:18 stop (live) @ $13.5k | -53% (-0.0381 SOL) |
| 20:20 | [Mmmmm](https://trade.padre.gg/trade/solana/6PVBJUjutwUuJk9pg4VCck5XbNbohoCrbhC2tCsRpump) | LIVE +15s | failed: a holder has 6.9%; top 10 hold 50%; only 28 holder | $12.7k | 20:24:33 gap through stop (live) @ $5.5k | -59% (-0.0437 SOL) |
| 19:09 | [JOVIE](https://trade.padre.gg/trade/solana/BD5jM1N89sjfk9uLCsEtTqCPu1RZeraPvMwHLQVXpump) | LIVE +15s | failed: already dumped 63% from its high in the last 15 mi | $2.3k | 20:09 time stop 55 min (no trades since) @ $2.1k | -12% (-0.0090 SOL) |
| 19:08 | [Beast](https://trade.padre.gg/trade/solana/7LWoQrSvcX8iuYY5CCfxVYmajFFAxT76ipGDCX1ywVD6) | LIVE +15s | failed: already dumped 67% from its high in the last 15 mi | $2.3k | 20:09 time stop 55 min (no trades since) @ $2.1k | -13% (-0.0097 SOL) |
| 20:00 | [SON](https://trade.padre.gg/trade/solana/nJBKxR8DvJph3sVkC8J8Q4cwXTXDZkEPo8ddeRFpump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle); fir | $11.8k | 20:05:22 target +60% (live) @ $18.9k | +53% (+0.0382 SOL) |
| 19:33 | [ECHO](https://trade.padre.gg/trade/solana/5D3Vz1foz2akjdPHCA2MLGW13pUJXXf2srtmrit4pump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $13.9k | 20:05:56 stop (live) @ $6.7k | -53% (-0.0404 SOL) |
| 19:38 | [RSI](https://trade.padre.gg/trade/solana/8M24kuBqSAD2jHUrAE3JCeX6FkYVssjw8humpfBHpump) | LIVE +15s | failed: dev holds 11.3%; a holder has 18.4%; top 10 hold 3 | $26.0k | 20:03:25 target +60% (live) @ $41.5k | +56% (+0.0432 SOL) |
| 20:00 | [ELIJAH](https://trade.padre.gg/trade/solana/6SqEoR3MJJnQWwJCUeJ4WGYtZSB5JYbm8qyo7vQMpump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); DEX | $14.3k | 20:02:45 target +60% (live) @ $22.9k | +53% (+0.0382 SOL) |
| 20:00 | [PLATO](https://trade.padre.gg/trade/solana/DpcJdsauLci4kakFX5E5C7bisptCoMVmpch3weJFpump) | LIVE +15s | ok | $58.3k | 20:01:49 target +60% (live) @ $93.3k | +56% (+0.0403 SOL) |
| 19:23 | [DEVOTED](https://trade.padre.gg/trade/solana/66GNrd8tEJGWqhBzcebxsVc1nsPy6xz9vHh3C4Xzpump) | LIVE +15s | failed: a holder has 6.9%; top 10 hold 49%; only 32 holder | $19.4k | 20:01:20 stop (live) @ $9.4k | -54% (-0.0411 SOL) |
| 18:54 | [PUMPKIT](https://trade.padre.gg/trade/solana/2YRdRcjbPxhZiLDesUBhkmUrUwdc73M4yeQktmtSpump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle); fir | $3.8k | 19:56 time stop 55 min (no trades since) @ $2.2k | -46% (-0.0351 SOL) |
| 18:49 | [rape](https://trade.padre.gg/trade/solana/AQby65jyMUE8CrD1ux6vpn2kkRPjDvrqMWQTcrw4pump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); onl | $4.3k | 19:49 time stop 55 min (no trades since) @ $2.2k | -52% (-0.0397 SOL) |
| 18:49 | [GROKAMI](https://trade.padre.gg/trade/solana/36nHamNUn94fs8akMRTHvFMhHCgrdXLsvGYsLug7pump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle) | $5.5k | 19:49 time stop 55 min (no trades since) @ $3.5k | -39% (-0.0302 SOL) |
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
| 22:14 | [LIBSOL](https://trade.padre.gg/trade/solana/CMWLpk6KXNiAcrrnEtb7zVr4hAx2pzgso7sEbrdSpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $62.5k | – | open |
| 22:11 | [JEW](https://trade.padre.gg/trade/solana/7zQJq9wkH76egyhpdvVgPXbGqSHvb8jcemNhHkDTpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $33.4k | – | open |
| 22:04 | [WHALE](https://trade.padre.gg/trade/solana/EiKEKtkhe4pg2nKSWKyFgo9WDRHJkjBXR5F51xiRpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $27.1k | – | open |
| 22:04 | [BUFFETT](https://trade.padre.gg/trade/solana/8w3TAFF2bJDztKnU6zP2cwxbjX7hn8SuQBLD76npump) | LIVE +15s | failed: a holder has 6.9%; top 10 hold 45% | $24.8k | – | open |
| 22:17 | [JEW](https://trade.padre.gg/trade/solana/3P8K5aRGn43ZkTRzoPRTrdZxw7N9n75q5tUNAEUVpump) | LIVE +15s | failed: a holder has 11.5%; top 10 hold 68%; 9 insider-net | $25.0k | 22:18:16 buyers dried up (<8 in 60 s, live) @ $26.9k | +5% (+0.0017 SOL) |
| 22:14 | [GELT](https://trade.padre.gg/trade/solana/217VjZCf23aRwGpVZwD5g1rWQki5Fdq2EfNERiBRpump) | LIVE +15s | failed: 10 wallets bought in the launch block (bundle) | $6.4k | 22:14:41 stop (live) @ $3.1k | -54% (-0.0212 SOL) |
| 22:01 | [Shekel](https://trade.padre.gg/trade/solana/8ynqhTVtdsa88LpPTiXejth8NsZRqYuciyCh8MW1pump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $92.7k | 22:10:47 gap through stop (live) @ $30.2k | -68% (-0.0276 SOL) |
| 21:59 | [Term](https://trade.padre.gg/trade/solana/termZV4rJCKzrsK6bTqt64NaGsbyYzeK7jVdskFHeWw) | LIVE +15s | failed: already dumped 51% from its high in the last 15 mi | $6.6k | 22:03:12 buyers dried up (<8 in 60 s, live) @ $8.7k | +27% (+0.0108 SOL) |
| 21:55 | [Bitcoin D](https://trade.padre.gg/trade/solana/2Etw2aRsEK5CuErWXaS4kuEVScnCxQSWdDB1ogA1pump) | LIVE +15s | failed: dev holds 19.4%; a holder has 15.2%; only 26 holde | $10.0k | 21:56:22 buyers dried up (<8 in 60 s, live) @ $9.4k | -11% (-0.0043 SOL) |
| 21:52 | [Warren](https://trade.padre.gg/trade/solana/pJBA2AruNzZgqkeh6J11N5mZms6z6bytsjbosjdpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $19.0k | 21:54:19 buyers dried up (<8 in 60 s, live) @ $14.7k | -24% (-0.0103 SOL) |
| 21:52 | [Nika](https://trade.padre.gg/trade/solana/3cqUjSXhWgEWW9uXfQrBvrsbxJ9jP8DZVtmf4yCppump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle) | $3.0k | 21:53:52 buyers dried up (<8 in 60 s, live) @ $2.9k | -5% (-0.0023 SOL) |
| 21:52 | [GYATT](https://trade.padre.gg/trade/solana/9XBNeCb7Xx8Yr9CykB2dZDpr84Cs8TefvU8CZKgTpump) | LIVE +15s | failed: already dumped 79% from its high in the last 15 mi | $5.3k | 21:53:46 stop (live) @ $2.6k | -53% (-0.0224 SOL) |
| 21:47 | [ALON](https://trade.padre.gg/trade/solana/tMYB3sY7MqajAJJvaQ1p1Bv8zGUksbnCqidPqsJpump) | LIVE +15s | failed: a holder has 6.9%; top 10 hold 50% | $20.6k | 21:50:36 buyers dried up (<8 in 60 s, live) @ $36.5k | +73% (+0.0261 SOL) |
| 21:31 | [Claude AI](https://trade.padre.gg/trade/solana/TZVg6LzGzU1Xn2RCsEprSFrJzSrvPgTnTUmfLompump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $33.8k | 21:50:36 buyers dried up (<8 in 60 s, live) @ $42.0k | +21% (+0.0089 SOL) |
| 21:27 | [LEADER](https://trade.padre.gg/trade/solana/4VBeu6vbTNxwjkJxZni2jj2nZEmWbFtV3PJJs6qkpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $30.7k | 21:50:36 buyers dried up (<8 in 60 s, live) @ $100.6k | +220% (+0.0920 SOL) |
| 21:40 | [BUFFETT](https://trade.padre.gg/trade/solana/99jrUR7Ts6LNn6RL6qujHoPMncbN1ryorDmiRCwhpump) | LIVE +15s | failed: a holder has 5.6%; top 10 hold 34% | $28.4k | 21:43:24 gap through stop (live) @ $9.2k | -69% (-0.0271 SOL) |
| 21:37 | [COTY](https://trade.padre.gg/trade/solana/BbqEgmYhqLMMFU4koZ2SG4wQoofQkbsawLTwoYvPpump) | LIVE +15s | failed: a holder has 6.4%; only 64 holders; dev wallet has | $11.6k | 21:42:04 stop (live) @ $5.6k | -54% (-0.0219 SOL) |
| 21:31 | [Forge](https://trade.padre.gg/trade/solana/3UVpoMHoRefnytKiDE6TbLNaFZojEa62e7TP3twHpump) | LIVE +15s | failed: a holder has 6.6%; top 10 hold 54% | $194.4k | 21:42:02 stop (live) @ $93.3k | -53% (-0.0224 SOL) |
| 21:34 | [ICON](https://trade.padre.gg/trade/solana/4QV4jpUDoHAEMnXQ1L9N8LzdaXxUoQhh49t8c4adpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $26.4k | 21:39:20 gap through stop (live) @ $10.0k | -63% (-0.0258 SOL) |
| 21:34 | [>_](https://trade.padre.gg/trade/solana/3tKTt2ShKB8upphjk5MXYsoTvhRN7RC47KzA3uzEpump) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle) | $6.3k | 21:36:07 buyers dried up (<8 in 60 s, live) @ $6.8k | +3% (+0.0013 SOL) |
| 21:28 | [Pumpers](https://trade.padre.gg/trade/solana/As681m9PKogiK9qw1ToWj53b4JpUYPFtF625jxHmpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $18.7k | 21:32:11 stop (live) @ $9.1k | -53% (-0.0221 SOL) |
| 21:20 | [LEAN](https://trade.padre.gg/trade/solana/LEANkAgR1udvU4U8nqPCncEwKgZzQvjpNbKsYx4GbVf) | LIVE +15s | failed: bundle/first-buyer wallets still hold 6% (Terminal | $20.9k | 21:23:46 buyers dried up (<8 in 60 s, live) @ $15.1k | -31% (-0.0148 SOL) |
| 21:21 | [LEADER](https://trade.padre.gg/trade/solana/FKScHTHWT3oyACrCgFqQJoG743UqFvNzEA2iF9k3pump) | LIVE +15s | failed: a holder has 12.9%; top 10 hold 47% | $24.0k | 21:23:09 stop (live) @ $11.5k | -53% (-0.0247 SOL) |
| 21:22 | [PE](https://trade.padre.gg/trade/solana/88qREndBXMdySAoEgR8RWNA4CBgMJfheVLQ34HKgpump) | LIVE +15s | failed: a holder has 8.6%; only 47 holders | $3.0k | 21:22:51 buyers dried up (<8 in 60 s, live) @ $2.9k | -6% (-0.0030 SOL) |
| 21:21 | [Forge](https://trade.padre.gg/trade/solana/HAQNqDveyz6VvFuHSAeZbYMs9X7AXFEgDaegSYmwpump) | LIVE +15s | failed: a holder has 7.5%; top 10 hold 46%; only 36 holder | $24.9k | 21:21:35 gap through stop (live) @ $0.5k | -98% (-0.0469 SOL) |
| 21:20 | [vibe](https://trade.padre.gg/trade/solana/3HjmPpaDmaXzKq7CMGhoqQA6PB4UDUPuarRPw1kapump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $8.1k | 21:20:59 gap through stop (live) @ $3.6k | -57% (-0.0274 SOL) |
| 21:14 | [Forge](https://trade.padre.gg/trade/solana/FF2VDBkM61ahMspg7CCMsq5f3ZC4PCqpHvLakixQpump) | LIVE +15s | failed: 15 insider-network wallets | $41.8k | 21:16:43 gap through stop (live) @ $17.5k | -59% (-0.0292 SOL) |
| 21:12 | [VIBESHIFT](https://trade.padre.gg/trade/solana/DKGcWFy4ZnQCDPTWELJv187NLBP3n7jZE8AFg3UCpump) | LIVE +15s | failed: already dumped 82% from its high in the last 15 mi | $0.3k | 21:13:22 buyers dried up (<8 in 60 s, live) @ $0.3k | -8% (-0.0041 SOL) |
| 21:06 | [WINTER](https://trade.padre.gg/trade/solana/DDkkpvWLbCwR79LRrp9QXC7EaJ2jrAs7BXWBqm1bpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $10.9k | 21:08:53 gap through stop (live) @ $4.6k | -59% (-0.0313 SOL) |
| 21:06 | [frub](https://trade.padre.gg/trade/solana/28Q17C9Wihha8s2HBs8A8ggyR8kGXMZGzaKR8KEfpump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); Rug | $7.2k | 21:07:53 buyers dried up (<8 in 60 s, live) @ $6.6k | -12% (-0.0060 SOL) |
| 21:06 | [vibe](https://trade.padre.gg/trade/solana/6PfDidEC6gy6FH5UoA9RXPiFz92GAkeKkyNzQfwNpump) | LIVE +15s | failed: 44 insider-network wallets | $28.2k | 21:06:09 gap through stop (live) @ $12.4k | -57% (-0.0301 SOL) |
| 21:04 | [XLH](https://trade.padre.gg/trade/solana/EECZmhMks3qMNx9WYJbt1DoD1yPkVBpAbdSC8xGBpump) | LIVE +15s | failed: 14 wallets bought in the launch block (bundle); fi | $8.0k | 21:06:00 buyers dried up (<8 in 60 s, live) @ $8.0k | -5% (-0.0026 SOL) |
| 21:03 | [HAMSTER](https://trade.padre.gg/trade/solana/4Vn6Y9AxHkr4ENC8mjQcysiBDJZkUXtap81e1mo5pump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); fir | $2.1k | 21:05:00 buyers dried up (<8 in 60 s, live) @ $2.1k | -7% (-0.0039 SOL) |
| 21:01 | [-](https://trade.padre.gg/trade/solana/AAPGjvWBLH7LwStW9c32U7JwYaqLvaiUJwH1n2STpump) | LIVE +15s | failed: already dumped 81% from its high in the last 15 mi | $5.2k | 21:03:18 stop (live) @ $2.5k | -54% (-0.0292 SOL) |
| 20:57 | [Bono](https://trade.padre.gg/trade/solana/DQG5U4L2NCooK2yQGPRugcbJf3QgBnZmzAu99angpump) | LIVE +15s | failed: 45 insider-network wallets | $25.6k | 20:57:57 stop (live) @ $12.0k | -54% (-0.0304 SOL) |
| 20:50 | [Bono](https://trade.padre.gg/trade/solana/5sBkTaxU9xyg584cTf4FXp8MCMV4Kppta5ZwC3gapump) | LIVE +15s | failed: RugCheck danger: Low Liquidity; 134 insider-networ | $0.6k | 20:51:41 buyers dried up (<8 in 60 s, live) @ $0.4k | -33% (-0.0187 SOL) |
| 20:32 | [MrBeast](https://trade.padre.gg/trade/solana/E6v1gXPxGpzJbTbc5ryyj1wBMC9vyFSD8UN3ssbMpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $27.1k | 20:50:25 buyers dried up (<8 in 60 s, live) @ $47.6k | +71% (+0.0449 SOL) |
| 20:42 | [SNOWFALL](https://trade.padre.gg/trade/solana/22QLkaa8ojmW2gq681VTAAeVKPMHwk4w56CVzXCNpump) | LIVE +15s | failed: 8 insider-network wallets | $12.3k | 20:47:31 stop (live) @ $5.8k | -54% (-0.0316 SOL) |
| 20:42 | [fomo](https://trade.padre.gg/trade/solana/hpVD9fza6p6FhEk4rGSDRiUQoQ7PJGNbumzi472pump) | LIVE +15s | failed: dev holds 5.7%; a holder has 39.0%; top 10 hold 43 | $8.5k | 20:44:24 gap through stop (live) @ $3.8k | -57% (-0.0333 SOL) |
| 20:40 | [Spiral](https://trade.padre.gg/trade/solana/Gqrk2mNcYZfzGdqeB1cyhCmcuLGj5eUj48DggbKKpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; dev hold | $16.4k | 20:39:45 gap through stop (live) @ $2.1k | -88% (-0.0533 SOL) |
| 20:36 | [FUN](https://trade.padre.gg/trade/solana/4qvfLcGuKEnbTexstS8pkZPCijSU3KiUZtNf8HAgKFUN) | LIVE +15s | failed: already dumped 72% from its high in the last 15 mi | $2.3k | 20:38:04 buyers dried up (<8 in 60 s, live) @ $2.2k | -7% (-0.0044 SOL) |
| 20:36 | [Creavia](https://trade.padre.gg/trade/solana/4aXJfaSTASeMJ2Hj4KyJGsaNHRJKciZu3fY5xqUTpump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); fir | $14.4k | 20:37:44 buyers dried up (<8 in 60 s, live) @ $12.7k | -16% (-0.0095 SOL) |
| 20:32 | [CHINKBEAM](https://trade.padre.gg/trade/solana/8kCvPH8hM7egtVnANvciPcydWRDU9Vi5GdZg6epqpump) | LIVE +15s | failed: a holder has 4.9%; top 10 hold 32% | $13.7k | 20:33:03 stop (live) @ $6.6k | -54% (-0.0338 SOL) |
| 20:26 | [Milo](https://trade.padre.gg/trade/solana/6PXL6UCkw2QXkE8Y4e6ViFfgUhqZDFnjs5vAAZGnpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $27.8k | 20:28:18 stop (live) @ $13.5k | -53% (-0.0342 SOL) |
| 20:21 | [RETARDMAXXING](https://trade.padre.gg/trade/solana/8GH4L4xibuqk7KAe5CSv9spiwVktPRjKcwAHwCffpump) | LIVE +15s | failed: 8 insider-network wallets | $4.4k | 20:22:15 buyers dried up (<8 in 60 s, live) @ $3.7k | -21% (-0.0137 SOL) |
| 20:20 | [Mmmmm](https://trade.padre.gg/trade/solana/6PVBJUjutwUuJk9pg4VCck5XbNbohoCrbhC2tCsRpump) | LIVE +15s | failed: a holder has 6.9%; top 10 hold 50%; only 28 holder | $12.7k | 20:21:52 buyers dried up (<8 in 60 s, live) @ $12.1k | -8% (-0.0055 SOL) |
| 20:17 | [LARS](https://trade.padre.gg/trade/solana/5e2hpqN2TiEp6Fdd1SM3L7bBTvYWsuE2otQe3c2Upump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); fir | $2.3k | 20:20:46 buyers dried up (<8 in 60 s, live) @ $2.1k | -13% (-0.0088 SOL) |
| 20:15 | [GTA6 Coin](https://trade.padre.gg/trade/solana/CcdubwKjXt7YnLKUq8d2mAgqtVzEoPQ5J4Fq2YBupump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $27.4k | 20:20:43 buyers dried up (<8 in 60 s, live) @ $26.5k | -6% (-0.0039 SOL) |
| 20:17 | [UJI](https://trade.padre.gg/trade/solana/A95iDxx7HUkNVDGhgJvoGJPok8YnjupUt3dAU1bQpump) | LIVE +15s | failed: already dumped 58% from its high in the last 15 mi | $3.0k | 20:19:04 buyers dried up (<8 in 60 s, live) @ $2.9k | -8% (-0.0055 SOL) |
| 20:17 | [Thalie ](https://trade.padre.gg/trade/solana/353bt7pFK2NCyPRR3XAYkdXPFPak3JtqvPu8hLQhpump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle); fir | $6.7k | 20:19:11 buyers dried up (<8 in 60 s, live) @ $4.3k | -39% (-0.0265 SOL) |
| 20:15 | [pеrp](https://trade.padre.gg/trade/solana/EbA4biEGFP46zzjNcbgwxq466optBcmgAYoAbWWppump) | LIVE +15s | failed: already dumped 61% from its high in the last 15 mi | $2.9k | 20:15:36 buyers dried up (<8 in 60 s, live) @ $2.7k | -10% (-0.0065 SOL) |
| 20:00 | [SON](https://trade.padre.gg/trade/solana/nJBKxR8DvJph3sVkC8J8Q4cwXTXDZkEPo8ddeRFpump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle); fir | $11.8k | 20:13:29 buyers dried up (<8 in 60 s, live) @ $10.0k | -19% (-0.0138 SOL) |
| 20:00 | [PLATO](https://trade.padre.gg/trade/solana/DpcJdsauLci4kakFX5E5C7bisptCoMVmpch3weJFpump) | LIVE +15s | ok | $58.3k | 20:11:45 stop (live) @ $27.2k | -55% (-0.0406 SOL) |
| 20:00 | [CIGINU](https://trade.padre.gg/trade/solana/Acja2mDJbsAGyQKhwzcHMT88FvJauKbuYoq3x2aBpump) | LIVE +15s | failed: fell 84% while being checked; already dumped 88% f | $2.1k | 20:11:05 buyers dried up (<8 in 60 s, live) @ $2.0k | -7% (-0.0053 SOL) |
| 20:08 | [MAIN](https://trade.padre.gg/trade/solana/7p2AdaeYUwuMVpfZUW9gXZCtqnZrqMFTLTiSRHampump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle) | $3.3k | 20:10:32 buyers dried up (<8 in 60 s, live) @ $2.5k | -28% (-0.0200 SOL) |
| 20:00 | [SI](https://trade.padre.gg/trade/solana/AKJmG9aoyjaQ7zNab5oSYgoiEGTP81qtiox4oi5spump) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle); tic | $6.0k | 20:01:15 buyers dried up (<8 in 60 s, live) @ $4.7k | -25% (-0.0188 SOL) |
| 20:00 | [seedplex](https://trade.padre.gg/trade/solana/Gm5gVMyuY1woGXPUtUJumbW9HK7UPNepvBnWoQbfpump) | LIVE +15s | failed: bundle/first-buyer wallets still hold 5% (Terminal | $3.7k | 20:01:09 buyers dried up (<8 in 60 s, live) @ $3.0k | -24% (-0.0176 SOL) |
| 20:00 | [ELIJAH](https://trade.padre.gg/trade/solana/6SqEoR3MJJnQWwJCUeJ4WGYtZSB5JYbm8qyo7vQMpump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); DEX | $14.3k | 20:01:14 buyers dried up (<8 in 60 s, live) @ $13.9k | -7% (-0.0052 SOL) |
| 19:38 | [RSI](https://trade.padre.gg/trade/solana/8M24kuBqSAD2jHUrAE3JCeX6FkYVssjw8humpfBHpump) | LIVE +15s | failed: dev holds 11.3%; a holder has 18.4%; top 10 hold 3 | $26.0k | 19:49:38 buyers dried up (<8 in 60 s, live) @ $30.4k | +14% (+0.0095 SOL) |
| 19:38 | [crossbow](https://trade.padre.gg/trade/solana/DbAj6ByDgSxYMi6Dw8kgCQw1LvuFgTQtzjoURTNFpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $35.4k | 19:49:38 buyers dried up (<8 in 60 s, live) @ $85.8k | +136% (+0.0907 SOL) |
| 19:26 | [BFT's Legacy](https://trade.padre.gg/trade/solana/BmBMyZaqD94Y9WC9H1AJjw1J8dKFbp86vxr3neHGpump) | LIVE +15s | failed: a holder has 5.3%; top 10 hold 32% | $25.3k | 19:49:38 buyers dried up (<8 in 60 s, live) @ $50.0k | +93% (+0.0624 SOL) |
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

- Bono (migrated, deep checks failed) – not checked yet
- - (migrated, deep checks failed) – not checked yet
- XLH (final stretch, deep checks failed) – not checked yet
- HAMSTER (final stretch, deep checks failed) – not checked yet
- frub (final stretch, deep checks failed) – not checked yet
- vibe (migrated, deep checks failed) – not checked yet
- WINTER (migrated, deep checks failed) – not checked yet
- TERMINUS (final stretch, deep checks failed) – not checked yet
- VIBESHIFT (migrated, deep checks failed) – not checked yet
- Forge (migrated, deep checks failed) – not checked yet
- Forge (migrated, deep checks failed) – not checked yet
- vibe (migrated, deep checks failed) – not checked yet
- LEAN (final stretch, deep checks failed) – not checked yet
- LEADER (migrated, deep checks failed) – not checked yet
- PE (final stretch, deep checks failed) – not checked yet
- WRAPPED (final stretch, deep checks failed) – not checked yet
- LEADER (migrated, deep checks failed) – not checked yet
- wPUMP (final stretch, deep checks failed) – not checked yet
- wINU (final stretch, deep checks failed) – not checked yet
- Pumpers (migrated, deep checks failed) – not checked yet
- Wpump (final stretch, deep checks failed) – not checked yet
- PUMP (final stretch, deep checks failed) – not checked yet
- Forge (migrated, deep checks failed) – not checked yet
- Claude AI (migrated, deep checks failed) – not checked yet
- >_ (final stretch, deep checks failed) – not checked yet
- ICON (migrated, deep checks failed) – not checked yet
- Pumpers (final stretch, deep checks failed) – not checked yet
- COTY (final stretch, deep checks failed) – not checked yet
- Coin (final stretch, deep checks failed) – not checked yet
- BUFFETT (migrated, deep checks failed) – not checked yet
- Leader (final stretch, deep checks failed) – not checked yet
- GIGAPILL (final stretch, deep checks ok) – not checked yet
- ALON (migrated, deep checks failed) – not checked yet
- GYATT (migrated, deep checks failed) – not checked yet
- Nika (final stretch, deep checks failed) – not checked yet
- Warren (migrated, deep checks failed) – not checked yet
- Life (final stretch, deep checks failed) – not checked yet
- Bitcoin D (final stretch, deep checks failed) – not checked yet
- Jello (final stretch, deep checks failed) – not checked yet
- Term (final stretch, deep checks failed) – not checked yet
- Shekel (migrated, deep checks failed) – not checked yet
- JEWMAS (final stretch, deep checks failed) – not checked yet
- BUFFETT (migrated, deep checks failed) – not checked yet
- WHALE (migrated, deep checks failed) – not checked yet
- LIFEMAXXER (final stretch, deep checks failed) – not checked yet
- JEW (migrated, deep checks failed) – not checked yet
- RALLY (final stretch, deep checks failed) – not checked yet
- Spiral (final stretch, deep checks failed) – not checked yet
- LIBSOL (migrated, deep checks failed) – not checked yet
- GELT (final stretch, deep checks failed) – not checked yet
- JEW (migrated, deep checks failed) – not checked yet
