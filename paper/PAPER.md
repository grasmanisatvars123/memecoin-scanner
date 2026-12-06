# Paper trading: learning which coins are good (fake money, 3 accounts × EUR 100)

Goal (2026-11-30): take as many trades as possible to learn which coins are NOT rugs. Each account: 5% per trade, up to 10 open. Exits: stop -20% (moved to break-even after +10%), half at +50%, rest at 2x, 60-min time stop.

Updated 2026-12-06 19:59 UTC · paper test runs until 2026-12-14 00:00 UTC · start EUR 100 = 1.541 SOL each

| Account | Rules | Balance | Trades | Win rate | Open |
|---|---|---|---|---|---|
| **M2 15+ buyers + money in** | 5% per trade, , basic checks only | **EUR 28.78** (0.443 SOL) | 373 | 169/373 = 45% | 1 |
| **S Smart wallet bought** | 5% per trade, , basic checks only | **EUR 100.46** (1.548 SOL) | 41 | 16/41 = 39% | 2 |

A, B, C, E: 5% of balance per trade, up to 10 open. D: 15% of balance per trade, up to 3 open (the fixed 0.5 SOL version is archived below). Hard flag = bundle / insiders / dumped / rug signs. Soft flag = serial dev, ticker rerun, DEX paid, same SOL balance, KOL wallets, few holders. Fees + slippage included. C's entries: DIP40 (35-55% pullback, green candle) and FLOOR (floor after a 55-80% nuke).

## M2 15+ buyers + money in

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 19:53 | [SpaceX](https://trade.padre.gg/trade/solana/7p6PgjaFWtKWYJuPESep66ik1jngrLarRQYCGAwKpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $22.4k | – | open |
| 19:36 | [fomo](https://trade.padre.gg/trade/solana/He7KvkzAMcs918KxDwYzSun3u7NhyeVCDrQviboGpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $26.0k | 19:50:34 target +60% (live) @ $41.6k | +55% (+0.0120 SOL) |
| 19:19 | [Clavicular](https://trade.padre.gg/trade/solana/9KaZzfhaLxa1TyS3Bj9A47tc8pK93XJySEwtSxBtBsb3) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $52.9k | 19:24:53 target +60% (live) @ $84.6k | +55% (+0.0117 SOL) |
| 19:15 | [Clavicular](https://trade.padre.gg/trade/solana/5cyqixAww7U2LUeYC7pwwbZtdNzxo14bNrTLGJsupump) | LIVE +15s | failed: a holder has 10.4% | $81.3k | 19:17:39 stop (live) @ $39.5k | -53% (-0.0115 SOL) |
| 19:10 | [Clavicular](https://trade.padre.gg/trade/solana/Fh5VuDt3fX4bjkJkx5tL2662vEMdYyYHVQFSLAW62EZB) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle) | $3.9k | 19:14:16 stop (live) @ $1.9k | -54% (-0.0120 SOL) |
| 18:50 | [QTC](https://trade.padre.gg/trade/solana/7dYdQB5gwVu6SC7VGVMJoQ3rS9BDEppsFCD5J9pQpump) | LIVE +15s | failed: dev holds 7.4%; a holder has 23.5%; top 10 hold 44 | $24.6k | 19:10:03 target +60% (live) @ $39.4k | +55% (+0.0117 SOL) |
| 18:53 | [PQB](https://trade.padre.gg/trade/solana/63f2b9FdWAxL2SPqHQuThWi3q8vZkhbqqNvUN6Hc8dbP) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $34.6k | 18:55:05 target +60% (live) @ $55.4k | +55% (+0.0117 SOL) |
| 18:38 | [Jesus](https://trade.padre.gg/trade/solana/FdKrSwJwwFbJKkv1NWKq8wiDrMhUfhEc2CJ9ThiYpump) | LIVE +15s | failed: a holder has 22.1%; top 10 hold 47% | $26.0k | 18:44:28 gap through stop (live) @ $9.8k | -64% (-0.0139 SOL) |
| 18:21 | [Elon TRUE](https://trade.padre.gg/trade/solana/3oGMRKP1s3AaRkndBNgQZv5RCDLkmv7n9rE6DWjXpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $22.3k | 18:27:54 target +60% (live) @ $35.7k | +55% (+0.0118 SOL) |
| 18:10 | [PushCoin](https://trade.padre.gg/trade/solana/7tFCQKaRTBfP2Fx824udboQeibJEQ8pbPyYNjGjdpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $277.6k | 18:10:05 gap through stop (live) @ $114.1k | -60% (-0.0132 SOL) |
| 18:00 | [Optus](https://trade.padre.gg/trade/solana/EW732qDnfToXmndZAjKSWKbF9XFoYHjPtvv5oahxpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $29.4k | 18:06 stop @ $14.2k | -53% (-0.0123 SOL) |
| 17:57 | [SCUM](https://trade.padre.gg/trade/solana/9mqveDudcaw3W11RG5wZfhqNAoPBs5qmNRXJEeRC1UpE) | LIVE +15s | failed: 4 top wallets first used in the same 10 min (walle | $14.9k | 18:00:26 stop (live) @ $7.2k | -54% (-0.0125 SOL) |
| 17:47 | [MRV](https://trade.padre.gg/trade/solana/HmUMW2KuZ6XxQP9qGmKeVj2JGEYkyi2jRyMGkNZtpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $6.7k | 17:56:25 stop (live) @ $3.2k | -55% (-0.0130 SOL) |
| 16:51 | [MPC](https://trade.padre.gg/trade/solana/7cUv9J5N7CV3587EKqxADzBYE4M4x6AazpuT7v7tpump) | LIVE +15s | failed: dev holds 11.2%; a holder has 18.7%; top 10 hold 4 | $24.7k | 17:46:18 time stop 55 min (live) @ $27.6k | +9% (+0.0022 SOL) |
| 17:39 | [Jesus](https://trade.padre.gg/trade/solana/CSH7CWtvUEMZXU1pVdCULEKYz7qAKXknX7A64xdGpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $6.2k | 17:40:47 gap through stop (live) @ $2.7k | -59% (-0.0143 SOL) |
| 17:31 | [Hare](https://trade.padre.gg/trade/solana/FTJZpjFx8nxoDmvz89woKZrnTFksyK4z1NmyyNZLpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $22.6k | 17:33:25 target +60% (live) @ $36.2k | +56% (+0.0132 SOL) |
| 17:12 | [Jesus](https://trade.padre.gg/trade/solana/FKAT3vXHpG8hNS2PzLYLNhyMmSGNXf2RPTiHV7VMpump) | LIVE +15s | failed: dev holds 8.2%; a holder has 5.2%; top 10 hold 35% | $5.8k | 17:14:31 stop (live) @ $2.7k | -56% (-0.0137 SOL) |
| 16:44 | [QTC](https://trade.padre.gg/trade/solana/9mZnHBeYtjaCwD3PfW8Gsbk3SLcCqj3RM8SQMG18pump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $6.6k | 16:56:25 stop (live) @ $3.0k | -56% (-0.0141 SOL) |
| 16:30 | [GTA 6](https://trade.padre.gg/trade/solana/9Hjfji65gE8U668Ns9GUyZ697GpRnnW91ZqpiGNZpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $24.4k | 16:38:19 target +60% (live) @ $39.0k | +56% (+0.0139 SOL) |
| 16:27 | [SLURPER](https://trade.padre.gg/trade/solana/ACKKM1ZthgjdPQVWw2NWYRWL2292gqrVuVQz1hmTpump) | LIVE +15s | failed: 13 wallets bought in the launch block (bundle); fi | $17.7k | 16:37:11 stop (live) @ $8.6k | -54% (-0.0135 SOL) |
| 15:54 | [SOL2.0](https://trade.padre.gg/trade/solana/5EHhN7giEyRnrFnqzuE3ceZRQMyM5htLFWGDHSp2pump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $22.1k | 16:22:11 target +60% (live) @ $35.4k | +53% (+0.0135 SOL) |
| 16:16 | [PANIC](https://trade.padre.gg/trade/solana/AnrjMvnU8YJF1eNQ61v6ttWyhrewbD8KuWADUczGpump) | LIVE +15s | failed: a holder has 34.2%; top 10 hold 71% | $20.6k | 16:21:04 target +60% (live) @ $33.0k | +56% (+0.0132 SOL) |
| 16:10 | [Jesus](https://trade.padre.gg/trade/solana/J8QCWs68gJkSzUtbJtTJbqvXRtHMTafbnofrTEVNpump) | LIVE +15s | failed: a holder has 22.6%; top 10 hold 46% | $24.8k | 16:15:21 gap through stop (live) @ $3.4k | -87% (-0.0215 SOL) |
| 15:08 | [USFF](https://trade.padre.gg/trade/solana/XMk6abf6eau8nNe9N9hURZAEYRMuf2g8X6gDudRpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $22.31M | 16:09 time stop 55 min (no trades since) @ $22.34M | -3% (-0.0007 SOL) |
| 15:49 | [Dormice](https://trade.padre.gg/trade/solana/2qva5fMsoUouFytjuMWxWuYdFpYA6Tn6jCyTuDS6pump) | LIVE +15s | failed: 10 wallets bought in the launch block (bundle) | $10.5k | 15:56:33 stop (live) @ $4.9k | -56% (-0.0143 SOL) |
| 15:31 | [BUFFETT](https://trade.padre.gg/trade/solana/EAJQzsbVu2gkPpe7FEwNMTbmZCmDfTDZF8W8HZsApump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 34 | $18.9k | 15:34 target +60% @ $30.3k | +53% (+0.0128 SOL) |
| 15:34 | [GNOCCHI](https://trade.padre.gg/trade/solana/7yvWTmLJjV7UXqaAK3csGYVAwNJj3LrZBU86Qk1Wpump) | LIVE +15s | failed: 13 insider-network wallets | $30.9k | 15:36:30 target +60% (live) @ $49.5k | +56% (+0.0135 SOL) |
| 15:25 | [BUNKERS](https://trade.padre.gg/trade/solana/67hY6Q24XwKcZxY3dnTNyCRnHJVzkJqCk8fYGxEHpump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle); fir | $12.6k | 15:29:38 stop (live) @ $6.1k | -54% (-0.0135 SOL) |
| 15:00 | [P=NIS](https://trade.padre.gg/trade/solana/BuqG88GdK21pmCrAQkQnp42iqtSujNMjLqMoQtgQpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.1%; top 10 hold 36 | $18.1k | 15:05 target +60% @ $29.0k | +53% (+0.0128 SOL) |
| 14:49 | [DONCAT](https://trade.padre.gg/trade/solana/XXE3EUxEDqhGcUe62hiSFoBDWMUnUbsUK54bj4wpump) | LIVE +15s | failed: a holder has 7.0%; top 10 hold 44% | $15.6k | 14:50:16 target +60% (live) @ $25.0k | +53% (+0.0124 SOL) |
| 14:46 | [QTC](https://trade.padre.gg/trade/solana/HJQopoakmp739JJi8Yxoy5gV1YEXo4LChwv4okyzpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $6.5k | 14:46:54 stop (live) @ $3.1k | -55% (-0.0135 SOL) |
| 14:38 | [FATTY](https://trade.padre.gg/trade/solana/kjEdmyyiYkKs3Nk4GMWUgmjZaXDsomZGPpsEHoSpump) | LIVE +15s | failed: a holder has 7.0%; top 10 hold 35% | $30.6k | 14:40:45 gap through stop (live) @ $13.6k | -57% (-0.0148 SOL) |
| 14:35 | [Banana](https://trade.padre.gg/trade/solana/7Feem5zEhWhPeW1eTYZBVe8fJmVUqkM9j4pvQUURRDS6) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $28.0k | 14:40:13 stop (live) @ $13.0k | -55% (-0.0142 SOL) |
| 14:31 | [Robert](https://trade.padre.gg/trade/solana/41m8SAf4F9YgWQvVFcZ6ADqSMJ6HTkRCbLGuq3RLpump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); fir | $6.6k | 14:35:09 stop (live) @ $3.2k | -54% (-0.0143 SOL) |
| 14:07 | [QBRO](https://trade.padre.gg/trade/solana/HbracREvysCA9ooiZUfBHfQr1gQm5ZVC9DjhiRx3tkXZ) | LIVE +15s | failed: RugCheck danger: Single holder ownership; dev hold | $32.2k | 14:30:00 target +60% (live) @ $51.5k | +56% (+0.0144 SOL) |
| 14:23 | [Chompa](https://trade.padre.gg/trade/solana/BGJxXx8HnGT6DvJxHJ1h1ee16puJvRNoueuMUVnRKsUv) | LIVE +15s | failed: already dumped 58% from its high in the last 15 mi | $6.9k | 14:25:23 stop (live) @ $3.2k | -56% (-0.0147 SOL) |
| 14:16 | [SUNBLEP](https://trade.padre.gg/trade/solana/FXheY2ZC7NPhqqjaek6GjMUFaXutDgtq1Qmgv5hpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $28.7k | 14:17:57 target +60% (live) @ $46.0k | +56% (+0.0144 SOL) |
| 13:07 | [NOAF](https://trade.padre.gg/trade/solana/kvxDkEQnxcWhoDoxzpnFTuegjstDQyQp44rRAsypump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $22.78M | 14:09 time stop 55 min (no trades since) @ $22.20M | -5% (-0.0013 SOL) |
| 13:50 | [bobby](https://trade.padre.gg/trade/solana/CwC78DRUtuvASVh8KJ81suwZfkciAFpm5PsKb9aipump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $10.5k | 13:52:03 target +60% (live) @ $16.8k | +56% (+0.0140 SOL) |
| 13:42 | [CHUDDHA](https://trade.padre.gg/trade/solana/BxQhXQ7cZNyjfEedgV8qBBbUqWY7jN77xfBQvjMApump) | LIVE +15s | failed: 4 top wallets first used in the same 10 min (walle | $9.3k | 13:45:04 target +60% (live) @ $14.9k | +53% (+0.0129 SOL) |
| 13:27 | [MI](https://trade.padre.gg/trade/solana/AxHZ1Dj3ydnnXgQKewmg6cSsLxCPwT6CeEEas6KZpump) | LIVE +15s | failed: 10 top wallets first used in the same 10 min (wall | $10.6k | 13:29:20 stop (live) @ $5.1k | -55% (-0.0138 SOL) |
| 12:27 | [QPANIC](https://trade.padre.gg/trade/solana/2B3DYcQfcqVgb4msbzfQcfxatUz4MzQfxGHTTHRSWekJ) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $20.5k | 13:02:51 target +60% (live) @ $32.8k | +53% (+0.0133 SOL) |
| 13:00 | [AOM](https://trade.padre.gg/trade/solana/FZt9X8ib1KaEMLxM8Frie4Efa42iYJrfjmiDBsmpump) | LIVE +15s | failed: 9 top wallets first used in the same 10 min (walle | $9.0k | 13:01:15 stop (live) @ $4.4k | -54% (-0.0136 SOL) |
| 12:59 | [CALIMERO](https://trade.padre.gg/trade/solana/GoKvMSYuQqeSctQLsdrT8AQ7LS9GaHVRJnEagZVZpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $31.3k | 12:59:13 target +60% (live) @ $50.1k | +56% (+0.0136 SOL) |
| 12:44 | [mao](https://trade.padre.gg/trade/solana/28WxqKEezfcYLu4yqBGYTTe55hKzWuADg47CAgW2pump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle) | $7.1k | 12:46:10 stop (live) @ $3.5k | -54% (-0.0136 SOL) |
| 12:32 | [HODL](https://trade.padre.gg/trade/solana/7JqteLgauowWKWJdxA48VzGfCYstUMSTTzbkNWwWHF7p) | LIVE +15s | failed: 10 wallets bought in the launch block (bundle); ti | $11.4k | 12:38:31 stop (live) @ $5.5k | -54% (-0.0140 SOL) |
| 12:16 | [MrBeast](https://trade.padre.gg/trade/solana/HmUpR6agyLMXxGxKrLjj5wCi1yh9hP8ueEm2yddxpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $23.4k | 12:29:00 target +60% (live) @ $37.4k | +56% (+0.0140 SOL) |
| 12:13 | [Cat](https://trade.padre.gg/trade/solana/7WHF5DwR61fEcuJ6sYYs7CfdWjuSrLkRVTpjK2cZrhwV) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle) | $5.4k | 12:15:19 stop (live) @ $2.6k | -54% (-0.0141 SOL) |
| 12:06 | [Thanos](https://trade.padre.gg/trade/solana/87p7c6M3cjJiGywxkvToZQfDY3wHvpfCcM8XCn6ppump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; a  | $24.9k | 12:11:49 target +60% (live) @ $39.8k | +56% (+0.0140 SOL) |
| 12:06 | [MRV](https://trade.padre.gg/trade/solana/Gj7TF26m2wXN3U8qxhfziGv68Wc7Jzyr4n8xC24Ppump) | LIVE +15s | failed: dev holds 10.2%; a holder has 5.2%; top 10 hold 35 | $5.8k | 12:11:43 target +60% (live) @ $9.2k | +53% (+0.0133 SOL) |
| 12:00 | [bottom](https://trade.padre.gg/trade/solana/5j2z9oBhaTaa3qMXPPNWZZBRVkf7Jdbu5rdGNEzapump) | LIVE +15s | failed: 13 wallets bought in the launch block (bundle); fi | $7.5k | 12:10:34 stop (live) @ $3.6k | -54% (-0.0145 SOL) |
| 12:02 | [QI](https://trade.padre.gg/trade/solana/9YpXLUKCzEVeGode5FKbwu9zpSMVepRfusN2vUHdpump) | LIVE +15s | failed: dev holds 9.2%; a holder has 5.1%; top 10 hold 35% | $8.9k | 12:04:48 stop (live) @ $4.1k | -56% (-0.0146 SOL) |
| 12:00 | [MRV](https://trade.padre.gg/trade/solana/8GpdenZHtv4fktQ8VoLGawYAm6D9sWcyaABiJnenpump) | LIVE +15s | failed: dev holds 10.2%; a holder has 5.2%; top 10 hold 35 | $5.5k | 12:02:19 gap through stop (live) @ $2.2k | -62% (-0.0167 SOL) |
| 11:29 | [Hampter](https://trade.padre.gg/trade/solana/Bfmhr12fQ4YG5xHYNjTS3fVVjJkC584jrfR7v7krFcxw) | LIVE +15s | failed: a holder has 14.3%; top 10 hold 35% | $12.0k | 11:29:34 target +60% (live) @ $19.3k | +53% (+0.0138 SOL) |
| 11:12 | [QTC](https://trade.padre.gg/trade/solana/EudMGXxhKFQbTaEA3uvNafG6tVXYJfLhGadk5E3Vpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 21.3%; top 10 hold 5 | $19.0k | 11:22 target +60% @ $30.3k | +53% (+0.0138 SOL) |
| 11:20 | [Warren](https://trade.padre.gg/trade/solana/2dfG9uTvEsCztmV9Qd3gzsuYN9vsRfy2jiq6NdeEpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 22.0%; top 10 hold 5 | $14.1k | 11:20:39 stop (live) @ $6.8k | -54% (-0.0142 SOL) |
| 11:15 | [WILBUR](https://trade.padre.gg/trade/solana/EMZ5xL615DpukgANo5D1aWiJtc4iysKEQya9UFfayAuB) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle) | $10.2k | 11:19:41 target +60% (live) @ $16.3k | +53% (+0.0130 SOL) |
| 11:06 | [Tesla](https://trade.padre.gg/trade/solana/6XABXMyTVFsNx1svhTM6G1ikV9jBdhR4cwgTCwXHpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $22.6k | 11:17:04 target +60% (live) @ $36.2k | +56% (+0.0146 SOL) |
| 11:11 | [SINGULARITY](https://trade.padre.gg/trade/solana/BMvFKiTviQ1QgTMYX2xRKxsC78KkcnDe2hAcRMJopump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle); fir | $8.6k | 11:15:38 stop (live) @ $4.2k | -54% (-0.0141 SOL) |
| 11:06 | [Otto](https://trade.padre.gg/trade/solana/4XwsYMYyJag2BuBV1RCmn6kdMbNSaD8xw4aasr1yEXyT) | LIVE +15s | failed: ticker already ran 2x before (not OG); dev wallet  | $10.0k | 11:14:28 stop (live) @ $4.9k | -54% (-0.0142 SOL) |
| 10:26 | [Anthropic](https://trade.padre.gg/trade/solana/DX9YEgUMsggvY1RfyAC1KysMRNwnM7RvbgBJhQigpump) | LIVE +15s | failed: a holder has 25.8%; top 10 hold 33% | $54.4k | 11:05:14 gap through stop (live) @ $13.3k | -77% (-0.0200 SOL) |
| 10:48 | [Tweet](https://trade.padre.gg/trade/solana/7bShtJ9PviUorQffcUrUaFKAeDCUJ75aiMW1kmVXpump) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle) | $16.0k | 10:55 stop @ $7.7k | -54% (-0.0147 SOL) |
| 10:56 | [Tweet](https://trade.padre.gg/trade/solana/2YhHKTJKqLvfzwpG2HqWK7mPkMQyKkBzja7s8PHNpump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle) | $7.6k | 10:57 target +60% @ $12.2k | +53% (+0.0143 SOL) |
| 10:34 | [QTC](https://trade.padre.gg/trade/solana/3BNtoEeLik19hLeRZ3GN5ufM9nJjmNJhdFPcEQRYpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $5.4k | 10:39:11 target +60% (live) @ $8.7k | +53% (+0.0136 SOL) |
| 10:32 | [Slurper](https://trade.padre.gg/trade/solana/4HbA2kzVxggzkUgVgxzkD7S9odMYcf9Z2JRfeMBtpump) | LIVE +15s | failed: bundle/first-buyer wallets still hold 8% (Terminal | $13.6k | 10:35:02 target +60% (live) @ $21.7k | +53% (+0.0136 SOL) |
| 10:27 | [QTC](https://trade.padre.gg/trade/solana/8RKTMEF2Qqv69vVnjVzjue9Gjp75EQ88deLymePRpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $5.8k | 10:29:16 gap through stop (live) @ $1.7k | -73% (-0.0190 SOL) |
| 10:23 | [Warren](https://trade.padre.gg/trade/solana/Anjn6HGZhqQZqX9x8kSxhLwUeYZhvUGxQmFbWpBtpump) | LIVE +15s | failed: a holder has 4.3%; top 10 hold 30% | $46.4k | 10:28 target +60% @ $74.3k | +56% (+0.0145 SOL) |
| 10:01 | [MPC](https://trade.padre.gg/trade/solana/8dazv48HsfeWb25qX9LgQLmYFRaf7DfqJTqQk2pfpump) | LIVE +15s | failed: a holder has 6.4%; top 10 hold 41% | $113.7k | 10:17:08 gap through stop (live) @ $27.5k | -77% (-0.0214 SOL) |
| 10:08 | [QTC](https://trade.padre.gg/trade/solana/4o5svQKp6XGQqB11oCpJWNPzLLuwyRuBhqE1m3mVpump) | LIVE +15s | failed: dev holds 7.9%; a holder has 5.2%; top 10 hold 35% | $5.8k | 10:14:14 stop (live) @ $2.7k | -55% (-0.0153 SOL) |
| 09:49 | [SIMON](https://trade.padre.gg/trade/solana/BGx1cQz3p4E3dWprmiXCBk3ErJGCayDmRYFJfQDJb2cj) | LIVE +15s | failed: 5 top wallets first used in the same 10 min (walle | $9.4k | 09:58:41 stop (live) @ $4.5k | -54% (-0.0159 SOL) |
| 09:51 | [Tried](https://trade.padre.gg/trade/solana/GAA3D8NQDQ79PHr65Rc1vwmkXnHm877zKDJq3dPrpump) | LIVE +15s | ok | $7.6k | 09:53:31 stop (live) @ $3.7k | -54% (-0.0159 SOL) |
| 09:40 | [ok](https://trade.padre.gg/trade/solana/G9saaXE9snvKNcGHWVGUuwRzasnZvM9iys3Fvjunpump) | LIVE +15s | failed: 5 top wallets first used in the same 10 min (walle | $4.8k | 09:45:52 stop (live) @ $2.3k | -54% (-0.0164 SOL) |
| 09:25 | [PICOLAS](https://trade.padre.gg/trade/solana/DiW28kFHUuDKuWZ9NRKkVdTaDJwEBPXy7RZcwx1YhyEj) | LIVE +15s | failed: a holder has 5.0%; dev wallet has 1000+ transactio | $12.9k | 09:26:20 target +60% (live) @ $20.7k | +53% (+0.0160 SOL) |
| 09:24 | [PICOLAS](https://trade.padre.gg/trade/solana/E4pzd9F9UgebQ2gxsKngCujyrPUJxPNFMWZHBT3LzkpZ) | LIVE +15s | failed: a holder has 10.0%; top 10 hold 32% | $15.9k | 09:26:14 stop (live) @ $7.4k | -56% (-0.0170 SOL) |
| 09:21 | [Baxter](https://trade.padre.gg/trade/solana/4PV1jWCL3oeh4SZCeRZCd5fsV1SQHhcjQZBgeQY4pump) | LIVE +15s | failed: 11 wallets bought in the launch block (bundle); fi | $9.1k | 09:12:56 stop (live) @ $4.4k | -54% (-0.0168 SOL) |
| 08:21 | [GTA 6](https://trade.padre.gg/trade/solana/B5jBN67btxX6Bc1boek8uAGprvr7sdXSe1SKkRgTpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $22.8k | 08:38:07 gap through stop (live) @ $0.8k | -97% (-0.0318 SOL) |
| 08:02 | [QuagBob](https://trade.padre.gg/trade/solana/66eru6xhuoKVvQnmEnxrZ7Vmz1XWbFHk67qq9wW1pump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle) | $10.2k | 08:05:32 stop (live) @ $4.9k | -54% (-0.0182 SOL) |
| 07:53 | [wifmas](https://trade.padre.gg/trade/solana/39dvLJMVm3S1SRh1eVELiLhwCaX8FubQkc3n8vzjFi58) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle) | $9.8k | 07:56:27 target +60% (live) @ $15.7k | +53% (+0.0174 SOL) |
| 07:47 | [Warren](https://trade.padre.gg/trade/solana/7b5ccr4DPLvoua4BnFGdwjtrLvMZ2EgTmFG6EX2rpump) | LIVE +15s | failed: a holder has 19.7%; top 10 hold 41% | $23.1k | 07:53:07 stop (live) @ $11.2k | -53% (-0.0184 SOL) |
| 07:03 | [USAID](https://trade.padre.gg/trade/solana/2Vvy8LkcJBsPWkr6BymdEMCrR6Ty5xK4p6hgXg75KtRY) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $10.2k | 07:49:04 stop (live) @ $5.0k | -53% (-0.0185 SOL) |
| 07:34 | [QI](https://trade.padre.gg/trade/solana/3Nrf3GWE6EtaivgcG14gLFnz1QPL4Myzng2EwmcHpump) | LIVE +15s | failed: a holder has 10.9%; top 10 hold 54% | $99.0k | 07:36:07 gap through stop (live) @ $31.6k | -69% (-0.0248 SOL) |
| 07:02 | [qGlow](https://trade.padre.gg/trade/solana/Q7UQEB4CFirunVtnAfdEAhpwUyzvxVQxa2sQfiJpump) | LIVE +15s | failed: 12 wallets bought in the launch block (bundle) | $16.3k | 07:10 target +60% @ $26.1k | +53% (+0.0185 SOL) |
| 06:34 | [FIGHT](https://trade.padre.gg/trade/solana/DUTNWP69SwoJBc3EMoyRy9tj73y4DJSffF2BpiZpump) | LIVE +15s | failed: dev holds 9.7%; a holder has 22.4%; top 10 hold 41 | $22.9k | 06:47:34 target +60% (live) @ $36.7k | +56% (+0.0196 SOL) |
| 06:39 | [insane](https://trade.padre.gg/trade/solana/G1WsHmUfQWBFeVRZdKWYWbu9YEB2uKs7PksKJAZcpump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle) | $7.6k | 06:41:49 stop (live) @ $3.7k | -54% (-0.0188 SOL) |
| 06:18 | [Bog ](https://trade.padre.gg/trade/solana/CMcm4zpqnPgcZHEQgK7QAXPGsfehpKyM9BCbNdrKpump) | LIVE +15s | failed: 12 wallets bought in the launch block (bundle) | $8.3k | 06:20:30 stop (live) @ $4.0k | -54% (-0.0194 SOL) |
| 05:56 | [QI](https://trade.padre.gg/trade/solana/Gap3VRg346KEzPbM7txxhq8RfCEaKpN68MqsCFNHpump) | LIVE +15s | failed: dev holds 11.2%; a holder has 9.8%; top 10 hold 50 | $22.6k | 06:05:58 target +60% (live) @ $36.1k | +56% (+0.0196 SOL) |
| 05:33 | [FIGHT](https://trade.padre.gg/trade/solana/6QyTQkHDWcYHWs86SH3xsmrnca13fMxtCt14eXHbpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 21.5%; top 10 hold 5 | $18.7k | 05:43 target +60% @ $29.9k | +53% (+0.0176 SOL) |
| 05:36 | [Donny](https://trade.padre.gg/trade/solana/3bQJxnNdrXUcs7xERduN1PPbHrLW1i5bh4UE75R6pump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle) | $3.6k | 05:36:56 target +60% (live) @ $5.8k | +53% (+0.0176 SOL) |
| 05:24 | [FIGHT](https://trade.padre.gg/trade/solana/92dKmGF3XEcFHEqXtStifGhHffHjqirqBbhYCMj7pump) | LIVE +15s | failed: dev holds 11.1%; a holder has 21.2%; top 10 hold 4 | $18.0k | 05:28:46 stop (live) @ $8.6k | -55% (-0.0187 SOL) |
| 04:04 | [PMC](https://trade.padre.gg/trade/solana/GviMXQYgpdkTZJix1WDUxyhx8z8BoTMGfwWMis27pump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $362.0k | 04:05:08 gap through stop (live) @ $152.4k | -59% (-0.0208 SOL) |
| 03:23 | [Jesus](https://trade.padre.gg/trade/solana/FhvySALqXj31NpMPeMN2h3jVDSDSS6L6hSL175qspump) | LIVE +15s | failed: a holder has 19.9%; top 10 hold 41% | $22.7k | 03:40:02 target +60% (live) @ $36.4k | +56% (+0.0192 SOL) |
| 03:30 | [retard](https://trade.padre.gg/trade/solana/2wJpSG7tj3cDMHV41pMijbxgXzaP8cea1DDckqFTpump) | LIVE +15s | failed: 11 wallets bought in the launch block (bundle); fi | $8.8k | 03:32:01 stop (live) @ $4.3k | -54% (-0.0194 SOL) |
| 03:26 | [Testicular](https://trade.padre.gg/trade/solana/D3CZDKWfCVAV3wyfF5rKQwGKwgDMYwWJo29Kdkh5Qv4j) | LIVE +15s | failed: 10 wallets bought in the launch block (bundle) | $14.4k | 03:31:46 stop (live) @ $7.0k | -54% (-0.0185 SOL) |
| 03:05 | [Qbag](https://trade.padre.gg/trade/solana/A8FGd5wArK5kAj4EUzFFkxqU2yV5C8nKyoQNGSZBe3XG) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $22.3k | 03:29:38 target +60% (live) @ $35.7k | +56% (+0.0186 SOL) |
| 02:40 | [QI](https://trade.padre.gg/trade/solana/39rWHCwrHgVRxEasVic41rtMZ4AucTNY1bTteNYJpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 6.3%; top 10 hold 36 | $18.7k | 03:27:52 target +60% (live) @ $29.9k | +53% (+0.0177 SOL) |
| 02:54 | [MrBeast](https://trade.padre.gg/trade/solana/Cz3PNogyCQajeMnsJZ3kwmSCvF8XyeXdCxLhHwkspump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $22.4k | 03:21:18 target +60% (live) @ $35.9k | +56% (+0.0186 SOL) |
| 01:54 | [ACR](https://trade.padre.gg/trade/solana/v9vaexUfVCmjSBVTi7tmMJBatKuKHRne7jchfHfpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $12.34M | 02:56 time stop 55 min (no trades since) @ $12.53M | -1% (-0.0004 SOL) |
| 02:12 | [Drone](https://trade.padre.gg/trade/solana/DDaNHCjYzX8dNfBq1mnE9YxTWybL8psgWSJCRX7rpump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle) | $17.1k | 02:29:40 stop (live) @ $8.3k | -54% (-0.0180 SOL) |
| 02:23 | [GBTC](https://trade.padre.gg/trade/solana/Au9ssNw7qNBKDV2owhphggiuWZMztcBomiH9kMqapump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $313.7k | 02:25:56 stop (live) @ $152.2k | -53% (-0.0176 SOL) |
| 02:25 | [QI](https://trade.padre.gg/trade/solana/6qeqRobVw3dwniqe6XdUxvBKKsSeEjqW7xLytEMfpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 6.3%; top 10 hold 36 | $7.6k | 02:25:25 target +60% (live) @ $12.2k | +53% (+0.0181 SOL) |
| 01:58 | [Jesus](https://trade.padre.gg/trade/solana/4RUEmBWF2dekjDYtLiK9iW3kFTQSwDZKVnJirDiQpump) | LIVE +15s | failed: a holder has 18.6%; top 10 hold 40% | $23.2k | 02:25 target +60% @ $37.2k | +56% (+0.0181 SOL) |
| 01:52 | [Satoshi](https://trade.padre.gg/trade/solana/9tL7sCYD5wdDSJLBfPB15wZvgBsNXcvDKEv8jEDPpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $20.9k | 02:02:44 target +60% (live) @ $33.5k | +56% (+0.0176 SOL) |
| 01:52 | [CHUCHU](https://trade.padre.gg/trade/solana/7Bcg2VehDntfFrpjB7nr4Y9S9daiZbSf6BZRuKvxpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $22.5k | 01:54:02 target +60% (live) @ $36.0k | +56% (+0.0176 SOL) |
| 01:45 | [Options](https://trade.padre.gg/trade/solana/7ES6EwhNfJmUbFYBo3YYG6EvXocrRLL8Cpu1ofPQpump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle); fir | $9.1k | 01:47:51 stop (live) @ $4.2k | -56% (-0.0182 SOL) |
| 00:56 | [Satoshi](https://trade.padre.gg/trade/solana/GY76SoEmcWqJDfTfFGCTLQXHcasxG82SEmjubsfApump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $37.9k | 01:41:53 stop (live) @ $17.3k | -56% (-0.0191 SOL) |
| 00:37 | [SOL2.0](https://trade.padre.gg/trade/solana/2e6VtnbmrHCYYjqrfB4qXMqLSY3zfqTg8nC1Qf1opump) | LIVE +15s | failed: dev holds 6.2%; a holder has 23.6%; top 10 hold 35 | $63.1k | 01:20:28 target +60% (live) @ $100.9k | +56% (+0.0187 SOL) |
| 01:03 | [traders](https://trade.padre.gg/trade/solana/DVdV4vk9NjJEv6TQJ9vf6HmhaSexdKMTz4pHW977pump) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle) | $10.0k | 01:05:10 stop (live) @ $4.8k | -54% (-0.0180 SOL) |
| 00:51 | [G](https://trade.padre.gg/trade/solana/dGRu4L7wgfAWznFJTXxik5p3uFtEGkz5k1ew6kapump) | LIVE +15s | failed: 4 top wallets first used in the same 10 min (walle | $15.0k | 00:56:40 stop (live) @ $7.3k | -54% (-0.0181 SOL) |
| 00:09 | [QRL](https://trade.padre.gg/trade/solana/7hbfGfrLNmQNwzepntyoz3qdBPa6PeqJjbiWTL1UnSbc) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $21.9k | 00:55:51 target +60% (live) @ $35.1k | +56% (+0.0182 SOL) |
| 00:17 | [FIGHT](https://trade.padre.gg/trade/solana/42S8R9qn3Yj82nNCdBbe8yWEQ58PU6W6hSEDqH5Cpump) | LIVE +15s | failed: dev holds 11.2%; a holder has 19.7% | $21.8k | 00:24:44 target +60% (live) @ $34.8k | +56% (+0.0182 SOL) |
| 23:05 | [SpaceX](https://trade.padre.gg/trade/solana/GXt4pxBYoPWBktew9RKUCojc3U4bLqBaYnqJPQfppump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $5.9k | 23:49:24 target +60% (live) @ $9.4k | +53% (+0.0159 SOL) |
| 23:26 | [disclosed](https://trade.padre.gg/trade/solana/HMFzx3o2FQCFJARejR5Utb7PuzWjQgr5boV6PETTpump) | LIVE +15s | failed: 10 wallets bought in the launch block (bundle); fi | $20.9k | 23:32 target +60% @ $33.5k | +53% (+0.0163 SOL) |
| 23:16 | [worth](https://trade.padre.gg/trade/solana/8Ug47bfLSUtUP8C1aNTUSetkD8zDR2D3hKPzEjUKpump) | LIVE +15s | failed: a holder has 7.6%; top 10 hold 64%; only 93 holder | $106.3k | 23:25:21 stop (live) @ $51.6k | -53% (-0.0163 SOL) |
| 23:14 | [PANIC](https://trade.padre.gg/trade/solana/6S5carRmWMv2RdpdAYoPoRAtKskRrYNsCFgXpZospump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $20.1k | 23:19:18 target +60% (live) @ $32.2k | +56% (+0.0172 SOL) |
| 22:52 | [QRL](https://trade.padre.gg/trade/solana/8Sj1qWci7VftAeBHvnBdFx2rVDGmfJV5gJaeF2gbiD7y) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $22.2k | 23:09:40 target +60% (live) @ $35.5k | +56% (+0.0163 SOL) |
| 22:58 | [DODO](https://trade.padre.gg/trade/solana/5sXpNr6tiMeEwfXHdiMzcbTcqrHeGhLxRqVKXgvVpump) | LIVE +15s | failed: a holder has 4.2%; 6 insider-network wallets | $12.3k | 23:00:25 target +60% (live) @ $19.6k | +53% (+0.0155 SOL) |
| 21:47 | [QLOCK](https://trade.padre.gg/trade/solana/3ThJnE6dWTBQpeW3r8UgkkWAZyqcatwEWnE7pM7mpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $24.3k | 22:42:26 stop (live) @ $11.6k | -54% (-0.0178 SOL) |
| 22:29 | [WARTIME](https://trade.padre.gg/trade/solana/FAa6jdYQhvpUqogLdNVKzyJCobEPwZKS7JHw9J8A6EbP) | LIVE +15s | failed: top 10 hold 30% | $7.9k | 22:31:59 stop (live) @ $3.8k | -54% (-0.0168 SOL) |
| 22:25 | [clav](https://trade.padre.gg/trade/solana/FK89GZbBXuZy1btQfTuPV5cGfv3fN6csZgiV65Nbpump) | LIVE +15s | failed: dev holds 28.4%; only 87 holders | $10.1k | 22:26:35 gap through stop (live) @ $2.2k | -79% (-0.0255 SOL) |
| 22:16 | [FAG6900](https://trade.padre.gg/trade/solana/2RjeBntTgrGDnGyhBAXLNWrUgdFLp8Vxxd7LUSUepump) | LIVE +15s | failed: 12 insider-network wallets | $17.0k | 22:19:08 stop (live) @ $8.3k | -53% (-0.0176 SOL) |
| 22:15 | [Tardigrade](https://trade.padre.gg/trade/solana/3LCv52Ki45kQdvKfUQtPWrSiaU2MjmRrXbYcWo4aNhFY) | LIVE +15s | failed: a holder has 18.0%; top 10 hold 35% | $12.8k | 22:15:48 target +60% (live) @ $20.5k | +56% (+0.0180 SOL) |
| 22:04 | [TSE](https://trade.padre.gg/trade/solana/5E8y1ugtxPa7bdSU2AyM6QC47ShDNbzoLHzAPoHXpump) | LIVE +15s | failed: a holder has 6.7%; top 10 hold 39% | $11.6k | 22:08:25 stop (live) @ $5.3k | -56% (-0.0187 SOL) |
| 21:59 | [LEET](https://trade.padre.gg/trade/solana/GmjYNc2qxrUsBe2o8xqB3wkXdCNZD9FFZn6TDogPpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $23.4k | 22:03:13 stop (live) @ $10.8k | -55% (-0.0183 SOL) |
| 21:58 | [Q](https://trade.padre.gg/trade/solana/FBdi6eUPCej2f993W1CiQf1Xur6jy4C2fzEf6hK8pump) | LIVE +15s | failed: RugCheck danger: Low Liquidity | $3.1k | 22:00:55 target +60% (live) @ $4.9k | +56% (+0.0185 SOL) |
| 21:33 | [EET](https://trade.padre.gg/trade/solana/7KJsCRb37c3KagUw9tvRydXcKTXKpkQvPYgZEG51pump) | LIVE +15s | failed: 15 insider-network wallets | $20.6k | 21:36 target +60% @ $32.9k | +53% (+0.0171 SOL) |
| 21:21 | [MrBeast](https://trade.padre.gg/trade/solana/9bKQh9jjHn57uqmx5uGHZFDWGtdCkJGFXJKdU1y8pump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $22.0k | 21:31:12 target +60% (live) @ $35.2k | +56% (+0.0176 SOL) |
| 20:50 | [fomo](https://trade.padre.gg/trade/solana/6N3ReT9sM6DGyK9vromZkkuYUm6X2pE5RzzEX9k3pump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $24.8k | 21:08 target +60% @ $39.7k | +56% (+0.0180 SOL) |
| 21:05 | [p(zoo)](https://trade.padre.gg/trade/solana/CzvE387qiU9SWwkpR6e7RuFtVZTY46fCUHTdnftkpVWE) | LIVE +15s | ok | $27.1k | 21:06:19 target +60% (live) @ $43.3k | +56% (+0.0166 SOL) |
| 20:59 | [Vie](https://trade.padre.gg/trade/solana/4CyVZzbgSmRjaqU2b2mVfroigdmdDZ2TTcXZE2QKhKf5) | LIVE +15s | failed: top 10 hold 30% | $14.4k | 21:01:33 stop (live) @ $7.0k | -54% (-0.0165 SOL) |
| 20:36 | [SOL2.0](https://trade.padre.gg/trade/solana/4vvowa3Ky1QHdqgJF7YtxFJSuSZGjmrUVfVmGQcxpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $23.1k | 20:55:59 stop (live) @ $11.2k | -53% (-0.0171 SOL) |
| 20:45 | [MEMESTONK](https://trade.padre.gg/trade/solana/93Ya6YLFpH7uVcNxrKjGtHHvafNNj2jcxqFcq952pump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $202.1k | 20:50:36 stop (live) @ $91.6k | -56% (-0.0181 SOL) |
| 20:18 | [SOL2.0](https://trade.padre.gg/trade/solana/GaJJzz9av7yqV88JisuHRNMimofD3RDAaPgTEqkapump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $23.0k | 20:24:10 gap through stop (live) @ $1.3k | -95% (-0.0325 SOL) |
| 19:20 | [QCHAN](https://trade.padre.gg/trade/solana/BsdVq2Ycmk2qAYbazCJ29itaedRxkw6pvSqTTXfKpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $28.0k | 20:19:24 time stop 55 min (live) @ $22.0k | -23% (-0.0078 SOL) |
| 20:07 | [Trump Arch](https://trade.padre.gg/trade/solana/8MUJhwkeXZ5raZ89BnLAZ1tfZPYsLyPYJLxwJBypump) | LIVE +15s | failed: a holder has 34.2%; top 10 hold 68% | $20.6k | 20:12:56 target +60% (live) @ $32.9k | +56% (+0.0181 SOL) |
| 19:56 | [Quantum](https://trade.padre.gg/trade/solana/F376GTQ1yfLD8JteFmdL9qmu3dnt72LSxbgSNC9Cpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $21.5k | 20:11 target +60% @ $34.4k | +56% (+0.0182 SOL) |
| 19:51 | [ObeseDog](https://trade.padre.gg/trade/solana/AK6vLEkw1x9RHfwCpTXBeofzDX2QoLXfdcTh4SLDaggF) | LIVE +15s | failed: 9 insider-network wallets | $23.3k | 19:54:06 gap through stop (live) @ $10.1k | -58% (-0.0193 SOL) |
| 19:25 | [THICC](https://trade.padre.gg/trade/solana/8c62WBM3tiPLAHA5opCoFwFiFMvrEvoEDwAzqqhLTHiC) | LIVE +15s | failed: 14 wallets bought in the launch block (bundle) | $13.3k | 19:29:58 target +60% (live) @ $21.2k | +53% (+0.0177 SOL) |
| 19:19 | [SATC](https://trade.padre.gg/trade/solana/HzU8QRNAw378zuBL1H43RhEWHUyt8vRxB182UbSPpump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle); fir | $15.0k | 19:28:20 stop (live) @ $7.3k | -54% (-0.0180 SOL) |
| 18:22 | [BUFFVAULT](https://trade.padre.gg/trade/solana/26GMd6w6KG32mthxBHG8MWo83nBoPfQvBki7QMgApump) | LIVE +15s | failed: a holder has 29.8%; top 10 hold 41% | $22.0k | 19:17:57 time stop 55 min (live) @ $26.3k | +16% (+0.0056 SOL) |
| 18:03 | [P=syop](https://trade.padre.gg/trade/solana/Gg3xyiEuM6HiAU94utUcVCPFowF5R4Q5fsffJMzApump) | LIVE +15s | failed: a holder has 7.5%; top 10 hold 64%; only 66 holder | $96.0k | 18:53:24 stop (live) @ $46.6k | -53% (-0.0191 SOL) |
| 18:30 | [QTC](https://trade.padre.gg/trade/solana/G5Uef5B4ge28tRUCxC5iY7fZSBuxyRotkGr8g1Xxpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $5.7k | 18:36:10 target +60% (live) @ $9.1k | +53% (+0.0176 SOL) |
| 18:28 | [Kweebo](https://trade.padre.gg/trade/solana/AMnaeGwhK6pCVcQSiNMwEoyXf9knM1RuTHP7BjXMuEHj) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle) | $11.1k | 18:29:40 stop (live) @ $5.4k | -54% (-0.0184 SOL) |
| 18:02 | [fomo](https://trade.padre.gg/trade/solana/DzCPCdPY9gNsgsw4JFYtGemzo2fzR8rQCEXUfTZfpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $5.8k | 18:12:28 stop (live) @ $2.8k | -54% (-0.0194 SOL) |
| 17:56 | [Survive](https://trade.padre.gg/trade/solana/8JHGcUhf5rBxCgYtL5PXGFQji9r5qBrggTmKsn85pump) | LIVE +15s | failed: a holder has 7.8%; top 10 hold 64%; only 51 holder | $128.5k | 18:03:55 stop (live) @ $62.3k | -53% (-0.0186 SOL) |
| 17:57 | [maxi](https://trade.padre.gg/trade/solana/3RA2PRP9D8QRPyTfmLaTLKsCK5s1gdJkieScV4fbpump) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle); a h | $13.6k | 17:58:20 target +60% (live) @ $21.8k | +53% (+0.0186 SOL) |
| 17:52 | [QROK](https://trade.padre.gg/trade/solana/DQYyeTngpqipsEme4WEx2TxVWtqoZLmumm4K2XHmpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $261.4k | 17:51:56 gap through stop (live) @ $109.1k | -60% (-0.0216 SOL) |
| 17:38 | [Blep](https://trade.padre.gg/trade/solana/FYmDhqhodkXmFmWUemmuPUrPtKhU2RpJWcabphRopump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 34 | $5.4k | 17:48 stop @ $2.6k | -54% (-0.0201 SOL) |
| 17:34 | [Tesla Throne](https://trade.padre.gg/trade/solana/EfFEpKCNyrV6efU1bUjeC47HxjwtzgfoXkhcJqSRpump) | LIVE +15s | failed: a holder has 5.5%; top 10 hold 36% | $21.6k | 17:37:01 target +60% (live) @ $34.6k | +56% (+0.0208 SOL) |
| 17:32 | [LAURA](https://trade.padre.gg/trade/solana/9xqpaQ6CrapDx5gRTgriWahyGLLwRhGQaHo9s4GTqBW2) | LIVE +15s | failed: a holder has 4.7%; only 64 holders; dev wallet has | $9.8k | 17:35:36 stop (live) @ $4.7k | -54% (-0.0206 SOL) |
| 17:11 | [QTC](https://trade.padre.gg/trade/solana/5dBUE6SmBT5cTEMj9TWt8maajDEBBRNCjH3ygmhgpump) | LIVE +15s | failed: dev holds 9.0%; a holder has 5.2%; top 10 hold 35% | $5.1k | 17:32:17 stop (live) @ $2.5k | -54% (-0.0201 SOL) |
| 17:29 | [QP=NIS](https://trade.padre.gg/trade/solana/2SaWGFqgcmKiVvKZw6dUiTDvpU4mQuz2fCYVhM5Apump) | LIVE +15s | failed: 7 top wallets first used in the same 10 min (walle | $7.4k | 17:29:43 target +60% (live) @ $11.8k | +53% (+0.0197 SOL) |
| 17:09 | [QROK](https://trade.padre.gg/trade/solana/2eeytKqD6L6kPhuhGwcwicfDEUPHxF1gjxvTp6v8pump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $250.1k | 17:09:38 gap through stop (live) @ $104.9k | -59% (-0.0228 SOL) |
| 16:54 | [PERP](https://trade.padre.gg/trade/solana/CeYBoAjxe9Gyj2ertNhXSg5ts7GDyF3ScPk4Yh9Cpump) | LIVE +15s | failed: a holder has 7.4%; top 10 hold 64% | $96.5k | 16:59:43 stop (live) @ $46.5k | -53% (-0.0210 SOL) |
| 16:49 | [Blep](https://trade.padre.gg/trade/solana/5xpFkGq6bQ7YdBu55UNcqv75XUH3KMA5FqqtMgSupump) | LIVE +15s | failed: 10 wallets bought in the launch block (bundle) | $9.7k | 16:50:52 target +60% (live) @ $15.6k | +53% (+0.0204 SOL) |
| 16:25 | [HUGLOCK](https://trade.padre.gg/trade/solana/6rELwNsSZf6mzTZ5qK2b7wxcC7GmnA34BdsQGT4pump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $21.9k | 16:29:25 stop (live) @ $10.6k | -53% (-0.0209 SOL) |
| 16:14 | [PANIC](https://trade.padre.gg/trade/solana/2iZcqdo7w17oobep1metiKLrRPUoArTMS6L51ueBpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $20.7k | 16:21:04 target +60% (live) @ $33.2k | +56% (+0.0215 SOL) |
| 15:43 | [B===D](https://trade.padre.gg/trade/solana/B1qpKpkxAW2xxGXB93yWJyVjjgPJMqyQerrUgeaopump) | LIVE +15s | failed: 7 top wallets first used in the same 10 min (walle | $13.5k | 15:47:16 target +60% (live) @ $21.5k | +53% (+0.0204 SOL) |
| 15:43 | [Ben](https://trade.padre.gg/trade/solana/BjUWfJKq366DSB8R3yztTGcSbtuhMiwN6CHsSdNBpump) | LIVE +15s | failed: 7 of top 15 wallets are < 24h old | $7.2k | 15:45:44 stop (live) @ $3.5k | -54% (-0.0207 SOL) |
| 15:28 | [PELOTUDO](https://trade.padre.gg/trade/solana/RmVzckU4cziTspsC46iMCaYKbyS62ri4qSLvfdjpump) | LIVE +15s | failed: a holder has 6.9%; top 10 hold 50%; only 88 holder | $18.2k | 15:31 target +60% @ $29.1k | +53% (+0.0198 SOL) |
| 15:10 | [JEET](https://trade.padre.gg/trade/solana/6u2Gx3KLfB6N42yXdsP4Qzeg8ezJoch5oNhc1LSFpump) | LIVE +15s | failed: fell 33% while being checked; RugCheck danger: Cre | $6.4k | 15:11:58 stop (live) @ $3.1k | -54% (-0.0207 SOL) |
| 15:01 | [Jesus](https://trade.padre.gg/trade/solana/8xPBTC2P3rtrzJMTWyUCp58MpgPcskU9pZTDfYFKpump) | LIVE +15s | failed: dev holds 10.2%; a holder has 22.6%; top 10 hold 5 | $11.7k | 15:03:16 target +60% (live) @ $18.8k | +53% (+0.0198 SOL) |
| 14:32 | [QTC](https://trade.padre.gg/trade/solana/GzuUeCdTBC3GsqBJgRr6PuLPk7RFmJkaTXuKARotpump) | LIVE +15s | failed: a holder has 17.7%; top 10 hold 39% | $22.8k | 14:58 target +60% @ $36.5k | +56% (+0.0198 SOL) |
| 14:36 | [GTA6](https://trade.padre.gg/trade/solana/3TWS5cYgTyN28tP5WM1X5QU1JQLiJJVmGABYJzF3pump) | LIVE +15s | failed: dev holds 9.0%; a holder has 4.9%; top 10 hold 31% | $5.1k | 14:56:26 stop (live) @ $2.5k | -54% (-0.0191 SOL) |
| 14:47 | [FEAR](https://trade.padre.gg/trade/solana/CDVkvZLaqTjh78JWBDC8DT1uYdP7zVGFJL5sVJWQpump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); fir | $11.8k | 14:49:37 target +60% (live) @ $18.8k | +53% (+0.0193 SOL) |
| 14:32 | [PANIC](https://trade.padre.gg/trade/solana/Dp3syY252RZiuMm9JaTLRTcsJVGM3CVWbm3xtVWtpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $21.4k | 14:41:44 target +60% (live) @ $34.3k | +56% (+0.0198 SOL) |
| 14:13 | [PumpFork](https://trade.padre.gg/trade/solana/6tP7dhryMmms1QgLthm1YTZbGUCJGqR8NeRStVgZpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $11.3k | 14:28 stop @ $5.5k | -54% (-0.0208 SOL) |
| 14:16 | [HOPE](https://trade.padre.gg/trade/solana/9YUkyMSiR6KLoJyXLA5DmvwjwxmDofS45wdHRkzjpump) | LIVE +15s | failed: a holder has 8.8%; top 10 hold 73%; 11 insider-net | $22.5k | 14:23:03 stop (live) @ $10.9k | -53% (-0.0204 SOL) |
| 14:13 | [Samsung](https://trade.padre.gg/trade/solana/AsGYATJx9QzCWYYGLay6W2wDJi4syuyJG1bSHiRCpump) | LIVE +15s | failed: dev holds 10.2%; a holder has 5.2%; top 10 hold 35 | $12.2k | 14:16:51 gap through stop (live) @ $5.3k | -58% (-0.0226 SOL) |
| 14:07 | [Pesca](https://trade.padre.gg/trade/solana/BJjKX6XcpwTtoM2nvmrCBwsZ26yfQ6jZppbnNDVbpump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle) | $6.1k | 14:10:03 stop (live) @ $2.9k | -55% (-0.0219 SOL) |
| 13:57 | [Fluffball](https://trade.padre.gg/trade/solana/4UvjtgjaukR7gnD6d74sxtnEjzrf3Nf7Y5RVfGTXYMzX) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); fir | $19.3k | 14:06:13 stop (live) @ $9.3k | -54% (-0.0214 SOL) |
| 13:52 | [MRV](https://trade.padre.gg/trade/solana/3Dx1naPK4heajq5WNL3zRB3BaM8YS3miuEJLcVrLpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 4.9%; top 10 hold 33 | $5.3k | 14:00 target +60% @ $8.4k | +53% (+0.0211 SOL) |
| 12:48 | [USAR](https://trade.padre.gg/trade/solana/GRyGCERwfvvCNNjgGhpETMNpaYwymj5GGynxmtepump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $26.76M | 13:43:40 time stop 55 min (live) @ $25.62M | -7% (-0.0028 SOL) |
| 13:01 | [Warren](https://trade.padre.gg/trade/solana/2JiX5JWjrCfXHpeFrj1JZwK5V14SjzGEDEECuaF4pump) | LIVE +15s | failed: a holder has 21.3%; top 10 hold 46% | $38.2k | 13:41:40 target +60% (live) @ $61.2k | +56% (+0.0224 SOL) |
| 13:38 | [SURVIVE](https://trade.padre.gg/trade/solana/HtAJygwwbzgND8MQLAmYo9Z1pJEqvV9fLXotnSW2RPEK) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $19.4k | 13:39:32 gap through stop (live) @ $8.7k | -56% (-0.0225 SOL) |
| 13:16 | [Grok AI](https://trade.padre.gg/trade/solana/5vWY89SGkH7BaqmxBtP4fGjmAKVPxLC552WSEZkzpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $5.6k | 13:23:15 target +60% (live) @ $8.9k | +53% (+0.0206 SOL) |
| 13:11 | [GREEN](https://trade.padre.gg/trade/solana/2SLJnwFiCWf6TgaqmoWNnuCzX3KyuuXUV6FBH9qjpump) | LIVE +15s | failed: 11 insider-network wallets | $6.9k | 13:14:29 stop (live) @ $3.3k | -54% (-0.0217 SOL) |
| 12:50 | [QI](https://trade.padre.gg/trade/solana/DEm1pM3sDu1se1B9xDjkNVkeBCxWoEQN5mvFycT9pump) | LIVE +15s | failed: dev holds 10.2%; a holder has 5.2%; top 10 hold 35 | $5.6k | 12:52:02 stop (live) @ $2.7k | -54% (-0.0222 SOL) |
| 12:40 | [Preguntale](https://trade.padre.gg/trade/solana/Hsmw5oNzPu8TpgLvKV4UeWcPe14cN5xvxUNDd5Vhpump) | LIVE +15s | ok | $8.2k | 12:45:34 stop (live) @ $4.0k | -54% (-0.0233 SOL) |
| 12:22 | [Rockstar](https://trade.padre.gg/trade/solana/842wykhrYEWxGaw5cjSMFvzciHtfsYF3qrZi3gwDpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $5.2k | 12:43:37 stop (live) @ $2.5k | -54% (-0.0233 SOL) |
| 12:14 | [spot](https://trade.padre.gg/trade/solana/BefmJXczjhPVSPTqzc7pRhQKU1XZp7tTmZjFhienpump) | LIVE +15s | failed: 13 wallets bought in the launch block (bundle); fi | $7.5k | 12:19:12 stop (live) @ $3.7k | -54% (-0.0240 SOL) |
| 11:58 | [nic51983676](https://trade.padre.gg/trade/solana/88B3pefEfSUea6iDHnmL9Z1DCNEwBfx8waE1Ns2LARSe) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); fir | $10.9k | 12:04:16 stop (live) @ $5.3k | -54% (-0.0253 SOL) |
| 11:27 | [QMONEY](https://trade.padre.gg/trade/solana/363q8XXi1euUbEtevPvi6UAjr5Ns73428M38dExTpump) | LIVE +15s | failed: bundle/first-buyer wallets still hold 8% (Terminal | $8.4k | 11:58:20 stop (live) @ $4.0k | -54% (-0.0263 SOL) |
| 11:52 | [TikTok US](https://trade.padre.gg/trade/solana/E1WEERZdDLy9FyMNKvsrxrBaCSwYk26heJhqENg2pump) | LIVE +15s | failed: dev holds 9.9%; a holder has 5.2%; top 10 hold 35% | $5.5k | 11:52:40 gap through stop (live) @ $2.5k | -57% (-0.0278 SOL) |
| 10:42 | [TROLLF5](https://trade.padre.gg/trade/solana/9xeeQ4bGsiT73YQ3RjVdgRMXTFDE7d9GtJ6RndNEpump) | LIVE +15s | failed: a holder has 13.2%; top 10 hold 51% | $22.2k | 10:54:30 target +60% (live) @ $35.5k | +56% (+0.0272 SOL) |
| 10:50 | [Warren](https://trade.padre.gg/trade/solana/5Y4uNgsaFsTSFwcW8UWtsLood9uahRBYTeixw9Cbpump) | LIVE +15s | failed: dev holds 10.2%; a holder has 22.1%; top 10 hold 5 | $11.9k | 10:52:26 stop (live) @ $5.7k | -55% (-0.0265 SOL) |
| 10:19 | [PumpFork](https://trade.padre.gg/trade/solana/4XCY7PKkg1jXYE4wNSjw3QRmAnWbnnRX5KoiGYbkpump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle); Rug | $10.1k | 10:22:59 stop (live) @ $4.9k | -54% (-0.0268 SOL) |
| 09:50 | [QTC](https://trade.padre.gg/trade/solana/EeGve33nnnmXV5Ber7mbCMTE93ZbhX2C2h5msxTRpump) | LIVE +15s | failed: a holder has 4.9%; top 10 hold 38% | $132.1k | 10:15:41 target +60% (live) @ $211.3k | +56% (+0.0265 SOL) |
| 09:49 | [memeployed](https://trade.padre.gg/trade/solana/67MQjrPCGnya9hftw6sfEGQqpNX4JFCGSSE5LaqHpump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle) | $10.2k | 09:52:22 target +60% (live) @ $16.3k | +53% (+0.0251 SOL) |
| 09:30 | [QRL](https://trade.padre.gg/trade/solana/4FNS9HrMtTGx2KMbqw2P5wY3vCqKiXa4hbjkau13MC7v) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $18.6k | 09:44 target +60% @ $29.8k | +53% (+0.0245 SOL) |
| 08:39 | [BIP-361](https://trade.padre.gg/trade/solana/Dau2opjcuq8gPbJ6YEzB4KisShdAhwoN9ZvnsYCLp23q) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle) | $11.0k | 08:44:29 stop (live) @ $5.2k | -55% (-0.0260 SOL) |
| 08:02 | [GHOSTLHQ](https://trade.padre.gg/trade/solana/iViPLHa1g7CLPUEZpVgKmWNwXpQFgwKfknzY5GYpump) | LIVE +15s | failed: bundle/first-buyer wallets still hold 9% (Terminal | $6.8k | 08:29:49 target +60% (live) @ $10.9k | +53% (+0.0245 SOL) |
| 08:25 | [PAWS](https://trade.padre.gg/trade/solana/AzEXLumTxPpBXZCVxQW8NjH3eh8Kr7tTk9tnantxpump) | LIVE +15s | failed: a holder has 10.3%; 89 insider-network wallets | $26.4k | 08:26:56 stop (live) @ $12.4k | -54% (-0.0256 SOL) |
| 08:21 | [Warren](https://trade.padre.gg/trade/solana/27u7HjLbQghhUeXzEHEo8bAoRSyJV5T4mAVKx1Ftpump) | LIVE +15s | failed: dev holds 10.2%; a holder has 22.1%; top 10 hold 5 | $11.5k | 08:23:14 target +60% (live) @ $18.3k | +53% (+0.0245 SOL) |
| 07:40 | [BUICED](https://trade.padre.gg/trade/solana/A21E4QqrDitB1DSAeJMdQfNgSzsYf4HdgcpWB9qGpump) | LIVE +15s | failed: dev holds 26.7%; a holder has 26.6%; top 10 hold 3 | $27.8k | 07:43:54 target +60% (live) @ $44.5k | +56% (+0.0252 SOL) |
| 07:34 | [Warren](https://trade.padre.gg/trade/solana/AdqfWg2iQBJou27CT1KBbGtUPm2mRTknsQTKuoCJpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 21.6%; top 10 hold 4 | $14.9k | 07:37:01 gap through stop (live) @ $1.7k | -90% (-0.0422 SOL) |
| 07:04 | [P=3N15](https://trade.padre.gg/trade/solana/BokbeXrEGkcCvr7nZm1Ve2hmH9rMdCt7x5JpkFoTpump) | LIVE +15s | failed: 12 insider-network wallets | $19.5k | 07:06 target +60% @ $31.3k | +53% (+0.0243 SOL) |
| 06:06 | [KNDL](https://trade.padre.gg/trade/solana/3Tyi3RTWCcTReJFiSoeiSJyuZ4YrScET6A5wXmoJpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $30.4k | 06:07:59 target +60% (live) @ $48.6k | +56% (+0.0250 SOL) |
| 05:54 | [KINDELIA](https://trade.padre.gg/trade/solana/4fswDDowVF28Xw88PxAaqYbjyJSBHFi9F1GwRseaSSe2) | LIVE +15s | failed: 6 insider-network wallets | $62.8k | 05:55:12 target +60% (live) @ $100.4k | +56% (+0.0250 SOL) |
| 05:52 | [CTC](https://trade.padre.gg/trade/solana/C13Y7nzi15dfEeWxszZYzmSmktiKCyanvh2yWeocpump) | LIVE +15s | failed: 8 insider-network wallets | $10.4k | 05:54:50 stop (live) @ $4.9k | -55% (-0.0245 SOL) |
| 05:37 | [Duvepad](https://trade.padre.gg/trade/solana/NF6JKQUeNBXpgBExg6qreMitA3eiPzhtPt1LzFGLEAo) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $30.8k | 05:37:59 stop (live) @ $14.1k | -55% (-0.0254 SOL) |
| 05:23 | [AEC](https://trade.padre.gg/trade/solana/25xczHpYtJTqsqwjSWrQNVHLw9xK8ZHHzyZ3At4gpump) | LIVE +15s | failed: 13 wallets bought in the launch block (bundle); fi | $10.7k | 05:28:46 stop (live) @ $5.2k | -54% (-0.0253 SOL) |
| 05:09 | [QESUS](https://trade.padre.gg/trade/solana/4RSV5cUCemxy3CiSHdpB7oYM2fuJFfzS3UZVpQx3pump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $213.1k | 05:15:54 gap through stop (live) @ $92.2k | -58% (-0.0281 SOL) |
| 05:06 | [U2FSDGVKX19DN](https://trade.padre.gg/trade/solana/3LjhzYyr1EbgHCWhTvLwaaikBX8krxNbjHsscQy7pump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle); fir | $12.5k | 05:08:27 stop (live) @ $5.9k | -55% (-0.0274 SOL) |
| 03:56 | [A=PE](https://trade.padre.gg/trade/solana/CvxWHcPbZGhUcVdV6hg8aZV4jH2rEu5VidKKwo2fpump) | LIVE +15s | failed: 10 wallets bought in the launch block (bundle) | $3.2k | 04:58 time stop 55 min (no trades since) @ $1.6k | -51% (-0.0282 SOL) |
| 04:48 | [QESUS](https://trade.padre.gg/trade/solana/CTQg8yygcRr42QPrPPEr82Nskvixu6n3C5QFwKpcpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $197.9k | 04:53:34 stop (live) @ $90.4k | -56% (-0.0293 SOL) |
| 04:28 | [Gingerbread](https://trade.padre.gg/trade/solana/5Z45GSbGf5vdjh3HVdXpL49GuzfTp8wg8GVSa4Dupump) | LIVE +15s | failed: 5 top wallets first used in the same 10 min (walle | $7.8k | 04:28:39 gap through stop (live) @ $2.3k | -72% (-0.0392 SOL) |
| 03:20 | [OTF](https://trade.padre.gg/trade/solana/dYwLvqK7GTEsciMtPEZPULzVAqAqrm9iFStbE1Wpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $22.58M | 04:22 time stop 55 min (no trades since) @ $22.32M | -4% (-0.0018 SOL) |
| 03:39 | [Topless](https://trade.padre.gg/trade/solana/AWJ4QXmk7yXJrU2erBq2orLbD3dPUJeXQC7RkQoNpump) | LIVE +15s | failed: 10 wallets bought in the launch block (bundle); fi | $16.4k | 03:40 target +60% @ $26.3k | +53% (+0.0276 SOL) |
| 03:37 | [QNTA](https://trade.padre.gg/trade/solana/h8P33Qjd7vXsJrntUqheAsJ6gCQrZYBYaSYisXbpump) | LIVE +15s | failed: 6 top wallets first used in the same 10 min (walle | $14.5k | 03:50:14 target +60% (live) @ $23.1k | +53% (+0.0285 SOL) |
| 03:37 | [QBTC](https://trade.padre.gg/trade/solana/HuY8cSA6utZPU3LobnnbHyJFqcRSQpB5nJVoYTyRpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $322.4k | 03:37:16 gap through stop (live) @ $135.6k | -59% (-0.0316 SOL) |
| 02:38 | [FIGHT](https://trade.padre.gg/trade/solana/76JmBvZ9WAtzkwm6rdj8bDwyWJ8Jy1kya66rTxLJpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 21.5%; top 10 hold 4 | $11.3k | 03:30 target +60% @ $18.1k | +53% (+0.0278 SOL) |
| 03:12 | [NONCE](https://trade.padre.gg/trade/solana/3yuAVEFvdRCgJ9UrxCp4RsdgbaHqBRDvLJiDtbvipump) | LIVE +15s | failed: a holder has 9.0%; top 10 hold 73%; 11 insider-net | $25.2k | 03:25:46 target +60% (live) @ $40.4k | +56% (+0.0284 SOL) |
| 03:13 | [DOOMO](https://trade.padre.gg/trade/solana/EytQXW9jKDyETgmRb5QH2YwXnzcdqyP3XC5w91Wqpump) | LIVE +15s | failed: 8 insider-network wallets | $18.4k | 03:23:15 target +60% (live) @ $29.4k | +56% (+0.0284 SOL) |
| 03:17 | [i=nu](https://trade.padre.gg/trade/solana/Eb5rocqi7uKpfyNckxxLSmSrknRJsBbBeL65Dht2pump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle) | $9.4k | 03:19:00 stop (live) @ $4.5k | -54% (-0.0272 SOL) |
| 01:54 | [QRL](https://trade.padre.gg/trade/solana/ZEcyqgNpfWEv8uvP5UPqddA7yKbva5dkMYcE4cCpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $20.29M | 02:55 time stop 55 min (no trades since) @ $20.41M | -2% (-0.0010 SOL) |
| 02:41 | [QAURA](https://trade.padre.gg/trade/solana/DCgFwoVGQjDLHYvbwUSNar1t31RJMLk6RLzuHFW9pump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $224.1k | 02:42:23 gap through stop (live) @ $92.9k | -60% (-0.0312 SOL) |
| 02:12 | [Potatude](https://trade.padre.gg/trade/solana/572jdVsax5m14p3Y3MpPPBTBFMsUPfbYGv4L3R5ppump) | LIVE +15s | failed: 7 top wallets first used in the same 10 min (walle | $6.9k | 02:15:47 target +60% (live) @ $11.1k | +53% (+0.0271 SOL) |
| 01:36 | [PANIC](https://trade.padre.gg/trade/solana/8pfexYCc5N1VSBJX8vam9uZScneGhD3cW4v6g3cjpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $18.6k | 01:42:07 target +60% (live) @ $29.8k | +56% (+0.0278 SOL) |
| 01:15 | [QPANIC](https://trade.padre.gg/trade/solana/EMNBJgNy8VFro69aqWFmRkdfNfiCqoWw8Amn3mhapump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $385.3k | 01:14:46 gap through stop (live) @ $133.8k | -66% (-0.0340 SOL) |
| 01:05 | [PANIC](https://trade.padre.gg/trade/solana/6wPEUXUKEA8YYpLrk3Gda6hRHGwj7p4GRQQcV1rBpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $18.9k | 01:11:19 target +60% (live) @ $30.2k | +56% (+0.0272 SOL) |
| 00:52 | [SOL2.0](https://trade.padre.gg/trade/solana/AMrDd9wPXcpUcV5pFJyvm8f2JnqmammD5EgkChrdpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $25.3k | 01:10 target +60% @ $40.5k | +56% (+0.0272 SOL) |
| 00:45 | [P](https://trade.padre.gg/trade/solana/DACG6aXqzSb5FisWPAKbaDwDonpBhCW7q41hsQ96pump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $30.1k | 00:45:47 target +60% (live) @ $48.2k | +56% (+0.0265 SOL) |
| 00:44 | [QESUS](https://trade.padre.gg/trade/solana/9SLH3TAMzgEKFc93ujF4Xpk14n6YDhtWaCkcYxvvpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $215.2k | 00:43:52 stop (live) @ $97.3k | -56% (-0.0272 SOL) |
| 00:34 | [P=ENIS](https://trade.padre.gg/trade/solana/UPVjhTdo29jkccHdr1eSNm6sk6AG7sTVVwQuTkJpump) | LIVE +15s | failed: 10 wallets bought in the launch block (bundle) | $20.4k | 00:36:48 stop (live) @ $9.9k | -54% (-0.0268 SOL) |
| 00:15 | [Homeless](https://trade.padre.gg/trade/solana/DY4AidJai15buYfsJSA8gHPR8K5dEDRLmv5XwXjmpump) | LIVE +15s | failed: a holder has 22.3%; top 10 hold 42%; 8 insider-net | $28.4k | 00:20:36 stop (live) @ $13.8k | -53% (-0.0271 SOL) |
| 23:48 | [fomo](https://trade.padre.gg/trade/solana/Dgkyst3MWYVRpBLbraYakcUAebbgEevFZVh9r618pump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $23.9k | 00:07:27 target +60% (live) @ $38.3k | +56% (+0.0273 SOL) |
| 23:48 | [MURTIN](https://trade.padre.gg/trade/solana/AY4YmeRncieZCeBnUXxDm4CgL5hp5vKtZ6RzDZNAmanX) | LIVE +15s | ok | $23.1k | 23:49 target +60% @ $36.9k | +53% (+0.0258 SOL) |
| 23:42 | [SHKRELI](https://trade.padre.gg/trade/solana/9Ggvcfk1WU4AssWB3C2HVJAxrZP36iK7NbTyW29Vpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $25.4k | 23:44 target +60% @ $40.6k | +56% (+0.0265 SOL) |
| 23:21 | [Jesus](https://trade.padre.gg/trade/solana/5mvmiqDTDRu6UEyo3ux8MMsYZyd4SD77UiEJ4BHApump) | LIVE +15s | failed: 7 insider-network wallets | $19.5k | 23:23 target +60% @ $31.3k | +53% (+0.0245 SOL) |
| 22:43 | [Hero](https://trade.padre.gg/trade/solana/EpzYpVXRoY7kiicohMb8uoVSGQrq91Ggnmxy6ZYXpump) | LIVE +15s | failed: 10 wallets bought in the launch block (bundle) | $8.4k | 22:48:22 gap through stop (live) @ $3.6k | -60% (-0.0283 SOL) |
| 22:23 | [Jeff](https://trade.padre.gg/trade/solana/9Yihe6MfjYJd4w78CDYLFACkLDuYtomZWtynX7Ropump) | LIVE +15s | ok | $19.5k | 22:28 target +60% @ $31.3k | +53% (+0.0246 SOL) |
| 21:34 | [FLOG](https://trade.padre.gg/trade/solana/Bmo9dZ9Jm28MWUnACAEap6Hjo5VxfUKjCCmb4PiLpump) | LIVE +15s | failed: 4 top wallets first used in the same 10 min (walle | $10.2k | 21:40:25 stop (live) @ $4.7k | -56% (-0.0267 SOL) |
| 21:03 | [QI](https://trade.padre.gg/trade/solana/B2t337HPPfWpDAPkuCqBtJbdXbPYpCyiyysGn7Aapump) | LIVE +15s | failed: dev holds 11.2%; a holder has 11.7%; top 10 hold 5 | $23.5k | 21:19 target +60% @ $37.5k | +56% (+0.0253 SOL) |
| 21:17 | [MQIM](https://trade.padre.gg/trade/solana/B4vzhX872TgMqKkAotBjE7Bsu3AAUDnFTjvjm7nUpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $17.7k | 21:18:25 target +60% (live) @ $28.3k | +56% (+0.0253 SOL) |
| 20:54 | [hackcat](https://trade.padre.gg/trade/solana/GXpd7VTqg9eXe4yTzHi8KiKdkD2uYcYn23f1QXo5pump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $94.1k | 21:02:05 target +60% (live) @ $150.6k | +56% (+0.0246 SOL) |
| 20:44 | [luticoin](https://trade.padre.gg/trade/solana/9F3cYEdZSw3BeNerZafSsDoqBoefRg5QTAPos2vjpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $21.1k | 20:47:15 stop (live) @ $9.7k | -55% (-0.0249 SOL) |
| 20:42 | [Luti](https://trade.padre.gg/trade/solana/BmHtq33EkhjvKyQfr32nqoWMbFRKaX79kKnSmBjGvG2o) | LIVE +15s | failed: 6 insider-network wallets | $17.3k | 20:43:35 stop (live) @ $8.4k | -54% (-0.0249 SOL) |
| 20:15 | [CHAIR](https://trade.padre.gg/trade/solana/GDKgbwK174pF8qitMJ7LwuDU1qzu6Rm1eeiE7CWQpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $83.2k | 20:16:30 target +60% (live) @ $133.1k | +56% (+0.0260 SOL) |
| 20:03 | [QFUD](https://trade.padre.gg/trade/solana/DjoK4ehbubiQNpTkVtDzCuPg6hM6r5R3qk2SHBZYpump) | LIVE +15s | failed: a holder has 7.2%; top 10 hold 51% | $21.2k | 20:15:27 stop (live) @ $10.3k | -53% (-0.0258 SOL) |
| 19:52 | [CATE](https://trade.padre.gg/trade/solana/3qmw4hME4a3GwKZGLGbfWsc1Gd5WVoxNkNv7v2Ctpump) | LIVE +15s | failed: dev holds 11.2%; a holder has 18.0%; top 10 hold 3 | $25.5k | 20:12:06 gap through stop (live) @ $0.1k | -100% (-0.0516 SOL) |
| 20:08 | [P=BQP](https://trade.padre.gg/trade/solana/CZDmgpdCRmCBFP3hmKoqZfxY2xCh1KNWGc1BJHSfpump) | LIVE +15s | failed: 9 insider-network wallets | $37.9k | 20:10:09 stop (live) @ $18.4k | -53% (-0.0265 SOL) |
| 20:02 | [GI](https://trade.padre.gg/trade/solana/GgCiqasMhugwrkZcCaA8FStmUQFwvnUXUi15xuhcpump) | LIVE +15s | failed: a holder has 5.8%; top 10 hold 36% | $24.1k | 20:06:55 target +60% (live) @ $38.5k | +56% (+0.0281 SOL) |
| 20:02 | [BITCOIN](https://trade.padre.gg/trade/solana/XfqdPMC8sQdRcP1br8ngZU8rszp2pqbC8mmJDGhpump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle) | $28.7k | 20:02:15 stop (live) @ $13.9k | -53% (-0.0265 SOL) |
| 19:51 | [CYBERGEDDON](https://trade.padre.gg/trade/solana/6bSdBwQ3AjqqdN5hJ84ZYVkDv7yvLjx8oiSzCbfTpump) | LIVE +15s | failed: RugCheck danger: Symbol Mismatch; a holder has 6.2 | $58.7k | 19:56:23 gap through stop (live) @ $24.4k | -60% (-0.0308 SOL) |
| 19:46 | [COKE](https://trade.padre.gg/trade/solana/7KUy5nbNhwfxJKMLZFJG9rKAkDR9T8M9UQTQHdAmpump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle) | $4.4k | 19:49:48 target +60% (live) @ $7.0k | +53% (+0.0268 SOL) |
| 19:21 | [Pois](https://trade.padre.gg/trade/solana/8McZfsDDy4Ahg9pqRzdTHwLAF68cesRxkd13nP74pump) | LIVE +15s | failed: dev holds 11.2%; a holder has 18.3%; top 10 hold 3 | $24.4k | 19:37:43 gap through stop (live) @ $7.0k | -72% (-0.0365 SOL) |
| 19:35 | [/GOAL](https://trade.padre.gg/trade/solana/Bbtv4rerioJJkhSpUgEP1Jp5KGTC67QZhugioRhbpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $30.2k | 19:36:35 target +60% (live) @ $48.3k | +56% (+0.0285 SOL) |
| 18:54 | [QI](https://trade.padre.gg/trade/solana/3RTTVUZkFrJXX6qFkNW1LVhEGD8SYVKq6eXDjHMwpump) | LIVE +15s | failed: a holder has 18.7%; top 10 hold 39% | $25.3k | 19:05:20 stop (live) @ $12.3k | -53% (-0.0275 SOL) |
| 18:43 | [Jesus](https://trade.padre.gg/trade/solana/55cdEQXwmDwzon5K8GYb6AAtiX4pDUXcYrUBG9p3pump) | LIVE +15s | failed: already dumped 57% from its high in the last 15 mi | $16.5k | 18:50:23 stop (live) @ $7.8k | -55% (-0.0304 SOL) |
| 18:47 | [JESUSINU](https://trade.padre.gg/trade/solana/EyLykxEJvnBZBgHHDLF4Mqx9AaZcEwWSSBdGvuVspump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $361.2k | 18:46:43 stop (live) @ $168.1k | -55% (-0.0301 SOL) |
| 18:38 | [juhn](https://trade.padre.gg/trade/solana/FHtqz7Djr9cedN6syyU5SgXoNMizT5rCjCA9Lh2Xpump) | LIVE +15s | failed: a holder has 7.0%; top 10 hold 38% | $25.4k | 18:38:43 gap through stop (live) @ $10.9k | -58% (-0.0331 SOL) |
| 18:31 | [Billy](https://trade.padre.gg/trade/solana/DHgD1pkECR4efnh9LxpdPMUtrESQGoGBKDN8RxZ8pump) | LIVE +15s | failed: already dumped 73% from its high in the last 15 mi | $4.8k | 18:33:06 gap through stop (live) @ $1.7k | -65% (-0.0384 SOL) |
| 17:32 | [Tesla](https://trade.padre.gg/trade/solana/JGMuc1FvgNbxhvUNvykRGD8cjoNSsUqSHsuqWgjpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $29.4k | 18:20:33 gap through stop (live) @ $2.9k | -91% (-0.0557 SOL) |
| 17:44 | [PHIL](https://trade.padre.gg/trade/solana/CjxZogvruK94cX6et1jxbu9FBc3YhUXyyq8YJKLppump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $47.5k | 17:53:10 target +60% (live) @ $76.0k | +56% (+0.0345 SOL) |
| 17:48 | [Bobina](https://trade.padre.gg/trade/solana/GcQMYpqw65sFSVAJn1Wr17k41UhQg5LfJvuYpZTCuooC) | LIVE +15s | failed: already dumped 51% from its high in the last 15 mi | $9.2k | 17:49:37 stop (live) @ $4.5k | -53% (-0.0324 SOL) |
| 17:28 | [FALCON](https://trade.padre.gg/trade/solana/3JpsrHbm6VXMLfqctxeRp65JULFVyjYXJB1Zxcq8pump) | LIVE +15s | failed: already dumped 66% from its high in the last 15 mi | $21.4k | 17:29 target +60% @ $34.2k | +53% (+0.0327 SOL) |
| 17:27 | [PVE](https://trade.padre.gg/trade/solana/ComS8CxjMCHSMHv9N82dzui89nnfhgDHfdZS9KDtpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $22.0k | 17:28:48 stop (live) @ $10.7k | -53% (-0.0324 SOL) |
| 17:09 | [Indie](https://trade.padre.gg/trade/solana/5JE5PQQSzPYYDwWHKnyB2HwZVvQwcFcW99uqUXVNSUXv) | LIVE +15s | failed: 5 top wallets first used in the same 10 min (walle | $9.7k | 17:16:49 gap through stop (live) @ $1.8k | -82% (-0.0510 SOL) |
| 17:01 | [Trump Arch](https://trade.padre.gg/trade/solana/CMtGBDCnCZSd5cVwqayCDc5hA5Qi5efjGPDd7dD2pump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $24.0k | 17:14:17 target +60% (live) @ $38.4k | +56% (+0.0359 SOL) |
| 17:04 | [damien](https://trade.padre.gg/trade/solana/AtoABdX77tA3SmGxUGmgbBbjR2thjS8cqVsC9BKApump) | LIVE +15s | failed: a holder has 8.7% | $22.0k | 17:04:41 stop (live) @ $10.7k | -54% (-0.0342 SOL) |
| 16:50 | [OKAYBOB](https://trade.padre.gg/trade/solana/4spgn1YpNJ7moTAdxrC1jKDFFZAoj3XoHFC1nNZHpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $27.8k | 16:55:36 gap through stop (live) @ $11.9k | -58% (-0.0371 SOL) |
| 16:07 | [QI](https://trade.padre.gg/trade/solana/GX5MF3i2pm1KCYFahikXB9H6fMpQwQ1w8bz22zDhpump) | LIVE +15s | failed: dev holds 11.2%; a holder has 17.9%; top 10 hold 3 | $25.4k | 16:51:43 target +60% (live) @ $40.7k | +56% (+0.0401 SOL) |
| 16:32 | [ANSEM](https://trade.padre.gg/trade/solana/DqCzv3b83Kw2K4syM3RMuBx67SC61tGvvKWvgyDKpump) | LIVE +15s | failed: a holder has 7.5%; top 10 hold 64%; only 43 holder | $124.6k | 16:41:42 stop (live) @ $56.8k | -56% (-0.0374 SOL) |
| 16:27 | [inumas](https://trade.padre.gg/trade/solana/UzrJoTSXpAvWaZwwmWvEAxNJbcpQGWFbtG5rSpWpump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); fir | $9.2k | 16:37:39 stop (live) @ $4.5k | -54% (-0.0361 SOL) |
| 16:24 | [Tesla Throne](https://trade.padre.gg/trade/solana/8zuhrgVqD2cX6tBsrvZMQp48YeTThTSWV46bdsnNpump) | LIVE +15s | failed: a holder has 5.4%; top 10 hold 35% | $25.9k | 16:27:19 stop (live) @ $12.6k | -53% (-0.0365 SOL) |
| 16:17 | [MERRY](https://trade.padre.gg/trade/solana/3qnzfVVSgPCNJzxpevddknhiXdumthn7Gvd6pSHPpump) | LIVE +15s | failed: already dumped 58% from its high in the last 15 mi | $5.0k | 16:18:33 stop (live) @ $2.3k | -55% (-0.0403 SOL) |
| 16:13 | [GOONER](https://trade.padre.gg/trade/solana/CN8tC8gLJeDR7npEh9RUx5oKZBw49rRVn51Sq2qApump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $63.1k | 16:17:39 stop (live) @ $30.6k | -53% (-0.0385 SOL) |
| 15:57 | [SANTAHAT](https://trade.padre.gg/trade/solana/Bp8sbDoCHbxy2aDn1gCNJD5uf1QHzDBwtnrADkD5pump) | LIVE +15s | failed: 13 wallets bought in the launch block (bundle); fi | $17.9k | 16:05 target +60% @ $28.6k | +53% (+0.0380 SOL) |
| 15:53 | [STARE](https://trade.padre.gg/trade/solana/MbuQtEGtEaT7dZUoYi1jpNG6sirXBWBuQALb5xUpump) | LIVE +15s | failed: a holder has 7.5%; top 10 hold 38% | $35.8k | 15:54:58 stop (live) @ $17.4k | -53% (-0.0386 SOL) |
| 15:35 | [0Block](https://trade.padre.gg/trade/solana/Ar9XGmw5jKXP2YDnoE4c2Wx3muPrQJsKwc9xGcjZjXGD) | LIVE +15s | failed: 103 insider-network wallets | $6.5k | 15:37 stop @ $3.1k | -54% (-0.0403 SOL) |
| 15:28 | [WINNER](https://trade.padre.gg/trade/solana/6VKuGfDW869rG8Lx6qYWcktXFkkbuStRu3mz36NTpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $61.1k | 15:30:35 target +60% (live) @ $97.8k | +56% (+0.0422 SOL) |
| 15:12 | [Warren](https://trade.padre.gg/trade/solana/DYCozSBywSmxntsiPJetf2myKcipSDfZDQyWaQiPpump) | LIVE +15s | failed: a holder has 21.9%; top 10 hold 43% | $24.9k | 15:28:52 gap through stop (live) @ $11.0k | -57% (-0.0395 SOL) |
| 15:17 | [Seter](https://trade.padre.gg/trade/solana/6FVMR6o4TQPfeHV2Uk5mPZC4cDHYomRvJSvMhfe8pump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $34.0k | 15:21:49 target +60% (live) @ $54.4k | +56% (+0.0389 SOL) |
| 15:17 | [Crime](https://trade.padre.gg/trade/solana/883ML5NvLmrkBJmMxbDcAZJmkdsQBbskmrxMWtUypump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $30.6k | 15:22:02 target +60% (live) @ $49.0k | +56% (+0.0389 SOL) |
| 15:12 | [cooked](https://trade.padre.gg/trade/solana/5z2jHgg98FfktAamFyLz3BZaKBc6G7Hjq6ZcggCqpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; a  | $59.9k | 15:19:21 target +60% (live) @ $95.9k | +56% (+0.0389 SOL) |
| 14:53 | [CopySol](https://trade.padre.gg/trade/solana/D7bgXAGFiyXKU5HHoXGMbywqHDNb97FrnBhzS9fNpump) | LIVE +15s | failed: 4 top wallets first used in the same 10 min (walle | $24.9k | 14:56:57 target +60% (live) @ $39.8k | +56% (+0.0379 SOL) |
| 14:43 | [Swan](https://trade.padre.gg/trade/solana/2ep7xnDcxQ59zoFtdYKZ8GBjnjo8SxqubYetYSn7pump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle) | $13.5k | 14:48:09 target +60% (live) @ $21.5k | +53% (+0.0349 SOL) |
| 14:22 | [Jesus](https://trade.padre.gg/trade/solana/DCVewg5k2np9mcgHqk9uCpQtH4D35nhgjYBzoaCnpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $30.8k | 14:24:29 stop (live) @ $14.9k | -53% (-0.0355 SOL) |
| 13:54 | [Cutebob](https://trade.padre.gg/trade/solana/J5vNUrUDACEN8sUByWiFVzAAmB9sawdycfxk1SXdpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; a  | $50.2k | 14:02:35 target +60% (live) @ $80.4k | +56% (+0.0368 SOL) |
| 13:34 | [Blindbench](https://trade.padre.gg/trade/solana/4vtjhBXSSVf8hgHf6H16vYBuTok3MvzB6gJRb4VBpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $23.2k | 13:45:54 stop (live) @ $10.9k | -54% (-0.0345 SOL) |
| 13:34 | [MRV](https://trade.padre.gg/trade/solana/8Uj5AbimqmE5HxYamj5QyBJ3JtjiPEefeQVNKff1pump) | LIVE +15s | failed: dev holds 11.2%; a holder has 14.0%; top 10 hold 4 | $25.2k | 13:46 target +60% @ $40.4k | +56% (+0.0358 SOL) |
| 13:41 | [SON](https://trade.padre.gg/trade/solana/8vQoWuqBz6HVJS9BiMtPmTUfVnb42eCNmf4yh7HHpump) | LIVE +15s | failed: a holder has 4.9%; 7 insider-network wallets | $12.8k | 13:44:59 target +60% (live) @ $20.4k | +53% (+0.0339 SOL) |
| 13:03 | [MetaMask](https://trade.padre.gg/trade/solana/mG2yK9sNhE9RkxNYHyptbGrXazVz1bLbkVT7vqepump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $25.4k | 13:13 target +60% @ $40.7k | +56% (+0.0349 SOL) |
| 12:43 | [Pois](https://trade.padre.gg/trade/solana/6pGDy6GH4ZxvWqUP6xgsDC5biQCMLiNU7bSEcyeFpump) | LIVE +15s | failed: dev holds 10.7%; a holder has 18.1%; top 10 hold 3 | $25.2k | 12:59:37 target +60% (live) @ $40.3k | +56% (+0.0339 SOL) |
| 12:36 | [QS](https://trade.padre.gg/trade/solana/7hm17wQzNTpaFCu1W9UsaWoiz6dDRdB5iRWP6xD4pump) | LIVE +15s | failed: 102 insider-network wallets | $12.4k | 12:35:39 stop (live) @ $6.0k | -54% (-0.0332 SOL) |
| 12:02 | [ILY](https://trade.padre.gg/trade/solana/G5V5sUVz7wupYbK4oajaUrvzesDuono4aJ2WXgmxpump) | LIVE +15s | ok | $11.8k | 12:07:35 stop (live) @ $5.7k | -54% (-0.0332 SOL) |
| 11:51 | [MUSK](https://trade.padre.gg/trade/solana/DZ23m3Vv9e3N6hEitRyCiRGuyB1tC5J9zY3sLeRCpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; a  | $56.4k | 12:07:17 target +60% (live) @ $90.2k | +56% (+0.0348 SOL) |
| 11:35 | [Claude AI](https://trade.padre.gg/trade/solana/HdBK8TwVdnTnAdkUv52pQKoQ3hbmfzVfszLV7gUspump) | LIVE +15s | failed: a holder has 18.9%; top 10 hold 40% | $27.4k | 11:38:17 gap through stop (live) @ $6.4k | -77% (-0.0497 SOL) |
| 11:12 | [Pillgeon](https://trade.padre.gg/trade/solana/4aUVEyvDMnvoFz7V6imCXQVaCWtdgaTKPLPt3jwypump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $32.0k | 11:17:39 target +60% (live) @ $51.2k | +56% (+0.0352 SOL) |
| 10:35 | [FIGHT](https://trade.padre.gg/trade/solana/47H2H37T2qszRy3KjfVN8y77CT9ctnEFFdK73hmspump) | LIVE +15s | failed: dev holds 11.2%; a holder has 14.0%; top 10 hold 3 | $26.8k | 10:49:22 target +60% (live) @ $43.0k | +56% (+0.0352 SOL) |
| 10:37 | [ATOMINA](https://trade.padre.gg/trade/solana/EnWYUFubnZF2ywdZ9iubpjUoPrrAnVPPe1PpL3JDpump) | LIVE +15s | failed: 10 top wallets first used in the same 10 min (wall | $14.1k | 10:38:19 stop (live) @ $6.8k | -54% (-0.0335 SOL) |
| 10:07 | [HI](https://trade.padre.gg/trade/solana/4q11M6jJGnRESAvaQiDEvMohM3wXyezphyWFJFisebSF) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle); onl | $8.2k | 10:09:30 stop (live) @ $4.0k | -54% (-0.0345 SOL) |
| 09:47 | [PerpsCard](https://trade.padre.gg/trade/solana/8PjmXn5dVhTMczc7YWicWd6ZBsQHbrzdRtsLL5VUpump) | LIVE +15s | failed: 5 top wallets first used in the same 10 min (walle | $6.0k | 09:56:58 target +60% (live) @ $9.6k | +53% (+0.0324 SOL) |
| 09:19 | [Warren](https://trade.padre.gg/trade/solana/6XCXiWLmJ8N5cX7PtNg1f9wdzTfkamhrTy6PLaKrpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 21.1%; top 10 hold 4 | $25.9k | 09:53 target +60% @ $41.5k | +56% (+0.0343 SOL) |
| 08:59 | [Warren](https://trade.padre.gg/trade/solana/BHWQmQ5UvC7e3bgdjie9UPLRvWKQV771SZ8t92ukpump) | LIVE +15s | failed: a holder has 21.8%; top 10 hold 39% | $25.9k | 09:11:18 gap through stop (live) @ $4.6k | -83% (-0.0527 SOL) |
| 08:52 | [Nabi](https://trade.padre.gg/trade/solana/BJN1eL634otGAczjb68nKdxVaxhFbewiJsaUYEZxpump) | LIVE +15s | failed: 15 wallets bought in the launch block (bundle); fi | $10.0k | 08:55:31 stop (live) @ $4.8k | -54% (-0.0353 SOL) |
| 08:31 | [Pois](https://trade.padre.gg/trade/solana/CraShGkiqiR58Dp6gmth7kbsxXV8D9E1myfZFenipump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $26.2k | 08:33:12 target +60% (live) @ $41.9k | +56% (+0.0348 SOL) |
| 08:11 | [Rockstar](https://trade.padre.gg/trade/solana/DvqacbxTUbn9WnFbST1WV3k7aWhwap4iDsnSSrNRpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $52.4k | 08:31:44 target +60% (live) @ $83.8k | +56% (+0.0338 SOL) |
| 07:56 | [Suzy](https://trade.padre.gg/trade/solana/35tFqjkqF7v2zMqJSJSA15EPusNTSdL7appKiX5upump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $25.0k | 08:28 target +60% @ $40.0k | +56% (+0.0348 SOL) |
| 07:35 | [NAEST](https://trade.padre.gg/trade/solana/9bGVLG2wB1zPE1kynkMe5McMLgqTK17ZESr4otZRpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $22.8k | 08:00:10 stop (live) @ $11.1k | -53% (-0.0345 SOL) |
| 07:51 | [QCLIENT](https://trade.padre.gg/trade/solana/8HDFtUVBFbNfXVhs3EJanR6GWMFJkfpGA9UFPocCpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $5.0k | 07:53:23 stop (live) @ $2.4k | -54% (-0.0350 SOL) |
| 07:50 | [Schrödinger](https://trade.padre.gg/trade/solana/4D4HLfSVC7HYcCCUHAGtG6QMuqnJyww2BjZP6xRGpump) | LIVE +15s | failed: 7 insider-network wallets | $22.5k | 07:52:42 stop (live) @ $10.9k | -54% (-0.0351 SOL) |
| 06:34 | [HEHE](https://trade.padre.gg/trade/solana/5DUtpQPjiQzWAvD3jaoWSFynrUTqihupdQSi2i7pump) | LIVE +15s | failed: dev holds 11.2%; a holder has 18.8%; top 10 hold 3 | $26.4k | 07:29:38 time stop 55 min (live) @ $39.6k | +46% (+0.0274 SOL) |
| 06:56 | [MrBeast](https://trade.padre.gg/trade/solana/G4kcZkr9wBoZYdvPX3zFmDmrBhRsXbnMwEVP4mfRpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $26.9k | 07:20:37 target +60% (live) @ $43.1k | +56% (+0.0341 SOL) |
| 06:37 | [Warren](https://trade.padre.gg/trade/solana/F5cuPzb7nKpyotYtKibpCtbHcgmcx6sgBHDkyXgkpump) | LIVE +15s | failed: a holder has 20.7%; top 10 hold 40% | $24.7k | 07:08:06 target +60% (live) @ $39.6k | +56% (+0.0332 SOL) |
| 05:52 | [ACR](https://trade.padre.gg/trade/solana/rPH7j4AvsaxUFWW7t5z1r9SCzBE8X1ZmWMcb2qipump) | LIVE +15s | failed: dev holds 99.3%; only 54 holders | $26.77M | 06:52 time stop 55 min (no trades since) @ $26.22M | -4% (-0.0029 SOL) |
| 06:41 | [PQBTC](https://trade.padre.gg/trade/solana/4nt9EEzERkxcyErXp46rWNq6832yHgQ74ZqgR1Pupump) | LIVE +15s | failed: a holder has 4.8%; 22 insider-network wallets | $15.5k | 06:42:10 target +60% (live) @ $24.8k | +56% (+0.0332 SOL) |
| 06:21 | [FIGHT](https://trade.padre.gg/trade/solana/H7Xgo6TZjX8nnE3smRecidZ6aCJmpMrDR1ykVDeLpump) | LIVE +15s | failed: dev holds 11.2%; a holder has 14.0%; top 10 hold 3 | $25.8k | 06:34:35 target +60% (live) @ $41.2k | +56% (+0.0341 SOL) |
| 06:19 | [KAKA](https://trade.padre.gg/trade/solana/14Sipi6YUKmEjAbfKAZCaAVUEjifGehwyp4pSLpPpump) | LIVE +15s | failed: 5 top wallets first used in the same 10 min (walle | $24.7k | 06:26 stop @ $12.0k | -54% (-0.0326 SOL) |
| 06:23 | [Warren](https://trade.padre.gg/trade/solana/3ZghsX91pfyuF8S8Z2k1Tn7q2VS1VG3EDZTW9z7Dpump) | LIVE +15s | failed: a holder has 19.9%; top 10 hold 38% | $26.2k | 06:28:50 stop (live) @ $12.3k | -54% (-0.0329 SOL) |
| 05:57 | [WOULDN'T](https://trade.padre.gg/trade/solana/HN1Tfm6Czvgfj1s5zEDyNtAuTFuFSQuxdRCDxC2Kpump) | LIVE +15s | failed: 7 insider-network wallets | $19.0k | 06:00:15 stop (live) @ $9.1k | -54% (-0.0339 SOL) |
| 05:52 | [psyop](https://trade.padre.gg/trade/solana/CD1sZakVyYNzcSVL8V9nGAsnxb5Y9bu2bqzdofTnJ4FM) | LIVE +15s | ok | $13.9k | 05:55:37 gap through stop (live) @ $5.7k | -61% (-0.0401 SOL) |
| 05:52 | [QW](https://trade.padre.gg/trade/solana/6q3KFP4uFuFxHppjyyrqmEsbJ1BSJ8cyVfA69SJnpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $27.2k | 05:53:56 stop (live) @ $13.1k | -53% (-0.0351 SOL) |
| 05:34 | [Jesus](https://trade.padre.gg/trade/solana/4nudep46jxo3zfFX17dtVGDSrw2PGGHuVioxXLbypump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $15.3k | 05:51:21 target +60% (live) @ $24.5k | +56% (+0.0334 SOL) |
| 05:19 | [Warren](https://trade.padre.gg/trade/solana/J9mN3gerRD9CzHw7wbmttKpRCCZ1LqxPzfnoSJ98pump) | LIVE +15s | failed: a holder has 19.8%; top 10 hold 42% | $25.8k | 05:39:06 target +60% (live) @ $41.3k | +56% (+0.0343 SOL) |
| 05:34 | [0X10⁰ˣᶜ](https://trade.padre.gg/trade/solana/ECSNe9bZZdA8g2TpFJyiFaibtMAn7ZjaXJDDtF1LAZZr) | LIVE +15s | failed: 24 insider-network wallets | $33.8k | 05:37:02 target +60% (live) @ $54.1k | +56% (+0.0334 SOL) |
| 05:26 | [FIGHT](https://trade.padre.gg/trade/solana/5fWnL3b4MF79Srha47bFRkWo3NZTC2pz3S53gRUJpump) | LIVE +15s | failed: dev holds 11.2%; a holder has 9.1%; top 10 hold 31 | $26.2k | 05:35:05 target +60% (live) @ $41.9k | +56% (+0.0334 SOL) |
| 05:13 | [q-pad](https://trade.padre.gg/trade/solana/AJd45AWijXBYkcjpp62g8UuLEaQcU1UfmhgrRYmCqpad) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle) | $14.6k | 05:23:39 stop (live) @ $7.1k | -54% (-0.0328 SOL) |
| 04:46 | [GTA 6](https://trade.padre.gg/trade/solana/2bGMg5hmEzEF1qQwBK6yb8m4ZtArBk8SxUmMKUfYpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $27.1k | 05:06:56 target +60% (live) @ $43.4k | +56% (+0.0334 SOL) |
| 04:33 | [Haru](https://trade.padre.gg/trade/solana/3mBp6xfpGS3Qrmnh31de435p3H9bMjXmor13kjk1pump) | LIVE +15s | failed: bundle/first-buyer wallets still hold 8% (Terminal | $11.3k | 04:35:28 stop (live) @ $5.5k | -54% (-0.0328 SOL) |
| 04:18 | [GTAVI](https://trade.padre.gg/trade/solana/GmGugrhs84pNw5Y5uEhMSWTudT8qZV9W577q1sghpump) | LIVE +15s | failed: a holder has 9.6%; top 10 hold 42% | $30.5k | 04:22:11 gap through stop (live) @ $13.5k | -57% (-0.0356 SOL) |
| 03:59 | [PYGME](https://trade.padre.gg/trade/solana/43nNqPpwqbgoiHpsCwg71KneX83Xq4o1Yh4gYFpBpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $34.5k | 04:02:20 target +60% (live) @ $55.2k | +56% (+0.0344 SOL) |
| 03:46 | [SATOSHI](https://trade.padre.gg/trade/solana/pF9jhLHXmjUoxAtER5sAJHgdCgx9aa4Vhisg8Zipump) | LIVE +15s | ok | $15.2k | 03:50:13 stop (live) @ $7.4k | -54% (-0.0347 SOL) |
| 03:47 | [Emmy](https://trade.padre.gg/trade/solana/4CZuQ8DbAf7abPwuXCRA6gJxsQEyCHJrw3vhDahGpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $387.3k | 03:47:55 gap through stop (live) @ $163.7k | -59% (-0.0381 SOL) |
| 03:38 | [Emmy](https://trade.padre.gg/trade/solana/8T896ySBVrafGFhFeVWHVk4rn8GLCc2Y2WEMGAK7pump) | LIVE +15s | failed: dev holds 74.8%; only 77 holders; serial dev (29 c | $338.3k | 03:38:34 gap through stop (live) @ $136.6k | -61% (-0.0405 SOL) |
| 03:24 | [Bob](https://trade.padre.gg/trade/solana/93tuDyJDQEtd8Hxr7BkxeHHA8JBoht7M6mgGVj5dpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $80.5k | 03:36:25 target +60% (live) @ $128.9k | +56% (+0.0365 SOL) |
| 02:58 | [Warren](https://trade.padre.gg/trade/solana/CJj1QFxQhtShHt4yowRw4cRtk6A2ceGM9QFdL7hHpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 20.1%; top 10 hold 3 | $25.4k | 03:14 target +60% @ $40.7k | +56% (+0.0345 SOL) |
| 02:50 | [Anthropic](https://trade.padre.gg/trade/solana/y9ymNt4PF5aAk6eW3MepzJ4C3MBbAhUA1rLKdjdpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $25.5k | 03:13 target +60% @ $40.9k | +56% (+0.0375 SOL) |
| 02:53 | [VIRUS](https://trade.padre.gg/trade/solana/CJ67QC8GSoWYq9yNG7tw3F9ERGmBPV2cqFubKiVtVRUS) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle); DEX | $15.0k | 02:55:24 stop (live) @ $7.3k | -54% (-0.0348 SOL) |
| 02:41 | [QUBITS](https://trade.padre.gg/trade/solana/2m9EQzaCtXHE9U8fzNPXnvjYBnCu5dtbsU1xAyYLpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $17.0k | 02:53:50 stop (live) @ $8.2k | -53% (-0.0351 SOL) |
| 02:46 | [Warren](https://trade.padre.gg/trade/solana/GRdbaSY19G2iD8c32H1UXmrFdS6DF7NdjtQ26qtMpump) | LIVE +15s | failed: a holder has 20.3%; top 10 hold 40% | $26.7k | 02:51:58 stop (live) @ $12.4k | -55% (-0.0364 SOL) |
| 02:04 | [Jarvis](https://trade.padre.gg/trade/solana/BYUpPVGDxbCvdJucKkJ6PJ2Vt1EhwMq9688DUE1Kpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $28.4k | 02:04:54 target +60% (live) @ $45.5k | +56% (+0.0365 SOL) |
| 01:54 | [Unfazed](https://trade.padre.gg/trade/solana/A5mKei36jd51PpqmsVSbVsYiEwVhrzuKMuwiWTfpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $39.5k | 01:58:09 gap through stop (live) @ $13.0k | -68% (-0.0456 SOL) |
| 01:43 | [QBIT](https://trade.padre.gg/trade/solana/6maAJLxiSxgu3z9CgsgVPrka5J4U4qh1xyKNBPx6pump) | LIVE +15s | failed: dev holds 76.7%; a holder has 11.3%; only 79 holde | $285.5k | 01:43:27 gap through stop (live) @ $110.8k | -62% (-0.0443 SOL) |
| 01:39 | [QCraft](https://trade.padre.gg/trade/solana/JAw3qk8zipbLm3P7zPdJcUQERSRU3WPxwvpU4vYJpump) | LIVE +15s | ok | $8.6k | 01:43:15 stop (live) @ $4.0k | -55% (-0.0395 SOL) |
| 01:33 | [L&C](https://trade.padre.gg/trade/solana/FFbCM6zi8q6u3PbA5pcyTF7WDdabhjVMRviyzSS2pump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $40.7k | 01:37:53 gap through stop (live) @ $14.1k | -66% (-0.0489 SOL) |
| 01:25 | [Jordglob](https://trade.padre.gg/trade/solana/FHHbDJEuAtqwN6Qx4ZAyo6VDKe1KmJ4pPbvaN86Vpump) | LIVE +15s | ok | $18.7k | 01:30:56 gap through stop (live) @ $7.6k | -61% (-0.0463 SOL) |
| 00:38 | [FKC](https://trade.padre.gg/trade/solana/BSUqayTUUEz5XaFPSKR1mmu13FWLAXRBU8U3AWSQpump) | LIVE +15s | failed: a holder has 13.5%; top 10 hold 48% | $20.9k | 00:40 stop @ $10.1k | -54% (-0.0437 SOL) |
| 00:44 | [qXRP](https://trade.padre.gg/trade/solana/D8QBwfJkHsBT41asrq5i9vEnrxjXbBDT7UiFMrjspump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $30.3k | 00:48:40 gap through stop (live) @ $6.1k | -80% (-0.0655 SOL) |
| 00:28 | [SLOPCOIN](https://trade.padre.gg/trade/solana/D8XhnNrGDWm5JkgTdmAA99uj156WFBuSFiFuGXidpump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); fir | $6.4k | 00:37:34 stop (live) @ $3.1k | -54% (-0.0425 SOL) |
| 00:16 | [KROG](https://trade.padre.gg/trade/solana/7rTsETLqfAAwpqrBovtmJVmwNo8SCPKeovvT1LREpump) | LIVE +15s | failed: a holder has 12.3%; top 10 hold 30% | $17.0k | 00:30:45 target +60% (live) @ $27.2k | +53% (+0.0412 SOL) |
| 00:05 | [JENSEN](https://trade.padre.gg/trade/solana/BRFiu7ispZ9nABwpg3szPX1rTfqSgLLRgZfm5aCMpump) | LIVE +15s | failed: dev holds 11.2%; a holder has 6.8%; top 10 hold 42 | $24.5k | 00:31:15 target +60% (live) @ $39.2k | +56% (+0.0435 SOL) |
| 00:22 | [Ibex](https://trade.padre.gg/trade/solana/DYxYsFH17cSfyNyxmQjo8hgZiLrYmrkeEzC1mX6Mpump) | LIVE +15s | failed: 6 insider-network wallets | $24.9k | 00:25:18 target +60% (live) @ $39.8k | +56% (+0.0435 SOL) |
| 23:49 | [JENSEN](https://trade.padre.gg/trade/solana/7L1dfqCyMUtR4VWBbJ5MyqfPxw1Xzdkpz8Zfcavypump) | LIVE +15s | failed: a holder has 7.2%; top 10 hold 42% | $25.1k | 23:53:49 gap through stop (live) @ $11.1k | -57% (-0.0451 SOL) |
| 23:41 | [hope](https://trade.padre.gg/trade/solana/7ci5TAxFHDWfJemQWsdFKuZybNddCZMFWLt92kWCpump) | LIVE +15s | failed: 11 wallets bought in the launch block (bundle) | $15.3k | 23:46:48 stop (live) @ $7.4k | -54% (-0.0414 SOL) |
| 23:07 | [BUFFVAULT](https://trade.padre.gg/trade/solana/AXprSUbByX6KNqa647ugbyRoYnaKCYKJHtCYL1mwpump) | LIVE +15s | failed: a holder has 4.7%; top 10 hold 33% | $31.1k | 23:45 target +60% @ $49.7k | +56% (+0.0446 SOL) |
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

## S Smart wallet bought

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 19:56 | [FROGGY](https://trade.padre.gg/trade/solana/DEdc4XS2natiKg8A2C2e7Rh1e17EdVCFEQkHi5NApump) | LIVE +15s | failed: a holder has 4.3%; dev wallet has 1000+ transactio | $2.8k | – | open |
| 19:53 | [SpaceX](https://trade.padre.gg/trade/solana/7p6PgjaFWtKWYJuPESep66ik1jngrLarRQYCGAwKpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $22.4k | – | open |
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

- Dividned (final stretch, deep checks failed) – not checked yet
- Astro (final stretch, deep checks failed) – not checked yet
- Jesus (migrated, deep checks failed) – not checked yet
- Dividend (final stretch, deep checks failed) – not checked yet
- USPR (migrated, deep checks failed) – not checked yet
- BOPE (final stretch, deep checks failed) – not checked yet
- attentionho (final stretch, deep checks failed) – not checked yet
- ASTRO (final stretch, deep checks failed) – not checked yet
- WG6900 (final stretch, deep checks failed) – not checked yet
- QTC (migrated, deep checks failed) – not checked yet
- CAT (final stretch, deep checks failed) – not checked yet
- PEPP (migrated, deep checks failed) – not checked yet
- PQB (migrated, deep checks failed) – not checked yet
- P=NIS (migrated, deep checks failed) – not checked yet
- DOGMAS (final stretch, deep checks failed) – not checked yet
- AI (migrated, deep checks failed) – not checked yet
- HASHGATE (final stretch, deep checks failed) – not checked yet
- Influencoor (final stretch, deep checks ok) – not checked yet
- it (final stretch, deep checks failed) – not checked yet
- BOYSCLUB (migrated, deep checks failed) – not checked yet
- SpaceX (final stretch, deep checks failed) – not checked yet
- TikTok US (final stretch, deep checks failed) – not checked yet
- Clavicular (final stretch, deep checks failed) – not checked yet
- Clavicular (final stretch, deep checks failed) – not checked yet
- maxing (final stretch, deep checks failed) – not checked yet
- maxing (final stretch, deep checks failed) – not checked yet
- Clavicular (migrated, deep checks failed) – not checked yet
- CAP (final stretch, deep checks failed) – not checked yet
- MOG (final stretch, deep checks failed) – not checked yet
- Clavicular (migrated, deep checks failed) – not checked yet
- GTA 6 (final stretch, deep checks failed) – not checked yet
- Zanara (migrated, deep checks failed) – not checked yet
- PACTR (final stretch, deep checks failed) – not checked yet
- Zanara (migrated, deep checks failed) – not checked yet
- Khameron (final stretch, deep checks failed) – not checked yet
- Tolean (migrated, deep checks failed) – not checked yet
- Airbag (final stretch, deep checks failed) – not checked yet
- GRINCH (final stretch, deep checks failed) – not checked yet
- Kot (final stretch, deep checks failed) – not checked yet
- BILL (migrated, deep checks failed) – not checked yet
- GAYTES (final stretch, deep checks failed) – not checked yet
- MOAT (final stretch, deep checks failed) – not checked yet
- fomo (migrated, deep checks failed) – not checked yet
- marble (final stretch, deep checks failed) – not checked yet
- clav (final stretch, deep checks failed) – not checked yet
- maxxxing (migrated, deep checks failed) – not checked yet
- CALL (final stretch, deep checks ok) – not checked yet
- NoPain (final stretch, deep checks failed) – not checked yet
- CALL (final stretch, deep checks failed) – not checked yet
- GRILLBILL (final stretch, deep checks failed) – not checked yet
- clev (final stretch, deep checks failed) – not checked yet
- clevicular (final stretch, deep checks failed) – not checked yet
- PQC (final stretch, deep checks failed) – not checked yet
- PSOVE (final stretch, deep checks failed) – not checked yet
- SpaceX (migrated, deep checks failed) – not checked yet
- FROGGY (final stretch, deep checks failed) – not checked yet
