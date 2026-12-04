# Scanner learning: which checks predict a rug?

Updated 2026-12-04 15:07 UTC · coins with a 1-hour result: **1804** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **708/1804 rugged (39%)**, 234 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 668 | 154 (23%) | 93 |
| dev wallet has N+ transactions (serial launcher) | 628 | 144 (23%) | 59 |
| a holder has N% | 594 | 287 (48%) | 109 |
| N wallets bought in the launch block (bundle) | 409 | 128 (31%) | 43 |
| top N hold N% | 388 | 225 (58%) | 83 |
| dev holds N% | 283 | 114 (40%) | 48 |
| first buyers took N% of supply (snipe/bundle) | 228 | 71 (31%) | 26 |
| N insider-network wallets | 200 | 109 (55%) | 29 |
| bonded in N min (one-candle bundle launch) | 197 | 137 (70%) | 21 |
| already dumped N% from its high in the last N min | 196 | 29 (15%) | 10 |
| RugCheck danger: Single holder ownership | 152 | 86 (57%) | 24 |
| ticker already ran Nx before (not OG) | 98 | 22 (22%) | 7 |
| fell N% while being checked | 90 | 2 (2%) | 3 |
| RugCheck danger: Top N holders high ownership | 87 | 43 (49%) | 16 |
| RugCheck danger: Creator history of rugged tokens | 84 | 36 (43%) | 16 |
| DEX paid early / at a low market cap | 81 | 27 (33%) | 7 |
| serial dev (N coins) | 53 | 22 (42%) | 10 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 48 | 8 (17%) | 14 |
| N top wallets first used in the same N min (wallet farm) | 47 | 11 (23%) | 2 |
| RugCheck danger: High ownership | 43 | 15 (35%) | 7 |
| N top holders have the same SOL balance | 23 | 6 (26%) | 3 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| RugCheck danger: Low Liquidity | 19 | 5 (26%) | 1 |
| N of top N wallets are < Nh old | 15 | 4 (27%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 6 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N top holders funded by the same wallet (cluster) | 2 | 0 (0%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
