# Paper trading: learning which coins are good (fake money, 3 accounts × EUR 100)

Goal (2026-11-30): take as many trades as possible to learn which coins are NOT rugs. Each account: 5% per trade, up to 10 open. Exits: stop -20% (moved to break-even after +10%), half at +50%, rest at 2x, 60-min time stop.

Updated 2026-12-02 13:31 UTC · paper test runs until 2026-12-14 00:00 UTC · start EUR 100 = 1.541 SOL each

| Account | Rules | Balance | Trades | Win rate | Open |
|---|---|---|---|---|---|
| **A All checks, buy now** | 5% per trade, buys at the check, only coins with no hard flag and max 1 soft flag | **EUR 84.64** (1.304 SOL) | 18 | 3/18 = 17% | 0 |
| **B RugCheck only, buy now** | 5% per trade, buys at the check, basic checks only | **EUR 27.67** (0.426 SOL) | 139 | 21/139 = 15% | 1 |
| **C Dip entries** | 5% per trade, waits for DIP40 / FLOOR, basic checks only | **EUR 81.11** (1.250 SOL) | 27 | 3/27 = 11% | 0 |
| **E Meta riders** | 5% per trade, buys at the check, only coins with no hard flag that fit the meta | **EUR 99.61** (1.535 SOL) | 2 | 1/2 = 50% | 0 |
| **D Bigger size, safe coins (15%)** | 15% per trade, buys at the check, only coins with no hard flag | **EUR 61.10** (0.941 SOL) | 21 | 5/21 = 24% | 0 |
| **F Breakout entries** | 5% per trade, waits for a volume breakout, stop -12% then trail 10% once +10%, basic checks only | **EUR 94.09** (1.450 SOL) | 10 | 2/10 = 20% | 0 |
| **G Wait 10 min entries** | 5% per trade, buys only if still up 10 min after the check, stop -12% then trail 10% once +10%, basic checks only | **EUR 87.64** (1.350 SOL) | 18 | 2/18 = 11% | 0 |
| **H Migrated, buy at check** | 5% per trade, buys at the check, stop -20% then trail 10% once +10%, migrated (PumpSwap) coins only, whatever the checks say | **EUR 138.79** (2.139 SOL) | 121 | 26/121 = 21% | 0 |
| **I Migrated, wait 10 min** | 5% per trade, buys only if still up 10 min after the check, stop -20% then trail 10% once +10%, migrated (PumpSwap) coins only, whatever the checks say | **EUR 73.51** (1.133 SOL) | 63 | 19/63 = 30% | 0 |
| **J Migrated + own X profile** | 5% per trade, buys at the check, stop -20% then trail 10% once +10%, only coins whose pump.fun metadata links their own X profile, migrated (PumpSwap) coins only, whatever the checks say | **EUR 501.15** (7.722 SOL) | 32 | 11/32 = 34% | 0 |

A, B, C, E: 5% of balance per trade, up to 10 open. D: 15% of balance per trade, up to 3 open (the fixed 0.5 SOL version is archived below). Hard flag = bundle / insiders / dumped / rug signs. Soft flag = serial dev, ticker rerun, DEX paid, same SOL balance, KOL wallets, few holders. Fees + slippage included. C's entries: DIP40 (35-55% pullback, green candle) and FLOOR (floor after a 55-80% nuke).

## A All checks, buy now

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 11:50 | [CWB](https://trade.padre.gg/trade/solana/296VHMZEdyQUAVCYf2tcjadmpKSWcVLeKc7u2dkcKSUQ) | BUY NOW | ok | $7.1k | 11:53:41 50% out at +50% (live) @ $10.6k; 12:13 break-even stop @ $6.9k | +18% (+0.0121 SOL) |
| 12:05 | [Disaster](https://trade.padre.gg/trade/solana/89yEV9DGGj1FZc5MGXoUMZZrdJf29qwqErev3QM1pump) | BUY NOW | ok | $6.7k | 12:09:11 stop (live) @ $5.1k | -26% (-0.0177 SOL) |
| 12:05 | [JELLYPUMP](https://trade.padre.gg/trade/solana/GJcMybE623AitqthoPWAtjbDfqbvBTbFiD3gUVckpump) | BUY NOW | ok | $7.3k | 12:05:18 gap through stop (live) @ $4.7k | -39% (-0.0262 SOL) |
| 10:45 | [memer](https://trade.padre.gg/trade/solana/Cf6ViLKGnK3EB5kWe2r47buZdhnaU3t97MyATghupump) | BUY NOW | ok | $7.9k | 10:46:31 stop (live) @ $6.1k | -27% (-0.0181 SOL) |
| 10:21 | [Groypmas](https://trade.padre.gg/trade/solana/4VSEXTj7gCSDdN5SBC7ciHC72zRyPvXcVnFVaJpgguto) | BUY NOW | ok | $7.4k | 10:22:03 50% out at +50% (live) @ $11.1k; 10:25:58 break-even stop (live) @ $7.1k | +18% (+0.0119 SOL) |
| 06:44 | [Goonberg](https://trade.padre.gg/trade/solana/DitosWZWPwMmWCQahxThPRRc75E3MGw6n4Fe45Cmpump) | BUY NOW | ok | $9.3k | 06:49:29 50% out at +50% (live) @ $14.0k; 06:51:15 target 2x (live) @ $18.6k | +67% (+0.0439 SOL) |
| 06:18 | [PIMP](https://trade.padre.gg/trade/solana/ANzBTCwwmyDovDKZfbMvPzpYHyUbLWK8sCAnbKQVpump) | BUY NOW | ok | $14.7k | 06:23 break-even stop @ $14.3k | -7% (-0.0047 SOL) |
| 00:18 | [OWB](https://trade.padre.gg/trade/solana/Diozcz68PC8wuE7xQ3QvNBYPrgngFtphXdCCvHw2pump) | BUY NOW | ok | $9.2k | 00:20 gap through stop @ $7.6k | -21% (-0.0141 SOL) |
| 21:00 | [Rip Alfred](https://trade.padre.gg/trade/solana/3A5e21bvjuaj67QP4mBHxzxcvJQKVuY3jDyAVQuw1TtA) | BUY NOW | ok | $4.7k | 21:11 stop @ $3.6k | -26% (-0.0172 SOL) |
| 13:45 | [INUMAS](https://trade.padre.gg/trade/solana/CJgMKV9N5Uajtdb67tSKF4KemUUQAqYeF6kbk8EUpump) | BUY NOW | ok | $15.7k | 14:18 break-even stop @ $15.7k | -4% (-0.0029 SOL) |
| 13:24 | [BAG](https://trade.padre.gg/trade/solana/7Xo33SoCHnG1WZqq95HA11z3w8p1y9NqTn6S237bD7Fj) | BUY NOW | ok | $22.8k | 13:25 gap through stop @ $12.2k | -49% (-0.0334 SOL) |
| 11:02 | [Diego](https://trade.padre.gg/trade/solana/5yyUY1rnhkp78Yefu26z7FDrmHXY6D9NKcn494vEpump) | BUY NOW | ok | $16.3k | 11:03 stop @ $13.0k | -23% (-0.0163 SOL) |
| 08:35 | [ebti](https://trade.padre.gg/trade/solana/D9vgT3GsTTt8LekCzbid9SrPjbYXonysCnYgpbq4pump) | BUY NOW | ok | $7.0k | 08:38 break-even stop @ $6.6k | -10% (-0.0070 SOL) |
| 05:14 | [KRUSTY](https://trade.padre.gg/trade/solana/HLRbWWNoiM4Uwu6NUdJj8s954UhURLi2ggYDAuibpump) | BUY NOW | ok | $13.7k | 05:15 gap through stop @ $3.1k | -79% (-0.0571 SOL) |
| 03:03 | [Called](https://trade.padre.gg/trade/solana/DqQBcqpc4EdviXD1CkdjjVD9LTsq7f2JRudHh4Thpump) | BUY NOW | ok | $9.0k | 03:04 stop @ $7.2k | -23% (-0.0172 SOL) |
| 01:07 | [hold](https://trade.padre.gg/trade/solana/GLZHEBXcN7gzLcCE3zpEfr7jYUpDchhoMoa1fypPpump) | BUY NOW | ok | $15.4k | 01:08 stop @ $12.3k | -23% (-0.0174 SOL) |
| 00:59 | [MONKEYS](https://trade.padre.gg/trade/solana/4qV9A898Qmg25JPCFGDepLXpLfWuu6KZmXHK1zgHpump) | BUY NOW | ok | $9.1k | 01:00 gap through stop @ $6.2k | -34% (-0.0258 SOL) |
| 20:25 | [Toffee](https://trade.padre.gg/trade/solana/61dxQzG3Ghk3bRCsxs17FW3aYCVfhwTKK1ehXwdWVV5T) | BUY NOW | ok | $5.1k | 20:26 gap through stop @ $3.3k | -38% (-0.0295 SOL) |

Lessons: 01:08 BUY NOW lost 3 in a row → switched off for 2 hours; 05:17 BUY NOW lost 3 in a row → switched off for 2 hours; 05:17 5 losses in a row → 1-hour pause; 08:38 BUY NOW lost 3 in a row → switched off for 2 hours; 11:05 BUY NOW lost 3 in a row → switched off for 2 hours; 13:27 BUY NOW lost 3 in a row → switched off for 2 hours; 21:12 BUY NOW lost 3 in a row → switched off for 2 hours; 21:12 5 losses in a row → 1-hour pause; 00:21 BUY NOW lost 3 in a row → switched off for 2 hours; 06:25 BUY NOW lost 3 in a row → switched off for 2 hours; 12:09 BUY NOW lost 3 in a row → switched off for 2 hours

## B RugCheck only, buy now

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 13:00 | [CKIT](https://trade.padre.gg/trade/solana/Gqr6EdyfKTxjVKGg2wMFEuWH4n45YtoFBWs5L4qupump) | BUY NOW | failed: 11 wallets bought in the launch block (bundle); fi | $5.6k | – | open |
| 11:50 | [CWB](https://trade.padre.gg/trade/solana/296VHMZEdyQUAVCYf2tcjadmpKSWcVLeKc7u2dkcKSUQ) | BUY NOW | ok | $7.1k | 11:53:41 50% out at +50% (live) @ $10.6k; 12:13 break-even stop @ $6.9k | +17% (+0.0037 SOL) |
| 11:56 | [masayume](https://trade.padre.gg/trade/solana/5GGmQMTterW2papJXj45u2nogoSDukEWoYVDQnNpump) | BUY NOW | failed: 10 wallets bought in the launch block (bundle); fi | $4.9k | 12:00:44 stop (live) @ $3.8k | -26% (-0.0057 SOL) |
| 11:59 | [JellyClaud](https://trade.padre.gg/trade/solana/FMFvCLaNi5g56t1G8o3AN7MbapxLo9dfaCqM75FZpump) | BUY NOW | failed: bundle/first-buyer wallets still hold 9% (Terminal | $5.3k | 11:59:08 break-even stop (live) @ $5.1k | -8% (-0.0017 SOL) |
| 11:44 | [MRG](https://trade.padre.gg/trade/solana/AaZTX9nsYhkxCoCcKV1jdtPranX8KCF7f2FnXRfCdiH1) | BUY NOW | failed: already dumped 67% from its high in the last 15 mi | $2.5k | 11:51:48 break-even stop (live) @ $2.5k | -8% (-0.0017 SOL) |
| 11:24 | [Obvious](https://trade.padre.gg/trade/solana/6N3rEVC8M1HAzxRbGXYiFxi6ufcHqoeYDjXNDkCXszpW) | BUY NOW | failed: already dumped 58% from its high in the last 15 mi | $5.1k | 11:24:56 stop (live) @ $4.0k | -26% (-0.0058 SOL) |
| 11:18 | [independ](https://trade.padre.gg/trade/solana/51sSQ92rM7cg4RT9sZGrozJG2cUvUrTd1woxSrCsTsCP) | BUY NOW | failed: 4 wallets bought in the launch block (bundle) | $5.8k | 11:19:09 break-even stop (live) @ $5.6k | -8% (-0.0017 SOL) |
| 11:15 | [BUFFETTINU](https://trade.padre.gg/trade/solana/55Hq3Nm3fqUy3GkbqCxWcuUpaFWBqa5LMriXM9D1pump) | BUY NOW | failed: bundle/first-buyer wallets still hold 20% (Termina | $32.8k | 11:15:59 stop (live) @ $24.5k | -29% (-0.0065 SOL) |
| 10:03 | [KURO](https://trade.padre.gg/trade/solana/ENvhv8MaUaKypZA184qYRinwBk8g18tvHeXyotvCpump) | BUY NOW | failed: 10 of top 15 wallets are < 24h old | $11.6k | 11:05:36 time stop 60 min (live) @ $15.7k | +29% (+0.0065 SOL) |
| 10:03 | [SALO](https://trade.padre.gg/trade/solana/6ZzH75VUHQf8WF2sqymNQGhoPqAFR9Eysq4s8jdDpump) | BUY NOW | failed: DEX paid early / at a low market cap; dev wallet h | $9.6k | 10:04 stop @ $7.5k | -26% (-0.0059 SOL) |
| 09:49 | [PEAK](https://trade.padre.gg/trade/solana/3bSYkG5bsM3NarUvcMUPnVqAmmvJjtfkpSxjPrNspump) | BUY NOW | failed: 9 wallets bought in the launch block (bundle); fir | $3.6k | 09:55:52 stop (live) @ $2.8k | -26% (-0.0060 SOL) |
| 09:44 | [TKIT](https://trade.padre.gg/trade/solana/BLBnoxDChN6qvXKpPihiUV5wQTA9e6M6deYehPAupump) | BUY NOW | failed: 7 wallets bought in the launch block (bundle); fir | $29.0k | 09:44:27 stop (live) @ $22.5k | -26% (-0.0060 SOL) |
| 08:31 | [der](https://trade.padre.gg/trade/solana/FY247DxggHWYK9WBfwP2MVHAEV27RffxsezGaRhQFYCM) | BUY NOW | failed: already dumped 63% from its high in the last 15 mi | $2.2k | 09:35:58 time stop 60 min (live) @ $2.0k | -13% (-0.0030 SOL) |
| 07:31 | [SI](https://trade.padre.gg/trade/solana/EFzovedrhQR2i2yyiaTpmfciVWY6TPW8aJSjN6dypump) | BUY NOW | failed: already dumped 70% from its high in the last 15 mi | $2.1k | 08:41 time stop 60 min (no trades since) @ $2.0k | -6% (-0.0016 SOL) |
| 07:24 | [Sentry](https://trade.padre.gg/trade/solana/H6UNvqz1mibXdSumjPFKpoY3EP5pG3fkTAE6EfVpTeDX) | BUY NOW | failed: 11 wallets bought in the launch block (bundle); on | $2.2k | 08:31 time stop 60 min (no trades since) @ $2.1k | -7% (-0.0017 SOL) |
| 08:28 | [SHARE](https://trade.padre.gg/trade/solana/yvkyd8hqhnrKaLCHdqxf1vEL5mC5mERLDS96oNDpump) | BUY NOW | failed: already dumped 53% from its high in the last 15 mi | $3.3k | 08:30:24 stop (live) @ $2.6k | -26% (-0.0062 SOL) |
| 08:09 | [shit](https://trade.padre.gg/trade/solana/B2Y2WJaW4nhVma6krUWFQqX2LMca8FcoDVt2iXrNpump) | BUY NOW | failed: 8 wallets bought in the launch block (bundle); fir | $6.2k | 08:10:29 stop (live) @ $4.8k | -26% (-0.0063 SOL) |
| 08:03 | [EMBER](https://trade.padre.gg/trade/solana/zjV6ABzHVsGZCXFZqtvizWJB19ubRorXgaLtQGupump) | BUY NOW | failed: first buyers took 52% of supply (snipe/bundle); DE | $11.4k | 08:04:03 stop (live) @ $8.9k | -26% (-0.0063 SOL) |
| 07:50 | [Liquidmine](https://trade.padre.gg/trade/solana/4Rdtm5DFLocC2vACvbH9qzJ87PaNKgJZofttVBFupump) | BUY NOW | failed: already dumped 60% from its high in the last 15 mi | $6.5k | 07:51 gap through stop @ $4.6k | -34% (-0.0083 SOL) |
| 06:44 | [R.I.P-Buffett](https://trade.padre.gg/trade/solana/CpQajA65UFmpWqqxdnEM12xUebDuxUxo4kGXSx1Npump) | BUY NOW | failed: bundle/first-buyer wallets still hold 9% (Terminal | $4.6k | 07:50 time stop 60 min (no trades since) @ $4.8k | +1% (+0.0002 SOL) |
| 07:12 | [R.I.P-Buffett](https://trade.padre.gg/trade/solana/2qZszGSSHr6MMvDzK1d1wRaimv7huC1PVVCu9vGHpump) | BUY NOW | failed: 4 top holders hold exactly the same % | $6.1k | 07:27:10 stop (live) @ $4.7k | -26% (-0.0065 SOL) |
| 06:44 | [Goonberg](https://trade.padre.gg/trade/solana/DitosWZWPwMmWCQahxThPRRc75E3MGw6n4Fe45Cmpump) | BUY NOW | ok | $9.3k | 06:49:29 50% out at +50% (live) @ $14.0k; 06:51:15 target 2x (live) @ $18.6k | +67% (+0.0161 SOL) |
| 05:08 | [TheManager](https://trade.padre.gg/trade/solana/3qPX1JoPmDXvTkfJhGcREDkkLrKKbffwMUS7S4m4pump) | BUY NOW | failed: already dumped 50% from its high in the last 15 mi | $4.5k | 05:21:57 50% out at +50% (live) @ $6.7k; 06:08:46 time stop 60 min (live) @ $5.4k | +29% (+0.0072 SOL) |
| 05:40 | [PUMPCHAN](https://trade.padre.gg/trade/solana/EwwBruKafZWTkWk3fDzn59Umr9ftFqLYj7NStZP1pump) | BUY NOW | failed: RugCheck danger: Creator history of rugged tokens; | $9.6k | 05:41 gap through stop @ $3.9k | -62% (-0.0154 SOL) |
| 05:40 | [NESSUS](https://trade.padre.gg/trade/solana/B2vRyNudWmDKxTkXPopCjysmWBt4t8x9jLh8PLkjpump) | BUY NOW | failed: 10 wallets bought in the launch block (bundle) | $4.5k | 05:41:12 break-even stop (live) @ $4.1k | -13% (-0.0032 SOL) |
| 05:23 | [SOCIAL](https://trade.padre.gg/trade/solana/Hg2aQHDgdbWJM86c6A4EtQiknWe1FMAiUTDeF25Apump) | BUY NOW | failed: only 91 holders; dev wallet has 1000+ transactions | $7.4k | 05:27 break-even stop @ $7.2k | -8% (-0.0019 SOL) |
| 04:11 | [SOLVED](https://trade.padre.gg/trade/solana/EPLEYrVSwJqXKafqY9aksSnwMf6v4ED1HxBSK8u3pump) | BUY NOW | failed: bundle/first-buyer wallets still hold 5% (Terminal | $5.3k | 05:20 time stop 60 min (no trades since) @ $5.5k | -2% (-0.0004 SOL) |
| 03:56 | [RIP.BUFFETT](https://trade.padre.gg/trade/solana/Ey2T997hYU2BqRQi8pzZ1ohcQcgRcT9C728wpPEvpump) | BUY NOW | failed: 8 top holders hold exactly the same % | $5.2k | 05:03:33 time stop 60 min (live) @ $5.0k | -7% (-0.0017 SOL) |
| 03:34 | [RIP.BUFFETT](https://trade.padre.gg/trade/solana/FeknZ5G7QN6CJY5NmpqDK4ZUjoafa3ad9rd26C6epump) | BUY NOW | failed: bundle/first-buyer wallets still hold 5% (Terminal | $5.9k | 04:42 time stop 60 min (no trades since) @ $5.7k | -8% (-0.0020 SOL) |
| 04:02 | [Phil](https://trade.padre.gg/trade/solana/Ba1sutp3oAne2EesRNzceSBRKvTca2u2wADPSL52pump) | BUY NOW | failed: 4 wallets bought in the launch block (bundle) | $14.9k | 04:10:14 50% out at +50% (live) @ $22.4k; 04:18:26 break-even stop (live) @ $13.9k | +16% (+0.0038 SOL) |
| 03:26 | [LUMI](https://trade.padre.gg/trade/solana/C1JLZJQgaRg6Vc3sBFE45rdjb9vVCvXVK4FcR8Jpump) | BUY NOW | failed: 8 wallets bought in the launch block (bundle); a h | $4.6k | 03:39:09 break-even stop (live) @ $4.5k | -8% (-0.0020 SOL) |
| 03:37 | [jdvanish](https://trade.padre.gg/trade/solana/2NUD1H529kqQZ7iBbYWiZ9s7PX2MGwJ4S5Ds7qQMpump) | BUY NOW | failed: 5 wallets bought in the launch block (bundle) | $12.4k | 03:38:08 stop (live) @ $9.5k | -27% (-0.0069 SOL) |
| 03:28 | [RIP.BUFFETT](https://trade.padre.gg/trade/solana/HfWJKWuD7qYzpcuHVQE24asAvyCjDJX3gHeiJa9Cpump) | BUY NOW | failed: 4 top holders hold exactly the same % | $6.6k | 03:33:54 break-even stop (live) @ $6.4k | -8% (-0.0020 SOL) |
| 03:28 | [ミロ](https://trade.padre.gg/trade/solana/4y2cR8p7fEVWUH1U9GBYDgv8qNyjCcyUUnSfLwGPpump) | BUY NOW | failed: 8 wallets bought in the launch block (bundle); fir | $3.1k | 03:28:57 stop (live) @ $2.4k | -27% (-0.0069 SOL) |
| 02:22 | [buffcat](https://trade.padre.gg/trade/solana/3sKJgRLKpZPwxUoscwuQ746NiHC1HAjYELfY9rD7pump) | BUY NOW | failed: already dumped 65% from its high in the last 15 mi | $4.4k | 02:22:52 stop (live) @ $3.4k | -26% (-0.0068 SOL) |
| 02:14 | [Mouse](https://trade.padre.gg/trade/solana/CPTHgCrguwdZreEvKfzXipwjTMv4yDL7URDDEov5pnSU) | BUY NOW | failed: 15 wallets bought in the launch block (bundle) | $8.1k | 02:14:39 stop (live) @ $6.3k | -26% (-0.0070 SOL) |
| 02:02 | [nigga](https://trade.padre.gg/trade/solana/9GnR1GWZy2wBfjzfL3YoLKKUvoZXqVpR6xEyEhrRvamp) | BUY NOW | failed: 4 wallets bought in the launch block (bundle); onl | $4.5k | 02:09:11 break-even stop (live) @ $4.3k | -8% (-0.0021 SOL) |
| 02:02 | [PQB](https://trade.padre.gg/trade/solana/4DRZLWWbS3vWma8xF9rnoyD88zh4S2EdFyKJymfyQ9bz) | BUY NOW | failed: fell 38% while being checked; already dumped 64% f | $6.4k | 02:02:15 gap through stop (live) @ $3.4k | -50% (-0.0139 SOL) |
| 01:57 | [Elyspad](https://trade.padre.gg/trade/solana/EzrKKnc9gcWushZCWyQKubyDEUscih3Nn7m64B1pump) | BUY NOW | failed: fell 24% while being checked; RugCheck danger: Cre | $4.8k | 01:59 stop @ $3.7k | -26% (-0.0072 SOL) |
| 00:34 | [AMCF](https://trade.padre.gg/trade/solana/3FEeoXNPSEGpqxqHR8ZndfnW4PefWqv9sX1mEJFhpump) | BUY NOW | failed: 9 wallets bought in the launch block (bundle); fir | $7.6k | 00:48:30 50% out at +50% (live) @ $11.4k; 00:54:10 target 2x (live) @ $15.2k | +67% (+0.0181 SOL) |
| 00:48 | [dip](https://trade.padre.gg/trade/solana/49QyM8GAYLGmiEcbXWWsdUEPNvYXihjU2UcPRZCHGRMm) | BUY NOW | failed: 6 wallets bought in the launch block (bundle); DEX | $9.5k | 00:48:08 gap through stop (live) @ $6.0k | -39% (-0.0107 SOL) |
| 00:18 | [Walt](https://trade.padre.gg/trade/solana/GMirABDgFZyAMzYHcv3VMb3rNGCaWa9SHfEak2q5pump) | BUY NOW | failed: 4 wallets bought in the launch block (bundle); onl | $5.9k | 00:26:26 break-even stop (live) @ $5.4k | -12% (-0.0034 SOL) |
| 00:23 | [Eoughh](https://trade.padre.gg/trade/solana/6fnh2KJHZjFBDv2em3aHbBrrmh2Wth2UmyjAKEs2zZdx) | BUY NOW | failed: only 57 holders; dev wallet has 1000+ transactions | $8.2k | 00:24 stop @ $6.3k | -26% (-0.0072 SOL) |
| 00:18 | [OWB](https://trade.padre.gg/trade/solana/Diozcz68PC8wuE7xQ3QvNBYPrgngFtphXdCCvHw2pump) | BUY NOW | ok | $9.2k | 00:20 gap through stop @ $7.6k | -22% (-0.0061 SOL) |
| 00:01 | [CHANGS](https://trade.padre.gg/trade/solana/D3GqhjRGMcfpuLySqCHULsajDqe6JvVA5ZA8xx8gpump) | BUY NOW | failed: only 35 holders; dev wallet has 1000+ transactions | $5.3k | 00:09 stop @ $4.1k | -26% (-0.0074 SOL) |
| 22:24 | [GOAT](https://trade.padre.gg/trade/solana/4L28B7KC4sbepXRWxGMz5qxZhUreDKxQkFmhuxgjpump) | BUY NOW | failed: 7 wallets bought in the launch block (bundle); fir | $8.7k | 22:24:05 50% out at +50% (live) @ $13.1k; 22:25:01 break-even stop (live) @ $8.5k | +17% (+0.0050 SOL) |
| 22:24 | [Wrapped](https://trade.padre.gg/trade/solana/rfE52C6vYHLvUCu2qL8ae5LqhVKWgeBdZz5kUiGpump) | BUY NOW | failed: 8 wallets bought in the launch block (bundle); fir | $5.6k | 22:25:01 gap through stop (live) @ $3.9k | -35% (-0.0099 SOL) |
| 22:11 | [CLAUDIA](https://trade.padre.gg/trade/solana/444sE6FHjVnDHdW3BczsgnuTKW4YZQMn3D16aaDWEzVB) | BUY NOW | failed: 4 wallets bought in the launch block (bundle); tic | $6.9k | 22:12:23 stop (live) @ $5.0k | -31% (-0.0089 SOL) |
| 21:00 | [CRPS](https://trade.padre.gg/trade/solana/G5TVerVBmPA8YwDdhUtRLtGs7H5qt3EqVmURF1Gpump) | BUY NOW | failed: 6 wallets bought in the launch block (bundle); fir | $2.1k | 22:05 time stop 60 min (no trades since) @ $2.1k | -6% (-0.0020 SOL) |
| 21:00 | [Rip Alfred](https://trade.padre.gg/trade/solana/3A5e21bvjuaj67QP4mBHxzxcvJQKVuY3jDyAVQuw1TtA) | BUY NOW | ok | $4.7k | 21:11 stop @ $3.6k | -26% (-0.0078 SOL) |
| 21:00 | [ROSCOE](https://trade.padre.gg/trade/solana/8XcfR8vQGeeJGJKwAY78KdyP6DmzoB9rk45gX6fxcv6W) | BUY NOW | failed: fell 52% while being checked; already dumped 68% f | $9.0k | 21:06 stop @ $7.0k | -26% (-0.0078 SOL) |
| 21:00 | [NotThisAgain](https://trade.padre.gg/trade/solana/3wxV9pxXYHEh2Do7SaaRm3V9e7aMQzQJusuCfBTupump) | BUY NOW | failed: only 43 holders; dev wallet has 1000+ transactions | $13.1k | 21:02 break-even stop @ $12.7k | -7% (-0.0022 SOL) |
| 20:13 | [MARS](https://trade.padre.gg/trade/solana/GAKJ3GXWo95QT2g3V5Fqmdo9o7bUYxfZGgFkuvNDBiJJ) | BUY NOW | failed: already dumped 64% from its high in the last 15 mi | $9.8k | 20:14 gap through stop @ $4.1k | -61% (-0.0188 SOL) |
| 19:06 | [BLU](https://trade.padre.gg/trade/solana/bQejNGWj3wZpAd6FWnYv9g17Do87AkzUqKaEwXRpump) | BUY NOW | failed: 4 top wallets first used in the same 10 min (walle | $17.9k | 19:32 break-even stop @ $17.3k | -7% (-0.0024 SOL) |
| 18:32 | [ERGO](https://trade.padre.gg/trade/solana/GGYAdqDm1HrTmcYyyn1EQm9hiCDFJsJmnyQdMzKd2vz7) | BUY NOW | failed: only 36 holders; dev wallet has 1000+ transactions | $6.2k | 19:24 break-even stop @ $6.0k | -7% (-0.0024 SOL) |
| 18:09 | [PILL](https://trade.padre.gg/trade/solana/4xNkvpUge9LbXHyzwigGHTwcHVGDX8ULKPdQqUk8u4iF) | BUY NOW | failed: already dumped 64% from its high in the last 15 mi | $3.9k | 19:18 time stop 60 min (no trades since) @ $3.2k | -22% (-0.0074 SOL) |
| 18:56 | [Conviction](https://trade.padre.gg/trade/solana/Cz8GvWjcFyNwnmJL1uiakjdY6BKxWakQSkxkb9NY3mm1) | BUY NOW | failed: 6 wallets bought in the launch block (bundle) | $2.9k | 19:04 stop @ $2.3k | -26% (-0.0084 SOL) |
| 18:36 | [EP](https://trade.padre.gg/trade/solana/G8caa5PLj5WvGCsBE1aXGz3iMNJEaFe4pXB4PvcBpump) | BUY NOW | failed: already dumped 72% from its high in the last 15 mi | $5.0k | 18:59 stop @ $3.9k | -26% (-0.0085 SOL) |
| 18:36 | [Dumpling](https://trade.padre.gg/trade/solana/5q75DLUqr7x5Va7ThsT2UBVtH4iq4TmaWEMgKT8Rpump) | BUY NOW | failed: 7 wallets bought in the launch block (bundle); fir | $2.9k | 18:38 stop @ $2.3k | -26% (-0.0085 SOL) |
| 18:23 | [shiken](https://trade.padre.gg/trade/solana/28NYVwPdkGPvJ7kViSFHQrPY8AkQYnYWAQJeBcQNpump) | BUY NOW | failed: 5 wallets bought in the launch block (bundle); Rug | $5.7k | 18:27 stop @ $4.5k | -26% (-0.0087 SOL) |
| 16:29 | [GOD](https://trade.padre.gg/trade/solana/6ohgDzd8qqnrC54u2i1M5whh1iw3JQUpocSkVtmya6WY) | BUY NOW | failed: only 43 holders; dev wallet has 1000+ transactions | $4.6k | 17:35 time stop 60 min (no trades since) @ $4.6k | -5% (-0.0018 SOL) |
| 16:29 | [Hate](https://trade.padre.gg/trade/solana/9GX6dY1buyzEosLYk8X6CzoFExEckYyB6J1SuyKppump) | BUY NOW | failed: 4 wallets bought in the launch block (bundle); onl | $3.9k | 16:47 50% out at +50% @ $5.9k; 17:31 time stop 60 min @ $7.1k | +58% (+0.0204 SOL) |
| 16:54 | [NOISE](https://trade.padre.gg/trade/solana/9D7F2sHX7pkQ6YewctsWWLXVg8APBgdUg6XAkQunpump) | BUY NOW | failed: 16 wallets bought in the launch block (bundle); fi | $7.5k | 16:59 break-even stop @ $7.5k | -5% (-0.0015 SOL) |
| 16:54 | [YMUS](https://trade.padre.gg/trade/solana/6PtdZDvYTgb1rVd2pZ3sq6dAb18dRGehTkos2FWsbhog) | BUY NOW | failed: fell 29% while being checked; only 79 holders; dev | $7.8k | 16:57 break-even stop @ $7.8k | -5% (-0.0015 SOL) |
| 16:54 | [Tor](https://trade.padre.gg/trade/solana/HyZwmWTXoHVGq9WPG675fBNTqRaYZ1D3gbuCJoLruyYk) | BUY NOW | failed: 4 wallets bought in the launch block (bundle) | $3.4k | 16:56 stop @ $2.5k | -30% (-0.0101 SOL) |
| 16:54 | [TOR](https://trade.padre.gg/trade/solana/HHmxFqSHkWnSi19j6VenQq8UDFY9ncTfoPzZ6tTND1RF) | BUY NOW | failed: first buyers took 28% of supply (snipe/bundle) | $6.1k | 16:55 stop @ $4.8k | -25% (-0.0083 SOL) |
| 16:41 | [WHOOP](https://trade.padre.gg/trade/solana/HMmoYuxoLnRFybxC4eQcADPiTCF5DTBS9YQ7cQTB4fun) | BUY NOW | failed: 7 wallets bought in the launch block (bundle) | $7.9k | 16:42 gap through stop @ $3.1k | -63% (-0.0220 SOL) |
| 16:41 | [Wall](https://trade.padre.gg/trade/solana/Ayimp927stxReoME3xAjKuSr1f5U2Ax8hQtU8cdjyjRf) | BUY NOW | failed: fell 61% while being checked; already dumped 61% f | $4.2k | 16:42 stop @ $3.1k | -30% (-0.0104 SOL) |
| 16:21 | [NEKAKAYDA](https://trade.padre.gg/trade/solana/B3q92tnBftgw1QQMTK6rmD7bLQmsCbyS73Xt9CNjpump) | BUY NOW | failed: 5 wallets bought in the launch block (bundle); fir | $4.9k | 16:27 break-even stop @ $4.9k | -5% (-0.0015 SOL) |
| 16:23 | [TUMBLEDORE](https://trade.padre.gg/trade/solana/CBPrudBhKSfzWyx9BSZVfhAaThnRMcp4ACQnXkvMqg46) | BUY NOW | failed: 5 wallets bought in the launch block (bundle) | $4.1k | 16:24 50% out at +50% @ $6.1k; 16:25 target 2x @ $8.2k | +67% (+0.0228 SOL) |
| 16:15 | [TUMBLEDORE](https://trade.padre.gg/trade/solana/GmkP3xsiPYSc5MAG4iscja82RPQZDvrU4KQhfuitpyo) | BUY NOW | failed: 7 wallets bought in the launch block (bundle); 3 t | $20.0k | 16:17 break-even stop @ $20.0k | -5% (-0.0016 SOL) |
| 16:09 | [AIR](https://trade.padre.gg/trade/solana/DYWXvXvT238dwWZmwRjwVNBdNnMgbWjsqrqzQgck8Gqk) | BUY NOW | failed: ticker already ran 3x before (not OG); dev wallet  | $6.7k | 16:11 gap through stop @ $3.8k | -46% (-0.0161 SOL) |
| 14:33 | [pDOGE](https://trade.padre.gg/trade/solana/C8LRCRwsdyvRk4L18gcsYRPMZcCL6G98dkCCCNGNpump) | BUY NOW | failed: already dumped 77% from its high in the last 15 mi | $5.6k | 14:35 gap through stop @ $3.8k | -35% (-0.0123 SOL) |
| 12:16 | [MONERINU](https://trade.padre.gg/trade/solana/DPNTPpW6AhBsLqKwi6QuniPNeqLNmwawQfvvC6icpump) | BUY NOW | failed: first buyers took 48% of supply (snipe/bundle); on | $5.2k | 14:01 time stop 60 min (no trades since) @ $3.2k | -40% (-0.0167 SOL) |
| 21:59 | [Bounty](https://trade.padre.gg/trade/solana/6SnPvaYxHSk2gaKvX3B9VKp7DbbfLjSvHbkuRyxipump) | BUY NOW | failed: fell 24% while being checked; only 25 holders; dev | $3.4k | 14:01 time stop 60 min (no trades since) @ $3.2k | -12% (-0.0088 SOL) |
| 21:12 | [HUSSMAS](https://trade.padre.gg/trade/solana/F76mgk1MbnktPcZPgEC7D7dDiZVfnMrqp75ypiVypump) | BUY NOW | failed: only 37 holders; dev wallet has 1000+ transactions | $3.6k | 14:00 time stop 60 min (no trades since) @ $2.1k | -46% (-0.0323 SOL) |
| 12:43 | [Dante](https://trade.padre.gg/trade/solana/2bHEUmpFoL3zXGbhULfkgzZT9PLyBjJ2puPPFvTnpump) | BUY NOW | failed: 5 wallets bought in the launch block (bundle); fir | $5.8k | 13:38 break-even stop @ $5.8k | -4% (-0.0018 SOL) |
| 13:18 | [Dec](https://trade.padre.gg/trade/solana/1457uNxYoSqay5Ymmu7YZHPZSveVJr8Yfsb9pM4Ppump) | BUY NOW | failed: 4 top wallets first used in the same 10 min (walle | $5.7k | 13:28 gap through stop @ $2.1k | -66% (-0.0267 SOL) |
| 13:24 | [BAG](https://trade.padre.gg/trade/solana/7Xo33SoCHnG1WZqq95HA11z3w8p1y9NqTn6S237bD7Fj) | BUY NOW | ok | $22.8k | 13:25 gap through stop @ $12.2k | -49% (-0.0199 SOL) |
| 12:47 | [SI](https://trade.padre.gg/trade/solana/DaZJJtUNRTcbsp1zFT6JisdXf6uiyHxRdmKv8V7xpump) | BUY NOW | failed: ticker already ran 5x before (not OG); dev wallet  | $15.7k | 12:48 stop @ $12.5k | -24% (-0.0097 SOL) |
| 12:12 | [GROKCHI](https://trade.padre.gg/trade/solana/GgnJtQom4ppyVyXEf2kp1ifQS8ZxMKkNifhH3ae5pump) | BUY NOW | failed: 8 wallets bought in the launch block (bundle) | $13.3k | 12:14 break-even stop @ $13.3k | -4% (-0.0018 SOL) |
| 12:04 | [JIMBO](https://trade.padre.gg/trade/solana/Fb4k2Fru1fPXRRMx1zLyip9EP8m7FctUrq5Z72cdpump) | BUY NOW | failed: 5 wallets bought in the launch block (bundle); fir | $15.0k | 12:05 stop @ $11.7k | -25% (-0.0106 SOL) |
| 10:45 | [KYBER](https://trade.padre.gg/trade/solana/FMAkuirXkPL7LWQSyErfg3kYKsJmLrVT9btfqzkFbifV) | BUY NOW | failed: only 50 holders; dev wallet has 1000+ transactions | $6.4k | 10:47 50% out at +50% @ $9.7k; 10:49 break-even stop @ $6.4k | +19% (+0.0081 SOL) |
| 10:45 | [KYBER](https://trade.padre.gg/trade/solana/F2vxHAYJgbQkLz2p2YNHvt9QQF3HsNwaJkG1XukyTzat) | BUY NOW | failed: fell 34% while being checked; already dumped 61% f | $4.3k | 10:46 stop @ $3.3k | -27% (-0.0112 SOL) |
| 10:28 | [ミロ](https://trade.padre.gg/trade/solana/Bx68VvgbfJ5XXFhQwXJ7sYMX8zjUG8Ph314VXzs3F6A8) | BUY NOW | failed: 7 wallets bought in the launch block (bundle) | $6.4k | 10:38 stop @ $5.2k | -24% (-0.0103 SOL) |
| 10:32 | [Archer](https://trade.padre.gg/trade/solana/AABvzvoMzqXKGfg1rdQmfuxZnoHz3jkGi24D2vAQKNqF) | BUY NOW | failed: fell 36% while being checked | $9.8k | 10:34 gap through stop @ $5.7k | -44% (-0.0193 SOL) |
| 10:08 | [Mochi](https://trade.padre.gg/trade/solana/8PyhAGhAHteFapBDD5pLyhMXvmBjQEHaGCF434fhpump) | BUY NOW | failed: already dumped 53% from its high in the last 15 mi | $8.0k | 10:11 break-even stop @ $8.0k | -4% (-0.0020 SOL) |
| 10:08 | [Upcember](https://trade.padre.gg/trade/solana/CtGnsdzEdyU3P24v7jeY2EPyYqXHxEtxUH675ewopump) | BUY NOW | failed: 6 wallets bought in the launch block (bundle) | $10.5k | 10:09 gap through stop @ $3.4k | -69% (-0.0314 SOL) |
| 10:03 | [Complain](https://trade.padre.gg/trade/solana/GochX7d6AqNz7kSejtEYEcrSpCjM9kck9wYWFoFFoKSr) | BUY NOW | failed: 7 wallets bought in the launch block (bundle); fir | $8.3k | 10:04 50% out at +50% @ $12.4k; 10:07 break-even stop @ $8.3k | +19% (+0.0089 SOL) |
| 10:01 | [BOUNCER](https://trade.padre.gg/trade/solana/AAFoA9EbEW8xcX8kcnJRc6dggGadXvNBfpGEdXcgNx7H) | BUY NOW | failed: already dumped 52% from its high in the last 15 mi | $11.1k | 10:05 stop @ $8.9k | -24% (-0.0108 SOL) |
| 10:01 | [LAMB](https://trade.padre.gg/trade/solana/FwU6oWx4mGi6UQ6BQ7jQ1tnq1Y4w3yGMCjjV7Km2dVKp) | BUY NOW | failed: fell 51% while being checked; already dumped 58% f | $3.3k | 10:02 gap through stop @ $2.4k | -32% (-0.0146 SOL) |
| 09:48 | [Asuka](https://trade.padre.gg/trade/solana/61hqPPubgQC1K11LStekuSrNw6ayRKo8QwQbmVbJpump) | BUY NOW | failed: 6 wallets bought in the launch block (bundle) | $8.7k | 09:49 gap through stop @ $6.2k | -32% (-0.0151 SOL) |
| 09:24 | [STSY](https://trade.padre.gg/trade/solana/5UTPf3pqUnBBQ6s2mtPPiFBpAfqU2MnPKE42WLxqpump) | BUY NOW | failed: only 68 holders; dev wallet has 1000+ transactions | $5.9k | 09:30 stop @ $4.7k | -24% (-0.0111 SOL) |
| 08:18 | [wif](https://trade.padre.gg/trade/solana/CGKAZKWmVzXMEPoTQCtAi6cBKpk7iZ3wADMopwe2pump) | BUY NOW | failed: 8 wallets bought in the launch block (bundle); fir | $11.8k | 08:19 gap through stop @ $4.4k | -65% (-0.0315 SOL) |
| 07:48 | [Infringed](https://trade.padre.gg/trade/solana/FTodUN63X4SGU6AZ5WcR7n4n6CJkvYcSDdQ1eYGpump) | BUY NOW | failed: 10 wallets bought in the launch block (bundle); fi | $7.7k | 07:53 break-even stop @ $7.7k | -4% (-0.0022 SOL) |
| 07:42 | [FLOKI](https://trade.padre.gg/trade/solana/CjFFC264k7q26zjzbB7a4CHAgWv8WMhsYLnbyVCCpump) | BUY NOW | failed: only 68 holders; dev wallet has 1000+ transactions | $6.6k | 07:46 stop @ $5.3k | -24% (-0.0120 SOL) |
| 06:28 | [DDD](https://trade.padre.gg/trade/solana/5n1bLrFUkoh9ZzkZ8t2M4HYxtmwy7YbJZaJK7C4Ypump) | BUY NOW | failed: fell 20% while being checked | $4.9k | 07:41 gap through stop @ $2.1k | -58% (-0.0316 SOL) |
| 06:21 | [4plebs](https://trade.padre.gg/trade/solana/8qLJMpkw3VBgxT9FsotUq5NxFY8ZGFwUK7N7d9h3pump) | BUY NOW | failed: 4 wallets bought in the launch block (bundle); fir | $5.7k | 06:30 gap through stop @ $2.1k | -65% (-0.0360 SOL) |
| 06:28 | [Swivel](https://trade.padre.gg/trade/solana/Dq2ixNNXvjKq36HMvnNqvpQXpqvPHA5Hdg9KEoLjpump) | BUY NOW | failed: 5 wallets bought in the launch block (bundle) | $7.9k | 06:29 gap through stop @ $4.3k | -48% (-0.0261 SOL) |
| 06:20 | [DEBT](https://trade.padre.gg/trade/solana/36X4JXT44TMecw9KjJv6CrA2RiGJydQbjCF3KpBrpump) | BUY NOW | failed: already dumped 66% from its high in the last 15 mi | $8.5k | 06:21 gap through stop @ $5.3k | -41% (-0.0227 SOL) |
| 05:56 | [Prognosticoin](https://trade.padre.gg/trade/solana/85LehNvxeU45U31vYdPwDYKVhgspf7byint4e6ANpump) | BUY NOW | failed: 12 wallets bought in the launch block (bundle); fi | $5.2k | 05:58 break-even stop @ $5.2k | -4% (-0.0024 SOL) |
| 05:56 | [GLUMLOT](https://trade.padre.gg/trade/solana/9Mq4jPPodyoWkedVXc37CNSx2sk64pte3E1bhrXepump) | BUY NOW | failed: 8 wallets bought in the launch block (bundle); onl | $7.3k | 05:57 stop @ $5.5k | -27% (-0.0153 SOL) |
| 05:29 | [WIC](https://trade.padre.gg/trade/solana/L8qnKYFWdyFwWQ7bCxmGrM6ajBViKtc61JvuZeKpump) | BUY NOW | failed: only 38 holders; dev wallet has 1000+ transactions | $6.4k | 05:52 stop @ $5.1k | -23% (-0.0131 SOL) |
| 05:38 | [frinkcoin](https://trade.padre.gg/trade/solana/8obfkxTx2c8DxVCiqGaCHTMG623EV9pBzMvn6eftpump) | BUY NOW | failed: 5 wallets bought in the launch block (bundle) | $6.0k | 05:39 50% out at +50% @ $9.1k; 05:44 target 2x @ $12.1k | +67% (+0.0367 SOL) |
| 05:34 | [TRENCHMAS](https://trade.padre.gg/trade/solana/AQw3rE6CVTUAZAvgnzDqShPYkXxx8xi7coztvjVbtmas) | BUY NOW | failed: bundle/first-buyer wallets still hold 6% (Terminal | $6.6k | 05:35 50% out at +50% @ $9.9k; 05:42 break-even stop @ $6.6k | +19% (+0.0106 SOL) |
| 05:29 | [KRUSTYCOIN](https://trade.padre.gg/trade/solana/A5vwHWyk9JKnMrF4rdHhHewr38RZcseP9iSMHqbopump) | BUY NOW | failed: first buyers took 27% of supply (snipe/bundle); on | $6.7k | 05:30 gap through stop @ $4.1k | -42% (-0.0232 SOL) |
| 05:14 | [KRUSTY](https://trade.padre.gg/trade/solana/HLRbWWNoiM4Uwu6NUdJj8s954UhURLi2ggYDAuibpump) | BUY NOW | ok | $13.7k | 05:15 gap through stop @ $3.1k | -79% (-0.0456 SOL) |
| 04:49 | [Pump](https://trade.padre.gg/trade/solana/6EvkkC3nhgq2ncb784X8n7nNvgZZh81ovhcMcjm3pump) | BUY NOW | failed: ticker already ran 14x before (not OG); dev wallet | $33.3k | 04:51 50% out at +50% @ $49.9k; 04:57 gap through stop @ $29.1k | +13% (+0.0078 SOL) |
| 04:44 | [HOE](https://trade.padre.gg/trade/solana/DfUc2vaTh3nD6ybA2nNhyjWaSckwsPgVG4oT5dRfpump) | BUY NOW | failed: 4 wallets bought in the launch block (bundle); tic | $13.5k | 04:45 gap through stop @ $9.2k | -35% (-0.0205 SOL) |
| 02:25 | [TRUNKS](https://trade.padre.gg/trade/solana/C44cYWmcsbyt8H9BFFuw9qqwNpncBvw6PvZRLmcNpump) | BUY NOW | failed: already dumped 51% from its high in the last 15 mi | $5.4k | 02:30 stop @ $4.3k | -23% (-0.0144 SOL) |
| 02:25 | [Pepe](https://trade.padre.gg/trade/solana/HcmKjHJPBkiv7wsUh7UGXUMHduVsmz5SaGuoWTPhpump) | BUY NOW | failed: 7 wallets bought in the launch block (bundle); fir | $17.9k | 02:26 gap through stop @ $6.5k | -65% (-0.0400 SOL) |
| 01:19 | [hold](https://trade.padre.gg/trade/solana/Dtw3v6x4mXhW6YdVcUGGq8votFeEmVLn28Bxu9Zipump) | BUY NOW | failed: already dumped 52% from its high in the last 15 mi | $9.2k | 01:20 stop @ $7.3k | -23% (-0.0146 SOL) |
| 01:15 | [Cortex](https://trade.padre.gg/trade/solana/DJHWUFV5tf89wWiMAxB7MJ7wHsHF1xVw79infKEpFAeD) | BUY NOW | failed: 10 wallets bought in the launch block (bundle); on | $4.8k | 01:18 break-even stop @ $4.5k | -11% (-0.0066 SOL) |
| 01:07 | [hold](https://trade.padre.gg/trade/solana/GLZHEBXcN7gzLcCE3zpEfr7jYUpDchhoMoa1fypPpump) | BUY NOW | ok | $15.4k | 01:08 stop @ $12.3k | -23% (-0.0148 SOL) |
| 00:59 | [MONKEYS](https://trade.padre.gg/trade/solana/4qV9A898Qmg25JPCFGDepLXpLfWuu6KZmXHK1zgHpump) | BUY NOW | ok | $9.1k | 01:00 gap through stop @ $6.2k | -34% (-0.0220 SOL) |
| 00:39 | [OPTIMUS](https://trade.padre.gg/trade/solana/HxEo4VPq7HGd77bkd2fsV88KXsGHPHg29XPAvcvZpump) | BUY NOW | failed: only 50 holders; ticker already ran 3x before (not | $12.0k | 00:40 gap through stop @ $3.5k | -73% (-0.0484 SOL) |
| 00:23 | [FEELESS](https://trade.padre.gg/trade/solana/77h1bNGjRzyV8xgm7XUdThM2b137TqCzsxq8mCbMpump) | BUY NOW | failed: already dumped 58% from its high in the last 15 mi | $6.2k | 00:24 stop @ $5.0k | -23% (-0.0158 SOL) |
| 23:07 | [PQC](https://trade.padre.gg/trade/solana/5azVaiy8TRVz86wigQjAD36da6EPArYHhbygm7VjNGeV) | BUY NOW | failed: already dumped 65% from its high in the last 15 mi | $5.2k | 23:08 gap through stop @ $2.3k | -59% (-0.0407 SOL) |
| 22:37 | [Brat](https://trade.padre.gg/trade/solana/AdVAbT8YWwwgpXSBZBk5aef1QwKC7wmtoGpD6VpYpump) | BUY NOW | failed: bundle/first-buyer wallets still hold 5% (Terminal | $5.2k | 22:57 stop @ $4.1k | -23% (-0.0165 SOL) |
| 22:32 | [Archive ](https://trade.padre.gg/trade/solana/7p3PwAaLg61szQfu3s4SepduVFXFAPNLjWXpUZzFpump) | BUY NOW | failed: 9 wallets bought in the launch block (bundle); fir | $14.6k | 22:33 stop @ $11.7k | -23% (-0.0167 SOL) |
| 22:03 | [chat](https://trade.padre.gg/trade/solana/3cwGDQeqPCUDYEKQrCpJN7MvTQC24ZE9uxfVKqK9pump) | BUY NOW | failed: fell 43% while being checked; already dumped 51% f | $5.9k | 22:05 stop @ $4.7k | -23% (-0.0169 SOL) |
| 21:55 | [Jessy](https://trade.padre.gg/trade/solana/6ejcswpnVFPGVnupLFxLLCSWYgKRHBr8xAZSAAW6pump) | BUY NOW | failed: 10 wallets bought in the launch block (bundle); fi | $9.4k | 21:57 stop @ $7.5k | -23% (-0.0171 SOL) |
| 21:12 | [WINSTON](https://trade.padre.gg/trade/solana/45Q9Tbe6wu9atJrY8F1FVj14yugQHXtptFVH711eXvkx) | BUY NOW | failed: already dumped 53% from its high in the last 15 mi | $4.0k | 21:13 50% out at +50% @ $6.0k; 21:14 target 2x @ $8.0k | +68% (+0.0477 SOL) |
| 21:01 | [Pineapple](https://trade.padre.gg/trade/solana/EnvgNkJwKFY2FGXsQmyA9RHYdUynAseJRRqnBT3Mpump) | BUY NOW | failed: only 21 holders; dev wallet has 1000+ transactions | $4.9k | 21:02 50% out at +50% @ $7.3k; 21:08 target 2x @ $9.7k | +68% (+0.0461 SOL) |
| 20:41 | [FullBall](https://trade.padre.gg/trade/solana/E3JXtcuNF2Pd2UVgfYMZqJo78v72v5PsKyvaUHt9pump) | BUY NOW | failed: dev wallet has 1000+ transactions (serial launcher | $6.1k | 20:43 break-even stop @ $6.1k | -4% (-0.0029 SOL) |
| 20:34 | [DREAM](https://trade.padre.gg/trade/solana/D4arhKPx8DcS8LA6GPSmCp1tJ3rMMkinvah3KH6spump) | BUY NOW | failed: ticker already ran 5x before (not OG) | $11.6k | 20:36 stop @ $9.3k | -23% (-0.0162 SOL) |
| 20:25 | [Toffee](https://trade.padre.gg/trade/solana/61dxQzG3Ghk3bRCsxs17FW3aYCVfhwTKK1ehXwdWVV5T) | BUY NOW | ok | $5.1k | 20:26 gap through stop @ $3.3k | -38% (-0.0271 SOL) |
| 19:54 | [BC](https://trade.padre.gg/trade/solana/A5sAyUzrUj57ugfzarbj4M9DpeGzbPfvFwF8zy24pump) | BUY NOW | failed: 3 tracked KOL wallets in it (Idontpaytaxes, PattyI | $5.2k | 19:55 50% out at +50% @ $7.9k; 19:56 break-even stop @ $5.2k | +20% (+0.0137 SOL) |
| 18:46 | [FORTPAD](https://trade.padre.gg/trade/solana/6pa4rrbMg7DwnzCWZVi2QNkCf1eDwxjWaB84E74ypump) | BUY NOW | failed: 4 wallets bought in the launch block (bundle); fir | $7.2k | 18:47 stop @ $5.7k | -23% (-0.0171 SOL) |
| 18:41 | [Shilled](https://trade.padre.gg/trade/solana/9bMDDWZiF7VWEBxiwjaZiCLFhfH5RGQ2B5N2W47Ppump) | BUY NOW | failed: dev wallet has 1000+ transactions (serial launcher | $11.2k | 18:42 gap through stop @ $4.8k | -59% (-0.0430 SOL) |
| 18:28 | [Alon](https://trade.padre.gg/trade/solana/3FvPSy9JionXbmVJq3cUJo9BRcEDz9U5vgFJeS52pump) | BUY NOW | failed: ticker already ran 8x before (not OG) | $17.5k | 18:29 stop @ $14.0k | -23% (-0.0173 SOL) |
| 18:16 | [FAIRHOUSE](https://trade.padre.gg/trade/solana/CcXQjeAmnBuiGJBaWwvUeEb64NuPnkH9thuHWR2YefHA) | BUY NOW | failed: first buyers took 21% of supply (snipe/bundle); de | $10.4k | 18:17 gap through stop @ $2.2k | -80% (-0.0615 SOL) |
| 18:12 | [Antisocial](https://trade.padre.gg/trade/solana/CmfpcXKdJfKrHo7ZsyjHz9x4V8iwwiiw7vANqFyupump) | BUY NOW | failed: dev wallet has 1000+ transactions (serial launcher | $14.0k | 18:14 break-even stop @ $14.0k | -4% (-0.0033 SOL) |
| 17:54 | [ANIMAL](https://trade.padre.gg/trade/solana/GjnkTkki55i5cYrMT1g6u525n8Fm8sevMpNj9rC11Dn6) | BUY NOW | failed: dev wallet has 1000+ transactions (serial launcher | $7.9k | 17:56 50% out at +50% @ $11.9k; 17:57 break-even stop @ $7.9k | +20% (+0.0156 SOL) |
| 17:50 | [McFlurry](https://trade.padre.gg/trade/solana/ALm6Zj57W6MTQB3DzcdkFD1rdRVHsp7vDfAY7Xs7WwNu) | BUY NOW | failed: dev wallet has 1000+ transactions (serial launcher | $11.1k | 17:51 stop @ $8.9k | -23% (-0.0186 SOL) |
| 17:50 | [PQC](https://trade.padre.gg/trade/solana/AYDbu4oEVpw4m4anwHaK4ybdzC9cnb9tznsKiZkN23QU) | BUY NOW | failed: ticker already ran 2x before (not OG) | $29.6k | 17:51 gap through stop @ $13.5k | -56% (-0.0449 SOL) |
| 17:09 | [WIC](https://trade.padre.gg/trade/solana/SUjkdMrMuWBDymt5K58sqRBQzdxmnHdJQmsnQwa52ZR) | BUY NOW | failed: dev wallet has 1000+ transactions (serial launcher | $5.3k | 17:24 50% out at +50% @ $8.0k; 17:32 target 2x @ $10.7k | +68% (+0.0519 SOL) |
| 17:00 | [SI](https://trade.padre.gg/trade/solana/5HGD1W7Z5kShfbdCwuzxwaYz2eBAyKp9A5L8LxNHnU3Z) | BUY NOW | failed: dev wallet has 1000+ transactions (serial launcher | $3.4k | 17:08 break-even stop @ $3.4k | -4% (-0.0032 SOL) |
| 16:51 | [chris](https://trade.padre.gg/trade/solana/GGzVw3jEZPiyeNDfkCa3rjKm2zU4AXSdifFTcrANYBka) | BUY NOW | failed: dev wallet has 1000+ transactions (serial launcher | $5.1k | 16:58 stop @ $4.1k | -23% (-0.0182 SOL) |
| 16:30 | [Nothing](https://trade.padre.gg/trade/solana/476v6bpad6TLSUz2hRh1pWRnpx5f9sKCXxH7MRbzpump) | BUY NOW | failed: ticker already ran 2x before (not OG) | $13.2k | 16:34 50% out at +50% @ $19.8k; 16:54 break-even stop @ $13.2k | +20% (+0.0151 SOL) |

Lessons: 18:20 2 rug gaps on coins that failed the funding/launch check → only fully-checked coins from now on; 18:32 BUY NOW lost 3 in a row → switched off for 2 hours; 18:51 5 losses in a row → 1-hour pause; 20:46 BUY NOW lost 3 in a row → switched off for 2 hours; 23:01 BUY NOW lost 3 in a row → switched off for 2 hours; 23:10 5 losses in a row → 1-hour pause; 01:02 BUY NOW lost 3 in a row → switched off for 2 hours; 01:20 5 losses in a row → 1-hour pause; 02:26 balance down 20% → 2-hour cool-off, then continue; 04:46 BUY NOW lost 3 in a row → switched off for 2 hours; 06:29 5 losses in a row → 1-hour pause; 07:44 BUY NOW lost 3 in a row → switched off for 2 hours; 08:19 5 losses in a row → 1-hour pause; 09:51 BUY NOW lost 3 in a row → switched off for 2 hours; 10:46 5 losses in a row → 1-hour pause; 12:52 BUY NOW lost 3 in a row → switched off for 2 hours; 13:31 5 losses in a row → 1-hour pause; 14:37 5 losses in a row → 1-hour pause; 16:15 BUY NOW lost 3 in a row → switched off for 2 hours; 17:03 5 losses in a row → 1-hour pause; 18:40 BUY NOW lost 3 in a row → switched off for 2 hours; 19:07 5 losses in a row → 1-hour pause; 21:06 BUY NOW lost 3 in a row → switched off for 2 hours; 21:06 5 losses in a row → 1-hour pause; 22:25 5 losses in a row → 1-hour pause; 00:25 BUY NOW lost 3 in a row → switched off for 2 hours; 00:48 5 losses in a row → 1-hour pause; 02:22 5 losses in a row → 1-hour pause; 03:29 BUY NOW lost 3 in a row → switched off for 2 hours; 05:29 BUY NOW lost 3 in a row → switched off for 2 hours; 05:41 5 losses in a row → 1-hour pause; 08:10 BUY NOW lost 3 in a row → switched off for 2 hours; 08:31 5 losses in a row → 1-hour pause; 10:05 5 losses in a row → 1-hour pause; 11:25 BUY NOW lost 3 in a row → switched off for 2 hours; 11:59 5 losses in a row → 1-hour pause

## C Dip entries

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 12:14 | [Social](https://trade.padre.gg/trade/solana/3iRfra5DN9E8ywQZWPfMe9EMG2LntDHUARqkT2Vepump) | FLOOR | failed: 5 wallets bought in the launch block (bundle); DEX | $37.6k | 12:14:41 gap through stop (live) @ $26.9k | -30% (-0.0192 SOL) |
| 09:53 | [GREMLIN](https://trade.padre.gg/trade/solana/5nEcemgJ8Dn9iiCed8wjHoKGw82UNA3tCWZT98YsbnCU) | DIP40 | failed: 4 wallets bought in the launch block (bundle); a h | $21.6k | 09:53:15 stop (live) @ $15.8k | -28% (-0.0184 SOL) |
| 09:24 | [POGE](https://trade.padre.gg/trade/solana/48ArUCptTSf1jtqaLstkFazqv1wMvbxEYAuGm466pump) | DIP40 | failed: only 97 holders; dev wallet has 1000+ transactions | $8.6k | 09:25 break-even stop @ $8.3k | -7% (-0.0046 SOL) |
| 08:47 | [EMBER](https://trade.padre.gg/trade/solana/zjV6ABzHVsGZCXFZqtvizWJB19ubRorXgaLtQGupump) | DIP40 | failed: first buyers took 52% of supply (snipe/bundle); DE | $18.7k | 08:47:34 stop (live) @ $14.0k | -27% (-0.0178 SOL) |
| 07:55 | [Goonberg](https://trade.padre.gg/trade/solana/DitosWZWPwMmWCQahxThPRRc75E3MGw6n4Fe45Cmpump) | FLOOR | ok | $13.0k | 07:55:52 stop (live) @ $9.7k | -27% (-0.0179 SOL) |
| 07:10 | [PIMP](https://trade.padre.gg/trade/solana/ANzBTCwwmyDovDKZfbMvPzpYHyUbLWK8sCAnbKQVpump) | DIP40 | ok | $12.8k | 07:25 50% out at +50% @ $19.2k; 07:44 break-even stop @ $12.4k | +18% (+0.0119 SOL) |
| 05:23 | [jdvanish](https://trade.padre.gg/trade/solana/2NUD1H529kqQZ7iBbYWiZ9s7PX2MGwJ4S5Ds7qQMpump) | FLOOR | failed: already dumped 67% from its high in the last 60 mi | $10.8k | 05:20:44 gap through stop (live) @ $7.1k | -36% (-0.0242 SOL) |
| 04:46 | [Phil](https://trade.padre.gg/trade/solana/Ba1sutp3oAne2EesRNzceSBRKvTca2u2wADPSL52pump) | DIP40 | failed: 4 wallets bought in the launch block (bundle) | $17.9k | 04:46:38 stop (live) @ $13.3k | -28% (-0.0189 SOL) |
| 01:17 | [SMAX](https://trade.padre.gg/trade/solana/HGemHuDtB2DhRyw5hgpqRmL7HfZgFaztq1cYvPx7oiRa) | DIP40 | failed: 9 wallets bought in the launch block (bundle); fir | $10.5k | 01:17:35 stop (live) @ $8.2k | -26% (-0.0177 SOL) |
| 22:30 | [GOAT](https://trade.padre.gg/trade/solana/4L28B7KC4sbepXRWxGMz5qxZhUreDKxQkFmhuxgjpump) | DIP40 | failed: 7 wallets bought in the launch block (bundle); fir | $13.3k | 22:24:42 stop (live) @ $9.9k | -29% (-0.0200 SOL) |
| 20:09 | [BLU](https://trade.padre.gg/trade/solana/bQejNGWj3wZpAd6FWnYv9g17Do87AkzUqKaEwXRpump) | DIP40 | failed: 4 top wallets first used in the same 10 min (walle | $16.7k | 20:18 break-even stop @ $16.2k | -7% (-0.0050 SOL) |
| 18:27 | [EI](https://trade.padre.gg/trade/solana/FDwh8ceSMFgSPWfcTwuKK7bi8sRYzJvvKnZVTmWvtGLc) | FLOOR | failed: already dumped 51% from its high in the last 15 mi | $15.5k | 18:33 break-even stop @ $15.0k | -7% (-0.0050 SOL) |
| 15:21 | [pDOGE](https://trade.padre.gg/trade/solana/C8LRCRwsdyvRk4L18gcsYRPMZcCL6G98dkCCCNGNpump) | DIP40 | failed: already dumped 77% from its high in the last 15 mi | $19.2k | 15:23 stop @ $15.4k | -23% (-0.0167 SOL) |
| 12:00 | [Diego](https://trade.padre.gg/trade/solana/5yyUY1rnhkp78Yefu26z7FDrmHXY6D9NKcn494vEpump) | FLOOR | ok | $19.8k | 12:02 50% out at +50% @ $29.7k; 12:24 break-even stop @ $19.8k | +22% (+0.0155 SOL) |
| 10:55 | [Complain](https://trade.padre.gg/trade/solana/GochX7d6AqNz7kSejtEYEcrSpCjM9kck9wYWFoFFoKSr) | DIP40 | failed: 7 wallets bought in the launch block (bundle); fir | $8.6k | 10:56 stop @ $6.9k | -23% (-0.0167 SOL) |
| 09:26 | [Haruka ](https://trade.padre.gg/trade/solana/DLesGgM3CobABAg8PfVYu94ZPQo16Sq5pKhe4SkGpump) | FLOOR | failed: 9 wallets bought in the launch block (bundle); fir | $15.3k | 09:36 stop @ $12.2k | -22% (-0.0158 SOL) |
| 08:07 | [Infringed](https://trade.padre.gg/trade/solana/FTodUN63X4SGU6AZ5WcR7n4n6CJkvYcSDdQ1eYGpump) | DIP40 | failed: 10 wallets bought in the launch block (bundle); fi | $7.7k | 08:28 stop @ $6.2k | -23% (-0.0171 SOL) |
| 05:16 | [Pump](https://trade.padre.gg/trade/solana/6EvkkC3nhgq2ncb784X8n7nNvgZZh81ovhcMcjm3pump) | FLOOR | failed: ticker already ran 14x before (not OG); dev wallet | $21.6k | 05:16 stop @ $17.3k | -22% (-0.0162 SOL) |
| 04:11 | [SNIBBU](https://trade.padre.gg/trade/solana/CWSh2A7Z5UtZcbtkL2RFpXzBEp3cimxaPX2qCvRopump) | DIP40 | failed: already dumped 56% from its high in the last 15 mi | $15.1k | 04:12 stop @ $12.0k | -23% (-0.0175 SOL) |
| 02:51 | [Pepe](https://trade.padre.gg/trade/solana/HcmKjHJPBkiv7wsUh7UGXUMHduVsmz5SaGuoWTPhpump) | FLOOR | failed: 7 wallets bought in the launch block (bundle); fir | $5.7k | 02:55 stop @ $4.5k | -23% (-0.0177 SOL) |
| 02:11 | [der](https://trade.padre.gg/trade/solana/EhjFw3uP8jiB3iG8v8gdPDPDbRqp8HFPP38qsn1opump) | DIP40 | failed: 6 wallets bought in the launch block (bundle); fir | $13.1k | 02:15 stop @ $10.5k | -23% (-0.0179 SOL) |
| 01:10 | [hold](https://trade.padre.gg/trade/solana/GLZHEBXcN7gzLcCE3zpEfr7jYUpDchhoMoa1fypPpump) | DIP40 | ok | $12.6k | 01:09 stop @ $10.1k | -23% (-0.0181 SOL) |
| 23:17 | [Archive ](https://trade.padre.gg/trade/solana/7p3PwAaLg61szQfu3s4SepduVFXFAPNLjWXpUZzFpump) | DIP40 | failed: 9 wallets bought in the launch block (bundle); fir | $10.3k | 23:27 50% out at +50% @ $15.4k; 23:34 target 2x @ $20.6k | +68% (+0.0505 SOL) |
| 22:18 | [Pineapple](https://trade.padre.gg/trade/solana/EnvgNkJwKFY2FGXsQmyA9RHYdUynAseJRRqnBT3Mpump) | FLOOR | failed: only 21 holders; dev wallet has 1000+ transactions | $11.6k | 22:22 stop @ $9.3k | -22% (-0.0166 SOL) |
| 20:00 | [Strawbaby](https://trade.padre.gg/trade/solana/4Ei1dRTEWSVmS2FA1mCUXQC77mnwTDYPCZ9edtEjpump) | DIP40 | failed: 5 wallets bought in the launch block (bundle); fir | $17.1k | 20:00 break-even stop @ $17.1k | -4% (-0.0032 SOL) |
| 19:37 | [MOG](https://trade.padre.gg/trade/solana/BCt5kFF4kWBwBJq8gQwuHbKExBfWvqsoHn8mzCYcpump) | DIP40 | failed: ticker already ran 2x before (not OG) | $8.4k | 19:38 break-even stop @ $7.8k | -12% (-0.0089 SOL) |
| 16:30 | [Nothing](https://trade.padre.gg/trade/solana/476v6bpad6TLSUz2hRh1pWRnpx5f9sKCXxH7MRbzpump) | DIP40 | failed: ticker already ran 2x before (not OG) | $13.2k | 16:30 stop @ $10.6k | -23% (-0.0181 SOL) |

Lessons: 20:03 DIP40 lost 3 in a row → switched off for 2 hours; 04:12 DIP40 lost 3 in a row → switched off for 2 hours; 05:21 FLOOR lost 3 in a row → switched off for 2 hours; 05:21 5 losses in a row → 1-hour pause; 08:30 DIP40 lost 3 in a row → switched off for 2 hours; 09:36 FLOOR lost 3 in a row → switched off for 2 hours; 11:00 DIP40 lost 3 in a row → switched off for 2 hours; 15:25 DIP40 lost 3 in a row → switched off for 2 hours; 20:19 DIP40 lost 3 in a row → switched off for 2 hours; 22:31 DIP40 lost 3 in a row → switched off for 2 hours; 01:17 DIP40 lost 3 in a row → switched off for 2 hours; 01:17 5 losses in a row → 1-hour pause; 04:46 DIP40 lost 3 in a row → switched off for 2 hours; 07:56 FLOOR lost 3 in a row → switched off for 2 hours; 09:53 DIP40 lost 3 in a row → switched off for 2 hours; 12:14 FLOOR lost 3 in a row → switched off for 2 hours; 12:14 5 losses in a row → 1-hour pause

## E Meta riders

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 00:18 | [OWB](https://trade.padre.gg/trade/solana/Diozcz68PC8wuE7xQ3QvNBYPrgngFtphXdCCvHw2pump) | BUY NOW | ok | $9.2k | 00:20 gap through stop @ $7.6k | -21% (-0.0166 SOL) |
| 04:49 | [Pump](https://trade.padre.gg/trade/solana/6EvkkC3nhgq2ncb784X8n7nNvgZZh81ovhcMcjm3pump) | BUY NOW | failed: ticker already ran 14x before (not OG); dev wallet | $33.3k | 04:51 50% out at +50% @ $49.9k; 04:57 gap through stop @ $29.1k | +14% (+0.0105 SOL) |

Lessons: none yet

## D Bigger size, safe coins (15%)

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 12:19 | [PUPPE](https://trade.padre.gg/trade/solana/FNvGbbjHeyq4KcyQJ3yKiK8jEE7zCk6bnD9T6XseDeTM) | BUY NOW | failed: a holder has 4.3%; dev wallet has 1000+ transactio | $7.2k | 12:19:13 50% out at +50% (live) @ $10.9k; 12:26:14 break-even stop (live) @ $7.0k | +18% (+0.0253 SOL) |
| 11:50 | [CWB](https://trade.padre.gg/trade/solana/296VHMZEdyQUAVCYf2tcjadmpKSWcVLeKc7u2dkcKSUQ) | BUY NOW | ok | $7.1k | 11:53:41 50% out at +50% (live) @ $10.6k; 12:13 break-even stop @ $6.9k | +18% (+0.0273 SOL) |
| 12:05 | [Disaster](https://trade.padre.gg/trade/solana/89yEV9DGGj1FZc5MGXoUMZZrdJf29qwqErev3QM1pump) | BUY NOW | ok | $6.7k | 12:09:11 stop (live) @ $5.1k | -26% (-0.0398 SOL) |
| 12:05 | [JELLYPUMP](https://trade.padre.gg/trade/solana/GJcMybE623AitqthoPWAtjbDfqbvBTbFiD3gUVckpump) | BUY NOW | ok | $7.3k | 12:05:18 gap through stop (live) @ $4.7k | -39% (-0.0589 SOL) |
| 10:45 | [memer](https://trade.padre.gg/trade/solana/Cf6ViLKGnK3EB5kWe2r47buZdhnaU3t97MyATghupump) | BUY NOW | ok | $7.9k | 10:46:31 stop (live) @ $6.1k | -27% (-0.0411 SOL) |
| 10:21 | [Groypmas](https://trade.padre.gg/trade/solana/4VSEXTj7gCSDdN5SBC7ciHC72zRyPvXcVnFVaJpgguto) | BUY NOW | ok | $7.4k | 10:22:03 50% out at +50% (live) @ $11.1k; 10:25:58 break-even stop (live) @ $7.1k | +18% (+0.0270 SOL) |
| 10:03 | [SALO](https://trade.padre.gg/trade/solana/6ZzH75VUHQf8WF2sqymNQGhoPqAFR9Eysq4s8jdDpump) | BUY NOW | failed: DEX paid early / at a low market cap; dev wallet h | $9.6k | 10:04 stop @ $7.5k | -26% (-0.0400 SOL) |
| 09:18 | [Chiw](https://trade.padre.gg/trade/solana/8g1ZZkJ5mETe9ry9XLtN3B6Znf2yxJ4nCwC4XuDwEydP) | BUY NOW | failed: only 81 holders; dev wallet has 1000+ transactions | $12.1k | 09:18:23 gap through stop (live) @ $4.3k | -66% (-0.1146 SOL) |
| 09:12 | [POGE](https://trade.padre.gg/trade/solana/48ArUCptTSf1jtqaLstkFazqv1wMvbxEYAuGm466pump) | BUY NOW | failed: only 97 holders; dev wallet has 1000+ transactions | $7.3k | 09:12:32 50% out at +50% (live) @ $10.9k; 09:14:57 break-even stop (live) @ $6.9k | +17% (+0.0290 SOL) |
| 05:40 | [PUMPCHAN](https://trade.padre.gg/trade/solana/EwwBruKafZWTkWk3fDzn59Umr9ftFqLYj7NStZP1pump) | BUY NOW | failed: RugCheck danger: Creator history of rugged tokens; | $9.6k | 05:41 gap through stop @ $3.9k | -61% (-0.1140 SOL) |
| 05:23 | [SOCIAL](https://trade.padre.gg/trade/solana/Hg2aQHDgdbWJM86c6A4EtQiknWe1FMAiUTDeF25Apump) | BUY NOW | failed: only 91 holders; dev wallet has 1000+ transactions | $7.4k | 05:27 break-even stop @ $7.2k | -7% (-0.0131 SOL) |
| 00:23 | [Eoughh](https://trade.padre.gg/trade/solana/6fnh2KJHZjFBDv2em3aHbBrrmh2Wth2UmyjAKEs2zZdx) | BUY NOW | failed: only 57 holders; dev wallet has 1000+ transactions | $8.2k | 00:24 stop @ $6.3k | -26% (-0.0501 SOL) |
| 00:18 | [OWB](https://trade.padre.gg/trade/solana/Diozcz68PC8wuE7xQ3QvNBYPrgngFtphXdCCvHw2pump) | BUY NOW | ok | $9.2k | 00:20 gap through stop @ $7.6k | -21% (-0.0429 SOL) |
| 00:01 | [CHANGS](https://trade.padre.gg/trade/solana/D3GqhjRGMcfpuLySqCHULsajDqe6JvVA5ZA8xx8gpump) | BUY NOW | failed: only 35 holders; dev wallet has 1000+ transactions | $5.3k | 00:09 stop @ $4.1k | -26% (-0.0537 SOL) |
| 21:00 | [Rip Alfred](https://trade.padre.gg/trade/solana/3A5e21bvjuaj67QP4mBHxzxcvJQKVuY3jDyAVQuw1TtA) | BUY NOW | ok | $4.7k | 21:11 stop @ $3.6k | -26% (-0.0564 SOL) |
| 21:00 | [NotThisAgain](https://trade.padre.gg/trade/solana/3wxV9pxXYHEh2Do7SaaRm3V9e7aMQzQJusuCfBTupump) | BUY NOW | failed: only 43 holders; dev wallet has 1000+ transactions | $13.1k | 21:02 break-even stop @ $12.7k | -7% (-0.0153 SOL) |
| 19:20 | [PC](https://trade.padre.gg/trade/solana/2pYSKyKmMxZhiWixvpxUVBMautK3Pg7v86xQUBospump) | BUY NOW | failed: RugCheck danger: Creator history of rugged tokens; | $5.1k | 19:22 50% out at +50% @ $7.7k; 20:21 time stop 60 min @ $6.9k | +36% (+0.0775 SOL) |
| 19:25 | [lucia](https://trade.padre.gg/trade/solana/AxfZzeViBYrkvNKAB29xRjidyK9n4o3AEwYEDyqBpump) | BUY NOW | failed: a holder has 4.2%; dev wallet has 1000+ transactio | $6.3k | 19:27 break-even stop @ $6.1k | -7% (-0.0148 SOL) |
| 18:32 | [ERGO](https://trade.padre.gg/trade/solana/GGYAdqDm1HrTmcYyyn1EQm9hiCDFJsJmnyQdMzKd2vz7) | BUY NOW | failed: only 36 holders; dev wallet has 1000+ transactions | $6.2k | 19:24 break-even stop @ $6.0k | -7% (-0.0148 SOL) |
| 16:29 | [GOD](https://trade.padre.gg/trade/solana/6ohgDzd8qqnrC54u2i1M5whh1iw3JQUpocSkVtmya6WY) | BUY NOW | failed: only 43 holders; dev wallet has 1000+ transactions | $4.6k | 17:35 time stop 60 min (no trades since) @ $4.6k | -5% (-0.0099 SOL) |
| 16:09 | [AIR](https://trade.padre.gg/trade/solana/DYWXvXvT238dwWZmwRjwVNBdNnMgbWjsqrqzQgck8Gqk) | BUY NOW | failed: ticker already ran 3x before (not OG); dev wallet  | $6.7k | 16:11 gap through stop @ $3.8k | -46% (-0.1060 SOL) |

Lessons: 19:26 BUY NOW lost 3 in a row → switched off for 2 hours; 00:11 BUY NOW lost 3 in a row → switched off for 2 hours; 00:25 5 losses in a row → 1-hour pause; 05:29 BUY NOW lost 3 in a row → switched off for 2 hours; 05:41 2 rug gaps on coins that failed the funding/launch check → only fully-checked coins from now on; 05:41 balance down 20% → 2-hour cool-off, then continue; 12:09 BUY NOW lost 3 in a row → switched off for 2 hours

## F Breakout entries

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 11:30 | [Social](https://trade.padre.gg/trade/solana/3iRfra5DN9E8ywQZWPfMe9EMG2LntDHUARqkT2Vepump) | BREAKOUT | failed: 5 wallets bought in the launch block (bundle); DEX | $25.0k | 11:31:15 stop (live) @ $21.2k | -19% (-0.0138 SOL) |
| 09:04 | [GREMLIN](https://trade.padre.gg/trade/solana/5nEcemgJ8Dn9iiCed8wjHoKGw82UNA3tCWZT98YsbnCU) | BREAKOUT | failed: 4 wallets bought in the launch block (bundle); a h | $22.7k | 09:05:45 stop (live) @ $18.3k | -23% (-0.0167 SOL) |
| 05:25 | [TheManager](https://trade.padre.gg/trade/solana/3qPX1JoPmDXvTkfJhGcREDkkLrKKbffwMUS7S4m4pump) | BREAKOUT | failed: already dumped 50% from its high in the last 15 mi | $6.9k | 05:25 stop @ $5.9k | -18% (-0.0137 SOL) |
| 03:56 | [jdvanish](https://trade.padre.gg/trade/solana/2NUD1H529kqQZ7iBbYWiZ9s7PX2MGwJ4S5Ds7qQMpump) | BREAKOUT | failed: 5 wallets bought in the launch block (bundle) | $17.7k | 03:57:12 stop (live) @ $15.1k | -18% (-0.0138 SOL) |
| 02:26 | [PQB](https://trade.padre.gg/trade/solana/4DRZLWWbS3vWma8xF9rnoyD88zh4S2EdFyKJymfyQ9bz) | BREAKOUT | failed: fell 38% while being checked; already dumped 64% f | $4.9k | 02:27:09 stop (live) @ $4.2k | -18% (-0.0139 SOL) |
| 02:12 | [CAN](https://trade.padre.gg/trade/solana/EtzMaomH5GXYsJjpJ2wXTC1BmMkpFfk8Xu8GXBgkpump) | BREAKOUT | failed: fell 39% while being checked | $18.3k | 02:17 trailing stop @ $19.6k | +3% (+0.0021 SOL) |
| 00:54 | [AMCF](https://trade.padre.gg/trade/solana/3FEeoXNPSEGpqxqHR8ZndfnW4PefWqv9sX1mEJFhpump) | BREAKOUT | failed: 9 wallets bought in the launch block (bundle); fir | $10.9k | 00:54:10 trailing stop (live) @ $14.6k | +27% (+0.0206 SOL) |
| 19:33 | [BLU](https://trade.padre.gg/trade/solana/bQejNGWj3wZpAd6FWnYv9g17Do87AkzUqKaEwXRpump) | BREAKOUT | failed: 4 top wallets first used in the same 10 min (walle | $24.3k | 19:32 stop @ $20.8k | -18% (-0.0138 SOL) |
| 19:02 | [ERGO](https://trade.padre.gg/trade/solana/GGYAdqDm1HrTmcYyyn1EQm9hiCDFJsJmnyQdMzKd2vz7) | BREAKOUT | failed: only 36 holders; dev wallet has 1000+ transactions | $8.2k | 19:13 stop @ $7.0k | -18% (-0.0140 SOL) |
| 17:33 | [Hate](https://trade.padre.gg/trade/solana/9GX6dY1buyzEosLYk8X6CzoFExEckYyB6J1SuyKppump) | BREAKOUT | failed: 4 wallets bought in the launch block (bundle); onl | $7.1k | 17:44 stop @ $6.1k | -18% (-0.0141 SOL) |

Lessons: 19:34 BREAKOUT lost 3 in a row → switched off for 2 hours; 05:26 BREAKOUT lost 3 in a row → switched off for 2 hours; 09:07 BREAKOUT lost 3 in a row → switched off for 2 hours; 11:31 BREAKOUT lost 3 in a row → switched off for 2 hours; 11:31 5 losses in a row → 1-hour pause

## G Wait 10 min entries

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 11:31 | [independ](https://trade.padre.gg/trade/solana/51sSQ92rM7cg4RT9sZGrozJG2cUvUrTd1woxSrCsTsCP) | WAIT10 | failed: 4 wallets bought in the launch block (bundle) | $6.4k | 11:32:28 stop (live) @ $5.4k | -18% (-0.0126 SOL) |
| 11:30 | [BUFFETTINU](https://trade.padre.gg/trade/solana/55Hq3Nm3fqUy3GkbqCxWcuUpaFWBqa5LMriXM9D1pump) | WAIT10 | failed: bundle/first-buyer wallets still hold 20% (Termina | $38.8k | 11:30:55 stop (live) @ $31.2k | -22% (-0.0150 SOL) |
| 09:24 | [POGE](https://trade.padre.gg/trade/solana/48ArUCptTSf1jtqaLstkFazqv1wMvbxEYAuGm466pump) | WAIT10 | failed: only 97 holders; dev wallet has 1000+ transactions | $8.5k | 09:24:48 trailing stop (live) @ $8.5k | -4% (-0.0030 SOL) |
| 09:16 | [Ozosnel](https://trade.padre.gg/trade/solana/6rSYawh4wree4ES4WaundHXLztj2szVwPBqeUfjSpump) | WAIT10 | failed: 6 top wallets first used in the same 10 min (walle | $12.6k | 09:20:19 gap through stop (live) @ $4.0k | -69% (-0.0497 SOL) |
| 09:04 | [GREMLIN](https://trade.padre.gg/trade/solana/5nEcemgJ8Dn9iiCed8wjHoKGw82UNA3tCWZT98YsbnCU) | WAIT10 | failed: 4 wallets bought in the launch block (bundle); a h | $22.7k | 09:05:45 stop (live) @ $18.3k | -23% (-0.0164 SOL) |
| 08:14 | [EMBER](https://trade.padre.gg/trade/solana/zjV6ABzHVsGZCXFZqtvizWJB19ubRorXgaLtQGupump) | WAIT10 | failed: first buyers took 52% of supply (snipe/bundle); DE | $15.1k | 08:16:50 trailing stop (live) @ $21.5k | +36% (+0.0258 SOL) |
| 06:04 | [HOLD](https://trade.padre.gg/trade/solana/Ai8AhTWXzEnfVGTPs7hKJoNkVV2PHp9r9qqAdjoupump) | WAIT10 | failed: 5 wallets bought in the launch block (bundle); a h | $37.0k | 06:04:46 stop (live) @ $31.4k | -17% (-0.0124 SOL) |
| 03:04 | [POKE](https://trade.padre.gg/trade/solana/8ZZq9NQjZ1hcte7M4KP1JQLz3MDe1TJTUpwL1T45pump) | WAIT10 | failed: first buyers took 43% of supply (snipe/bundle) | $43.8k | 03:58 time stop 60 min (no trades since) @ $43.2k | -6% (-0.0041 SOL) |
| 03:41 | [LUMI](https://trade.padre.gg/trade/solana/C1JLZJQgaRg6Vc3sBFE45rdjb9vVCvXVK4FcR8Jpump) | WAIT10 | failed: 8 wallets bought in the launch block (bundle); a h | $5.6k | 03:39:09 stop (live) @ $4.8k | -18% (-0.0133 SOL) |
| 00:31 | [Walt](https://trade.padre.gg/trade/solana/GMirABDgFZyAMzYHcv3VMb3rNGCaWa9SHfEak2q5pump) | WAIT10 | failed: 4 wallets bought in the launch block (bundle); onl | $8.3k | 00:26:26 gap through stop (live) @ $5.4k | -38% (-0.0281 SOL) |
| 21:10 | [CRPS](https://trade.padre.gg/trade/solana/G5TVerVBmPA8YwDdhUtRLtGs7H5qt3EqVmURF1Gpump) | WAIT10 | failed: 6 wallets bought in the launch block (bundle); fir | $2.1k | 22:00 time stop 60 min (no trades since) @ $2.1k | -7% (-0.0052 SOL) |
| 21:44 | [OFFCUT](https://trade.padre.gg/trade/solana/Debu7uyAvPXCugLVR9p8UPfhnP3iMiEw63dJJfBNpump) | WAIT10 | failed: bundle/first-buyer wallets still hold 7% (Terminal | $70.9k | 21:44:51 stop (live) @ $60.3k | -17% (-0.0127 SOL) |
| 21:10 | [Rip Alfred](https://trade.padre.gg/trade/solana/3A5e21bvjuaj67QP4mBHxzxcvJQKVuY3jDyAVQuw1TtA) | WAIT10 | ok | $4.7k | 21:04:44 stop (live) @ $4.0k | -18% (-0.0138 SOL) |
| 20:58 | [BLU](https://trade.padre.gg/trade/solana/bQejNGWj3wZpAd6FWnYv9g17Do87AkzUqKaEwXRpump) | WAIT10 | failed: 7 wallets bought in the launch block (bundle); fir | $13.0k | 21:05:59 stop (live) @ $10.9k | -19% (-0.0148 SOL) |
| 20:11 | [Barney](https://trade.padre.gg/trade/solana/pQ6whWZwYzUN3xiArbw7cGjBjkLBPFFY2eEc3Ggpump) | WAIT10 | failed: 6 wallets bought in the launch block (bundle); fir | $16.5k | 20:20 trailing stop @ $23.3k | +36% (+0.0268 SOL) |
| 17:11 | [Hate](https://trade.padre.gg/trade/solana/9GX6dY1buyzEosLYk8X6CzoFExEckYyB6J1SuyKppump) | WAIT10 | failed: 4 wallets bought in the launch block (bundle); onl | $6.7k | 17:48 stop @ $5.7k | -18% (-0.0140 SOL) |
| 17:11 | [GOD](https://trade.padre.gg/trade/solana/6ohgDzd8qqnrC54u2i1M5whh1iw3JQUpocSkVtmya6WY) | WAIT10 | failed: only 43 holders; dev wallet has 1000+ transactions | $4.7k | 17:38 stop @ $4.0k | -18% (-0.0139 SOL) |
| 17:07 | [NOISE](https://trade.padre.gg/trade/solana/9D7F2sHX7pkQ6YewctsWWLXVg8APBgdUg6XAkQunpump) | WAIT10 | failed: 16 wallets bought in the launch block (bundle); fi | $8.9k | 17:07 stop @ $7.6k | -18% (-0.0141 SOL) |

Lessons: 17:50 WAIT10 lost 3 in a row → switched off for 2 hours; 21:45 WAIT10 lost 3 in a row → switched off for 2 hours; 00:31 WAIT10 lost 3 in a row → switched off for 2 hours; 00:31 5 losses in a row → 1-hour pause; 03:41 WAIT10 lost 3 in a row → switched off for 2 hours; 06:04 WAIT10 lost 3 in a row → switched off for 2 hours; 09:25 WAIT10 lost 3 in a row → switched off for 2 hours; 11:31 WAIT10 lost 3 in a row → switched off for 2 hours; 11:32 5 losses in a row → 1-hour pause

## H Migrated, buy at check

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 13:06 | [Buffet](https://trade.padre.gg/trade/solana/HYpYV8FrddgtBo566ehaBPEKjAfkG6j9Tp7pS7nWpump) | BUY NOW | failed: RugCheck danger: Single holder ownership; a holder | $41.6k | 13:07:00 stop (live) @ $32.3k | -24% (-0.0264 SOL) |
| 12:51 | [Warren](https://trade.padre.gg/trade/solana/6M5SrjKM2cbr5NGFW7ymFGVwGhLefEVmtePJd71bpump) | BUY NOW | failed: a holder has 19.7%; top 10 hold 38% | $40.9k | 12:51:11 stop (live) @ $31.8k | -24% (-0.0265 SOL) |
| 12:31 | [SpaceXSI](https://trade.padre.gg/trade/solana/7j1cwBLUbjpANxfXyjfLEnXHSMCqyxm5mLtZSWwCnFkr) | BUY NOW | failed: RugCheck danger: Top 10 holders high ownership; Ru | $32.4k | 12:31:59 stop (live) @ $24.3k | -27% (-0.0298 SOL) |
| 12:19 | [SisCapital](https://trade.padre.gg/trade/solana/nbREQWNLQtwErsBqEuAPxcvE4CkAFbSshrLEicmpump) | BUY NOW | failed: 102 insider-network wallets | $30.1k | 12:20:31 trailing stop (live) @ $42.2k | +37% (+0.0404 SOL) |
| 12:17 | [OpenFile](https://trade.padre.gg/trade/solana/mz8Z8mcL9CbpiVNMW5q2uuMb4woZpq7jEiRX3qepump) | BUY NOW | failed: already dumped 51% from its high in the last 15 mi | $17.1k | 12:17:30 gap through stop (live) @ $8.5k | -51% (-0.0584 SOL) |
| 12:16 | [JOHN](https://trade.padre.gg/trade/solana/BtXaHgwgbMNZuiopvmygaJdAe4YqEMR72B2eNCvppump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $39.1k | 12:16:31 gap through stop (live) @ $27.1k | -32% (-0.0368 SOL) |
| 12:13 | [Warren](https://trade.padre.gg/trade/solana/64B5QmiHeKN3VZEFqTZ1UvLy2eej1rDXRdBVhczupump) | BUY NOW | failed: a holder has 19.1%; top 10 hold 34% | $34.6k | 12:13:32 stop (live) @ $26.8k | -24% (-0.0279 SOL) |
| 11:58 | [SBC](https://trade.padre.gg/trade/solana/3htCqLo5Yj1oRBsyei2jFc1AXB6wswdj9KaSEeeEpump) | BUY NOW | failed: a holder has 11.9%; 101 insider-network wallets | $39.5k | 11:59:22 trailing stop (live) @ $39.5k | -2% (-0.0026 SOL) |
| 11:56 | [BEL-0](https://trade.padre.gg/trade/solana/2X5bmuDhLLgSXVcrsRonVZc4QHTVkiT1g836a3R6TJjw) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $13.6k | 11:57:01 trailing stop (live) @ $17.2k | +24% (+0.0276 SOL) |
| 11:18 | [BUFFETT](https://trade.padre.gg/trade/solana/B41cHYixLD1NJfK8uTFiPXaUKDCkaWoQKEefF5Jrpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $44.1k | 11:31:36 trailing stop (live) @ $65.2k | +44% (+0.0496 SOL) |
| 11:11 | [Obvious](https://trade.padre.gg/trade/solana/FpCthvebU2nzpshhVqtneNT7K6hRummUiNUaYsuTfimj) | BUY NOW | failed: already dumped 84% from its high in the last 15 mi | $7.2k | 11:11:43 gap through stop (live) @ $4.7k | -37% (-0.0417 SOL) |
| 11:11 | [MI](https://trade.padre.gg/trade/solana/7H21fv86vCKmxKzr44HNV9E5XY61UuBWkdBa8arGpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $39.5k | 11:11:35 stop (live) @ $30.7k | -24% (-0.0278 SOL) |
| 10:51 | [BUFFETT](https://trade.padre.gg/trade/solana/6ZCYqoqJw3VwtxGxmZKV3m7c1kqajWZBggQ1fperpump) | BUY NOW | failed: a holder has 10.9%; top 10 hold 31% | $41.6k | 11:02:37 trailing stop (live) @ $58.4k | +37% (+0.0423 SOL) |
| 10:45 | [JELLYKIT](https://trade.padre.gg/trade/solana/6fZGmytn9TRPUwMYAxehRNpbo7AFDsKGT7dsGBpupump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $57.0k | 10:45:29 stop (live) @ $43.2k | -26% (-0.0296 SOL) |
| 10:42 | [FORTFINITE](https://trade.padre.gg/trade/solana/8p9rNCBT1LNLhF6UqTbojJyRB7M56vdJTKgxFwEkpump) | BUY NOW | failed: RugCheck danger: Single holder ownership; a holder | $32.4k | 10:42:57 gap through stop (live) @ $21.5k | -35% (-0.0413 SOL) |
| 10:36 | [MrBeast](https://trade.padre.gg/trade/solana/CN5iy9ygZoPeQ7JDKZ2a8Pr3QNw25EfByEmq6Ydhpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $39.2k | 10:41:50 stop (live) @ $30.4k | -24% (-0.0285 SOL) |
| 10:23 | [SI](https://trade.padre.gg/trade/solana/94pXrLXzX7jMM9WfrySknrcCnYhLa2J8XpPA5S8bpump) | BUY NOW | failed: a holder has 21.4%; top 10 hold 44% | $33.9k | 10:23:42 stop (live) @ $26.3k | -24% (-0.0288 SOL) |
| 08:24 | [VIDA](https://trade.padre.gg/trade/solana/qLqDwUwViL7sM9BrGw4dbfEP6Np8FqBgaU3sKUupump) | BUY NOW | failed: dev holds 79.3%; a holder has 8.7% | $792.44M | 09:59 time stop 90 min (no trades since) @ $769.81M | -5% (-0.0064 SOL) |
| 09:37 | [Warren](https://trade.padre.gg/trade/solana/EoSLXbAEXt4uhe6KF4tf22ur5DTrnPNNyrWiAUaepump) | BUY NOW | failed: a holder has 20.6%; top 10 hold 37% | $33.8k | 09:37:42 stop (live) @ $26.2k | -24% (-0.0293 SOL) |
| 09:31 | [PKTBLOOP](https://trade.padre.gg/trade/solana/5UJsm8oFQ8dfJNpy3Kd52887jhfi27UoPxX1SQKApump) | BUY NOW | failed: 7 insider-network wallets | $34.9k | 09:31:13 stop (live) @ $27.1k | -24% (-0.0296 SOL) |
| 08:58 | [HAKIMI](https://trade.padre.gg/trade/solana/3HR4nE7RzfcCMnHZ22pgA38dXMyzYkAhHTYvbbgVpump) | BUY NOW | failed: a holder has 5.1%; 19 insider-network wallets | $5.0k | 08:58:22 gap through stop (live) @ $1.4k | -74% (-0.0940 SOL) |
| 06:51 | [VIDA](https://trade.padre.gg/trade/solana/K2G3dBx7yaYgTHsXVUrxN8zhF6mrnbpMiBna5m3pump) | BUY NOW | failed: RugCheck danger: Top 10 holders high ownership; Ru | $3.54M | 08:21:56 time stop 90 min (live) @ $6.31M | +73% (+0.0195 SOL) |
| 07:50 | [FOMO](https://trade.padre.gg/trade/solana/ntpEi4eLYi4UWbjvvteg7Scs9BJUFiWR8YMZxg3pump) | BUY NOW | failed: dev holds 11.3%; a holder has 25.8%; top 10 hold 3 | $33.6k | 08:19:48 gap through stop (live) @ $7.0k | -80% (-0.1074 SOL) |
| 07:54 | [Jellykit](https://trade.padre.gg/trade/solana/As3rxG4S3zAfWiKfxdJmZNP2YERkif94yio9MZ7Jpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $26.6k | 07:55:20 trailing stop (live) @ $26.0k | -5% (-0.0061 SOL) |
| 07:54 | [2027](https://trade.padre.gg/trade/solana/J49QhskHdYkE16kJyj7jPDu3X1YezKkF2Jva6F6Mpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $34.0k | 07:54:23 stop (live) @ $26.4k | -24% (-0.0323 SOL) |
| 07:24 | [BUFFETT](https://trade.padre.gg/trade/solana/FVdAybVq8X141qUL2uuq2Xsxt8ibuekjPg3qRbizpump) | BUY NOW | failed: RugCheck danger: Single holder ownership; a holder | $35.4k | 07:51:37 gap through stop (live) @ $31.4k | -13% (-0.0191 SOL) |
| 07:31 | [Warren](https://trade.padre.gg/trade/solana/w6FCHtofEuKEj8hebwRcb4iyrj4JHCbFpCoeSAzpump) | BUY NOW | failed: a holder has 12.0% | $3.10M | 07:31:36 gap through stop (live) @ $828.1k | -74% (-0.1033 SOL) |
| 05:51 | [OTF](https://trade.padre.gg/trade/solana/LYQQaLrnReXWe5eWPb6VoVBFDXE6ipcciEF3LuGpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $127.17M | 07:26 time stop 90 min (no trades since) @ $125.70M | -4% (-0.0011 SOL) |
| 07:24 | [BILL](https://trade.padre.gg/trade/solana/NqivfDoKhGF5nJAcbuDNpLzfLhUEt12CPykcLg4pump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $55.8k | 07:24:12 stop (live) @ $43.3k | -24% (-0.0346 SOL) |
| 07:24 | [Warren](https://trade.padre.gg/trade/solana/E2uoUdsiWEJhpme9GmxY8N2KcdFs3djB1ye4qqyWpump) | BUY NOW | failed: a holder has 19.3%; top 10 hold 34% | $33.2k | 07:24:06 stop (live) @ $25.8k | -24% (-0.0346 SOL) |
| 07:17 | [GTECH](https://trade.padre.gg/trade/solana/71CoU7PbaTVvgznGCdyN7CBmneM6JUVoVodpehMUc1QD) | BUY NOW | failed: a holder has 17.8%; 15 insider-network wallets; on | $41.8k | 07:23:11 trailing stop (live) @ $4.05M | +9349% (+2.3686 SOL) |
| 07:17 | [BUFFET](https://trade.padre.gg/trade/solana/Bf1HoJCgmZf14QgZSxJU7Ex9XNQPnGS9d3wQcxV46eJx) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $6.0k | 07:17:52 gap through stop (live) @ $3.6k | -42% (-0.0105 SOL) |
| 06:51 | [RAWR](https://trade.padre.gg/trade/solana/5Nz48zhrCtbsoUP7GMRmrYgGMm8f8pEZ7CGoAEb6pump) | BUY NOW | failed: a holder has 8.1%; top 10 hold 52%; 13 insider-net | $60.6k | 06:52:41 trailing stop (live) @ $62.6k | +0% (+0.0001 SOL) |
| 06:38 | [BUFFETT](https://trade.padre.gg/trade/solana/8ugjHvBrTLvKsaaQiNWC7U92BkoJiEKKFwNcCNYEpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $37.8k | 06:53:09 gap through stop (live) @ $1.6k | -96% (-0.0256 SOL) |
| 06:01 | [NAIWA](https://trade.padre.gg/trade/solana/547vDzvKbEemKgR6fAzPpy7SJa5boDEeQgV7yNX1pump) | BUY NOW | failed: 9 insider-network wallets | $35.5k | 06:01:12 gap through stop (live) @ $23.9k | -35% (-0.0094 SOL) |
| 05:47 | [GTA6 Coin](https://trade.padre.gg/trade/solana/HYvTA7wD9deqGpGxcwBU6EQ5di4SMZLP1G7Wv9jzpump) | BUY NOW | failed: dev holds 11.5%; a holder has 6.8%; top 10 hold 45 | $33.1k | 05:55:27 trailing stop (live) @ $37.6k | +11% (+0.0028 SOL) |
| 05:34 | [CAN](https://trade.padre.gg/trade/solana/Ar3n9AukJDU46XXXXwFShJnVeVerZqRzNEKpbZ3Spump) | BUY NOW | failed: a holder has 9.8%; top 10 hold 61%; 9 insider-netw | $44.8k | 05:36:57 trailing stop (live) @ $51.4k | +12% (+0.0033 SOL) |
| 05:34 | [BUFFETT](https://trade.padre.gg/trade/solana/BdcHNrT8txZis1QyGpsdWtWhusqrxw1YGaR8cWLYpump) | BUY NOW | failed: RugCheck danger: Single holder ownership; a holder | $48.2k | 05:36:10 gap through stop (live) @ $1.7k | -97% (-0.0273 SOL) |
| 05:33 | [Appix0](https://trade.padre.gg/trade/solana/7wvvpZ25wmaYv24RmwydCW6zw8Zeju8KgEvjh3WVpump) | BUY NOW | failed: a holder has 30.5%; top 10 hold 46% | $31.8k | 05:35:26 trailing stop (live) @ $31.8k | -3% (-0.0008 SOL) |
| 05:23 | [BUFFETT](https://trade.padre.gg/trade/solana/HzJoYBpLAVqJ9waeVZkBgDj9RCKtxd3gDYb1kC5ipump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $33.2k | 05:23:50 gap through stop (live) @ $30.5k | -11% (-0.0031 SOL) |
| 05:23 | [WCENTS](https://trade.padre.gg/trade/solana/BHbunvHezkpydEpuUoaTnq43SCCqxihjbTgpx8Twpump) | BUY NOW | failed: 7 insider-network wallets | $36.1k | 05:23:41 stop (live) @ $28.0k | -25% (-0.0071 SOL) |
| 05:20 | [jdvanish](https://trade.padre.gg/trade/solana/2NUD1H529kqQZ7iBbYWiZ9s7PX2MGwJ4S5Ds7qQMpump) | BUY NOW | failed: already dumped 67% from its high in the last 60 mi | $11.2k | 05:20:44 gap through stop (live) @ $7.1k | -38% (-0.0113 SOL) |
| 05:08 | [Anthropic](https://trade.padre.gg/trade/solana/o1c7E6HooV1XepWtb3H6QeKKrzSjUPpWiso8bJSpump) | BUY NOW | failed: a holder has 32.4%; top 10 hold 36% | $91.7k | 05:08:06 gap through stop (live) @ $0.2k | -100% (-0.0309 SOL) |
| 04:42 | [LAURA](https://trade.padre.gg/trade/solana/7fpujBUuKvTumBnZFBVcf7ppEepaUAde2mbWXhzApump) | BUY NOW | failed: RugCheck danger: Creator history of rugged tokens; | $62.2k | 04:56:10 stop (live) @ $48.3k | -25% (-0.0075 SOL) |
| 04:47 | [BIBBLOOP](https://trade.padre.gg/trade/solana/Gma2G6Uc6ciGzbHPeQLuXakeQv7ZDCpb8bHjU1cKpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $31.0k | 04:49:07 trailing stop (live) @ $30.5k | -4% (-0.0013 SOL) |
| 04:42 | [BUFFETT](https://trade.padre.gg/trade/solana/FUdPXLEE86J6xoppCDgxRrCLgxHzzzGY4QkmK6kCpump) | BUY NOW | failed: dev holds 25.6%; a holder has 4.3% | $309.3k | 04:49:12 trailing stop (live) @ $407.7k | +28% (+0.0087 SOL) |
| 04:30 | [GTA6 Coin](https://trade.padre.gg/trade/solana/Adwf5KGvAtFMfLDrADSfwiXxMzooiPyERUSjCfnFpump) | BUY NOW | failed: a holder has 7.0%; top 10 hold 42% | $32.6k | 04:42:51 trailing stop (live) @ $36.2k | +8% (+0.0027 SOL) |
| 04:27 | [BUFFET](https://trade.padre.gg/trade/solana/7g3TZ21a3SEpnAwaK9f2WaGP82tb6S19EsiqnibEpump) | BUY NOW | failed: dev holds 10.5%; a holder has 6.0%; top 10 hold 36 | $1.4k | 04:30:41 gap through stop (live) @ $0.1k | -95% (-0.0320 SOL) |
| 04:27 | [Slownobi](https://trade.padre.gg/trade/solana/5RVQFt18c7Sh3vHcP6UWQYUVNpjbGqz7CgR8QYkmpump) | BUY NOW | failed: a holder has 9.8%; top 10 hold 61% | $46.6k | 04:27:38 gap through stop (live) @ $33.2k | -31% (-0.0104 SOL) |
| 04:27 | [BUFFETT](https://trade.padre.gg/trade/solana/JB7WczvBPjYVjqUutrjN6f1AFYja7NbrPU9EBhcNpump) | BUY NOW | failed: a holder has 6.6%; top 10 hold 31% | $58.1k | 04:27:22 gap through stop (live) @ $27.3k | -54% (-0.0183 SOL) |
| 04:04 | [RIP.BUFFETT](https://trade.padre.gg/trade/solana/ASieCKyfyH9c3fCBj4RxvvnVeZJx27uNPPzuYwtXpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $37.0k | 04:13:04 trailing stop (live) @ $35.7k | -6% (-0.0022 SOL) |
| 04:04 | [POINTLESS](https://trade.padre.gg/trade/solana/BZ3tMRgBkNaTCD52qLLAd8WFtMUnm7eR3vn5PXJWpump) | BUY NOW | failed: RugCheck danger: Top 10 holders high ownership; Ru | $205.0k | 04:04:53 stop (live) @ $159.1k | -25% (-0.0085 SOL) |
| 04:04 | [GROKTIMUS](https://trade.padre.gg/trade/solana/8ngAPUKPjr9NMn6SoNeKfAg2KspBQYdLRo9Ka5jppump) | BUY NOW | failed: a holder has 16.9%; top 10 hold 34% | $34.2k | 04:04:29 stop (live) @ $26.6k | -25% (-0.0085 SOL) |
| 04:02 | [RAWR](https://trade.padre.gg/trade/solana/8yWEtVUbZoXhnS8azUS6RNVYHDdVcYFUnbzyXrPWpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $22.4k | 04:02:53 stop (live) @ $17.4k | -25% (-0.0091 SOL) |
| 03:50 | [Rockstar](https://trade.padre.gg/trade/solana/BUJ8VsyDhzrzrYJRSJqiSUHVkKUuRxC1HwPdjvFcpump) | BUY NOW | failed: RugCheck danger: Single holder ownership; a holder | $37.0k | 04:02:25 gap through stop (live) @ $1.7k | -96% (-0.0364 SOL) |
| 02:21 | [USOI](https://trade.padre.gg/trade/solana/CdT8W9Ea4xMkEx4d34hAwjs1nPjJ4offzx1Q6u9pump) | BUY NOW | failed: dev holds 5.1% | $170.51M | 03:58 time stop 90 min (no trades since) @ $169.13M | -3% (-0.0014 SOL) |
| 03:56 | [BUFFETT](https://trade.padre.gg/trade/solana/HXPH7bYo9H31x5hp9gvfEB4hyyQLch1HzvpxQ2Bjpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $45.6k | 03:57:34 stop (live) @ $35.1k | -25% (-0.0095 SOL) |
| 03:56 | [WBH](https://trade.padre.gg/trade/solana/CZG867nDcnwTUHcfAgnahdkeaPbkuiiqjZYgWoo1pump) | BUY NOW | failed: 13 insider-network wallets | $41.0k | 03:56:52 stop (live) @ $30.7k | -27% (-0.0103 SOL) |
| 03:37 | [SCRAP](https://trade.padre.gg/trade/solana/BTbP7QckBbsEqnkynYF4BcmAz8CQAnxYsuPHbtXYpump) | BUY NOW | failed: top 10 hold 31% | $76.6k | 03:37:03 gap through stop (live) @ $18.7k | -76% (-0.0302 SOL) |
| 03:06 | [GTA6 Coin](https://trade.padre.gg/trade/solana/9F7uEhGUKp1SALSSJaCZNNQ4HjoTnBjGKE8QqUPRpump) | BUY NOW | failed: a holder has 6.7%; top 10 hold 43% | $35.6k | 03:35:55 trailing stop (live) @ $87.2k | +139% (+0.0513 SOL) |
| 03:06 | [BUFFET](https://trade.padre.gg/trade/solana/8Gk4uEN4gNWmfvgRXaryy2irZ8cRG6ainR7MHd26pump) | BUY NOW | failed: RugCheck danger: Top 10 holders high ownership; Ru | $638.5k | 03:08:59 trailing stop (live) @ $647.7k | -1% (-0.0004 SOL) |
| 02:54 | [R.I.P-Buffett](https://trade.padre.gg/trade/solana/9dAgTkaZueD6FvNebDPSJEzG3dUSLcYLoKUgPKJVpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $34.2k | 02:54:29 stop (live) @ $26.5k | -24% (-0.0092 SOL) |
| 02:47 | [BUFFETT](https://trade.padre.gg/trade/solana/8siGU29CxmFMK3MQxxzaH7s9mPtNgmqApPWtaZK8pump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $41.8k | 02:51:22 stop (live) @ $31.5k | -27% (-0.0102 SOL) |
| 02:46 | [RIPBUFFETT](https://trade.padre.gg/trade/solana/549DGUXFr76wbydVQKYxDFtwVbF4rPwoc12LJBTQsXxP) | BUY NOW | failed: a holder has 15.6%; top 10 hold 39% | $20.5k | 02:46:38 stop (live) @ $14.8k | -30% (-0.0115 SOL) |
| 02:21 | [Gemini](https://trade.padre.gg/trade/solana/AUWMPFA39NqFVSKWSbCvQjRR4iRyRY1vxNZv92wGpump) | BUY NOW | failed: RugCheck danger: Single holder ownership; a holder | $34.1k | 02:34:30 gap through stop (live) @ $1.1k | -97% (-0.0398 SOL) |
| 02:21 | [BUFFETT](https://trade.padre.gg/trade/solana/DsrReqcw22RvPX9c2Z18GSo5dyZC3Z2bB3Syi8pwpump) | BUY NOW | failed: dev holds 11.2%; a holder has 4.9% | $34.8k | 02:21:52 stop (live) @ $27.0k | -24% (-0.0100 SOL) |
| 01:47 | [BUFFETT](https://trade.padre.gg/trade/solana/G5JSfQP1HJHfiY6MZ5FpaJRNPFoJiZ1TayWJjA5Apump) | BUY NOW | failed: dev holds 9.2%; a holder has 4.4%; top 10 hold 42% | $296.8k | 01:52:52 trailing stop (live) @ $418.0k | +37% (+0.0150 SOL) |
| 01:25 | [AMC](https://trade.padre.gg/trade/solana/DbJmoVvR86FwsMFwybAXpWps3pMYrxq4RrckMwvRpump) | BUY NOW | failed: 71 insider-network wallets | $1.8k | 01:27:51 gap through stop (live) @ $0.3k | -85% (-0.0367 SOL) |
| 01:25 | [NVIDIA](https://trade.padre.gg/trade/solana/5nnZ1mRUBpBXGXRqvs2tEd85F42i1mq9ZoCoTf4qpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $35.3k | 01:25:09 stop (live) @ $27.4k | -24% (-0.0105 SOL) |
| 01:25 | [ATH](https://trade.padre.gg/trade/solana/yvDLZL9eDpNV6CBdK13hdBdpNP44ueXEB8bXKxkpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $25.3k | 01:25:09 stop (live) @ $19.4k | -25% (-0.0110 SOL) |
| 01:18 | [Forever](https://trade.padre.gg/trade/solana/E8cEaZfMmAfapcf1dPWYNQkJnuQJY8CVJiKbhiZcpump) | BUY NOW | failed: 8 insider-network wallets | $107.9k | 01:20:15 trailing stop (live) @ $108.2k | -2% (-0.0011 SOL) |
| 01:09 | [RIPBUFFETT](https://trade.padre.gg/trade/solana/EuHxA9qo4svGWaCpZ5c1k1MTNDoYsTyzsNDfwJ5AfrPW) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $50.6k | 01:19:08 gap through stop (live) @ $0.1k | -100% (-0.0511 SOL) |
| 00:48 | [RIPBUFFETT](https://trade.padre.gg/trade/solana/WS2mtbQ2b6xHtTZsVyv4MNDzXYSdxPrEaHKVRf4pump) | BUY NOW | failed: RugCheck danger: Top 10 holders high ownership; Ru | $41.1k | 01:18:34 gap through stop (live) @ $0.4k | -99% (-0.0501 SOL) |
| 01:11 | [ATH](https://trade.padre.gg/trade/solana/62hxsYqbdqpsmSSzBi7itoVQB8HL7r98NMtPg4dpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $26.7k | 01:11:09 gap through stop (live) @ $5.2k | -81% (-0.0415 SOL) |
| 01:11 | [UNCRUSTABLES](https://trade.padre.gg/trade/solana/HuCQrRhgYHAFGzRmJdf4GgqPs2mK7ucS7fkAgQQuxY6s) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $45.1k | 01:11:03 gap through stop (live) @ $32.5k | -30% (-0.0153 SOL) |
| 23:37 | [Warren](https://trade.padre.gg/trade/solana/BrgaRbR4KYUoxPUjLfRd7EF31B2nHrTP6JF3C6Ppump) | BUY NOW | failed: 3986 insider-network wallets | $2.99M | 01:08:00 time stop 90 min (live) @ $6.55M | +114% (+0.0611 SOL) |
| 00:48 | [Gambling](https://trade.padre.gg/trade/solana/9bno4eieuhDsqbi4TtXirFDtqm46UhExXfnQmHispump) | BUY NOW | failed: 58 insider-network wallets | $1.4k | 00:48:54 gap through stop (live) @ $0.1k | -95% (-0.0477 SOL) |
| 00:40 | [XmAss](https://trade.padre.gg/trade/solana/C3JAbNhxgfW2fvLmTubdGTYMHmUmzdQSYW2CFYfUpump) | BUY NOW | failed: a holder has 6.8%; top 10 hold 51% | $134.7k | 00:42:33 trailing stop (live) @ $161.2k | +17% (+0.0084 SOL) |
| 23:05 | [ABR](https://trade.padre.gg/trade/solana/2mxvYeokUmbMCs9oNyT6NYnBmAm1UYAfzG6Hc2Ngpump) | BUY NOW | failed: dev holds 79.3%; a holder has 20.3%; only 20 holde | $106.19M | 00:41 time stop 90 min (no trades since) @ $104.83M | -4% (-0.0024 SOL) |
| 22:57 | [VIDA](https://trade.padre.gg/trade/solana/NoXiSeTAac693ZL4rWuMjD6Aqhwe71fMLsSARcTpump) | BUY NOW | failed: a holder has 12.5% | $2.76M | 00:27:40 time stop 90 min (live) @ $4.58M | +62% (+0.0387 SOL) |
| 00:21 | [IFO](https://trade.padre.gg/trade/solana/AH5cEJyA4EqGXjSN6HqHengGYfhjDz74Zvos54Atpump) | BUY NOW | failed: a holder has 10.2%; top 10 hold 65%; 10 insider-ne | $27.0k | 00:25:52 trailing stop (live) @ $43.4k | +57% (+0.0282 SOL) |
| 00:23 | [CatBoy](https://trade.padre.gg/trade/solana/7u5N2a6aRjL3EpmvFp5LL7dNBHqeC6EAhZ6MMsUspump) | BUY NOW | failed: dev holds 73.6%; a holder has 4.0% | $341.4k | 00:23:10 gap through stop (live) @ $174.2k | -50% (-0.0240 SOL) |
| 00:23 | [NLM](https://trade.padre.gg/trade/solana/7QhD3EiUHXHwBMBFJzXg8hT6hn4BHEVHxrWcUSyNpump) | BUY NOW | failed: a holder has 6.5%; 76 insider-network wallets | $65.8k | 00:23:10 trailing stop (live) @ $75.7k | +12% (+0.0058 SOL) |
| 00:21 | [NLM](https://trade.padre.gg/trade/solana/CpyMdaFjzP3oJfQnAnTAjXtcAwB85FppZwqCb8nBpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $33.9k | 00:21:15 stop (live) @ $26.3k | -24% (-0.0121 SOL) |
| 00:21 | [RIPBUFFETT](https://trade.padre.gg/trade/solana/uRRFj3oxkRD5HHq6Bu9y47PBw2FD5uAfZqKmWXwpump) | BUY NOW | failed: dev holds 12.8%; a holder has 13.9%; top 10 hold 3 | $19.8k | 00:21:16 stop (live) @ $14.7k | -28% (-0.0136 SOL) |
| 00:21 | [R.I.P-Buffett](https://trade.padre.gg/trade/solana/B9eCGgKjkoK97tPKiuTeoYzLDuUz6oeqBVFLheECpump) | BUY NOW | failed: a holder has 5.6%; top 10 hold 34% | $33.1k | 00:21:14 stop (live) @ $25.6k | -24% (-0.0121 SOL) |
| 00:18 | [GROKIA](https://trade.padre.gg/trade/solana/J52GVyKvp7gyDnuxeg5N1MQozzYTEGRA3UcfTWhkpump) | BUY NOW | failed: dev holds 10.1% | $20.5k | 00:19:20 trailing stop (live) @ $37.3k | +78% (+0.0373 SOL) |
| 00:09 | [BUFFETT](https://trade.padre.gg/trade/solana/FofZKxGv2bhNkzsaP6BWz4tv9FztPCcWaspZdSWBpump) | BUY NOW | failed: top 10 hold 32% | $281.6k | 00:10:47 trailing stop (live) @ $300.8k | +4% (+0.0020 SOL) |
| 00:03 | [GLUMLOT](https://trade.padre.gg/trade/solana/9Mq4jPPodyoWkedVXc37CNSx2sk64pte3E1bhrXepump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $38.0k | 00:03:36 gap through stop (live) @ $15.1k | -61% (-0.0301 SOL) |
| 00:01 | [Astrid](https://trade.padre.gg/trade/solana/BbSvse8v2QD5L1FA4hwNjzUuzR35f88cn182q6H6pump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $178.9k | 00:01:31 stop (live) @ $138.8k | -24% (-0.0121 SOL) |
| 23:38 | [GTA6 Coin](https://trade.padre.gg/trade/solana/9vTKTZaBXuJa7gYqdtsmmQVVLEKKRfk48pQVfcRdpump) | BUY NOW | failed: dev holds 10.3%; a holder has 7.3%; top 10 hold 42 | $32.1k | 23:41:22 stop (live) @ $24.9k | -24% (-0.0128 SOL) |
| 23:39 | [WARREN](https://trade.padre.gg/trade/solana/Fz9yqAjcQCszJMdiit8V9dMgaRod8R8KHaadeUXKpump) | BUY NOW | failed: already dumped 90% from its high in the last 15 mi | $12.5k | 23:39:21 gap through stop (live) @ $1.7k | -87% (-0.0459 SOL) |
| 23:38 | [DREAMER](https://trade.padre.gg/trade/solana/CrPUiY4SY6QeNJV82jJ7qCfD8huhko4p97BnM4Djpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $52.8k | 23:38:05 gap through stop (live) @ $36.8k | -32% (-0.0172 SOL) |
| 23:36 | [BUFFETT](https://trade.padre.gg/trade/solana/3KoXQ9utKEH1VF74H31VKL5cdmxBopqFStjKNvyFpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $17.2k | 23:37:06 gap through stop (live) @ $11.4k | -35% (-0.0197 SOL) |
| 23:36 | [BUFFET](https://trade.padre.gg/trade/solana/AjksovuWbHXwknSqGfqoMF3ZRHnkawJEpkB2UspWpump) | BUY NOW | failed: 15 insider-network wallets | $14.3k | 23:37:04 gap through stop (live) @ $10.0k | -32% (-0.0180 SOL) |
| 23:36 | [GOAT](https://trade.padre.gg/trade/solana/GdjQjR26MpTGxfpMa97RdG7WifB1yS22UVCk2DrGpump) | BUY NOW | failed: 66 insider-network wallets | $39.2k | 23:36:53 stop (live) @ $30.4k | -24% (-0.0138 SOL) |
| 23:36 | [GROKIA](https://trade.padre.gg/trade/solana/BV3B87Qp1xg4qV6haTtXxLUmMEoCjrQDjZN8u1Vfpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $40.6k | 23:36:52 stop (live) @ $31.5k | -24% (-0.0138 SOL) |
| 23:35 | [BUFFETT](https://trade.padre.gg/trade/solana/9XbasU5Apx3JC4LnPfaoRMtS1u5JPS5Wj8NgY9exuZkX) | BUY NOW | failed: RugCheck danger: Low Liquidity; 12 insider-network | $4.4k | 23:35:50 stop (live) @ $3.2k | -28% (-0.0159 SOL) |
| 23:05 | [MUSKRACK](https://trade.padre.gg/trade/solana/4peJekWi15PHZdQPA4svHvvCcS3k9nGJN3r9TPB2pump) | BUY NOW | failed: a holder has 26.6%; top 10 hold 44% | $51.9k | 23:15:52 stop (live) @ $40.3k | -24% (-0.0157 SOL) |
| 23:05 | [PUMPCEMBER](https://trade.padre.gg/trade/solana/8ixLXGPxYTQMn8R1M3MXP2WgC2im7UpFkESekLampump) | BUY NOW | failed: bundle/first-buyer wallets still hold 12% (Termina | $1.4k | 23:13:48 gap through stop (live) @ $0.1k | -94% (-0.0607 SOL) |
| 22:31 | [Reggie](https://trade.padre.gg/trade/solana/D8CXZTqwg4cBJsN4wHBhHwNuv2d4p14dTNMGYoJipump) | BUY NOW | failed: 56 insider-network wallets | $1.5k | 23:13:28 gap through stop (live) @ $0.1k | -95% (-0.0654 SOL) |
| 22:57 | [GTA 7 VII](https://trade.padre.gg/trade/solana/EGEbNegbHAz71PbxQXVJMQErDme56VNerWYGG5ipump) | BUY NOW | failed: RugCheck danger: Top 10 holders high ownership; Ru | $17.6k | 22:58:17 trailing stop (live) @ $30.5k | +69% (+0.0433 SOL) |
| 22:43 | [fomo](https://trade.padre.gg/trade/solana/EJS9MtPTos4Jqf3kuRBWByFysDfTEQNsTGqc7jDM2H3y) | BUY NOW | failed: RugCheck danger: Top 10 holders high ownership; Ru | $49.7k | 22:47:07 gap through stop (live) @ $0.8k | -99% (-0.0651 SOL) |
| 22:43 | [FOMOGUY](https://trade.padre.gg/trade/solana/4vNoLadRJE6H9nedMGwWjiB31EqAfPqo4sVwbBLzpump) | BUY NOW | failed: a holder has 4.4%; 70 insider-network wallets | $44.3k | 22:45:49 trailing stop (live) @ $43.2k | -5% (-0.0032 SOL) |
| 22:31 | [TOAST](https://trade.padre.gg/trade/solana/9HSQbRzY1ET5uBcG1rCZG9qCTQPVEmVewgGNR227pump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $1.4k | 22:32:57 gap through stop (live) @ $0.1k | -93% (-0.0646 SOL) |
| 22:17 | [CHANG](https://trade.padre.gg/trade/solana/F8BBAk9WX3X2UM9u9Nm1nQotCkiSKcaHjmqf4HKCpump) | BUY NOW | failed: 19 insider-network wallets | $21.9k | 22:17:59 gap through stop (live) @ $15.1k | -33% (-0.0232 SOL) |
| 21:48 | [coded](https://trade.padre.gg/trade/solana/AGA3r7vh3jsWUCdQWukk9brEj7N9uEZ68W6sxRfxpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $48.4k | 21:50:00 gap through stop (live) @ $1.6k | -97% (-0.0716 SOL) |
| 21:47 | [Pikachu](https://trade.padre.gg/trade/solana/XU4fxTeiXpP6UkqXra1UpCNhYxHuDvLyD8U8yStpump) | BUY NOW | failed: 60 insider-network wallets | $64.0k | 21:47:47 stop (live) @ $49.7k | -24% (-0.0182 SOL) |
| 21:40 | [cleudia](https://trade.padre.gg/trade/solana/7Rp6tjXN3ts73uvXDPukgQANs4K6teq1HEYAfxSypump) | BUY NOW | failed: RugCheck danger: Top 10 holders high ownership; Ru | $298.7k | 21:40:03 gap through stop (live) @ $97.5k | -68% (-0.0528 SOL) |
| 21:15 | [cleudia](https://trade.padre.gg/trade/solana/Ae6JrYrF6urAJbTEKpDaQTY9jqrfhmdVtvNAyMhWpump) | BUY NOW | failed: a holder has 4.1%; top 10 hold 37% | $103.2k | 21:16:32 gap through stop (live) @ $127.0k | +20% (+0.0154 SOL) |
| 21:11 | [FSG](https://trade.padre.gg/trade/solana/EajySrRw5GCfRCRVPdPQDPXhfvsF3XeTegnQtBDMpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $49.5k | 21:11:42 gap through stop (live) @ $31.5k | -38% (-0.0297 SOL) |
| 21:05 | [GROKTIMUS](https://trade.padre.gg/trade/solana/B8Tx7wxj466Y4bCJFiEc5JixuCByKuLkRrJrjm1fpump) | BUY NOW | failed: a holder has 7.3%; top 10 hold 59%; 11 insider-net | $54.5k | 21:10:43 stop (live) @ $42.3k | -24% (-0.0195 SOL) |
| 21:05 | [$BROKE](https://trade.padre.gg/trade/solana/CR7qZaHhkUgNF5hi6is2mbNFRg5AiunGeF4NVcxdpump) | BUY NOW | failed: a holder has 12.3%; top 10 hold 34% | $28.6k | 21:05:28 stop (live) @ $21.0k | -28% (-0.0227 SOL) |
| 21:05 | [SHEEP](https://trade.padre.gg/trade/solana/GKnRLKTbkh4Y3jSSqZK5ng61Xh6piu912G1TjFWmpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $135.3k | 21:05:27 trailing stop (live) @ $133.5k | -4% (-0.0030 SOL) |
| 20:52 | [EMMA](https://trade.padre.gg/trade/solana/CkbVwbWc1GqFoaVpxopq1z3bQwy96m2G7AwEY7YUpump) | BUY NOW | failed: a holder has 8.2%; top 10 hold 73%; 11 insider-net | $32.1k | 20:52:26 stop (live) @ $23.3k | -29% (-0.0244 SOL) |
| 20:39 | [DI](https://trade.padre.gg/trade/solana/FA2cSNtL4W3dgbWK6NXuVzwJAtfNdRJnPEX5BFznpump) | BUY NOW | failed: a holder has 4.2%; 2522 insider-network wallets | $7.8k | 20:52:34 gap through stop (live) @ $4.2k | -48% (-0.0401 SOL) |
| 20:13 | [Bungus](https://trade.padre.gg/trade/solana/GWuKuEy3QnimWaaLczxcVREJ3TBCTwSqSAXaTd5upump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $17.2k | 20:14 stop @ $13.3k | -24% (-0.0205 SOL) |
| 19:51 | [charity](https://trade.padre.gg/trade/solana/8qe7mX3Dt9ZdYe4NrizF9s6bvpVj2CDJ9N9FZGdXpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $58.9k | 19:54 trailing stop @ $136.1k | +126% (+0.0985 SOL) |
| 19:50 | [Kota](https://trade.padre.gg/trade/solana/5eLRxKKf6hC2udXW7xoKrxtNfEQqxy2Ho9tgDYePrfRX) | BUY NOW | failed: already dumped 54% from its high in the last 15 mi | $11.8k | 19:52 gap through stop @ $16.3k | +34% (+0.0268 SOL) |
| 19:29 | [XMASS](https://trade.padre.gg/trade/solana/2Xg4PGv4G4d83mRjpWayGZcz59WvHEgnbQUiW5fepump) | BUY NOW | failed: already dumped 77% from its high in the last 15 mi | $75.0k | 19:31 trailing stop @ $90.6k | +18% (+0.0138 SOL) |
| 19:25 | [ADA](https://trade.padre.gg/trade/solana/6RaLz2mWcA7JqANaB6rLNoP4UR4pfw7AnHT864oipump) | BUY NOW | failed: RugCheck danger: Creator history of rugged tokens; | $28.9k | 19:28 trailing stop @ $34.1k | +15% (+0.0116 SOL) |

Lessons: none yet

## I Migrated, wait 10 min

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 13:06 | [Warren](https://trade.padre.gg/trade/solana/6M5SrjKM2cbr5NGFW7ymFGVwGhLefEVmtePJd71bpump) | WAIT10 | failed: a holder has 19.7%; top 10 hold 38% | $44.4k | 13:10:55 gap through stop (live) @ $26.9k | -41% (-0.0236 SOL) |
| 12:31 | [OpenFile](https://trade.padre.gg/trade/solana/mz8Z8mcL9CbpiVNMW5q2uuMb4woZpq7jEiRX3qepump) | WAIT10 | failed: already dumped 51% from its high in the last 15 mi | $35.7k | 12:33:05 gap through stop (live) @ $25.0k | -32% (-0.0187 SOL) |
| 11:30 | [BUFFETT](https://trade.padre.gg/trade/solana/B41cHYixLD1NJfK8uTFiPXaUKDCkaWoQKEefF5Jrpump) | WAIT10 | failed: bonded in 0 min (one-candle bundle launch) | $54.2k | 11:31:36 trailing stop (live) @ $65.2k | +18% (+0.0102 SOL) |
| 11:01 | [BUFFETT](https://trade.padre.gg/trade/solana/6ZCYqoqJw3VwtxGxmZKV3m7c1kqajWZBggQ1fperpump) | WAIT10 | failed: a holder has 10.9%; top 10 hold 31% | $51.4k | 11:02:37 trailing stop (live) @ $58.4k | +11% (+0.0063 SOL) |
| 10:36 | [SI](https://trade.padre.gg/trade/solana/94pXrLXzX7jMM9WfrySknrcCnYhLa2J8XpPA5S8bpump) | WAIT10 | failed: a holder has 21.4%; top 10 hold 44% | $49.3k | 10:59:33 gap through stop (live) @ $27.0k | -47% (-0.0277 SOL) |
| 09:43 | [PKTBLOOP](https://trade.padre.gg/trade/solana/5UJsm8oFQ8dfJNpy3Kd52887jhfi27UoPxX1SQKApump) | WAIT10 | failed: 7 insider-network wallets | $36.7k | 10:04 gap through stop @ $38.0k | +1% (+0.0006 SOL) |
| 09:49 | [Warren](https://trade.padre.gg/trade/solana/EoSLXbAEXt4uhe6KF4tf22ur5DTrnPNNyrWiAUaepump) | WAIT10 | failed: a holder has 20.6%; top 10 hold 37% | $41.5k | 09:59:42 trailing stop (live) @ $65.8k | +55% (+0.0315 SOL) |
| 08:38 | [VIDA](https://trade.padre.gg/trade/solana/qLqDwUwViL7sM9BrGw4dbfEP6Np8FqBgaU3sKUupump) | WAIT10 | failed: dev holds 79.3%; a holder has 8.7% | $793.59M | 09:32 time stop 60 min (no trades since) @ $775.98M | -5% (-0.0027 SOL) |
| 07:44 | [Warren](https://trade.padre.gg/trade/solana/w6FCHtofEuKEj8hebwRcb4iyrj4JHCbFpCoeSAzpump) | WAIT10 | failed: a holder has 12.0% | $3.15M | 08:22:27 trailing stop (live) @ $3.70M | +15% (+0.0083 SOL) |
| 08:08 | [Jellykit](https://trade.padre.gg/trade/solana/As3rxG4S3zAfWiKfxdJmZNP2YERkif94yio9MZ7Jpump) | WAIT10 | failed: bonded in 0 min (one-candle bundle launch) | $29.0k | 08:09:58 trailing stop (live) @ $34.8k | +17% (+0.0098 SOL) |
| 08:02 | [FOMO](https://trade.padre.gg/trade/solana/ntpEi4eLYi4UWbjvvteg7Scs9BJUFiWR8YMZxg3pump) | WAIT10 | failed: dev holds 11.3%; a holder has 25.8%; top 10 hold 3 | $45.0k | 07:58:01 stop (live) @ $35.0k | -24% (-0.0142 SOL) |
| 07:37 | [Warren](https://trade.padre.gg/trade/solana/E2uoUdsiWEJhpme9GmxY8N2KcdFs3djB1ye4qqyWpump) | WAIT10 | failed: a holder has 19.3%; top 10 hold 34% | $49.0k | 07:57:34 gap through stop (live) @ $66.6k | +33% (+0.0190 SOL) |
| 07:04 | [VIDA](https://trade.padre.gg/trade/solana/K2G3dBx7yaYgTHsXVUrxN8zhF6mrnbpMiBna5m3pump) | WAIT10 | failed: RugCheck danger: Top 10 holders high ownership; Ru | $5.18M | 07:57:00 time stop 60 min (live) @ $5.96M | +12% (+0.0071 SOL) |
| 07:38 | [BILL](https://trade.padre.gg/trade/solana/NqivfDoKhGF5nJAcbuDNpLzfLhUEt12CPykcLg4pump) | WAIT10 | failed: bonded in 0 min (one-candle bundle launch) | $81.4k | 07:39:06 stop (live) @ $62.9k | -25% (-0.0143 SOL) |
| 07:38 | [BUFFETT](https://trade.padre.gg/trade/solana/FVdAybVq8X141qUL2uuq2Xsxt8ibuekjPg3qRbizpump) | WAIT10 | failed: RugCheck danger: Single holder ownership; a holder | $44.2k | 07:32:01 stop (live) @ $34.3k | -24% (-0.0141 SOL) |
| 07:04 | [RAWR](https://trade.padre.gg/trade/solana/5Nz48zhrCtbsoUP7GMRmrYgGMm8f8pEZ7CGoAEb6pump) | WAIT10 | failed: a holder has 8.1%; top 10 hold 52%; 13 insider-net | $72.7k | 07:06:30 stop (live) @ $56.4k | -24% (-0.0142 SOL) |
| 06:03 | [OTF](https://trade.padre.gg/trade/solana/LYQQaLrnReXWe5eWPb6VoVBFDXE6ipcciEF3LuGpump) | WAIT10 | failed: bonded in 0 min (one-candle bundle launch) | $128.15M | 06:57:48 time stop 60 min (live) @ $123.58M | -6% (-0.0036 SOL) |
| 06:51 | [BUFFETT](https://trade.padre.gg/trade/solana/8ugjHvBrTLvKsaaQiNWC7U92BkoJiEKKFwNcCNYEpump) | WAIT10 | failed: bonded in 0 min (one-candle bundle launch) | $44.2k | 06:44:01 stop (live) @ $34.3k | -24% (-0.0144 SOL) |
| 06:03 | [GTA6 Coin](https://trade.padre.gg/trade/solana/HYvTA7wD9deqGpGxcwBU6EQ5di4SMZLP1G7Wv9jzpump) | WAIT10 | failed: dev holds 11.5%; a holder has 6.8%; top 10 hold 45 | $86.7k | 06:09:25 gap through stop (live) @ $37.5k | -58% (-0.0355 SOL) |
| 05:40 | [WCENTS](https://trade.padre.gg/trade/solana/BHbunvHezkpydEpuUoaTnq43SCCqxihjbTgpx8Twpump) | WAIT10 | failed: 7 insider-network wallets | $37.9k | 05:49 gap through stop @ $38.4k | -1% (-0.0007 SOL) |
| 05:44 | [CAN](https://trade.padre.gg/trade/solana/Ar3n9AukJDU46XXXXwFShJnVeVerZqRzNEKpbZ3Spump) | WAIT10 | failed: a holder has 9.8%; top 10 hold 61%; 9 insider-netw | $58.6k | 05:48:34 trailing stop (live) @ $63.9k | +6% (+0.0039 SOL) |
| 05:44 | [Appix0](https://trade.padre.gg/trade/solana/7wvvpZ25wmaYv24RmwydCW6zw8Zeju8KgEvjh3WVpump) | WAIT10 | failed: a holder has 30.5%; top 10 hold 46% | $65.2k | 05:44:32 stop (live) @ $50.1k | -25% (-0.0155 SOL) |
| 05:39 | [BUFFETT](https://trade.padre.gg/trade/solana/HzJoYBpLAVqJ9waeVZkBgDj9RCKtxd3gDYb1kC5ipump) | WAIT10 | failed: bonded in 0 min (one-candle bundle launch) | $54.8k | 05:42:30 gap through stop (live) @ $33.9k | -40% (-0.0250 SOL) |
| 05:00 | [BIBBLOOP](https://trade.padre.gg/trade/solana/Gma2G6Uc6ciGzbHPeQLuXakeQv7ZDCpb8bHjU1cKpump) | WAIT10 | failed: bonded in 0 min (one-candle bundle launch) | $58.9k | 05:04:45 stop (live) @ $45.7k | -24% (-0.0155 SOL) |
| 04:54 | [LAURA](https://trade.padre.gg/trade/solana/7fpujBUuKvTumBnZFBVcf7ppEepaUAde2mbWXhzApump) | WAIT10 | failed: RugCheck danger: Creator history of rugged tokens; | $66.2k | 04:56:01 stop (live) @ $51.2k | -25% (-0.0158 SOL) |
| 04:54 | [BUFFETT](https://trade.padre.gg/trade/solana/FUdPXLEE86J6xoppCDgxRrCLgxHzzzGY4QkmK6kCpump) | WAIT10 | failed: dev holds 25.6%; a holder has 4.3% | $471.7k | 04:54:16 trailing stop (live) @ $522.5k | +8% (+0.0052 SOL) |
| 04:41 | [GTA6 Coin](https://trade.padre.gg/trade/solana/Adwf5KGvAtFMfLDrADSfwiXxMzooiPyERUSjCfnFpump) | WAIT10 | failed: a holder has 7.0%; top 10 hold 42% | $39.4k | 04:37:01 stop (live) @ $30.6k | -24% (-0.0158 SOL) |
| 04:17 | [POINTLESS](https://trade.padre.gg/trade/solana/BZ3tMRgBkNaTCD52qLLAd8WFtMUnm7eR3vn5PXJWpump) | WAIT10 | failed: RugCheck danger: Top 10 holders high ownership; Ru | $307.4k | 04:18:04 stop (live) @ $238.6k | -24% (-0.0164 SOL) |
| 04:17 | [RIP.BUFFETT](https://trade.padre.gg/trade/solana/ASieCKyfyH9c3fCBj4RxvvnVeZJx27uNPPzuYwtXpump) | WAIT10 | failed: bonded in 0 min (one-candle bundle launch) | $43.5k | 04:13:41 stop (live) @ $33.7k | -24% (-0.0164 SOL) |
| 04:17 | [RAWR](https://trade.padre.gg/trade/solana/8yWEtVUbZoXhnS8azUS6RNVYHDdVcYFUnbzyXrPWpump) | WAIT10 | failed: bonded in 0 min (one-candle bundle launch) | $31.0k | 04:17:14 stop (live) @ $23.8k | -25% (-0.0169 SOL) |
| 04:01 | [Rockstar](https://trade.padre.gg/trade/solana/BUJ8VsyDhzrzrYJRSJqiSUHVkKUuRxC1HwPdjvFcpump) | WAIT10 | failed: RugCheck danger: Single holder ownership; a holder | $45.3k | 03:54:38 stop (live) @ $35.1k | -24% (-0.0166 SOL) |
| 03:20 | [GTA6 Coin](https://trade.padre.gg/trade/solana/9F7uEhGUKp1SALSSJaCZNNQ4HjoTnBjGKE8QqUPRpump) | WAIT10 | failed: a holder has 6.7%; top 10 hold 43% | $44.3k | 03:57:37 trailing stop (live) @ $204.5k | +351% (+0.2023 SOL) |
| 03:05 | [R.I.P-Buffett](https://trade.padre.gg/trade/solana/9dAgTkaZueD6FvNebDPSJEzG3dUSLcYLoKUgPKJVpump) | WAIT10 | failed: bonded in 0 min (one-candle bundle launch) | $55.5k | 03:52:35 trailing stop (live) @ $160.6k | +183% (+0.1063 SOL) |
| 03:49 | [SCRAP](https://trade.padre.gg/trade/solana/BTbP7QckBbsEqnkynYF4BcmAz8CQAnxYsuPHbtXYpump) | WAIT10 | failed: top 10 hold 31% | $82.2k | 03:49:43 gap through stop (live) @ $17.3k | -80% (-0.0532 SOL) |
| 03:20 | [BUFFET](https://trade.padre.gg/trade/solana/8Gk4uEN4gNWmfvgRXaryy2irZ8cRG6ainR7MHd26pump) | WAIT10 | failed: RugCheck danger: Top 10 holders high ownership; Ru | $643.1k | 03:26:18 gap through stop (live) @ $380.3k | -42% (-0.0244 SOL) |
| 02:58 | [RIPBUFFETT](https://trade.padre.gg/trade/solana/549DGUXFr76wbydVQKYxDFtwVbF4rPwoc12LJBTQsXxP) | WAIT10 | failed: a holder has 15.6%; top 10 hold 39% | $48.0k | 03:13:40 gap through stop (live) @ $28.6k | -42% (-0.0243 SOL) |
| 02:32 | [BUFFETT](https://trade.padre.gg/trade/solana/DsrReqcw22RvPX9c2Z18GSo5dyZC3Z2bB3Syi8pwpump) | WAIT10 | failed: dev holds 11.2%; a holder has 4.9% | $52.1k | 02:32:56 stop (live) @ $38.2k | -28% (-0.0168 SOL) |
| 02:32 | [Gemini](https://trade.padre.gg/trade/solana/AUWMPFA39NqFVSKWSbCvQjRR4iRyRY1vxNZv92wGpump) | WAIT10 | failed: RugCheck danger: Single holder ownership; a holder | $43.4k | 02:26:01 stop (live) @ $32.1k | -28% (-0.0167 SOL) |
| 02:00 | [BUFFETT](https://trade.padre.gg/trade/solana/G5JSfQP1HJHfiY6MZ5FpaJRNPFoJiZ1TayWJjA5Apump) | WAIT10 | failed: dev holds 9.2%; a holder has 4.4%; top 10 hold 42% | $351.4k | 02:04:50 trailing stop (live) @ $566.7k | +57% (+0.0334 SOL) |
| 01:39 | [NVIDIA](https://trade.padre.gg/trade/solana/5nnZ1mRUBpBXGXRqvs2tEd85F42i1mq9ZoCoTf4qpump) | WAIT10 | failed: bonded in 0 min (one-candle bundle launch) | $40.3k | 01:45:49 gap through stop (live) @ $2.5k | -94% (-0.0574 SOL) |
| 01:31 | [Forever](https://trade.padre.gg/trade/solana/E8cEaZfMmAfapcf1dPWYNQkJnuQJY8CVJiKbhiZcpump) | WAIT10 | failed: 8 insider-network wallets | $191.7k | 01:36:19 stop (live) @ $148.8k | -24% (-0.0150 SOL) |
| 01:01 | [RIPBUFFETT](https://trade.padre.gg/trade/solana/WS2mtbQ2b6xHtTZsVyv4MNDzXYSdxPrEaHKVRf4pump) | WAIT10 | failed: RugCheck danger: Top 10 holders high ownership; Ru | $48.7k | 01:18:34 gap through stop (live) @ $0.4k | -99% (-0.0646 SOL) |
| 00:54 | [XmAss](https://trade.padre.gg/trade/solana/C3JAbNhxgfW2fvLmTubdGTYMHmUmzdQSYW2CFYfUpump) | WAIT10 | failed: a holder has 6.8%; top 10 hold 51% | $157.1k | 00:56:36 trailing stop (live) @ $167.6k | +4% (+0.0027 SOL) |
| 00:32 | [R.I.P-Buffett](https://trade.padre.gg/trade/solana/B9eCGgKjkoK97tPKiuTeoYzLDuUz6oeqBVFLheECpump) | WAIT10 | failed: a holder has 5.6%; top 10 hold 34% | $63.0k | 00:55:29 trailing stop (live) @ $77.1k | +19% (+0.0129 SOL) |
| 23:47 | [Warren](https://trade.padre.gg/trade/solana/BrgaRbR4KYUoxPUjLfRd7EF31B2nHrTP6JF3C6Ppump) | WAIT10 | failed: 3986 insider-network wallets | $3.03M | 00:39:00 time stop 60 min (live) @ $5.95M | +92% (+0.0630 SOL) |
| 00:34 | [CatBoy](https://trade.padre.gg/trade/solana/7u5N2a6aRjL3EpmvFp5LL7dNBHqeC6EAhZ6MMsUspump) | WAIT10 | failed: dev holds 73.6%; a holder has 4.0% | $374.8k | 00:35:08 gap through stop (live) @ $342.9k | -11% (-0.0070 SOL) |
| 00:33 | [IFO](https://trade.padre.gg/trade/solana/AH5cEJyA4EqGXjSN6HqHengGYfhjDz74Zvos54Atpump) | WAIT10 | failed: a holder has 10.2%; top 10 hold 65%; 10 insider-ne | $62.2k | 00:34:10 trailing stop (live) @ $61.6k | -3% (-0.0021 SOL) |
| 00:31 | [GROKIA](https://trade.padre.gg/trade/solana/J52GVyKvp7gyDnuxeg5N1MQozzYTEGRA3UcfTWhkpump) | WAIT10 | failed: dev holds 10.1% | $42.2k | 00:32:08 gap through stop (live) @ $27.0k | -38% (-0.0248 SOL) |
| 23:19 | [ABR](https://trade.padre.gg/trade/solana/2mxvYeokUmbMCs9oNyT6NYnBmAm1UYAfzG6Hc2Ngpump) | WAIT10 | failed: dev holds 79.3%; a holder has 20.3%; only 20 holde | $106.56M | 00:12 time stop 60 min (no trades since) @ $104.83M | -4% (-0.0028 SOL) |
| 23:11 | [VIDA](https://trade.padre.gg/trade/solana/NoXiSeTAac693ZL4rWuMjD6Aqhwe71fMLsSARcTpump) | WAIT10 | failed: a holder has 12.5% | $3.33M | 00:04:00 time stop 60 min (live) @ $4.23M | +24% (+0.0172 SOL) |
| 23:19 | [PUMPCEMBER](https://trade.padre.gg/trade/solana/8ixLXGPxYTQMn8R1M3MXP2WgC2im7UpFkESekLampump) | WAIT10 | failed: bundle/first-buyer wallets still hold 12% (Termina | $1.4k | 23:59:49 gap through stop (live) @ $0.1k | -95% (-0.0677 SOL) |
| 23:53 | [GTA6 Coin](https://trade.padre.gg/trade/solana/9vTKTZaBXuJa7gYqdtsmmQVVLEKKRfk48pQVfcRdpump) | WAIT10 | failed: dev holds 10.3%; a holder has 7.3%; top 10 hold 42 | $42.0k | 23:55:25 stop (live) @ $32.6k | -24% (-0.0169 SOL) |
| 23:52 | [BUFFET](https://trade.padre.gg/trade/solana/AjksovuWbHXwknSqGfqoMF3ZRHnkawJEpkB2UspWpump) | WAIT10 | failed: 15 insider-network wallets | $33.9k | 23:53:13 stop (live) @ $26.3k | -24% (-0.0171 SOL) |
| 23:47 | [GROKIA](https://trade.padre.gg/trade/solana/BV3B87Qp1xg4qV6haTtXxLUmMEoCjrQDjZN8u1Vfpump) | WAIT10 | failed: bonded in 0 min (one-candle bundle launch) | $54.5k | 23:48:45 stop (live) @ $42.3k | -24% (-0.0166 SOL) |
| 23:47 | [GOAT](https://trade.padre.gg/trade/solana/GdjQjR26MpTGxfpMa97RdG7WifB1yS22UVCk2DrGpump) | WAIT10 | failed: 66 insider-network wallets | $61.9k | 23:47:51 trailing stop (live) @ $65.4k | +3% (+0.0022 SOL) |
| 23:11 | [GTA 7 VII](https://trade.padre.gg/trade/solana/EGEbNegbHAz71PbxQXVJMQErDme56VNerWYGG5ipump) | WAIT10 | failed: RugCheck danger: Top 10 holders high ownership; Ru | $52.9k | 23:41:32 trailing stop (live) @ $57.0k | +5% (+0.0036 SOL) |
| 23:19 | [MUSKRACK](https://trade.padre.gg/trade/solana/4peJekWi15PHZdQPA4svHvvCcS3k9nGJN3r9TPB2pump) | WAIT10 | failed: a holder has 26.6%; top 10 hold 44% | $53.3k | 23:22:17 gap through stop (live) @ $0.1k | -100% (-0.0712 SOL) |
| 21:52 | [cleudia](https://trade.padre.gg/trade/solana/7Rp6tjXN3ts73uvXDPukgQANs4K6teq1HEYAfxSypump) | WAIT10 | failed: RugCheck danger: Top 10 holders high ownership; Ru | $368.4k | 21:53:30 stop (live) @ $278.1k | -26% (-0.0190 SOL) |
| 21:19 | [$BROKE](https://trade.padre.gg/trade/solana/CR7qZaHhkUgNF5hi6is2mbNFRg5AiunGeF4NVcxdpump) | WAIT10 | failed: a holder has 12.3%; top 10 hold 34% | $30.0k | 21:22:16 stop (live) @ $22.9k | -26% (-0.0187 SOL) |
| 20:51 | [DI](https://trade.padre.gg/trade/solana/FA2cSNtL4W3dgbWK6NXuVzwJAtfNdRJnPEX5BFznpump) | WAIT10 | failed: a holder has 4.2%; 2522 insider-network wallets | $8.3k | 20:52:34 gap through stop (live) @ $4.2k | -51% (-0.0382 SOL) |
| 20:03 | [charity](https://trade.padre.gg/trade/solana/8qe7mX3Dt9ZdYe4NrizF9s6bvpVj2CDJ9N9FZGdXpump) | WAIT10 | failed: bonded in 0 min (one-candle bundle launch) | $100.3k | 20:02 stop @ $77.9k | -24% (-0.0184 SOL) |
| 19:40 | [XMASS](https://trade.padre.gg/trade/solana/2Xg4PGv4G4d83mRjpWayGZcz59WvHEgnbQUiW5fepump) | WAIT10 | failed: already dumped 77% from its high in the last 15 mi | $142.3k | 19:42 trailing stop @ $141.2k | -3% (-0.0024 SOL) |
| 19:28 | [Elonia](https://trade.padre.gg/trade/solana/HoxmeU3ZNRhkjoVBg9D2BSxKtRwu89KT55WRorp1pump) | WAIT10 | failed: fell 23% while being checked; a holder has 4.7%; d | $26.1k | 19:05 stop @ $20.1k | -26% (-0.0204 SOL) |

Lessons: none yet

## J Migrated + own X profile

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 12:19 | [SisCapital](https://trade.padre.gg/trade/solana/nbREQWNLQtwErsBqEuAPxcvE4CkAFbSshrLEicmpump) | BUY NOW | failed: 102 insider-network wallets | $30.1k | 12:20:31 trailing stop (live) @ $42.2k | +37% (+0.1409 SOL) |
| 12:16 | [JOHN](https://trade.padre.gg/trade/solana/BtXaHgwgbMNZuiopvmygaJdAe4YqEMR72B2eNCvppump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $39.1k | 12:16:31 gap through stop (live) @ $27.1k | -32% (-0.1240 SOL) |
| 11:58 | [SBC](https://trade.padre.gg/trade/solana/3htCqLo5Yj1oRBsyei2jFc1AXB6wswdj9KaSEeeEpump) | BUY NOW | failed: a holder has 11.9%; 101 insider-network wallets | $39.5k | 11:59:22 trailing stop (live) @ $39.5k | -2% (-0.0081 SOL) |
| 10:36 | [MrBeast](https://trade.padre.gg/trade/solana/CN5iy9ygZoPeQ7JDKZ2a8Pr3QNw25EfByEmq6Ydhpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $39.2k | 10:41:50 stop (live) @ $30.4k | -24% (-0.0940 SOL) |
| 10:23 | [SI](https://trade.padre.gg/trade/solana/94pXrLXzX7jMM9WfrySknrcCnYhLa2J8XpPA5S8bpump) | BUY NOW | failed: a holder has 21.4%; top 10 hold 44% | $33.9k | 10:23:42 stop (live) @ $26.3k | -24% (-0.0951 SOL) |
| 07:50 | [FOMO](https://trade.padre.gg/trade/solana/ntpEi4eLYi4UWbjvvteg7Scs9BJUFiWR8YMZxg3pump) | BUY NOW | failed: dev holds 11.3%; a holder has 25.8%; top 10 hold 3 | $33.6k | 08:19:48 gap through stop (live) @ $7.0k | -80% (-0.3305 SOL) |
| 07:24 | [BUFFETT](https://trade.padre.gg/trade/solana/FVdAybVq8X141qUL2uuq2Xsxt8ibuekjPg3qRbizpump) | BUY NOW | failed: RugCheck danger: Single holder ownership; a holder | $35.4k | 07:51:37 gap through stop (live) @ $31.4k | -13% (-0.0550 SOL) |
| 07:17 | [GTECH](https://trade.padre.gg/trade/solana/71CoU7PbaTVvgznGCdyN7CBmneM6JUVoVodpehMUc1QD) | BUY NOW | failed: a holder has 17.8%; 15 insider-network wallets; on | $41.8k | 07:23:11 trailing stop (live) @ $4.05M | +9374% (+6.8322 SOL) |
| 06:38 | [BUFFETT](https://trade.padre.gg/trade/solana/8ugjHvBrTLvKsaaQiNWC7U92BkoJiEKKFwNcCNYEpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $37.8k | 06:53:09 gap through stop (live) @ $1.6k | -96% (-0.0735 SOL) |
| 05:47 | [GTA6 Coin](https://trade.padre.gg/trade/solana/HYvTA7wD9deqGpGxcwBU6EQ5di4SMZLP1G7Wv9jzpump) | BUY NOW | failed: dev holds 11.5%; a holder has 6.8%; top 10 hold 45 | $33.1k | 05:55:27 trailing stop (live) @ $37.6k | +11% (+0.0084 SOL) |
| 05:34 | [CAN](https://trade.padre.gg/trade/solana/Ar3n9AukJDU46XXXXwFShJnVeVerZqRzNEKpbZ3Spump) | BUY NOW | failed: a holder has 9.8%; top 10 hold 61%; 9 insider-netw | $44.8k | 05:36:57 trailing stop (live) @ $51.4k | +12% (+0.0096 SOL) |
| 05:34 | [BUFFETT](https://trade.padre.gg/trade/solana/BdcHNrT8txZis1QyGpsdWtWhusqrxw1YGaR8cWLYpump) | BUY NOW | failed: RugCheck danger: Single holder ownership; a holder | $48.2k | 05:36:10 gap through stop (live) @ $1.7k | -97% (-0.0769 SOL) |
| 05:33 | [Appix0](https://trade.padre.gg/trade/solana/7wvvpZ25wmaYv24RmwydCW6zw8Zeju8KgEvjh3WVpump) | BUY NOW | failed: a holder has 30.5%; top 10 hold 46% | $31.8k | 05:35:26 trailing stop (live) @ $31.8k | -2% (-0.0019 SOL) |
| 05:08 | [Anthropic](https://trade.padre.gg/trade/solana/o1c7E6HooV1XepWtb3H6QeKKrzSjUPpWiso8bJSpump) | BUY NOW | failed: a holder has 32.4%; top 10 hold 36% | $91.7k | 05:08:06 gap through stop (live) @ $0.2k | -100% (-0.0837 SOL) |
| 04:42 | [LAURA](https://trade.padre.gg/trade/solana/7fpujBUuKvTumBnZFBVcf7ppEepaUAde2mbWXhzApump) | BUY NOW | failed: RugCheck danger: Creator history of rugged tokens; | $62.2k | 04:56:10 stop (live) @ $48.3k | -24% (-0.0196 SOL) |
| 04:30 | [GTA6 Coin](https://trade.padre.gg/trade/solana/Adwf5KGvAtFMfLDrADSfwiXxMzooiPyERUSjCfnFpump) | BUY NOW | failed: a holder has 7.0%; top 10 hold 42% | $32.6k | 04:51:55 trailing stop (live) @ $56.3k | +69% (+0.0584 SOL) |
| 04:47 | [BIBBLOOP](https://trade.padre.gg/trade/solana/Gma2G6Uc6ciGzbHPeQLuXakeQv7ZDCpb8bHjU1cKpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $31.0k | 04:49:07 trailing stop (live) @ $30.5k | -4% (-0.0031 SOL) |
| 04:42 | [BUFFETT](https://trade.padre.gg/trade/solana/FUdPXLEE86J6xoppCDgxRrCLgxHzzzGY4QkmK6kCpump) | BUY NOW | failed: dev holds 25.6%; a holder has 4.3% | $309.3k | 04:49:12 trailing stop (live) @ $407.7k | +29% (+0.0233 SOL) |
| 04:27 | [BUFFET](https://trade.padre.gg/trade/solana/7g3TZ21a3SEpnAwaK9f2WaGP82tb6S19EsiqnibEpump) | BUY NOW | failed: dev holds 10.5%; a holder has 6.0%; top 10 hold 36 | $1.4k | 04:30:41 gap through stop (live) @ $0.1k | -95% (-0.0804 SOL) |
| 04:04 | [POINTLESS](https://trade.padre.gg/trade/solana/BZ3tMRgBkNaTCD52qLLAd8WFtMUnm7eR3vn5PXJWpump) | BUY NOW | failed: RugCheck danger: Top 10 holders high ownership; Ru | $205.0k | 04:04:53 stop (live) @ $159.1k | -24% (-0.0211 SOL) |
| 04:04 | [GROKTIMUS](https://trade.padre.gg/trade/solana/8ngAPUKPjr9NMn6SoNeKfAg2KspBQYdLRo9Ka5jppump) | BUY NOW | failed: a holder has 16.9%; top 10 hold 34% | $34.2k | 04:04:29 stop (live) @ $26.6k | -24% (-0.0211 SOL) |
| 03:50 | [Rockstar](https://trade.padre.gg/trade/solana/BUJ8VsyDhzrzrYJRSJqiSUHVkKUuRxC1HwPdjvFcpump) | BUY NOW | failed: RugCheck danger: Single holder ownership; a holder | $37.0k | 04:02:25 gap through stop (live) @ $1.7k | -96% (-0.0703 SOL) |
| 03:06 | [GTA6 Coin](https://trade.padre.gg/trade/solana/9F7uEhGUKp1SALSSJaCZNNQ4HjoTnBjGKE8QqUPRpump) | BUY NOW | failed: a holder has 6.7%; top 10 hold 43% | $35.6k | 03:57:37 trailing stop (live) @ $204.5k | +461% (+0.3391 SOL) |
| 02:21 | [Gemini](https://trade.padre.gg/trade/solana/AUWMPFA39NqFVSKWSbCvQjRR4iRyRY1vxNZv92wGpump) | BUY NOW | failed: RugCheck danger: Single holder ownership; a holder | $34.1k | 02:34:30 gap through stop (live) @ $1.1k | -97% (-0.0749 SOL) |
| 01:47 | [BUFFETT](https://trade.padre.gg/trade/solana/G5JSfQP1HJHfiY6MZ5FpaJRNPFoJiZ1TayWJjA5Apump) | BUY NOW | failed: dev holds 9.2%; a holder has 4.4%; top 10 hold 42% | $296.8k | 01:52:52 trailing stop (live) @ $418.0k | +38% (+0.0285 SOL) |
| 01:25 | [NVIDIA](https://trade.padre.gg/trade/solana/5nnZ1mRUBpBXGXRqvs2tEd85F42i1mq9ZoCoTf4qpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $35.3k | 01:25:09 stop (live) @ $27.4k | -24% (-0.0186 SOL) |
| 00:40 | [XmAss](https://trade.padre.gg/trade/solana/C3JAbNhxgfW2fvLmTubdGTYMHmUmzdQSYW2CFYfUpump) | BUY NOW | failed: a holder has 6.8%; top 10 hold 51% | $134.7k | 00:42:33 trailing stop (live) @ $161.2k | +17% (+0.0129 SOL) |
| 00:23 | [CatBoy](https://trade.padre.gg/trade/solana/7u5N2a6aRjL3EpmvFp5LL7dNBHqeC6EAhZ6MMsUspump) | BUY NOW | failed: dev holds 73.6%; a holder has 4.0% | $341.4k | 00:23:10 gap through stop (live) @ $174.2k | -50% (-0.0392 SOL) |
| 00:18 | [GROKIA](https://trade.padre.gg/trade/solana/J52GVyKvp7gyDnuxeg5N1MQozzYTEGRA3UcfTWhkpump) | BUY NOW | failed: dev holds 10.1% | $20.5k | 00:19:20 trailing stop (live) @ $37.3k | +78% (+0.0589 SOL) |
| 00:09 | [BUFFETT](https://trade.padre.gg/trade/solana/FofZKxGv2bhNkzsaP6BWz4tv9FztPCcWaspZdSWBpump) | BUY NOW | failed: top 10 hold 32% | $281.6k | 00:10:47 trailing stop (live) @ $300.8k | +4% (+0.0032 SOL) |
| 23:38 | [GTA6 Coin](https://trade.padre.gg/trade/solana/9vTKTZaBXuJa7gYqdtsmmQVVLEKKRfk48pQVfcRdpump) | BUY NOW | failed: dev holds 10.3%; a holder has 7.3%; top 10 hold 42 | $32.1k | 23:41:22 stop (live) @ $24.9k | -24% (-0.0184 SOL) |
| 23:38 | [DREAMER](https://trade.padre.gg/trade/solana/CrPUiY4SY6QeNJV82jJ7qCfD8huhko4p97BnM4Djpump) | BUY NOW | failed: bonded in 0 min (one-candle bundle launch) | $52.8k | 23:38:05 gap through stop (live) @ $36.8k | -32% (-0.0247 SOL) |

Lessons: none yet

- Earlier test **A Baseline**: 2 trades, 1 wins, balance 1.541 SOL
- Earlier test **B Quick scalp**: 2 trades, 1 wins, balance 1.541 SOL
- Earlier test **D Setuh size (0.5 SOL)**: 2 trades, 0 wins, balance 1.131 SOL
- Earlier test **D Setuh size, safe coins (0.5 SOL)**: 16 trades, 3 wins, balance 0.330 SOL

## Watching for entries

- BEL-0 (migrated, deep checks failed) – dead pool
- masayume (final stretch, deep checks failed) – waiting (drawdown 71%)
- SBC (migrated, deep checks failed) – dead pool
- JellyClaud (final stretch, deep checks failed) – waiting (drawdown 66%)
- Disaster (final stretch, deep checks ok) – dead pool
- JELLYPUMP (final stretch, deep checks ok) – dead pool
- Warren (migrated, deep checks failed) – waiting (drawdown 97%)
- JOHN (migrated, deep checks failed) – dead pool
- OpenFile (migrated, deep checks failed) – waiting (drawdown 0%)
- memekit (final stretch, deep checks failed) – dead pool
- PUPPE (final stretch, deep checks failed) – dead pool
- SisCapital (migrated, deep checks failed) – dead pool
- ELEPHANT (final stretch, deep checks failed) – dead pool
- MEMEWAY (final stretch, deep checks failed) – dead pool
- Hanukkah (final stretch, deep checks failed) – dead pool
- ESP32AI (final stretch, deep checks failed) – waiting (drawdown 11%)
- Hannukkah (final stretch, deep checks failed) – dead pool
- Bepin (final stretch, deep checks failed) – dead pool
- WRAPPED (final stretch, deep checks failed) – waiting (drawdown 0%)
- SpaceXSI (migrated, deep checks failed) – waiting (drawdown 65%)
- Warren (migrated, deep checks failed) – DIP40
- CKIT (final stretch, deep checks failed) – waiting (drawdown 0%)
- Buffet (migrated, deep checks failed) – waiting (drawdown 36%)
