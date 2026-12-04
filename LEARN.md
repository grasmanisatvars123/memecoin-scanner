# Scanner learning: which checks predict a rug?

Updated 2026-12-04 10:21 UTC · coins with a 1-hour result: **1735** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **697/1735 rugged (40%)**, 224 went up > 20%.
Coins that passed **every** check: 5, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 633 | 147 (23%) | 87 |
| dev wallet has N+ transactions (serial launcher) | 600 | 141 (24%) | 59 |
| a holder has N% | 569 | 277 (49%) | 103 |
| N wallets bought in the launch block (bundle) | 397 | 126 (32%) | 42 |
| top N hold N% | 367 | 216 (59%) | 78 |
| dev holds N% | 271 | 112 (41%) | 44 |
| first buyers took N% of supply (snipe/bundle) | 215 | 66 (31%) | 26 |
| bonded in N min (one-candle bundle launch) | 196 | 138 (70%) | 21 |
| N insider-network wallets | 188 | 102 (54%) | 26 |
| already dumped N% from its high in the last N min | 184 | 29 (16%) | 9 |
| RugCheck danger: Single holder ownership | 145 | 84 (58%) | 22 |
| ticker already ran Nx before (not OG) | 99 | 24 (24%) | 7 |
| fell N% while being checked | 93 | 3 (3%) | 4 |
| DEX paid early / at a low market cap | 82 | 27 (33%) | 7 |
| RugCheck danger: Top N holders high ownership | 82 | 42 (51%) | 13 |
| RugCheck danger: Creator history of rugged tokens | 81 | 34 (42%) | 15 |
| serial dev (N coins) | 54 | 23 (43%) | 9 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 44 | 7 (16%) | 13 |
| RugCheck danger: High ownership | 43 | 16 (37%) | 7 |
| N top wallets first used in the same N min (wallet farm) | 39 | 9 (23%) | 2 |
| N top holders have the same SOL balance | 25 | 6 (24%) | 3 |
| RugCheck danger: Low Liquidity | 22 | 7 (32%) | 1 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| N of top N wallets are < Nh old | 13 | 3 (23%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 5 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
