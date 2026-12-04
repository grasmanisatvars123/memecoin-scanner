# Scanner learning: which checks predict a rug?

Updated 2026-12-04 08:27 UTC · coins with a 1-hour result: **1700** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **686/1700 rugged (40%)**, 223 went up > 20%.
Coins that passed **every** check: 5, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 615 | 142 (23%) | 87 |
| dev wallet has N+ transactions (serial launcher) | 588 | 139 (24%) | 60 |
| a holder has N% | 549 | 272 (50%) | 98 |
| N wallets bought in the launch block (bundle) | 390 | 127 (33%) | 42 |
| top N hold N% | 356 | 212 (60%) | 75 |
| dev holds N% | 258 | 108 (42%) | 43 |
| first buyers took N% of supply (snipe/bundle) | 211 | 66 (31%) | 26 |
| bonded in N min (one-candle bundle launch) | 195 | 138 (71%) | 21 |
| N insider-network wallets | 186 | 102 (55%) | 26 |
| already dumped N% from its high in the last N min | 185 | 29 (16%) | 11 |
| RugCheck danger: Single holder ownership | 142 | 82 (58%) | 21 |
| ticker already ran Nx before (not OG) | 97 | 24 (25%) | 6 |
| fell N% while being checked | 91 | 3 (3%) | 4 |
| DEX paid early / at a low market cap | 80 | 27 (34%) | 8 |
| RugCheck danger: Top N holders high ownership | 80 | 40 (50%) | 13 |
| RugCheck danger: Creator history of rugged tokens | 76 | 31 (41%) | 14 |
| serial dev (N coins) | 51 | 21 (41%) | 8 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 44 | 7 (16%) | 12 |
| RugCheck danger: High ownership | 41 | 14 (34%) | 7 |
| N top wallets first used in the same N min (wallet farm) | 37 | 8 (22%) | 2 |
| N top holders have the same SOL balance | 26 | 7 (27%) | 3 |
| RugCheck danger: Low Liquidity | 22 | 7 (32%) | 1 |
| N top holders hold exactly the same % | 21 | 5 (24%) | 2 |
| N of top N wallets are < Nh old | 13 | 3 (23%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 4 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
