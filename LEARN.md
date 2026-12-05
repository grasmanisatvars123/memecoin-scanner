# Scanner learning: which checks predict a rug?

Updated 2026-12-05 11:08 UTC · coins with a 1-hour result: **2226** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **908/2226 rugged (41%)**, 280 went up > 20%.
Coins that passed **every** check: 9, rugged 4, up > 20%: 1.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 812 | 220 (27%) | 119 |
| dev wallet has N+ transactions (serial launcher) | 809 | 202 (25%) | 77 |
| a holder has N% | 742 | 380 (51%) | 130 |
| top N hold N% | 491 | 297 (60%) | 96 |
| N wallets bought in the launch block (bundle) | 481 | 155 (32%) | 54 |
| dev holds N% | 336 | 141 (42%) | 61 |
| first buyers took N% of supply (snipe/bundle) | 253 | 79 (31%) | 35 |
| N insider-network wallets | 245 | 142 (58%) | 34 |
| already dumped N% from its high in the last N min | 238 | 30 (13%) | 11 |
| RugCheck danger: Single holder ownership | 222 | 128 (58%) | 35 |
| bonded in N min (one-candle bundle launch) | 203 | 142 (70%) | 20 |
| RugCheck danger: Top N holders high ownership | 139 | 73 (53%) | 26 |
| ticker already ran Nx before (not OG) | 127 | 25 (20%) | 10 |
| fell N% while being checked | 122 | 3 (2%) | 4 |
| RugCheck danger: Creator history of rugged tokens | 112 | 57 (51%) | 15 |
| serial dev (N coins) | 82 | 45 (55%) | 12 |
| RugCheck danger: High ownership | 78 | 33 (42%) | 13 |
| N top wallets first used in the same N min (wallet farm) | 75 | 28 (37%) | 4 |
| DEX paid early / at a low market cap | 74 | 27 (36%) | 6 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 55 | 9 (16%) | 15 |
| RugCheck danger: Low Liquidity | 29 | 14 (48%) | 1 |
| N of top N wallets are < Nh old | 27 | 13 (48%) | 2 |
| N top holders have the same SOL balance | 26 | 7 (27%) | 2 |
| N top holders hold exactly the same % | 22 | 7 (32%) | 3 |
| bundle check could not run (Solana RPC busy): retry later | 10 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
