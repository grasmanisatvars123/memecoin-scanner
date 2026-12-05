# Scanner learning: which checks predict a rug?

Updated 2026-12-05 07:49 UTC · coins with a 1-hour result: **2174** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **887/2174 rugged (41%)**, 273 went up > 20%.
Coins that passed **every** check: 9, rugged 4, up > 20%: 1.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 787 | 199 (25%) | 75 |
| only N holders | 779 | 204 (26%) | 113 |
| a holder has N% | 721 | 365 (51%) | 129 |
| top N hold N% | 479 | 286 (60%) | 96 |
| N wallets bought in the launch block (bundle) | 474 | 154 (32%) | 52 |
| dev holds N% | 330 | 133 (40%) | 60 |
| first buyers took N% of supply (snipe/bundle) | 252 | 77 (31%) | 34 |
| N insider-network wallets | 240 | 137 (57%) | 32 |
| already dumped N% from its high in the last N min | 229 | 31 (14%) | 10 |
| RugCheck danger: Single holder ownership | 212 | 121 (57%) | 34 |
| bonded in N min (one-candle bundle launch) | 205 | 142 (69%) | 21 |
| RugCheck danger: Top N holders high ownership | 137 | 72 (53%) | 25 |
| ticker already ran Nx before (not OG) | 124 | 26 (21%) | 10 |
| fell N% while being checked | 117 | 3 (3%) | 3 |
| RugCheck danger: Creator history of rugged tokens | 108 | 54 (50%) | 15 |
| DEX paid early / at a low market cap | 83 | 29 (35%) | 8 |
| serial dev (N coins) | 80 | 43 (54%) | 12 |
| RugCheck danger: High ownership | 77 | 33 (43%) | 12 |
| N top wallets first used in the same N min (wallet farm) | 74 | 28 (38%) | 4 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 55 | 10 (18%) | 14 |
| RugCheck danger: Low Liquidity | 29 | 14 (48%) | 1 |
| N of top N wallets are < Nh old | 28 | 13 (46%) | 3 |
| N top holders have the same SOL balance | 24 | 7 (29%) | 2 |
| N top holders hold exactly the same % | 21 | 7 (33%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 9 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
