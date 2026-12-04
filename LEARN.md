# Scanner learning: which checks predict a rug?

Updated 2026-12-04 04:38 UTC · coins with a 1-hour result: **1648** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **674/1648 rugged (41%)**, 209 went up > 20%.
Coins that passed **every** check: 6, rugged 3, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 589 | 141 (24%) | 79 |
| dev wallet has N+ transactions (serial launcher) | 566 | 132 (23%) | 56 |
| a holder has N% | 528 | 267 (51%) | 89 |
| N wallets bought in the launch block (bundle) | 376 | 120 (32%) | 41 |
| top N hold N% | 343 | 206 (60%) | 70 |
| dev holds N% | 242 | 104 (43%) | 38 |
| first buyers took N% of supply (snipe/bundle) | 204 | 62 (30%) | 25 |
| bonded in N min (one-candle bundle launch) | 199 | 140 (70%) | 22 |
| N insider-network wallets | 179 | 99 (55%) | 26 |
| already dumped N% from its high in the last N min | 177 | 30 (17%) | 11 |
| RugCheck danger: Single holder ownership | 133 | 76 (57%) | 19 |
| ticker already ran Nx before (not OG) | 92 | 25 (27%) | 4 |
| fell N% while being checked | 87 | 3 (3%) | 4 |
| DEX paid early / at a low market cap | 78 | 28 (36%) | 8 |
| RugCheck danger: Top N holders high ownership | 76 | 39 (51%) | 10 |
| RugCheck danger: Creator history of rugged tokens | 75 | 31 (41%) | 13 |
| serial dev (N coins) | 50 | 21 (42%) | 7 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 42 | 7 (17%) | 12 |
| RugCheck danger: High ownership | 40 | 14 (35%) | 6 |
| N top wallets first used in the same N min (wallet farm) | 33 | 5 (15%) | 2 |
| N top holders have the same SOL balance | 24 | 6 (25%) | 3 |
| RugCheck danger: Low Liquidity | 22 | 9 (41%) | 0 |
| N top holders hold exactly the same % | 20 | 5 (25%) | 2 |
| N of top N wallets are < Nh old | 10 | 2 (20%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 4 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
