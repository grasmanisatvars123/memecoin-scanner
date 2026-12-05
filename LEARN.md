# Scanner learning: which checks predict a rug?

Updated 2026-12-05 04:01 UTC · coins with a 1-hour result: **2110** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **851/2110 rugged (40%)**, 276 went up > 20%.
Coins that passed **every** check: 8, rugged 3, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 761 | 190 (25%) | 113 |
| dev wallet has N+ transactions (serial launcher) | 753 | 185 (25%) | 74 |
| a holder has N% | 708 | 356 (50%) | 132 |
| top N hold N% | 477 | 283 (59%) | 97 |
| N wallets bought in the launch block (bundle) | 457 | 144 (32%) | 52 |
| dev holds N% | 324 | 129 (40%) | 59 |
| first buyers took N% of supply (snipe/bundle) | 244 | 75 (31%) | 33 |
| N insider-network wallets | 223 | 125 (56%) | 31 |
| already dumped N% from its high in the last N min | 223 | 30 (13%) | 11 |
| bonded in N min (one-candle bundle launch) | 210 | 146 (70%) | 22 |
| RugCheck danger: Single holder ownership | 200 | 109 (55%) | 34 |
| RugCheck danger: Top N holders high ownership | 126 | 63 (50%) | 23 |
| ticker already ran Nx before (not OG) | 115 | 22 (19%) | 9 |
| fell N% while being checked | 110 | 3 (3%) | 3 |
| RugCheck danger: Creator history of rugged tokens | 100 | 48 (48%) | 16 |
| DEX paid early / at a low market cap | 86 | 30 (35%) | 9 |
| serial dev (N coins) | 75 | 38 (51%) | 12 |
| RugCheck danger: High ownership | 71 | 26 (37%) | 13 |
| N top wallets first used in the same N min (wallet farm) | 70 | 24 (34%) | 4 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 56 | 10 (18%) | 14 |
| N of top N wallets are < Nh old | 26 | 11 (42%) | 3 |
| RugCheck danger: Low Liquidity | 24 | 11 (46%) | 1 |
| N top holders have the same SOL balance | 24 | 7 (29%) | 2 |
| N top holders hold exactly the same % | 21 | 7 (33%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 7 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
