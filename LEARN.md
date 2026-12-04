# Scanner learning: which checks predict a rug?

Updated 2026-12-04 11:45 UTC · coins with a 1-hour result: **1758** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **697/1758 rugged (40%)**, 230 went up > 20%.
Coins that passed **every** check: 5, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 651 | 149 (23%) | 92 |
| dev wallet has N+ transactions (serial launcher) | 608 | 141 (23%) | 58 |
| a holder has N% | 576 | 276 (48%) | 106 |
| N wallets bought in the launch block (bundle) | 403 | 126 (31%) | 43 |
| top N hold N% | 371 | 215 (58%) | 80 |
| dev holds N% | 276 | 111 (40%) | 48 |
| first buyers took N% of supply (snipe/bundle) | 221 | 66 (30%) | 26 |
| bonded in N min (one-candle bundle launch) | 196 | 138 (70%) | 21 |
| N insider-network wallets | 190 | 103 (54%) | 28 |
| already dumped N% from its high in the last N min | 186 | 29 (16%) | 9 |
| RugCheck danger: Single holder ownership | 144 | 83 (58%) | 22 |
| ticker already ran Nx before (not OG) | 101 | 24 (24%) | 7 |
| fell N% while being checked | 94 | 2 (2%) | 4 |
| RugCheck danger: Top N holders high ownership | 83 | 42 (51%) | 14 |
| RugCheck danger: Creator history of rugged tokens | 82 | 34 (41%) | 16 |
| DEX paid early / at a low market cap | 81 | 26 (32%) | 7 |
| serial dev (N coins) | 55 | 23 (42%) | 10 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 46 | 7 (15%) | 13 |
| N top wallets first used in the same N min (wallet farm) | 44 | 11 (25%) | 2 |
| RugCheck danger: High ownership | 43 | 16 (37%) | 7 |
| N top holders have the same SOL balance | 25 | 6 (24%) | 3 |
| RugCheck danger: Low Liquidity | 22 | 7 (32%) | 1 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| N of top N wallets are < Nh old | 14 | 4 (29%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 6 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
