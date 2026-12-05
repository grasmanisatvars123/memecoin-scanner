# Scanner learning: which checks predict a rug?

Updated 2026-12-05 06:53 UTC · coins with a 1-hour result: **2163** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **879/2163 rugged (41%)**, 275 went up > 20%.
Coins that passed **every** check: 9, rugged 4, up > 20%: 1.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 779 | 201 (26%) | 114 |
| dev wallet has N+ transactions (serial launcher) | 778 | 195 (25%) | 73 |
| a holder has N% | 718 | 360 (50%) | 133 |
| top N hold N% | 479 | 284 (59%) | 98 |
| N wallets bought in the launch block (bundle) | 469 | 151 (32%) | 51 |
| dev holds N% | 327 | 130 (40%) | 60 |
| first buyers took N% of supply (snipe/bundle) | 250 | 76 (30%) | 33 |
| N insider-network wallets | 237 | 135 (57%) | 32 |
| already dumped N% from its high in the last N min | 227 | 31 (14%) | 10 |
| RugCheck danger: Single holder ownership | 211 | 119 (56%) | 35 |
| bonded in N min (one-candle bundle launch) | 206 | 143 (69%) | 22 |
| RugCheck danger: Top N holders high ownership | 135 | 70 (52%) | 25 |
| ticker already ran Nx before (not OG) | 123 | 25 (20%) | 9 |
| fell N% while being checked | 115 | 3 (3%) | 3 |
| RugCheck danger: Creator history of rugged tokens | 106 | 53 (50%) | 15 |
| DEX paid early / at a low market cap | 83 | 29 (35%) | 8 |
| serial dev (N coins) | 80 | 43 (54%) | 12 |
| RugCheck danger: High ownership | 75 | 31 (41%) | 12 |
| N top wallets first used in the same N min (wallet farm) | 74 | 28 (38%) | 4 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 55 | 10 (18%) | 14 |
| RugCheck danger: Low Liquidity | 29 | 14 (48%) | 1 |
| N of top N wallets are < Nh old | 28 | 13 (46%) | 3 |
| N top holders have the same SOL balance | 24 | 7 (29%) | 2 |
| N top holders hold exactly the same % | 22 | 7 (32%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 9 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
