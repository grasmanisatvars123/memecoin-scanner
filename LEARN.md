# Scanner learning: which checks predict a rug?

Updated 2026-12-05 06:24 UTC · coins with a 1-hour result: **2158** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **873/2158 rugged (40%)**, 278 went up > 20%.
Coins that passed **every** check: 9, rugged 3, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 779 | 200 (26%) | 115 |
| dev wallet has N+ transactions (serial launcher) | 777 | 194 (25%) | 73 |
| a holder has N% | 716 | 359 (50%) | 134 |
| top N hold N% | 479 | 283 (59%) | 99 |
| N wallets bought in the launch block (bundle) | 469 | 150 (32%) | 51 |
| dev holds N% | 329 | 131 (40%) | 61 |
| first buyers took N% of supply (snipe/bundle) | 251 | 76 (30%) | 33 |
| N insider-network wallets | 233 | 132 (57%) | 33 |
| already dumped N% from its high in the last N min | 227 | 31 (14%) | 10 |
| RugCheck danger: Single holder ownership | 212 | 119 (56%) | 36 |
| bonded in N min (one-candle bundle launch) | 207 | 144 (70%) | 22 |
| RugCheck danger: Top N holders high ownership | 136 | 70 (51%) | 26 |
| ticker already ran Nx before (not OG) | 120 | 24 (20%) | 9 |
| fell N% while being checked | 115 | 3 (3%) | 3 |
| RugCheck danger: Creator history of rugged tokens | 105 | 52 (50%) | 15 |
| DEX paid early / at a low market cap | 85 | 29 (34%) | 8 |
| serial dev (N coins) | 80 | 43 (54%) | 12 |
| RugCheck danger: High ownership | 76 | 31 (41%) | 13 |
| N top wallets first used in the same N min (wallet farm) | 73 | 27 (37%) | 4 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 56 | 10 (18%) | 14 |
| RugCheck danger: Low Liquidity | 28 | 13 (46%) | 1 |
| N of top N wallets are < Nh old | 27 | 12 (44%) | 3 |
| N top holders have the same SOL balance | 24 | 7 (29%) | 2 |
| N top holders hold exactly the same % | 22 | 7 (32%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 9 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
