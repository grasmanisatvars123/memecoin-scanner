# Scanner learning: which checks predict a rug?

Updated 2026-12-05 16:22 UTC · coins with a 1-hour result: **2272** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **910/2272 rugged (40%)**, 283 went up > 20%.
Coins that passed **every** check: 8, rugged 4, up > 20%: 1.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 855 | 210 (25%) | 83 |
| only N holders | 840 | 232 (28%) | 122 |
| a holder has N% | 778 | 394 (51%) | 133 |
| top N hold N% | 522 | 315 (60%) | 97 |
| N wallets bought in the launch block (bundle) | 495 | 163 (33%) | 56 |
| dev holds N% | 350 | 145 (41%) | 63 |
| first buyers took N% of supply (snipe/bundle) | 255 | 79 (31%) | 35 |
| already dumped N% from its high in the last N min | 244 | 28 (11%) | 9 |
| N insider-network wallets | 238 | 142 (60%) | 32 |
| RugCheck danger: Single holder ownership | 233 | 129 (55%) | 39 |
| bonded in N min (one-candle bundle launch) | 187 | 127 (68%) | 18 |
| RugCheck danger: Top N holders high ownership | 151 | 79 (52%) | 28 |
| fell N% while being checked | 134 | 3 (2%) | 5 |
| ticker already ran Nx before (not OG) | 131 | 28 (21%) | 10 |
| RugCheck danger: Creator history of rugged tokens | 115 | 60 (52%) | 14 |
| RugCheck danger: High ownership | 86 | 39 (45%) | 14 |
| serial dev (N coins) | 81 | 44 (54%) | 11 |
| N top wallets first used in the same N min (wallet farm) | 77 | 29 (38%) | 4 |
| DEX paid early / at a low market cap | 67 | 24 (36%) | 6 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 53 | 9 (17%) | 13 |
| RugCheck danger: Low Liquidity | 30 | 15 (50%) | 1 |
| N of top N wallets are < Nh old | 26 | 13 (50%) | 2 |
| N top holders have the same SOL balance | 24 | 6 (25%) | 2 |
| N top holders hold exactly the same % | 18 | 5 (28%) | 3 |
| bundle check could not run (Solana RPC busy): retry later | 11 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N top holders funded by the same wallet (cluster) | 2 | 0 (0%) | 1 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| N tracked KOL wallets in it (Hien, Shawty, ban) | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
