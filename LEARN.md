# Scanner learning: which checks predict a rug?

Updated 2026-12-05 08:18 UTC · coins with a 1-hour result: **2189** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **891/2189 rugged (41%)**, 276 went up > 20%.
Coins that passed **every** check: 9, rugged 4, up > 20%: 1.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 793 | 200 (25%) | 77 |
| only N holders | 784 | 205 (26%) | 115 |
| a holder has N% | 726 | 368 (51%) | 131 |
| top N hold N% | 480 | 287 (60%) | 96 |
| N wallets bought in the launch block (bundle) | 478 | 154 (32%) | 53 |
| dev holds N% | 332 | 132 (40%) | 62 |
| first buyers took N% of supply (snipe/bundle) | 251 | 77 (31%) | 33 |
| N insider-network wallets | 243 | 139 (57%) | 33 |
| already dumped N% from its high in the last N min | 232 | 31 (13%) | 10 |
| RugCheck danger: Single holder ownership | 216 | 122 (56%) | 36 |
| bonded in N min (one-candle bundle launch) | 204 | 142 (70%) | 20 |
| RugCheck danger: Top N holders high ownership | 138 | 72 (52%) | 26 |
| ticker already ran Nx before (not OG) | 123 | 25 (20%) | 9 |
| fell N% while being checked | 117 | 3 (3%) | 3 |
| RugCheck danger: Creator history of rugged tokens | 110 | 56 (51%) | 15 |
| DEX paid early / at a low market cap | 82 | 29 (35%) | 7 |
| serial dev (N coins) | 81 | 44 (54%) | 12 |
| RugCheck danger: High ownership | 78 | 33 (42%) | 13 |
| N top wallets first used in the same N min (wallet farm) | 75 | 28 (37%) | 4 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 55 | 10 (18%) | 14 |
| RugCheck danger: Low Liquidity | 29 | 14 (48%) | 1 |
| N of top N wallets are < Nh old | 28 | 13 (46%) | 3 |
| N top holders have the same SOL balance | 24 | 7 (29%) | 2 |
| N top holders hold exactly the same % | 21 | 7 (33%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 10 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
