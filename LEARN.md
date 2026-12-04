# Scanner learning: which checks predict a rug?

Updated 2026-12-04 05:35 UTC · coins with a 1-hour result: **1661** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **676/1661 rugged (41%)**, 212 went up > 20%.
Coins that passed **every** check: 5, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 597 | 142 (24%) | 81 |
| dev wallet has N+ transactions (serial launcher) | 572 | 134 (23%) | 57 |
| a holder has N% | 532 | 267 (50%) | 90 |
| N wallets bought in the launch block (bundle) | 382 | 120 (31%) | 42 |
| top N hold N% | 344 | 205 (60%) | 71 |
| dev holds N% | 245 | 104 (42%) | 39 |
| first buyers took N% of supply (snipe/bundle) | 211 | 63 (30%) | 26 |
| bonded in N min (one-candle bundle launch) | 198 | 140 (71%) | 22 |
| N insider-network wallets | 180 | 99 (55%) | 27 |
| already dumped N% from its high in the last N min | 179 | 30 (17%) | 11 |
| RugCheck danger: Single holder ownership | 133 | 75 (56%) | 20 |
| ticker already ran Nx before (not OG) | 93 | 24 (26%) | 5 |
| fell N% while being checked | 88 | 3 (3%) | 4 |
| DEX paid early / at a low market cap | 80 | 28 (35%) | 8 |
| RugCheck danger: Top N holders high ownership | 77 | 39 (51%) | 11 |
| RugCheck danger: Creator history of rugged tokens | 75 | 31 (41%) | 13 |
| serial dev (N coins) | 51 | 21 (41%) | 8 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 44 | 7 (16%) | 12 |
| RugCheck danger: High ownership | 41 | 14 (34%) | 7 |
| N top wallets first used in the same N min (wallet farm) | 35 | 7 (20%) | 2 |
| N top holders have the same SOL balance | 24 | 6 (25%) | 3 |
| RugCheck danger: Low Liquidity | 23 | 9 (39%) | 0 |
| N top holders hold exactly the same % | 20 | 5 (25%) | 2 |
| N of top N wallets are < Nh old | 11 | 2 (18%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 4 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
