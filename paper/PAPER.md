# Paper trading: learning which coins are good (fake money, 3 accounts × EUR 100)

Goal (2026-11-30): take as many trades as possible to learn which coins are NOT rugs. Each account: 5% per trade, up to 10 open. Exits: stop -20% (moved to break-even after +10%), half at +50%, rest at 2x, 60-min time stop.

Updated 2026-12-03 08:20 UTC · paper test runs until 2026-12-14 00:00 UTC · start EUR 100 = 1.541 SOL each

| Account | Rules | Balance | Trades | Win rate | Open |
|---|---|---|---|---|---|
| **K Stop -50%, out at +60%** | 5% per trade, , basic checks only | **EUR 83.42** (1.285 SOL) | 250 | 93/250 = 37% | 5 |
| **M K + money flowing in** | 5% per trade, , basic checks only | **EUR 104.95** (1.617 SOL) | 46 | 25/46 = 54% | 2 |

A, B, C, E: 5% of balance per trade, up to 10 open. D: 15% of balance per trade, up to 3 open (the fixed 0.5 SOL version is archived below). Hard flag = bundle / insiders / dumped / rug signs. Soft flag = serial dev, ticker rerun, DEX paid, same SOL balance, KOL wallets, few holders. Fees + slippage included. C's entries: DIP40 (35-55% pullback, green candle) and FLOOR (floor after a 55-80% nuke).

## K Stop -50%, out at +60%

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 08:17 | [Grok AI](https://trade.padre.gg/trade/solana/4oGvX43UPuzs1HQgKAJSfQUn2KmonHApvkoC3vnRpump) | LIVE +15s | failed: dev holds 10.1%; a holder has 6.4% | $21.2k | – | open |
| 08:09 | [BUFFETT](https://trade.padre.gg/trade/solana/44FvAWS2n581eK12aro2QyXfkeF93CVvuuXTJ9vRpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $27.6k | – | open |
| 07:44 | [HASHPAD](https://trade.padre.gg/trade/solana/6TxSgkRPJ78N76bR5KtKPWqqtMyhUFdqWCqkcbjQpump) | LIVE +15s | failed: already dumped 51% from its high in the last 15 mi | $2.7k | – | open |
| 07:40 | [HOPIUM](https://trade.padre.gg/trade/solana/4YCJLncj8aWxSMh9BvLi8eCJnxT3iGtqKspj9Bztpump) | LIVE +15s | failed: already dumped 53% from its high in the last 15 mi | $3.1k | – | open |
| 07:26 | [OKO](https://trade.padre.gg/trade/solana/8pj2gccjrqzgYjcYUUMrvY1PRiz8qaxaiH9vTTQYpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $5.9k | – | open |
| 07:16 | [SAFE](https://trade.padre.gg/trade/solana/2nJKfFo9KWYLVfxUmnk8Joj1KbBbSYsYQySYNPM3AKGd) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle); tic | $2.6k | 08:17 time stop 55 min (no trades since) @ $2.3k | -18% (-0.0133 SOL) |
| 08:09 | [QOOMER](https://trade.padre.gg/trade/solana/BohtV4nrSYwxe7CNHNRshKk6kEY1Bjcw4kDtXy9F1RFH) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $33.1k | 08:17:06 stop (live) @ $16.0k | -53% (-0.0356 SOL) |
| 08:12 | [PQB](https://trade.padre.gg/trade/solana/HpRQLN9bAEXxBxccw6BuQpzKgdjs7BLy5uqWWZXppump) | LIVE +15s | failed: 44 insider-network wallets | $26.7k | 08:16:01 stop (live) @ $13.0k | -53% (-0.0356 SOL) |
| 08:09 | [QAL](https://trade.padre.gg/trade/solana/EdAN6VRQKZ5AgBokhSTDwuFB4XtAbNfXGS17cRjzpump) | LIVE +15s | failed: a holder has 11.5%; top 10 hold 68%; 10 insider-ne | $22.8k | 08:15:18 target +60% (live) @ $36.4k | +56% (+0.0379 SOL) |
| 07:17 | [SI](https://trade.padre.gg/trade/solana/43Qd2uRhk6CdZeDmmwCBRwSF9osaU3u9yYcnuPgdpump) | LIVE +15s | failed: fell 22% while being checked; only 43 holders; tic | $3.7k | 08:14:14 time stop 55 min (live) @ $3.0k | -22% (-0.0165 SOL) |
| 07:58 | [qINU](https://trade.padre.gg/trade/solana/9es3MpPwvtHhmEYp1vW1B6dwfSimgWvTbefzCBu9pump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle); onl | $4.3k | 08:08:18 stop (live) @ $2.1k | -54% (-0.0388 SOL) |
| 07:57 | [HAMSTER](https://trade.padre.gg/trade/solana/AFZ8nS744vgTPtsS37qTCipu9Dh2oGfrTrFZeJmcpump) | LIVE +15s | failed: already dumped 71% from its high in the last 15 mi | $5.9k | 08:06:41 target +60% (live) @ $9.4k | +53% (+0.0386 SOL) |
| 08:00 | [PLRAGE](https://trade.padre.gg/trade/solana/EjNtmYYwW7aKekTcaoBn8bRRfQG8WDc68yFHKvfpump) | LIVE +15s | failed: dev holds 13.8% | $9.3k | 08:03:50 stop (live) @ $4.5k | -54% (-0.0388 SOL) |
| 08:00 | [PQSOL](https://trade.padre.gg/trade/solana/5gi6mwCaBbvADsurpZi133ivnEf92JuP7TXY8cC5Lmsu) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $22.0k | 08:02:21 gap through stop (live) @ $9.7k | -57% (-0.0412 SOL) |
| 07:04 | [QDAY](https://trade.padre.gg/trade/solana/HkwRiW4sADsKETv31HfL9SMqv5juGiBmrakR8c9Dpump) | LIVE +15s | failed: already dumped 72% from its high in the last 15 mi | $3.7k | 08:00:56 time stop 55 min (live) @ $2.5k | -35% (-0.0209 SOL) |
| 07:39 | [X](https://trade.padre.gg/trade/solana/GEFzPH3zjwgsM6qtBLcXr1bC48iSy9hQdJzFg7jpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $24.7k | 07:59:56 target +60% (live) @ $39.4k | +56% (+0.0401 SOL) |
| 07:55 | [QAL](https://trade.padre.gg/trade/solana/3wfgoLpJbYtnfco6eZXrT3q4RXUvomT3xSRLk96YDDDF) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle) | $5.3k | 07:58:27 stop (live) @ $2.6k | -54% (-0.0388 SOL) |
| 06:54 | [QVault](https://trade.padre.gg/trade/solana/88YU3do6hTLUxQzjHHoufZc46MCTG9tbP3YXqsYhpump) | LIVE +15s | failed: already dumped 65% from its high in the last 15 mi | $2.3k | 07:55 time stop 55 min (no trades since) @ $2.0k | -18% (-0.0105 SOL) |
| 07:46 | [qacc](https://trade.padre.gg/trade/solana/GJgWovMTuWJBJoSFvTquNzn9yFpcjNZRRPPhdWg2f3v3) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle) | $7.8k | 07:47:56 stop (live) @ $3.6k | -56% (-0.0419 SOL) |
| 07:34 | [baton](https://trade.padre.gg/trade/solana/6irR5esDDodWCUgkx2zJNp6GMRyECcAedhDyMSndpump) | LIVE +15s | failed: a holder has 18.3%; top 10 hold 39% | $26.4k | 07:42:35 target +60% (live) @ $42.2k | +56% (+0.0401 SOL) |
| 07:40 | [q/acc](https://trade.padre.gg/trade/solana/HZaqG2tQp82rWueMWVAAvsVdHZh1GUXzbKFqBAdLpump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle) | $19.1k | 07:42 target +60% @ $30.6k | +53% (+0.0379 SOL) |
| 07:21 | [Warren](https://trade.padre.gg/trade/solana/8uZ1W1pMjWs9nBK8dqkHCSHpwj8xBNpg2HHSf2tipump) | LIVE +15s | failed: dev holds 8.9% | $25.3k | 07:34:26 target +60% (live) @ $40.5k | +56% (+0.0420 SOL) |
| 07:24 | [SPC](https://trade.padre.gg/trade/solana/25SmkSHXCTupt353rU7hYrd4rAfUokKKUUe39iP1pump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle); fir | $10.0k | 07:28:32 stop (live) @ $4.8k | -54% (-0.0400 SOL) |
| 07:24 | [calculated](https://trade.padre.gg/trade/solana/DFvQ4M4c4oeGRTh8qymUoRhWtR9Vor7CL6HfWXcepump) | LIVE +15s | failed: a holder has 15.2%; 101 insider-network wallets | $6.1k | 07:27:00 stop (live) @ $2.9k | -53% (-0.0393 SOL) |
| 07:07 | [QTC](https://trade.padre.gg/trade/solana/N4YXdXoT6nDq7cwkkHf2cD5yvnpx4HtTHUsBnsXpump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle); fir | $7.3k | 07:24:04 stop (live) @ $3.5k | -54% (-0.0312 SOL) |
| 06:59 | [BUFFETT](https://trade.padre.gg/trade/solana/EtguVQVrUC4enNcJQ3x7BWwNiJ6pB7HMoHZHFdXzpump) | LIVE +15s | failed: a holder has 6.5%; top 10 hold 32% | $25.7k | 07:15:48 target +60% (live) @ $41.2k | +56% (+0.0341 SOL) |
| 06:06 | [Jellyjak](https://trade.padre.gg/trade/solana/2XAziwm5nZRYd7bA38AARuYrR9RyHM9M1XJaSqPupump) | LIVE +15s | failed: a holder has 15.5%; 101 insider-network wallets | $0.2k | 07:07 time stop 55 min (no trades since) @ $1.5k | +773% (+0.2999 SOL) |
| 07:01 | [Decembear](https://trade.padre.gg/trade/solana/EonNMSTm6zocD2bvMd8QCQkjhdaK6n5y8DwC2tCApump) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle); fir | $5.7k | 07:05:46 stop (live) @ $2.8k | -54% (-0.0325 SOL) |
| 06:03 | [KMS](https://trade.padre.gg/trade/solana/9QagMt2kDDe4Ra1J8Y2Y7wNUv8ignQsJiKFN6mUhpump) | LIVE +15s | failed: already dumped 54% from its high in the last 15 mi | $3.5k | 07:04 time stop 55 min (no trades since) @ $1.9k | -46% (-0.0176 SOL) |
| 06:43 | [Samsung](https://trade.padre.gg/trade/solana/pCuLoKcEkn9i19M2Sni4yr9dH5KdvC3zJ11E3N4pump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $26.4k | 06:57:04 target +60% (live) @ $42.3k | +56% (+0.0214 SOL) |
| 06:24 | [BURN](https://trade.padre.gg/trade/solana/3CBzkuzud7nGiS3H5x3XD1wagyMJosu4EzeuLnz2BURN) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle); fir | $6.2k | 06:56:07 target +60% (live) @ $9.8k | +53% (+0.0211 SOL) |
| 05:50 | [QTARD](https://trade.padre.gg/trade/solana/j6EppSQsrePHFRH7Ffa139VEhDXYxP5FQuqZVDkpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; a  | $0.1k | 06:52 time stop 55 min (no trades since) @ $1.3k | +1145% (+0.4394 SOL) |
| 05:48 | [ACT:Q](https://trade.padre.gg/trade/solana/8i6PsoRKHZokfX52BB5uJE6ikkCBYa1baVLoeq9Rpump) | LIVE +15s | failed: 10 wallets bought in the launch block (bundle); fi | $2.4k | 06:49 time stop 55 min (no trades since) @ $2.2k | -15% (-0.0057 SOL) |
| 05:50 | [QN](https://trade.padre.gg/trade/solana/2nEFyaoarmNoDe5t1CsTENAipABaN99gZr9D2EvPpump) | LIVE +15s | failed: already dumped 77% from its high in the last 15 mi | $3.7k | 06:46:42 time stop 55 min (live) @ $2.1k | -46% (-0.0178 SOL) |
| 05:50 | [QI](https://trade.padre.gg/trade/solana/34RWarBQahPQm8eSXcNnMVrudvp1aNmqkGtasRuZyLVE) | LIVE +15s | failed: already dumped 57% from its high in the last 15 mi | $3.1k | 06:45:26 time stop 55 min (live) @ $2.0k | -37% (-0.0141 SOL) |
| 06:38 | [REKEY](https://trade.padre.gg/trade/solana/BoGRrBkWnUuZgdCqav9WS9yV8hf8z54dxEHwGCtpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $20.3k | 06:41:47 target +60% (live) @ $32.5k | +56% (+0.0214 SOL) |
| 06:10 | [NIO](https://trade.padre.gg/trade/solana/4P3P7tpnditdU6oJh2xEc6nm4jVhMSNnFrGKqezvHtb3) | LIVE +15s | failed: 12 wallets bought in the launch block (bundle); ti | $5.8k | 06:39:23 stop (live) @ $2.8k | -54% (-0.0209 SOL) |
| 05:31 | [PGP](https://trade.padre.gg/trade/solana/D4iQhqZZx3YQ3grQHML6cQf2op9Er9HNNnHZfCbhEAEQ) | LIVE +15s | failed: already dumped 52% from its high in the last 15 mi | $3.5k | 06:35 time stop 55 min (no trades since) @ $2.2k | -39% (-0.0162 SOL) |
| 05:30 | [QPAD](https://trade.padre.gg/trade/solana/HnzMBCVeDUeLo4ow6L6vd1tKhFHNFEMF6THyfV8Spump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle) | $3.6k | 06:34 time stop 55 min (no trades since) @ $2.3k | -40% (-0.0166 SOL) |
| 05:30 | [Wheel](https://trade.padre.gg/trade/solana/5MzF4oHZyG6uzyLDeXtoNb8JoTZLfVUvoFpDYPFvpump) | LIVE +15s | failed: 11 wallets bought in the launch block (bundle); fi | $15.2k | 06:21:01 target +60% (live) @ $24.3k | +53% (+0.0213 SOL) |
| 05:03 | [BTCAT](https://trade.padre.gg/trade/solana/HGgD8BQzp112C4ZnEZAPygEyjj1tbNHj6tULxapmpump) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle); fir | $2.2k | 06:06 time stop 55 min (no trades since) @ $2.0k | -15% (-0.0065 SOL) |
| 06:03 | [P=BQP](https://trade.padre.gg/trade/solana/H4iY6LGmdKhL1eVfoB6qsYuABZLBKMseUoTmvmzApump) | LIVE +15s | failed: 8 insider-network wallets | $4.9k | 06:05:38 target +60% (live) @ $7.9k | +53% (+0.0202 SOL) |
| 04:57 | [Offchain](https://trade.padre.gg/trade/solana/2BnYMyxGYYvXCidr4wfJqdoZKyekRwXXdgLcGpZcpump) | LIVE +15s | failed: already dumped 62% from its high in the last 15 mi | $2.1k | 06:00 time stop 55 min (no trades since) @ $2.0k | -9% (-0.0042 SOL) |
| 05:54 | [NQP](https://trade.padre.gg/trade/solana/331U5BfQLWVGWgRKwdUfM5aU14ESuNh4nrJKqqLdRzhm) | LIVE +15s | failed: fell 26% while being checked | $6.7k | 05:59:25 target +60% (live) @ $10.7k | +53% (+0.0198 SOL) |
| 04:50 | [PqSC](https://trade.padre.gg/trade/solana/5H3B6V3HeMrP3NBEXraP2et1uETgu2hRg4k7UMYpcEmw) | LIVE +15s | failed: already dumped 54% from its high in the last 15 mi | $3.7k | 05:50 time stop 55 min (no trades since) @ $2.0k | -48% (-0.0208 SOL) |
| 05:37 | [PC](https://trade.padre.gg/trade/solana/GDTJi6v4GgDRtnRN1Qi2HhvQ13J2irzpowYcVoL5pump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $16.9k | 05:48:38 stop (live) @ $8.2k | -53% (-0.0221 SOL) |
| 05:13 | [AMOR](https://trade.padre.gg/trade/solana/9mUfX6SGgJYySrdPGBGpRJo8amMj68GSK82J7c7eWhAu) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $48.5k | 05:44:03 stop (live) @ $23.5k | -53% (-0.0228 SOL) |
| 05:02 | [PQI](https://trade.padre.gg/trade/solana/8AsocvboVZPn1DyF9BDjEzNCacQkSSTUjd427egBpump) | LIVE +15s | failed: only 76 holders; dev wallet has 1000+ transactions | $5.2k | 05:43:43 stop (live) @ $2.5k | -54% (-0.0245 SOL) |
| 05:25 | [PQC](https://trade.padre.gg/trade/solana/DQN6912csq6HSGLpe4f9odPNsLAYSs1w5hpyNNMcuyn3) | LIVE +15s | failed: fell 21% while being checked; a holder has 6.6%; o | $4.0k | 05:34:07 target +60% (live) @ $6.4k | +53% (+0.0213 SOL) |
| 04:30 | [WPM](https://trade.padre.gg/trade/solana/wbojc44EQ74mPtddUXUAhMtB1hkZVSoqb7nCWctPRDT) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle); fir | $2.4k | 05:32 time stop 55 min (no trades since) @ $2.0k | -21% (-0.0090 SOL) |
| 05:27 | [CATACLYSM](https://trade.padre.gg/trade/solana/7j2U6CRPMCPPVQShsS1mVb1RQbc82g9fKNtVg6cLpump) | LIVE +15s | failed: a holder has 14.8%; 101 insider-network wallets | $22.8k | 05:30:16 target +60% (live) @ $36.6k | +56% (+0.0225 SOL) |
| 05:21 | [Pixel](https://trade.padre.gg/trade/solana/AmwfTUgQ7w4BDiJFPZqapCFZJJP6z87Ruuh6HHDjpump) | LIVE +15s | failed: 12 wallets bought in the launch block (bundle); fi | $9.1k | 05:26:28 target +60% (live) @ $14.6k | +53% (+0.0213 SOL) |
| 05:15 | [BUFFETT](https://trade.padre.gg/trade/solana/8tNwGPLVcRKxEhYd1WgisS5T6pBBDrfkrfFKEbG5pump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; only 32 holder | $6.1k | 05:26:26 stop (live) @ $3.0k | -54% (-0.0232 SOL) |
| 05:13 | [QCash](https://trade.padre.gg/trade/solana/Cz4Kyd76fAdSq4BGpzn2gBDH5x76Hk57Av3W7wWqpump) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle) | $24.7k | 05:16 stop @ $12.0k | -54% (-0.0232 SOL) |
| 05:02 | [Edward](https://trade.padre.gg/trade/solana/FoPTrPxLge5QWs3WA4u2GeXWxUw85cxE9hu2YyjUpump) | LIVE +15s | failed: 6 insider-network wallets | $18.5k | 05:05 stop @ $9.0k | -54% (-0.0245 SOL) |
| 04:16 | [wCAT](https://trade.padre.gg/trade/solana/3hmBnZKYu4mbKYKYnh28u4mHJWRxisgPuKU9jfsjpump) | LIVE +15s | failed: bundle/first-buyer wallets still hold 7% (Terminal | $2.6k | 05:15:33 time stop 55 min (live) @ $2.0k | -25% (-0.0117 SOL) |
| 04:30 | [SOPRANOS](https://trade.padre.gg/trade/solana/6BiLWSmppHRLsdkEgrNBcwZJda2m3c6dZtqvWsEmpump) | LIVE +15s | failed: only 43 holders; dev wallet has 1000+ transactions | $5.5k | 05:08 stop @ $2.7k | -54% (-0.0231 SOL) |
| 04:54 | [Hooks](https://trade.padre.gg/trade/solana/7eQNps4YP7eDFztaF5UoPrFoctHZo5iQYuzYoc7Lpump) | LIVE +15s | failed: only 81 holders; dev wallet has 1000+ transactions | $5.1k | 05:02:31 stop (live) @ $2.5k | -54% (-0.0238 SOL) |
| 05:00 | [INSIDER](https://trade.padre.gg/trade/solana/23rhnmyeJqfi4XChKKHgFTPvBY9VPE3pWJT2k6Sdpump) | LIVE +15s | failed: a holder has 8.9%; 104 insider-network wallets | $17.5k | 05:01:09 target +60% (live) @ $28.0k | +56% (+0.0248 SOL) |
| 04:03 | [RSI](https://trade.padre.gg/trade/solana/DtT8t4KRmutfkEEXE5gXAsf86nWtnahL9JUt5ayXpump) | LIVE +15s | failed: a holder has 20.1%; top 10 hold 35% | $29.5k | 04:57:10 time stop 55 min (live) @ $30.5k | +1% (+0.0005 SOL) |
| 04:53 | [Buppnut](https://trade.padre.gg/trade/solana/6PurG3RvArb2hDG7AwQJa2X5W6C2Se9PNm6XUifkpump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle) | $3.8k | 04:54:12 target +60% (live) @ $6.0k | +53% (+0.0229 SOL) |
| 03:48 | [Zaar](https://trade.padre.gg/trade/solana/4FbbnGHJNMFKe2b4RQC7FRjApeye1QQsCtvndmjfpump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle) | $14.0k | 04:42:39 time stop 55 min (live) @ $17.8k | +21% (+0.0093 SOL) |
| 04:32 | [QEPE](https://trade.padre.gg/trade/solana/CMQGJSuCj3nRCaCu2oPDTMj6KNSAa49DDNA4zKEipump) | LIVE +15s | failed: 11 insider-network wallets | $14.7k | 04:39:29 stop (live) @ $7.1k | -54% (-0.0232 SOL) |
| 04:35 | [PQC](https://trade.padre.gg/trade/solana/CUSR7fWKDHNBybcjA4DQhSAK6Kbp49qa6z8YhcFyhsbP) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); a h | $8.2k | 04:37:58 target +60% (live) @ $13.1k | +53% (+0.0222 SOL) |
| 04:32 | [BONECAT](https://trade.padre.gg/trade/solana/4uSfQvUjAy9zQ5zrtjEGXNzcGwPfUe9igsgJvqfbpump) | LIVE +15s | failed: 102 insider-network wallets | $36.6k | 04:36:15 target +60% (live) @ $58.6k | +56% (+0.0241 SOL) |
| 03:38 | [BUFFVAULT](https://trade.padre.gg/trade/solana/AXprSUbByX6KNqa647ugbyRoYnaKCYKJHtCYL1mwpump) | LIVE +15s | failed: 12 top wallets first used in the same 10 min (wall | $6.1k | 04:36:09 time stop 55 min (live) @ $5.4k | -15% (-0.0068 SOL) |
| 04:32 | [Kattobu](https://trade.padre.gg/trade/solana/6fLBzuAMCJm8LKFK48GN6xdguL6wN2iqy2A2e9GDpump) | LIVE +15s | failed: a holder has 9.2%; top 10 hold 36%; only 75 holder | $9.7k | 04:35:11 stop (live) @ $4.7k | -54% (-0.0225 SOL) |
| 04:32 | [PQC](https://trade.padre.gg/trade/solana/7qiUHFVELgxEVAnAL5btDe3BpM7vWKnqMQP9Czbdpump) | LIVE +15s | failed: 9 insider-network wallets | $7.7k | 04:32:57 target +60% (live) @ $12.3k | +53% (+0.0228 SOL) |
| 03:59 | [TELEX](https://trade.padre.gg/trade/solana/TeLEXGPRXU4exJfQhfPb39Z6fG3RvKJf5KfJs6CDJ4v) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); fir | $4.3k | 04:32:11 stop (live) @ $2.1k | -54% (-0.0239 SOL) |
| 04:24 | [PoWH](https://trade.padre.gg/trade/solana/v6kY2sHhkcZXqBQupcUzSicwULudyx8EWAJgrbfpump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); fir | $27.6k | 04:25:03 stop (live) @ $13.4k | -54% (-0.0237 SOL) |
| 04:22 | [BAPLE](https://trade.padre.gg/trade/solana/26xzozXPH6C7mP6ZRLFbnoHfjQ28LZgYT4vaxMU2pump) | LIVE +15s | failed: dev holds 32.6%; top 10 hold 34% | $303.3k | 04:28:11 target +60% (live) @ $485.3k | +56% (+0.0267 SOL) |
| 04:19 | [PQC](https://trade.padre.gg/trade/solana/4ZKxbtKDv9MF34Mc3AfF1qf7qqquBgwuxV87SAeNDvvj) | LIVE +15s | failed: already dumped 80% from its high in the last 15 mi | $25.4k | 04:25:13 stop (live) @ $12.2k | -54% (-0.0251 SOL) |
| 03:28 | [VAULT](https://trade.padre.gg/trade/solana/AQZFaT7zBYMSPhGajNQJCoicuNwt9gBzgHnfxwWPpump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle) | $4.4k | 04:23:23 time stop 55 min (live) @ $2.2k | -52% (-0.0243 SOL) |
| 04:16 | [BUFFETT](https://trade.padre.gg/trade/solana/BzTqCqztXFt4aLqUKdaLGP6FDmwKuHcaezXgjWF8pump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $24.0k | 04:21:38 gap through stop (live) @ $0.3k | -99% (-0.0459 SOL) |
| 04:11 | [ELEPUSSY](https://trade.padre.gg/trade/solana/2CtB4tkzNkmCTShR9KfjgYX2sRSJkNj9kccd2hG3pump) | LIVE +15s | failed: 13 top wallets first used in the same 10 min (wall | $6.7k | 04:21:16 target +60% (live) @ $10.7k | +53% (+0.0240 SOL) |
| 04:03 | [SHIELD](https://trade.padre.gg/trade/solana/BPiyprWCyR4BtFAWBpEXdAFxn7PKrGhtrrMDdEQDpump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); fir | $5.7k | 04:11:51 target +60% (live) @ $9.1k | +53% (+0.0236 SOL) |
| 03:07 | [Heretic](https://trade.padre.gg/trade/solana/FCCgZvpfou27SsSR2PmuUhd5hC1A2xFRQmkcgFx8pump) | LIVE +15s | failed: already dumped 83% from its high in the last 15 mi | $2.8k | 04:08 time stop 55 min (no trades since) @ $2.1k | -29% (-0.0134 SOL) |
| 03:07 | [BURN](https://trade.padre.gg/trade/solana/3tYJtKntNjZRKVHRWqg1sVVTWWTVikkGACuCR62jpump) | LIVE +15s | failed: already dumped 55% from its high in the last 15 mi | $3.7k | 04:05:42 time stop 55 min (live) @ $2.1k | -47% (-0.0215 SOL) |
| 03:13 | [TERMINUS](https://trade.padre.gg/trade/solana/egBccymGhMrDYD3aEWzU8w85Lh9HzHn5KyntNDLpump) | LIVE +15s | failed: dev holds 79.3%; only 24 holders | $3.05M | 04:04:36 target +60% (live) @ $4.89M | +56% (+0.0262 SOL) |
| 03:40 | [FLOXEN](https://trade.padre.gg/trade/solana/5feGcGvfE8PdeboigSwGTMCZuPcwf2HGtEKEMKdxpump) | LIVE +15s | failed: a holder has 6.5%; top 10 hold 31%; only 70 holder | $12.3k | 04:02:31 target +60% (live) @ $19.7k | +53% (+0.0234 SOL) |
| 02:55 | [Buffett](https://trade.padre.gg/trade/solana/Adjqf2F4FvRHtvBxrTUt4KTwSnkSW1vNqPc97Dtwpump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle); a h | $2.2k | 03:58 time stop 55 min (no trades since) @ $2.0k | -10% (-0.0048 SOL) |
| 03:51 | [BUFFETT](https://trade.padre.gg/trade/solana/564hyUdxYS3EohWSq1NqPdxnyr6TViCQFK5cab9kpump) | LIVE +15s | failed: dev holds 11.2%; a holder has 6.9%; top 10 hold 31 | $30.8k | 03:58:03 target +60% (live) @ $49.3k | +56% (+0.0250 SOL) |
| 03:40 | [GRETA](https://trade.padre.gg/trade/solana/DqbFmA2tjTQPKjDmjdjGjy4o53tgD11ehXqLqUXfpump) | LIVE +15s | failed: 21 insider-network wallets | $14.5k | 03:56:31 stop (live) @ $7.0k | -54% (-0.0236 SOL) |
| 02:52 | [clavhitular](https://trade.padre.gg/trade/solana/5Yw2sWi4Qhaxm6ov5L6mwsH17jWZS9JfuwrS3e8opump) | LIVE +15s | failed: only 64 holders; dev wallet has 1000+ transactions | $4.4k | 03:47:53 time stop 55 min (live) @ $6.0k | +32% (+0.0156 SOL) |
| 02:49 | [Frosty](https://trade.padre.gg/trade/solana/AhdcViow3RY9GPB3dee96nG2mKitfFRmoXxiSqTKpump) | LIVE +15s | ok | $7.0k | 03:45:12 time stop 55 min (live) @ $6.8k | -7% (-0.0033 SOL) |
| 03:39 | [Epstein Files](https://trade.padre.gg/trade/solana/B58MjJWHx9DKXr6jfMZnzrEhuWfahAZUEvXeem8Apump) | LIVE +15s | failed: 3 top holders hold exactly the same % | $5.2k | 03:39:06 stop (live) @ $2.5k | -54% (-0.0243 SOL) |
| 02:35 | [Epstein Files](https://trade.padre.gg/trade/solana/GiebZgFyrS29h5nhPbjaW9vh9oNkjh4nLVzef2Jupump) | LIVE +15s | failed: 4 top holders hold exactly the same %; only 82 hol | $6.0k | 03:33 time stop 55 min @ $5.5k | -12% (-0.0060 SOL) |
| 03:11 | [SLOPAGAND](https://trade.padre.gg/trade/solana/AFAFLKZFS2kdoSLEAukmaoU3onD2yfPbXvnehshvpump) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle) | $8.0k | 03:27:57 stop (live) @ $3.9k | -54% (-0.0244 SOL) |
| 03:13 | [AUDIOTWIN](https://trade.padre.gg/trade/solana/H9ahSiG37BpCxQPaNpG1j9AZmb1jSE5dwCBstL4Xpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; dev hold | $74.1k | 03:26 target +60% @ $118.5k | +56% (+0.0262 SOL) |
| 02:55 | [Berkshire](https://trade.padre.gg/trade/solana/4bCBXNbNDLeK9fkbkhbU2R9ZBbMdbiNtoobstkRm22tQ) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); onl | $7.1k | 03:24:53 stop (live) @ $3.4k | -54% (-0.0252 SOL) |
| 02:54 | [LickCat](https://trade.padre.gg/trade/solana/BCuKaQmvZf6uFPman2otzG62hoygA153dZ3ihrNLpump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle); fir | $7.2k | 03:13:13 target +60% (live) @ $11.5k | +53% (+0.0249 SOL) |
| 02:39 | [Danielle](https://trade.padre.gg/trade/solana/EGE5K93nTqEQJ8dahn6KYKfqNrtKBGrW6jskrvzBpump) | LIVE +15s | failed: only 88 holders; dev wallet has 1000+ transactions | $6.5k | 03:05:20 stop (live) @ $3.1k | -54% (-0.0277 SOL) |
| 02:47 | [Buffett](https://trade.padre.gg/trade/solana/HmRmpiHSfYs6igJyX3VQgZuhSkVPVAiV58e3vUTipump) | LIVE +15s | failed: 8 insider-network wallets | $19.6k | 02:52:55 stop (live) @ $9.1k | -56% (-0.0285 SOL) |
| 02:39 | [GTA 6](https://trade.padre.gg/trade/solana/B6UFJ1sLrAJPF84x7b4MgoTLq3h79pD7DzscxZ8Gpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $40.6k | 02:50:19 gap through stop (live) @ $1.9k | -96% (-0.0493 SOL) |
| 01:45 | [Trader](https://trade.padre.gg/trade/solana/6R4cwCevb6sLCg1xzuTRVUmm3jCTRTqnMSJ25c4xpump) | LIVE +15s | failed: already dumped 62% from its high in the last 15 mi | $2.4k | 02:47 time stop 55 min (no trades since) @ $2.1k | -17% (-0.0084 SOL) |
| 01:48 | [BUFFETT](https://trade.padre.gg/trade/solana/4gNFAoYRHHnUoUFscYBcCw15dtV6wfm31yJ1Nbqbpump) | LIVE +15s | failed: dev holds 11.1% | $14.2k | 02:44:11 time stop 55 min (live) @ $13.7k | -8% (-0.0039 SOL) |
| 02:07 | [MrBeast](https://trade.padre.gg/trade/solana/41csuXF9PxUYxqP61egYx7TcSfF5NrE1voWmLpZapump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $23.0k | 02:36:14 target +60% (live) @ $36.8k | +53% (+0.0269 SOL) |
| 02:16 | [TikTok US](https://trade.padre.gg/trade/solana/ZV3Z1UnzL865X85MHo9tQP9cGVrRc9mR55noEycpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $27.0k | 02:35:18 target +60% (live) @ $43.2k | +56% (+0.0292 SOL) |
| 02:30 | [Jew](https://trade.padre.gg/trade/solana/8U6AiwojqQGtZTATq1iiRJ7oRS9caJ2NEQoVfKkVpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $5.9k | 02:33:05 stop (live) @ $2.9k | -54% (-0.0269 SOL) |
| 02:25 | [SENTRY](https://trade.padre.gg/trade/solana/XFWL2EK9HaFGzxN5TXuiYXTUPijfZsJk1FNQzMmLFBc) | LIVE +15s | ok | $12.6k | 02:29:06 target +60% (live) @ $20.1k | +53% (+0.0252 SOL) |
| 01:28 | [NOF](https://trade.padre.gg/trade/solana/zPKd1Efc3koFDskVoFsZJ599rgc49exjsm2XsRypump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $432.93M | 02:28 time stop 55 min (no trades since) @ $429.64M | -3% (-0.0016 SOL) |
| 02:07 | [GTA6 Coin](https://trade.padre.gg/trade/solana/FdQhCUVthDbx6g4FdB2bTbcjCR4GKYMfutFDjLEfpump) | LIVE +15s | failed: a holder has 7.1%; top 10 hold 41% | $26.7k | 02:26:33 target +60% (live) @ $42.8k | +56% (+0.0284 SOL) |
| 02:23 | [BAPLE](https://trade.padre.gg/trade/solana/FT3mGoQUkJWH5ozEXYrL9MmSxDEihNAfeieCmYwcpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $326.2k | 02:23:54 gap through stop (live) @ $128.5k | -62% (-0.0302 SOL) |
| 02:12 | [NELK](https://trade.padre.gg/trade/solana/CwNA75XsjktLuVo35CBczS4hfmaczqGk2mEuisChpump) | LIVE +15s | failed: dev holds 10.5%; a holder has 4.5%; only 83 holder | $6.1k | 02:23:01 gap through stop (live) @ $2.1k | -68% (-0.0355 SOL) |
| 02:12 | [STREAMERMAS](https://trade.padre.gg/trade/solana/GraHFHQwttku4PpiyXEYvQtE1WfMStruRCM2BYFYpump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle); Rug | $6.5k | 02:17:52 stop (live) @ $3.2k | -54% (-0.0280 SOL) |
| 02:10 | [moss](https://trade.padre.gg/trade/solana/A1oPNAUprQMtNZopsN7c5bjKwuH7SabP8Mv9UZHgpump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); fir | $25.3k | 02:11 target +60% @ $40.5k | +53% (+0.0268 SOL) |
| 01:16 | [Anthropic](https://trade.padre.gg/trade/solana/jfxXanXeokfUUeLSE5Z9UeKqPVJnKWssvK8D63apump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $38.4k | 02:10:48 time stop 55 min (live) @ $45.8k | +16% (+0.0047 SOL) |
| 01:58 | [Qmine](https://trade.padre.gg/trade/solana/G31XxJvZe2YQU3SExQSTFnCQPZTVeMSD4wxKtTpWmine) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); fir | $2.2k | 02:05:55 target +60% (live) @ $3.5k | +53% (+0.0256 SOL) |
| 01:05 | [LARPMAS](https://trade.padre.gg/trade/solana/masXUPvawxPVN6VhUsV46AepeM4JiTSoesjSfubYh8P) | LIVE +15s | failed: 7 wallets bought in the launch block (bundle) | $2.4k | 02:05 time stop 55 min (no trades since) @ $2.1k | -18% (-0.0053 SOL) |
| 01:56 | [BUFFETT](https://trade.padre.gg/trade/solana/5Af6SvgKUvuYYMDJoxHZuX4L3WBu8d4rNmXR7QCJpump) | LIVE +15s | failed: dev holds 11.1% | $14.9k | 01:59:27 target +60% (live) @ $23.8k | +53% (+0.0256 SOL) |
| 01:43 | [BUFFETT](https://trade.padre.gg/trade/solana/CryxVKxjTAka49GuPEXnhFMje8JtgWPb2A9qbjBppump) | LIVE +15s | failed: dev holds 11.1% | $15.5k | 01:54 stop @ $7.5k | -54% (-0.0259 SOL) |
| 01:27 | [TikTok US](https://trade.padre.gg/trade/solana/5ob6KvjGvhWVQAsudzkYk82HMoDM4NYmzLVo6VMpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $29.8k | 01:52:46 target +60% (live) @ $47.7k | +56% (+0.0278 SOL) |
| 00:40 | [BANKER](https://trade.padre.gg/trade/solana/JAUVmcqNiTABe1nZDwXUqW9FJCnD4GfACLEPghxApump) | LIVE +15s | failed: bundle/first-buyer wallets still hold 5% (Terminal | $2.1k | 01:40 time stop 55 min (no trades since) @ $2.1k | -5% (-0.0017 SOL) |
| 00:40 | [PATATE](https://trade.padre.gg/trade/solana/7obJAHqyWsmFQjwHj2giBik9fD9gD25fynjG3w1ipump) | LIVE +15s | failed: 5 wallets bought in the launch block (bundle); onl | $5.3k | 01:39:53 time stop 55 min (live) @ $3.8k | -32% (-0.0100 SOL) |
| 00:43 | [Kakapo](https://trade.padre.gg/trade/solana/55htpU7uyrWXurgqehH988Yq4phFZxxYbygJb5ULpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $17.4k | 01:35:36 stop (live) @ $8.1k | -55% (-0.0173 SOL) |
| 00:20 | [GROKIA](https://trade.padre.gg/trade/solana/J69xMbY19FYaXo4JTGo2gJFew38t1TLcGBgDFVhJpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $0.1k | 01:24 time stop 55 min (no trades since) @ $1.4k | +1322% (+0.4318 SOL) |
| 00:18 | [moss](https://trade.padre.gg/trade/solana/HYwg222LuqK1Sqtjyy3vF4Gmhux5LuuzpuSFfbjspump) | LIVE +15s | failed: already dumped 55% from its high in the last 15 mi | $2.1k | 01:23 time stop 55 min (no trades since) @ $2.1k | -5% (-0.0017 SOL) |
| 01:16 | [NEON](https://trade.padre.gg/trade/solana/AgnAmtYN7pvGQ5mrNpjbkaXrN3huarXnimy61rDgpump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle) | $8.0k | 01:19:49 stop (live) @ $3.9k | -54% (-0.0160 SOL) |
| 01:16 | [quantasm](https://trade.padre.gg/trade/solana/DoRwBVwGjUrmZqs2eJYoaWG4czVVZzaFyevfDxf3pump) | LIVE +15s | failed: a holder has 10.3% | $8.4k | 01:18:07 stop (live) @ $4.1k | -53% (-0.0157 SOL) |
| 00:12 | [USAWHALE](https://trade.padre.gg/trade/solana/A41xtQcn9CaoJsEsR2seDM5ZgshzeeedR2NYowMKpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $2.4k | 01:15 time stop 55 min (no trades since) @ $3.2k | +29% (+0.0102 SOL) |
| 01:12 | [Epstein Files](https://trade.padre.gg/trade/solana/8TafzKmaAxehAMmfFo1YxM4LooevqYWK7Xh95bVYpump) | LIVE +15s | ok | $5.4k | 01:12:31 target +60% (live) @ $8.6k | +53% (+0.0151 SOL) |
| 01:12 | [Epstein Files](https://trade.padre.gg/trade/solana/5w2jfdNngBAqjqSxjNeeEkx2NAjVxbAB7gMZvJqxpump) | LIVE +15s | failed: a holder has 5.8%; top 10 hold 32% | $24.3k | 01:11:32 gap through stop (live) @ $8.9k | -64% (-0.0184 SOL) |
| 01:12 | [forma](https://trade.padre.gg/trade/solana/Aj266TibTkzLXRUqs9qAFXdmMFkkaRR2BxWe6tznpump) | LIVE +15s | failed: bundle/first-buyer wallets still hold 7% (Terminal | $10.6k | 01:11:53 target +60% (live) @ $17.0k | +53% (+0.0151 SOL) |
| 01:05 | [TWIN](https://trade.padre.gg/trade/solana/G5qsRcW6wXui5gj1SRYZ7JsTTzfb4pjCEVuFbsnDpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $24.0k | 01:10:04 target +60% (live) @ $38.5k | +56% (+0.0164 SOL) |
| 01:08 | [2027](https://trade.padre.gg/trade/solana/45cu1NtoBLZ2kiFB2aQ1wAFZHRAx81EAWMQQuKf6pump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); fir | $16.1k | 01:09:29 stop (live) @ $7.8k | -54% (-0.0154 SOL) |
| 00:43 | [FIGHT](https://trade.padre.gg/trade/solana/36SLn6GyvMi2cEiKHS6MCAUi9Va1okL8k9LmfPVWpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 35 | $9.0k | 01:04:56 stop (live) @ $4.3k | -54% (-0.0169 SOL) |
| 00:06 | [BUFFVAULT](https://trade.padre.gg/trade/solana/4pYdJxnff6zUyhf68hafopAGqeVwBVMySZMzwaxhpump) | LIVE +15s | failed: 8 top holders hold exactly the same % | $5.6k | 01:05:05 time stop 55 min (live) @ $5.5k | -7% (-0.0026 SOL) |
| 23:58 | [BUFFVAULT](https://trade.padre.gg/trade/solana/DrEABWBqjhw98AbidoVuSCh3uAS4fPk9aGu4Mj1Epump) | LIVE +15s | failed: 7 top holders hold exactly the same % | $5.9k | 00:55:44 time stop 55 min (live) @ $5.6k | -8% (-0.0030 SOL) |
| 00:53 | [Anthropic](https://trade.padre.gg/trade/solana/ksh2qiT8xadmhoPrAmhjGK5GyL2UayLydcFiypopump) | LIVE +15s | failed: dev holds 8.8%; only 38 holders | $6.2k | 00:54:29 gap through stop (live) @ $2.4k | -64% (-0.0196 SOL) |
| 00:40 | [RESET](https://trade.padre.gg/trade/solana/HMeByqhHMw5uC4VsbACPFj2k1nHPTEjZU2h67g4xJuyd) | LIVE +15s | failed: already dumped 52% from its high in the last 15 mi | $4.8k | 00:46:09 stop (live) @ $2.3k | -54% (-0.0169 SOL) |
| 00:17 | [POS](https://trade.padre.gg/trade/solana/DvSm9ThyzWRXQr1QAXgtzsthsE9XhTtACDrXSsoMpump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle); DEX | $9.0k | 00:41:06 target +60% (live) @ $14.3k | +53% (+0.0169 SOL) |
| 00:30 | [POOCH](https://trade.padre.gg/trade/solana/EWUHx9DrPszzt3hjCoawnWGC3mVVAoU9KqfHnQdXpump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle) | $18.5k | 00:40:47 stop (live) @ $8.5k | -56% (-0.0173 SOL) |
| 23:47 | [woblie](https://trade.padre.gg/trade/solana/28QEKXa5rkx9eNBNcrYfmy3jCaT45ynuD7aqTzmXpump) | LIVE +15s | failed: dev holds 10.0% | $7.5k | 00:39:40 stop (live) @ $3.5k | -55% (-0.0221 SOL) |
| 00:30 | [POOCH](https://trade.padre.gg/trade/solana/GMis4xYZsar56c9cpVnExcFyGRj9XpS5bCjwwiDepump) | LIVE +15s | failed: a holder has 11.3%; top 10 hold 64%; 10 insider-ne | $30.1k | 00:38:59 target +60% (live) @ $48.1k | +56% (+0.0172 SOL) |
| 00:30 | [Bully](https://trade.padre.gg/trade/solana/36bwUmCjuGjKEaopgDYHF4NjJNgpmLnzTUNgzLttpump) | LIVE +15s | failed: a holder has 14.4%; top 10 hold 37%; 65 insider-ne | $28.3k | 00:36:10 target +60% (live) @ $45.2k | +56% (+0.0172 SOL) |
| 23:21 | [BAGCHECK](https://trade.padre.gg/trade/solana/HQ63kAKNhEPvFasP1jEFeffupu2cmM11s7oZiqyagaEb) | LIVE +15s | failed: fell 78% while being checked; already dumped 79% f | $2.0k | 00:23 time stop 55 min (no trades since) @ $2.0k | -6% (-0.0029 SOL) |
| 00:14 | [Anthropic](https://trade.padre.gg/trade/solana/PWYtQx9j9jEJbYCuXkxHZg3B6rWAuZuNt3D6ooepump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $27.2k | 00:22:09 gap through stop (live) @ $1.2k | -96% (-0.0341 SOL) |
| 23:18 | [$SQSHY](https://trade.padre.gg/trade/solana/7m3bnpFwfiDfgsQo6BFg9Pz9LRh1Tw5n1pTob62ppump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $51.9k | 00:20 time stop 55 min (no trades since) @ $50.8k | -6% (-0.0028 SOL) |
| 00:17 | [Jimmy](https://trade.padre.gg/trade/solana/CteV3x5jJHzaU3Yq9pwsnQ2b25GwaRUF5BYRitzrpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $45.5k | 00:19:14 target +60% (live) @ $72.9k | +56% (+0.0178 SOL) |
| 00:12 | [RHOSIE](https://trade.padre.gg/trade/solana/7ejj9v17gLi9RRA49Q3Uvi3bZgE5v2fm1fD6jsvhpump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle); fir | $6.5k | 00:15:32 stop (live) @ $3.2k | -54% (-0.0192 SOL) |
| 00:14 | [GROKIA](https://trade.padre.gg/trade/solana/3foh1Bd72SZgRT3XzVqNpzfJmvkJnhLLdU3vn6Gjpump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $15.1k | 00:14:25 gap through stop (live) @ $0.1k | -100% (-0.0356 SOL) |
| 00:03 | [0x](https://trade.padre.gg/trade/solana/HgVL68JBHMsAcAtjKJUCd8vNLQXJzadAznpdh5fwpump) | LIVE +15s | ok | $12.6k | 00:14:40 stop (live) @ $6.1k | -54% (-0.0196 SOL) |
| 00:03 | [CTA](https://trade.padre.gg/trade/solana/CRVohvMwN97RFANQyhZeenCB2sbw5vnV5tjGkqxYpump) | LIVE +15s | failed: 18 insider-network wallets | $6.5k | 00:13:21 stop (live) @ $3.1k | -54% (-0.0196 SOL) |
| 23:56 | [GTA6 Coin](https://trade.padre.gg/trade/solana/DXjYtMfwWutcSj9JUbWNM38oWUB8uwAE1NE2KyKepump) | LIVE +15s | failed: dev holds 11.1%; a holder has 7.3%; top 10 hold 39 | $22.5k | 00:13:40 target +60% (live) @ $36.0k | +53% (+0.0196 SOL) |
| 00:06 | [MEMETEAM](https://trade.padre.gg/trade/solana/teamiNgZfcamNbbMiRFn1rc7eFDVUKgRwCL6a7YhvTr) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $22.4k | 00:07:09 stop (live) @ $10.9k | -53% (-0.0194 SOL) |
| 00:03 | [ALONBUFF](https://trade.padre.gg/trade/solana/G5M61TCJxiTJJoN5agHwbddVAVccHQjJikPmnAk2pump) | LIVE +15s | failed: dev holds 23.6%; a holder has 5.8%; top 10 hold 38 | $10.0k | 00:04:54 stop (live) @ $4.9k | -53% (-0.0193 SOL) |
| 23:34 | [BFT's Legacy](https://trade.padre.gg/trade/solana/DskEVSg8fUfeZz5dHzfNJHXRoGzsXDRB7uJmyakbpump) | LIVE +15s | failed: a holder has 4.5%; top 10 hold 32% | $37.7k | 00:04:43 target +60% (live) @ $60.3k | +56% (+0.0235 SOL) |
| 23:27 | [BALTHAZAR](https://trade.padre.gg/trade/solana/JECnSMy94ZPMNEWNYzRJYqzY5PGyqk8SWoz7DmR4pump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); fir | $10.0k | 00:01:27 target +60% (live) @ $16.0k | +53% (+0.0233 SOL) |
| 23:02 | [THMRW](https://trade.padre.gg/trade/solana/28QD6j1qAJM4pXW5UXqNmFZQgRdKwjUs2k2hBbucpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; dev hold | $23.3k | 23:59:44 time stop 55 min (live) @ $19.2k | -21% (-0.0095 SOL) |
| 23:48 | [WINTER](https://trade.padre.gg/trade/solana/2dEsnNMNhJoeivXA54qzWCvMfUavr5NgsfYNAyKgpump) | LIVE +15s | failed: 77 insider-network wallets | $24.7k | 23:56:39 gap through stop (live) @ $9.4k | -64% (-0.0256 SOL) |
| 23:43 | [HAPPENS](https://trade.padre.gg/trade/solana/AXpfKDVfbYKrCSPJKo1Y7uj1xiTUgVzermMLyhV2pump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); fir | $4.8k | 23:51:48 stop (live) @ $2.3k | -54% (-0.0216 SOL) |
| 23:43 | [ODIE](https://trade.padre.gg/trade/solana/HwYnRUYx47mG6NH1dSsKb4J2jM896kyCCdfZq7fNrr9q) | LIVE +15s | ok | $6.7k | 23:51:15 stop (live) @ $3.3k | -54% (-0.0216 SOL) |
| 23:37 | [SOLANA](https://trade.padre.gg/trade/solana/GCCmxZZuJrnHahemJ1v22aQEZRZfJxR6V5be6VxSpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $94.1k | 23:47:42 stop (live) @ $45.6k | -53% (-0.0211 SOL) |
| 22:42 | [Mariah](https://trade.padre.gg/trade/solana/Fcp5JR8r62zEpjfzwg7QZzgpjGLxSQzWaUADLP6ceAaA) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle) | $10.5k | 23:43 time stop 55 min (no trades since) @ $6.8k | -39% (-0.0175 SOL) |
| 23:19 | [FWIP](https://trade.padre.gg/trade/solana/AzeZdSxF6g7BxDiemMmzKhfiSXXdoD3MALGqeJNR9Rrp) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle) | $12.3k | 23:39:35 target +60% (live) @ $19.7k | +53% (+0.0241 SOL) |
| 22:36 | [DURN](https://trade.padre.gg/trade/solana/6rUC4ToeMknKYKAgJ5ugkL4jht7dCeVdSPGcfHJz4CXE) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $0.3k | 23:37 time stop 55 min (no trades since) @ $0.2k | -44% (-0.0207 SOL) |
| 23:34 | [SANTA](https://trade.padre.gg/trade/solana/28QE5CuCGGqFapXD4YSPXr5jXyj1pA6ijXQLwtzHpump) | LIVE +15s | failed: already dumped 59% from its high in the last 15 mi | $7.3k | 23:36:57 stop (live) @ $3.6k | -54% (-0.0226 SOL) |
| 23:14 | [BUFFETT](https://trade.padre.gg/trade/solana/GT1BCQT7xrqdRxS4ANNcBonQvbEHKHNAkjg2BQCmpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 7.5%; only 93 holder | $15.9k | 23:28:15 gap through stop (live) @ $6.5k | -61% (-0.0256 SOL) |
| 22:31 | [CAC](https://trade.padre.gg/trade/solana/9DzEw1R8M7kBrjGBEUV5oyVdzXozRBa3VYHvv4Expump) | LIVE +15s | failed: a holder has 9.8%; top 10 hold 49%; 262 insider-ne | $35.5k | 23:27:58 time stop 55 min (live) @ $27.4k | -25% (-0.0125 SOL) |
| 23:17 | [FIGHT](https://trade.padre.gg/trade/solana/9V3H57JJEtV1DkiZ3QFH2GKT8n3YL7FhfX6WypYXpump) | LIVE +15s | failed: dev holds 9.5%; a holder has 5.2%; top 10 hold 34% | $5.9k | 23:24:31 gap through stop (live) @ $2.0k | -68% (-0.0292 SOL) |
| 23:16 | [LIANG](https://trade.padre.gg/trade/solana/h649hRTwuLGWh68BzEq8EZqburVdLoiX8ckRcV3pump) | LIVE +15s | failed: bundle/first-buyer wallets still hold 11% (Termina | $5.6k | 23:18:57 target +60% (live) @ $8.9k | +53% (+0.0229 SOL) |
| 23:08 | [BUFFETT](https://trade.padre.gg/trade/solana/C8Pur3yPcoTej5zFbdV7N7aykHcBviPA2B8ecZVpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; de | $26.6k | 23:18:00 target +60% (live) @ $42.6k | +56% (+0.0242 SOL) |
| 23:14 | [MoonMan](https://trade.padre.gg/trade/solana/2NKSnoNPoysEdBop4xpYZtkXTWXhPJYaVaRmKuRapump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $131.4k | 23:15:41 target +60% (live) @ $210.3k | +56% (+0.0235 SOL) |
| 23:07 | [Doxxed](https://trade.padre.gg/trade/solana/7o7rvSETpdDpVwPEPLUAUseS1pzMZL92yCe39JMppump) | LIVE +15s | ok | $7.9k | 23:12:03 target +60% (live) @ $12.6k | +53% (+0.0229 SOL) |
| 23:11 | [CLAUDE](https://trade.padre.gg/trade/solana/D5giRwoLauHPnX43PkcsBJzvtZ5K3TPEGrk76sA1tZzu) | LIVE +15s | failed: only 45 holders; dev wallet has 1000+ transactions | $5.3k | 23:11:40 stop (live) @ $2.6k | -54% (-0.0225 SOL) |
| 22:50 | [BUFFVAULT](https://trade.padre.gg/trade/solana/85piWpMErdYXKVP6rqx9h2tTegBtSsoetEGsGnDvpump) | LIVE +15s | failed: 7 top holders hold exactly the same %; only 72 hol | $6.1k | 23:08:53 stop (live) @ $2.9k | -54% (-0.0248 SOL) |
| 22:27 | [TUKTAKPOTATO](https://trade.padre.gg/trade/solana/D75QFn5R7Yr3o4VymGFTNFTMFSZAJAN8SsZS441qhpVe) | LIVE +15s | failed: only 27 holders; dev wallet has 1000+ transactions | $6.6k | 23:01:52 stop (live) @ $3.1k | -55% (-0.0277 SOL) |
| 22:59 | [BUFFETT](https://trade.padre.gg/trade/solana/GdBeYiaBt2abvyYVTJXwEVkpJ2yZV7ZZL98jUEpfpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 5.2%; top 10 hold 31 | $6.2k | 22:58:59 stop (live) @ $2.8k | -56% (-0.0258 SOL) |
| 22:36 | [DOPE](https://trade.padre.gg/trade/solana/79f8vFhPp15hMgbneUrXHEdT2kJdTGhXn5EpzDSZpump) | LIVE +15s | failed: already dumped 52% from its high in the last 15 mi | $9.0k | 22:55:50 stop (live) @ $4.4k | -54% (-0.0250 SOL) |
| 21:52 | [Nika](https://trade.padre.gg/trade/solana/3cqUjSXhWgEWW9uXfQrBvrsbxJ9jP8DZVtmf4yCppump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle) | $3.0k | 22:53 time stop 55 min (no trades since) @ $2.1k | -33% (-0.0150 SOL) |
| 22:49 | [BUFFVAULT](https://trade.padre.gg/trade/solana/6cazFyj3xh4UNnPaxVkGCo5KBGenfYBENZnhZ1njpump) | LIVE +15s | failed: 6 top holders hold exactly the same %; a holder ha | $6.3k | 22:50:58 target +60% (live) @ $10.1k | +53% (+0.0245 SOL) |
| 21:55 | [Bitcoin D](https://trade.padre.gg/trade/solana/2Etw2aRsEK5CuErWXaS4kuEVScnCxQSWdDB1ogA1pump) | LIVE +15s | failed: dev holds 19.4%; a holder has 15.2%; only 26 holde | $10.0k | 22:50:16 time stop 55 min (live) @ $12.2k | +17% (+0.0074 SOL) |
| 22:47 | [DONTCALL](https://trade.padre.gg/trade/solana/9DVBiWRPAsbcKVzRbM3RPHxxW4KpAmByJvFUoVSQpump) | LIVE +15s | failed: 11 insider-network wallets | $34.2k | 22:48:15 stop (live) @ $16.6k | -53% (-0.0250 SOL) |
| 22:39 | [뚝딱감자](https://trade.padre.gg/trade/solana/Btd66swtc91txbFcgaoSnsg5ueird2s8FPygFa7eDzVv) | LIVE +15s | failed: only 87 holders; dev wallet has 1000+ transactions | $6.0k | 22:45:00 target +60% (live) @ $9.6k | +53% (+0.0239 SOL) |
| 22:42 | [TRENCHPAL](https://trade.padre.gg/trade/solana/4hEsU2vkR8hEaosNRDScqCunMfXyGNNpxJoMdEGEpump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle) | $9.2k | 22:44:24 target +60% (live) @ $14.8k | +53% (+0.0239 SOL) |
| 22:36 | [BAGSI](https://trade.padre.gg/trade/solana/ABdkW4qiELFJDcdUKGxBx5PQ5hnEENw7J6LMVXPiooW8) | LIVE +15s | ok | $13.3k | 22:38:31 gap through stop (live) @ $5.5k | -61% (-0.0283 SOL) |
| 21:59 | [Term](https://trade.padre.gg/trade/solana/termZV4rJCKzrsK6bTqt64NaGsbyYzeK7jVdskFHeWw) | LIVE +15s | failed: already dumped 51% from its high in the last 15 mi | $6.6k | 22:33:26 stop (live) @ $3.2k | -54% (-0.0246 SOL) |
| 22:27 | [GIGAPILL](https://trade.padre.gg/trade/solana/7pUEvMgHXN9osYrNQSQWXLZKYShafmnfrzWEE9Xrpump) | LIVE +15s | failed: a holder has 7.5%; top 10 hold 61%; only 46 holder | $115.4k | 22:31:29 stop (live) @ $55.9k | -53% (-0.0266 SOL) |
| 22:30 | [DRAGIRL](https://trade.padre.gg/trade/solana/EjAqFr9kXUviQLzN5qTft9j6ew155o4xtaLgb7g9pump) | LIVE +15s | failed: a holder has 18.4%; top 10 hold 58%; 12 insider-ne | $19.4k | 22:30:32 stop (live) @ $9.4k | -54% (-0.0271 SOL) |
| 22:25 | [BTV](https://trade.padre.gg/trade/solana/GkmTFsMwjiTiAcoCfxwr3dPhrKE1oBBAA4TATkQppump) | LIVE +15s | failed: already dumped 76% from its high in the last 15 mi | $3.5k | 22:26:58 stop (live) @ $1.7k | -53% (-0.0272 SOL) |
| 21:31 | [Claude AI](https://trade.padre.gg/trade/solana/TZVg6LzGzU1Xn2RCsEprSFrJzSrvPgTnTUmfLompump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $33.8k | 22:26:31 time stop 55 min (live) @ $37.6k | +9% (+0.0038 SOL) |
| 22:17 | [JEW](https://trade.padre.gg/trade/solana/3P8K5aRGn43ZkTRzoPRTrdZxw7N9n75q5tUNAEUVpump) | LIVE +15s | failed: a holder has 11.5%; top 10 hold 68%; 9 insider-net | $25.0k | 22:22:31 target +60% (live) @ $40.0k | +56% (+0.0271 SOL) |
| 21:22 | [PE](https://trade.padre.gg/trade/solana/88qREndBXMdySAoEgR8RWNA4CBgMJfheVLQ34HKgpump) | LIVE +15s | failed: a holder has 8.6%; only 47 holders | $3.0k | 22:22 time stop 55 min (no trades since) @ $2.2k | -29% (-0.0146 SOL) |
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

## M K + money flowing in

| Entry | Coin | Setup | Deep checks | Entry MC | Exits | Result |
|---|---|---|---|---|---|---|
| 08:17 | [Grok AI](https://trade.padre.gg/trade/solana/4oGvX43UPuzs1HQgKAJSfQUn2KmonHApvkoC3vnRpump) | LIVE +15s | failed: dev holds 10.1%; a holder has 6.4% | $21.2k | – | open |
| 08:09 | [BUFFETT](https://trade.padre.gg/trade/solana/44FvAWS2n581eK12aro2QyXfkeF93CVvuuXTJ9vRpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $27.6k | – | open |
| 08:09 | [QOOMER](https://trade.padre.gg/trade/solana/BohtV4nrSYwxe7CNHNRshKk6kEY1Bjcw4kDtXy9F1RFH) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $33.1k | 08:17:06 stop (live) @ $16.0k | -53% (-0.0438 SOL) |
| 07:34 | [baton](https://trade.padre.gg/trade/solana/6irR5esDDodWCUgkx2zJNp6GMRyECcAedhDyMSndpump) | LIVE +15s | failed: a holder has 18.3%; top 10 hold 39% | $26.4k | 07:42:35 target +60% (live) @ $42.2k | +56% (+0.0444 SOL) |
| 07:40 | [q/acc](https://trade.padre.gg/trade/solana/HZaqG2tQp82rWueMWVAAvsVdHZh1GUXzbKFqBAdLpump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle) | $19.1k | 07:42 target +60% @ $30.6k | +53% (+0.0421 SOL) |
| 06:59 | [BUFFETT](https://trade.padre.gg/trade/solana/EtguVQVrUC4enNcJQ3x7BWwNiJ6pB7HMoHZHFdXzpump) | LIVE +15s | failed: a holder has 6.5%; top 10 hold 32% | $25.7k | 07:15:48 target +60% (live) @ $41.2k | +56% (+0.0432 SOL) |
| 06:43 | [Samsung](https://trade.padre.gg/trade/solana/pCuLoKcEkn9i19M2Sni4yr9dH5KdvC3zJ11E3N4pump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; a holder | $26.4k | 06:57:04 target +60% (live) @ $42.3k | +56% (+0.0409 SOL) |
| 06:20 | [SLOP](https://trade.padre.gg/trade/solana/SKa94xktNx5V9gd6mURuutmSf9rK41vr6MXXqLKpump) | LIVE +15s | failed: a holder has 8.9%; top 10 hold 42% | $38.3k | 06:46:52 target +60% (live) @ $61.3k | +56% (+0.0408 SOL) |
| 06:38 | [REKEY](https://trade.padre.gg/trade/solana/BoGRrBkWnUuZgdCqav9WS9yV8hf8z54dxEHwGCtpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $20.3k | 06:41:47 target +60% (live) @ $32.5k | +56% (+0.0408 SOL) |
| 06:10 | [NIO](https://trade.padre.gg/trade/solana/4P3P7tpnditdU6oJh2xEc6nm4jVhMSNnFrGKqezvHtb3) | LIVE +15s | failed: 12 wallets bought in the launch block (bundle); ti | $5.8k | 06:39:23 stop (live) @ $2.8k | -54% (-0.0389 SOL) |
| 06:03 | [P=BQP](https://trade.padre.gg/trade/solana/H4iY6LGmdKhL1eVfoB6qsYuABZLBKMseUoTmvmzApump) | LIVE +15s | failed: 8 insider-network wallets | $4.9k | 06:05:38 target +60% (live) @ $7.9k | +53% (+0.0377 SOL) |
| 05:21 | [Pixel](https://trade.padre.gg/trade/solana/AmwfTUgQ7w4BDiJFPZqapCFZJJP6z87Ruuh6HHDjpump) | LIVE +15s | failed: 12 wallets bought in the launch block (bundle); fi | $9.1k | 05:26:28 target +60% (live) @ $14.6k | +53% (+0.0367 SOL) |
| 05:02 | [Edward](https://trade.padre.gg/trade/solana/FoPTrPxLge5QWs3WA4u2GeXWxUw85cxE9hu2YyjUpump) | LIVE +15s | failed: 6 insider-network wallets | $18.5k | 05:05 stop @ $9.0k | -54% (-0.0379 SOL) |
| 04:32 | [QEPE](https://trade.padre.gg/trade/solana/CMQGJSuCj3nRCaCu2oPDTMj6KNSAa49DDNA4zKEipump) | LIVE +15s | failed: 11 insider-network wallets | $14.7k | 04:39:29 stop (live) @ $7.1k | -54% (-0.0395 SOL) |
| 04:32 | [BONECAT](https://trade.padre.gg/trade/solana/4uSfQvUjAy9zQ5zrtjEGXNzcGwPfUe9igsgJvqfbpump) | LIVE +15s | failed: 102 insider-network wallets | $36.6k | 04:36:15 target +60% (live) @ $58.6k | +56% (+0.0414 SOL) |
| 04:24 | [PoWH](https://trade.padre.gg/trade/solana/v6kY2sHhkcZXqBQupcUzSicwULudyx8EWAJgrbfpump) | LIVE +15s | failed: 6 wallets bought in the launch block (bundle); fir | $27.6k | 04:30 gap through stop @ $5.2k | -82% (-0.0603 SOL) |
| 03:28 | [VAULT](https://trade.padre.gg/trade/solana/AQZFaT7zBYMSPhGajNQJCoicuNwt9gBzgHnfxwWPpump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle) | $4.4k | 04:23:23 time stop 55 min (live) @ $2.2k | -52% (-0.0377 SOL) |
| 03:13 | [AUDIOTWIN](https://trade.padre.gg/trade/solana/H9ahSiG37BpCxQPaNpG1j9AZmb1jSE5dwCBstL4Xpump) | LIVE +15s | failed: RugCheck danger: Single holder ownership; dev hold | $74.1k | 04:08:53 time stop 55 min (live) @ $88.6k | +17% (+0.0125 SOL) |
| 03:13 | [TERMINUS](https://trade.padre.gg/trade/solana/egBccymGhMrDYD3aEWzU8w85Lh9HzHn5KyntNDLpump) | LIVE +15s | failed: dev holds 79.3%; only 24 holders | $3.05M | 04:04:36 target +60% (live) @ $4.89M | +56% (+0.0420 SOL) |
| 03:51 | [BUFFETT](https://trade.padre.gg/trade/solana/564hyUdxYS3EohWSq1NqPdxnyr6TViCQFK5cab9kpump) | LIVE +15s | failed: dev holds 11.2%; a holder has 6.9%; top 10 hold 31 | $30.8k | 03:58:03 target +60% (live) @ $49.3k | +56% (+0.0409 SOL) |
| 03:40 | [GRETA](https://trade.padre.gg/trade/solana/DqbFmA2tjTQPKjDmjdjGjy4o53tgD11ehXqLqUXfpump) | LIVE +15s | failed: 21 insider-network wallets | $14.5k | 03:56:31 stop (live) @ $7.0k | -54% (-0.0389 SOL) |
| 02:55 | [Berkshire](https://trade.padre.gg/trade/solana/4bCBXNbNDLeK9fkbkhbU2R9ZBbMdbiNtoobstkRm22tQ) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); onl | $7.1k | 03:24:53 stop (live) @ $3.4k | -54% (-0.0390 SOL) |
| 02:54 | [LickCat](https://trade.padre.gg/trade/solana/BCuKaQmvZf6uFPman2otzG62hoygA153dZ3ihrNLpump) | LIVE +15s | failed: 4 wallets bought in the launch block (bundle); fir | $7.2k | 03:13:13 target +60% (live) @ $11.5k | +53% (+0.0388 SOL) |
| 02:47 | [Buffett](https://trade.padre.gg/trade/solana/HmRmpiHSfYs6igJyX3VQgZuhSkVPVAiV58e3vUTipump) | LIVE +15s | failed: 8 insider-network wallets | $19.6k | 02:52:55 stop (live) @ $9.1k | -56% (-0.0416 SOL) |
| 02:16 | [TikTok US](https://trade.padre.gg/trade/solana/ZV3Z1UnzL865X85MHo9tQP9cGVrRc9mR55noEycpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $27.0k | 02:35:18 target +60% (live) @ $43.2k | +56% (+0.0411 SOL) |
| 02:07 | [GTA6 Coin](https://trade.padre.gg/trade/solana/FdQhCUVthDbx6g4FdB2bTbcjCR4GKYMfutFDjLEfpump) | LIVE +15s | failed: a holder has 7.1%; top 10 hold 41% | $26.7k | 02:26:33 target +60% (live) @ $42.8k | +56% (+0.0397 SOL) |
| 02:23 | [BAPLE](https://trade.padre.gg/trade/solana/FT3mGoQUkJWH5ozEXYrL9MmSxDEihNAfeieCmYwcpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $326.2k | 02:23:54 gap through stop (live) @ $128.5k | -62% (-0.0450 SOL) |
| 02:10 | [moss](https://trade.padre.gg/trade/solana/A1oPNAUprQMtNZopsN7c5bjKwuH7SabP8Mv9UZHgpump) | LIVE +15s | failed: 9 wallets bought in the launch block (bundle); fir | $25.3k | 02:11 target +60% @ $40.5k | +53% (+0.0376 SOL) |
| 01:16 | [Anthropic](https://trade.padre.gg/trade/solana/jfxXanXeokfUUeLSE5Z9UeKqPVJnKWssvK8D63apump) | LIVE +15s | failed: RugCheck danger: Creator history of rugged tokens; | $38.4k | 02:10:48 time stop 55 min (live) @ $45.8k | +16% (+0.0116 SOL) |
| 01:56 | [BUFFETT](https://trade.padre.gg/trade/solana/5Af6SvgKUvuYYMDJoxHZuX4L3WBu8d4rNmXR7QCJpump) | LIVE +15s | failed: dev holds 11.1% | $14.9k | 01:59:27 target +60% (live) @ $23.8k | +53% (+0.0366 SOL) |
| 01:27 | [TikTok US](https://trade.padre.gg/trade/solana/5ob6KvjGvhWVQAsudzkYk82HMoDM4NYmzLVo6VMpump) | LIVE +15s | failed: RugCheck danger: Top 10 holders high ownership; Ru | $29.8k | 01:52:46 target +60% (live) @ $47.7k | +56% (+0.0386 SOL) |
| 01:16 | [LIANG](https://trade.padre.gg/trade/solana/h649hRTwuLGWh68BzEq8EZqburVdLoiX8ckRcV3pump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $45.3k | 01:53:26 stop (live) @ $22.0k | -53% (-0.0372 SOL) |
| 01:16 | [quantasm](https://trade.padre.gg/trade/solana/DoRwBVwGjUrmZqs2eJYoaWG4czVVZzaFyevfDxf3pump) | LIVE +15s | failed: a holder has 10.3% | $8.4k | 01:18:07 stop (live) @ $4.1k | -53% (-0.0372 SOL) |
| 01:12 | [Epstein Files](https://trade.padre.gg/trade/solana/5w2jfdNngBAqjqSxjNeeEkx2NAjVxbAB7gMZvJqxpump) | LIVE +15s | failed: a holder has 5.8%; top 10 hold 32% | $24.3k | 01:11:32 gap through stop (live) @ $8.9k | -64% (-0.0455 SOL) |
| 01:12 | [forma](https://trade.padre.gg/trade/solana/Aj266TibTkzLXRUqs9qAFXdmMFkkaRR2BxWe6tznpump) | LIVE +15s | failed: bundle/first-buyer wallets still hold 7% (Terminal | $10.6k | 01:11:53 target +60% (live) @ $17.0k | +53% (+0.0378 SOL) |
| 00:30 | [POOCH](https://trade.padre.gg/trade/solana/EWUHx9DrPszzt3hjCoawnWGC3mVVAoU9KqfHnQdXpump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle) | $18.5k | 00:40:47 stop (live) @ $8.5k | -56% (-0.0396 SOL) |
| 00:30 | [Bully](https://trade.padre.gg/trade/solana/36bwUmCjuGjKEaopgDYHF4NjJNgpmLnzTUNgzLttpump) | LIVE +15s | failed: a holder has 14.4%; top 10 hold 37%; 65 insider-ne | $28.3k | 00:36:10 target +60% (live) @ $45.2k | +56% (+0.0399 SOL) |
| 00:17 | [Jimmy](https://trade.padre.gg/trade/solana/CteV3x5jJHzaU3Yq9pwsnQ2b25GwaRUF5BYRitzrpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $45.5k | 00:19:14 target +60% (live) @ $72.9k | +56% (+0.0388 SOL) |
| 00:06 | [MEMETEAM](https://trade.padre.gg/trade/solana/teamiNgZfcamNbbMiRFn1rc7eFDVUKgRwCL6a7YhvTr) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $22.4k | 00:07:09 stop (live) @ $10.9k | -53% (-0.0373 SOL) |
| 23:34 | [BFT's Legacy](https://trade.padre.gg/trade/solana/DskEVSg8fUfeZz5dHzfNJHXRoGzsXDRB7uJmyakbpump) | LIVE +15s | failed: a holder has 4.5%; top 10 hold 32% | $37.7k | 00:04:43 target +60% (live) @ $60.3k | +56% (+0.0420 SOL) |
| 23:43 | [ODIE](https://trade.padre.gg/trade/solana/HwYnRUYx47mG6NH1dSsKb4J2jM896kyCCdfZq7fNrr9q) | LIVE +15s | ok | $6.7k | 23:51:15 stop (live) @ $3.3k | -54% (-0.0389 SOL) |
| 23:37 | [SOLANA](https://trade.padre.gg/trade/solana/GCCmxZZuJrnHahemJ1v22aQEZRZfJxR6V5be6VxSpump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $94.1k | 23:47:42 stop (live) @ $45.6k | -53% (-0.0382 SOL) |
| 23:34 | [SANTA](https://trade.padre.gg/trade/solana/28QE5CuCGGqFapXD4YSPXr5jXyj1pA6ijXQLwtzHpump) | LIVE +15s | failed: already dumped 59% from its high in the last 15 mi | $7.3k | 23:36:57 stop (live) @ $3.6k | -54% (-0.0400 SOL) |
| 23:14 | [BUFFETT](https://trade.padre.gg/trade/solana/GT1BCQT7xrqdRxS4ANNcBonQvbEHKHNAkjg2BQCmpump) | LIVE +15s | failed: dev holds 11.1%; a holder has 7.5%; only 93 holder | $15.9k | 23:28:15 gap through stop (live) @ $6.5k | -61% (-0.0454 SOL) |
| 23:14 | [MoonMan](https://trade.padre.gg/trade/solana/2NKSnoNPoysEdBop4xpYZtkXTWXhPJYaVaRmKuRapump) | LIVE +15s | failed: bonded in 0 min (one-candle bundle launch) | $131.4k | 23:15:41 target +60% (live) @ $210.3k | +56% (+0.0421 SOL) |
| 22:42 | [TRENCHPAL](https://trade.padre.gg/trade/solana/4hEsU2vkR8hEaosNRDScqCunMfXyGNNpxJoMdEGEpump) | LIVE +15s | failed: 8 wallets bought in the launch block (bundle) | $9.2k | 22:44:24 target +60% (live) @ $14.8k | +53% (+0.0388 SOL) |
| 22:36 | [BAGSI](https://trade.padre.gg/trade/solana/ABdkW4qiELFJDcdUKGxBx5PQ5hnEENw7J6LMVXPiooW8) | LIVE +15s | ok | $13.3k | 22:38:31 gap through stop (live) @ $5.5k | -61% (-0.0456 SOL) |
| 22:30 | [DRAGIRL](https://trade.padre.gg/trade/solana/EjAqFr9kXUviQLzN5qTft9j6ew155o4xtaLgb7g9pump) | LIVE +15s | failed: a holder has 18.4%; top 10 hold 58%; 12 insider-ne | $19.4k | 22:30:32 stop (live) @ $9.4k | -54% (-0.0414 SOL) |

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
- Earlier test **L Out when buyers dry up**: 86 trades, 19 wins, balance 0.818 SOL

## Watching for entries

- mɔ (final stretch, deep checks failed) – not checked yet
- QVault (final stretch, deep checks failed) – not checked yet
- BUFFETT (migrated, deep checks failed) – not checked yet
- BUFFETT (final stretch, deep checks failed) – not checked yet
- Decembear (final stretch, deep checks failed) – not checked yet
- QDAY (final stretch, deep checks failed) – not checked yet
- MINECRAFT2 (final stretch, deep checks failed) – not checked yet
- QTC (final stretch, deep checks failed) – not checked yet
- USOI (migrated, deep checks failed) – not checked yet
- SAFE (final stretch, deep checks failed) – not checked yet
- SAFE (final stretch, deep checks failed) – not checked yet
- SI (final stretch, deep checks failed) – not checked yet
- Warren (migrated, deep checks failed) – not checked yet
- SPC (final stretch, deep checks failed) – not checked yet
- calculated (migrated, deep checks failed) – not checked yet
- OKO (final stretch, deep checks failed) – not checked yet
- PQC (final stretch, deep checks failed) – not checked yet
- goldcoin (final stretch, deep checks failed) – not checked yet
- baton (migrated, deep checks failed) – not checked yet
- X (migrated, deep checks failed) – not checked yet
- HOPIUM (final stretch, deep checks failed) – not checked yet
- q/acc (final stretch, deep checks failed) – not checked yet
- HASHPAD (final stretch, deep checks failed) – not checked yet
- qacc (final stretch, deep checks failed) – not checked yet
- QAL (final stretch, deep checks failed) – not checked yet
- HAMSTER (final stretch, deep checks failed) – not checked yet
- qINU (final stretch, deep checks failed) – not checked yet
- PQSOL (migrated, deep checks failed) – not checked yet
- PLRAGE (final stretch, deep checks failed) – not checked yet
- BUFFETT (migrated, deep checks failed) – not checked yet
- QAL (migrated, deep checks failed) – not checked yet
- QOOMER (migrated, deep checks failed) – not checked yet
- SHA-256 (final stretch, deep checks ok) – not checked yet
- PQB (migrated, deep checks failed) – not checked yet
- Grok AI (final stretch, deep checks failed) – not checked yet
