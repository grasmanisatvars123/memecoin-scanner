# Scanner learning: which checks predict a rug?

Updated 2026-12-04 20:21 UTC · coins with a 1-hour result: **1946** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **773/1946 rugged (40%)**, 259 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 714 | 176 (25%) | 103 |
| dev wallet has N+ transactions (serial launcher) | 673 | 152 (23%) | 66 |
| a holder has N% | 660 | 330 (50%) | 122 |
| top N hold N% | 448 | 266 (59%) | 92 |
| N wallets bought in the launch block (bundle) | 430 | 130 (30%) | 50 |
| dev holds N% | 304 | 123 (40%) | 54 |
| first buyers took N% of supply (snipe/bundle) | 238 | 70 (29%) | 32 |
| already dumped N% from its high in the last N min | 210 | 29 (14%) | 11 |
| bonded in N min (one-candle bundle launch) | 207 | 143 (69%) | 22 |
| N insider-network wallets | 205 | 111 (54%) | 29 |
| RugCheck danger: Single holder ownership | 170 | 94 (55%) | 28 |
| ticker already ran Nx before (not OG) | 105 | 21 (20%) | 9 |
| RugCheck danger: Top N holders high ownership | 100 | 49 (49%) | 18 |
| fell N% while being checked | 99 | 2 (2%) | 4 |
| RugCheck danger: Creator history of rugged tokens | 90 | 40 (44%) | 15 |
| DEX paid early / at a low market cap | 81 | 29 (36%) | 8 |
| serial dev (N coins) | 59 | 25 (42%) | 10 |
| N top wallets first used in the same N min (wallet farm) | 56 | 20 (36%) | 2 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 54 | 8 (15%) | 15 |
| RugCheck danger: High ownership | 51 | 17 (33%) | 9 |
| N top holders have the same SOL balance | 24 | 5 (21%) | 3 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| N of top N wallets are < Nh old | 22 | 10 (45%) | 3 |
| RugCheck danger: Low Liquidity | 20 | 6 (30%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 6 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
