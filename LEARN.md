# Scanner learning: which checks predict a rug?

Updated 2026-12-05 05:55 UTC · coins with a 1-hour result: **2155** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **870/2155 rugged (40%)**, 277 went up > 20%.
Coins that passed **every** check: 9, rugged 3, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 781 | 199 (25%) | 115 |
| dev wallet has N+ transactions (serial launcher) | 774 | 193 (25%) | 72 |
| a holder has N% | 718 | 360 (50%) | 133 |
| top N hold N% | 479 | 283 (59%) | 99 |
| N wallets bought in the launch block (bundle) | 467 | 149 (32%) | 51 |
| dev holds N% | 327 | 130 (40%) | 61 |
| first buyers took N% of supply (snipe/bundle) | 249 | 75 (30%) | 33 |
| N insider-network wallets | 232 | 131 (56%) | 33 |
| already dumped N% from its high in the last N min | 228 | 31 (14%) | 10 |
| RugCheck danger: Single holder ownership | 210 | 117 (56%) | 36 |
| bonded in N min (one-candle bundle launch) | 207 | 144 (70%) | 22 |
| RugCheck danger: Top N holders high ownership | 134 | 68 (51%) | 26 |
| ticker already ran Nx before (not OG) | 119 | 24 (20%) | 9 |
| fell N% while being checked | 115 | 3 (3%) | 3 |
| RugCheck danger: Creator history of rugged tokens | 103 | 51 (50%) | 15 |
| DEX paid early / at a low market cap | 86 | 30 (35%) | 8 |
| serial dev (N coins) | 79 | 42 (53%) | 12 |
| N top wallets first used in the same N min (wallet farm) | 74 | 27 (36%) | 4 |
| RugCheck danger: High ownership | 74 | 29 (39%) | 13 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 57 | 10 (18%) | 14 |
| N of top N wallets are < Nh old | 27 | 12 (44%) | 3 |
| RugCheck danger: Low Liquidity | 27 | 12 (44%) | 1 |
| N top holders have the same SOL balance | 24 | 7 (29%) | 2 |
| N top holders hold exactly the same % | 22 | 7 (32%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 8 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
