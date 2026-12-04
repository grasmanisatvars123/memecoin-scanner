# Scanner learning: which checks predict a rug?

Updated 2026-12-04 02:44 UTC · coins with a 1-hour result: **1601** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **661/1601 rugged (41%)**, 197 went up > 20%.
Coins that passed **every** check: 6, rugged 3, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 566 | 132 (23%) | 74 |
| dev wallet has N+ transactions (serial launcher) | 553 | 129 (23%) | 53 |
| a holder has N% | 512 | 257 (50%) | 84 |
| N wallets bought in the launch block (bundle) | 366 | 118 (32%) | 38 |
| top N hold N% | 328 | 197 (60%) | 66 |
| dev holds N% | 235 | 102 (43%) | 34 |
| first buyers took N% of supply (snipe/bundle) | 197 | 61 (31%) | 24 |
| bonded in N min (one-candle bundle launch) | 194 | 138 (71%) | 20 |
| N insider-network wallets | 179 | 102 (57%) | 25 |
| already dumped N% from its high in the last N min | 175 | 31 (18%) | 12 |
| RugCheck danger: Single holder ownership | 128 | 74 (58%) | 19 |
| ticker already ran Nx before (not OG) | 89 | 24 (27%) | 4 |
| fell N% while being checked | 86 | 3 (3%) | 4 |
| DEX paid early / at a low market cap | 76 | 27 (36%) | 8 |
| RugCheck danger: Top N holders high ownership | 74 | 39 (53%) | 10 |
| RugCheck danger: Creator history of rugged tokens | 70 | 28 (40%) | 12 |
| serial dev (N coins) | 47 | 20 (43%) | 6 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 39 | 7 (18%) | 12 |
| RugCheck danger: High ownership | 37 | 13 (35%) | 6 |
| N top wallets first used in the same N min (wallet farm) | 33 | 5 (15%) | 2 |
| N top holders have the same SOL balance | 24 | 6 (25%) | 3 |
| RugCheck danger: Low Liquidity | 20 | 9 (45%) | 0 |
| N top holders hold exactly the same % | 20 | 5 (25%) | 2 |
| N of top N wallets are < Nh old | 8 | 2 (25%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 4 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
