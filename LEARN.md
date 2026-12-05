# Scanner learning: which checks predict a rug?

Updated 2026-12-05 00:41 UTC · coins with a 1-hour result: **2032** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **805/2032 rugged (40%)**, 266 went up > 20%.
Coins that passed **every** check: 7, rugged 3, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 728 | 177 (24%) | 107 |
| dev wallet has N+ transactions (serial launcher) | 726 | 171 (24%) | 70 |
| a holder has N% | 676 | 338 (50%) | 124 |
| top N hold N% | 458 | 271 (59%) | 94 |
| N wallets bought in the launch block (bundle) | 453 | 142 (31%) | 52 |
| dev holds N% | 302 | 121 (40%) | 56 |
| first buyers took N% of supply (snipe/bundle) | 242 | 73 (30%) | 31 |
| already dumped N% from its high in the last N min | 223 | 30 (13%) | 11 |
| bonded in N min (one-candle bundle launch) | 213 | 148 (69%) | 22 |
| N insider-network wallets | 204 | 109 (53%) | 29 |
| RugCheck danger: Single holder ownership | 172 | 96 (56%) | 30 |
| fell N% while being checked | 112 | 3 (3%) | 4 |
| ticker already ran Nx before (not OG) | 110 | 23 (21%) | 9 |
| RugCheck danger: Top N holders high ownership | 103 | 52 (50%) | 20 |
| RugCheck danger: Creator history of rugged tokens | 93 | 42 (45%) | 15 |
| DEX paid early / at a low market cap | 87 | 31 (36%) | 9 |
| N top wallets first used in the same N min (wallet farm) | 67 | 22 (33%) | 3 |
| serial dev (N coins) | 63 | 27 (43%) | 11 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 53 | 7 (13%) | 14 |
| RugCheck danger: High ownership | 52 | 18 (35%) | 11 |
| N of top N wallets are < Nh old | 26 | 11 (42%) | 3 |
| N top holders have the same SOL balance | 24 | 6 (25%) | 2 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| RugCheck danger: Low Liquidity | 21 | 8 (38%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 7 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| RugCheck danger: Symbol Mismatch | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
