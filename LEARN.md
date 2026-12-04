# Scanner learning: which checks predict a rug?

Updated 2026-12-04 04:10 UTC · coins with a 1-hour result: **1637** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **673/1637 rugged (41%)**, 207 went up > 20%.
Coins that passed **every** check: 6, rugged 3, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 587 | 140 (24%) | 79 |
| dev wallet has N+ transactions (serial launcher) | 562 | 131 (23%) | 55 |
| a holder has N% | 529 | 266 (50%) | 89 |
| N wallets bought in the launch block (bundle) | 374 | 119 (32%) | 41 |
| top N hold N% | 343 | 205 (60%) | 70 |
| dev holds N% | 243 | 103 (42%) | 38 |
| first buyers took N% of supply (snipe/bundle) | 201 | 61 (30%) | 25 |
| bonded in N min (one-candle bundle launch) | 197 | 140 (71%) | 21 |
| N insider-network wallets | 181 | 101 (56%) | 26 |
| already dumped N% from its high in the last N min | 175 | 30 (17%) | 11 |
| RugCheck danger: Single holder ownership | 131 | 76 (58%) | 19 |
| ticker already ran Nx before (not OG) | 91 | 25 (27%) | 4 |
| fell N% while being checked | 84 | 3 (4%) | 4 |
| DEX paid early / at a low market cap | 78 | 28 (36%) | 8 |
| RugCheck danger: Top N holders high ownership | 75 | 39 (52%) | 10 |
| RugCheck danger: Creator history of rugged tokens | 73 | 30 (41%) | 13 |
| serial dev (N coins) | 48 | 20 (42%) | 7 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 41 | 7 (17%) | 12 |
| RugCheck danger: High ownership | 39 | 14 (36%) | 6 |
| N top wallets first used in the same N min (wallet farm) | 32 | 5 (16%) | 2 |
| N top holders have the same SOL balance | 24 | 6 (25%) | 3 |
| RugCheck danger: Low Liquidity | 22 | 9 (41%) | 0 |
| N top holders hold exactly the same % | 20 | 5 (25%) | 2 |
| N of top N wallets are < Nh old | 9 | 2 (22%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 4 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
