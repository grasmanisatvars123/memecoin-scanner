# Scanner learning: which checks predict a rug?

Updated 2026-12-04 11:17 UTC · coins with a 1-hour result: **1749** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **696/1749 rugged (40%)**, 228 went up > 20%.
Coins that passed **every** check: 5, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 649 | 149 (23%) | 92 |
| dev wallet has N+ transactions (serial launcher) | 607 | 142 (23%) | 58 |
| a holder has N% | 572 | 276 (48%) | 106 |
| N wallets bought in the launch block (bundle) | 404 | 127 (31%) | 42 |
| top N hold N% | 369 | 215 (58%) | 80 |
| dev holds N% | 273 | 111 (41%) | 47 |
| first buyers took N% of supply (snipe/bundle) | 220 | 66 (30%) | 26 |
| bonded in N min (one-candle bundle launch) | 196 | 138 (70%) | 21 |
| N insider-network wallets | 189 | 103 (54%) | 27 |
| already dumped N% from its high in the last N min | 185 | 29 (16%) | 9 |
| RugCheck danger: Single holder ownership | 144 | 83 (58%) | 22 |
| ticker already ran Nx before (not OG) | 100 | 24 (24%) | 7 |
| fell N% while being checked | 94 | 2 (2%) | 4 |
| RugCheck danger: Top N holders high ownership | 83 | 42 (51%) | 14 |
| DEX paid early / at a low market cap | 82 | 27 (33%) | 7 |
| RugCheck danger: Creator history of rugged tokens | 81 | 34 (42%) | 15 |
| serial dev (N coins) | 54 | 23 (43%) | 9 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 45 | 7 (16%) | 13 |
| RugCheck danger: High ownership | 43 | 16 (37%) | 7 |
| N top wallets first used in the same N min (wallet farm) | 41 | 9 (22%) | 2 |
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
