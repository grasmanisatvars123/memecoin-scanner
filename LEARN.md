# Scanner learning: which checks predict a rug?

Updated 2026-12-05 05:26 UTC · coins with a 1-hour result: **2147** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **864/2147 rugged (40%)**, 279 went up > 20%.
Coins that passed **every** check: 8, rugged 3, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 779 | 199 (26%) | 115 |
| dev wallet has N+ transactions (serial launcher) | 771 | 191 (25%) | 73 |
| a holder has N% | 717 | 358 (50%) | 135 |
| top N hold N% | 481 | 284 (59%) | 100 |
| N wallets bought in the launch block (bundle) | 464 | 147 (32%) | 52 |
| dev holds N% | 328 | 130 (40%) | 61 |
| first buyers took N% of supply (snipe/bundle) | 247 | 75 (30%) | 33 |
| N insider-network wallets | 233 | 131 (56%) | 33 |
| already dumped N% from its high in the last N min | 227 | 30 (13%) | 10 |
| RugCheck danger: Single holder ownership | 209 | 116 (56%) | 36 |
| bonded in N min (one-candle bundle launch) | 207 | 144 (70%) | 22 |
| RugCheck danger: Top N holders high ownership | 134 | 68 (51%) | 26 |
| ticker already ran Nx before (not OG) | 118 | 23 (19%) | 9 |
| fell N% while being checked | 115 | 3 (3%) | 3 |
| RugCheck danger: Creator history of rugged tokens | 103 | 50 (49%) | 15 |
| DEX paid early / at a low market cap | 87 | 30 (34%) | 9 |
| serial dev (N coins) | 79 | 41 (52%) | 12 |
| RugCheck danger: High ownership | 74 | 29 (39%) | 13 |
| N top wallets first used in the same N min (wallet farm) | 72 | 25 (35%) | 4 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 56 | 10 (18%) | 14 |
| N of top N wallets are < Nh old | 27 | 12 (44%) | 3 |
| RugCheck danger: Low Liquidity | 26 | 11 (42%) | 1 |
| N top holders have the same SOL balance | 24 | 7 (29%) | 2 |
| N top holders hold exactly the same % | 22 | 7 (32%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 8 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
