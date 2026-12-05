# Scanner learning: which checks predict a rug?

Updated 2026-12-05 15:25 UTC · coins with a 1-hour result: **2283** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **918/2283 rugged (40%)**, 282 went up > 20%.
Coins that passed **every** check: 8, rugged 4, up > 20%: 1.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 849 | 229 (27%) | 122 |
| dev wallet has N+ transactions (serial launcher) | 847 | 208 (25%) | 81 |
| a holder has N% | 772 | 388 (50%) | 134 |
| top N hold N% | 520 | 309 (59%) | 99 |
| N wallets bought in the launch block (bundle) | 495 | 163 (33%) | 54 |
| dev holds N% | 347 | 144 (41%) | 62 |
| first buyers took N% of supply (snipe/bundle) | 256 | 79 (31%) | 34 |
| N insider-network wallets | 246 | 145 (59%) | 33 |
| already dumped N% from its high in the last N min | 244 | 30 (12%) | 9 |
| RugCheck danger: Single holder ownership | 229 | 127 (55%) | 38 |
| bonded in N min (one-candle bundle launch) | 196 | 136 (69%) | 18 |
| RugCheck danger: Top N holders high ownership | 146 | 77 (53%) | 27 |
| ticker already ran Nx before (not OG) | 131 | 27 (21%) | 10 |
| fell N% while being checked | 131 | 3 (2%) | 5 |
| RugCheck danger: Creator history of rugged tokens | 116 | 61 (53%) | 15 |
| RugCheck danger: High ownership | 84 | 37 (44%) | 14 |
| serial dev (N coins) | 83 | 46 (55%) | 12 |
| N top wallets first used in the same N min (wallet farm) | 79 | 29 (37%) | 4 |
| DEX paid early / at a low market cap | 69 | 25 (36%) | 6 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 53 | 9 (17%) | 12 |
| RugCheck danger: Low Liquidity | 30 | 15 (50%) | 1 |
| N of top N wallets are < Nh old | 27 | 13 (48%) | 2 |
| N top holders have the same SOL balance | 26 | 7 (27%) | 2 |
| N top holders hold exactly the same % | 22 | 7 (32%) | 3 |
| bundle check could not run (Solana RPC busy): retry later | 11 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| N tracked KOL wallets in it (Hien, Shawty, ban) | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
