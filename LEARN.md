# Scanner learning: which checks predict a rug?

Updated 2026-12-05 18:43 UTC · coins with a 1-hour result: **2273** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **913/2273 rugged (40%)**, 277 went up > 20%.
Coins that passed **every** check: 8, rugged 4, up > 20%: 1.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 852 | 212 (25%) | 77 |
| only N holders | 840 | 240 (29%) | 117 |
| a holder has N% | 801 | 407 (51%) | 132 |
| top N hold N% | 542 | 329 (61%) | 97 |
| N wallets bought in the launch block (bundle) | 493 | 165 (33%) | 54 |
| dev holds N% | 348 | 145 (42%) | 61 |
| first buyers took N% of supply (snipe/bundle) | 257 | 79 (31%) | 35 |
| already dumped N% from its high in the last N min | 246 | 28 (11%) | 8 |
| RugCheck danger: Single holder ownership | 235 | 129 (55%) | 39 |
| N insider-network wallets | 227 | 132 (58%) | 31 |
| bonded in N min (one-candle bundle launch) | 178 | 122 (69%) | 17 |
| RugCheck danger: Top N holders high ownership | 149 | 79 (53%) | 26 |
| ticker already ran Nx before (not OG) | 135 | 28 (21%) | 9 |
| fell N% while being checked | 132 | 3 (2%) | 5 |
| RugCheck danger: Creator history of rugged tokens | 109 | 57 (52%) | 13 |
| RugCheck danger: High ownership | 84 | 39 (46%) | 12 |
| N top wallets first used in the same N min (wallet farm) | 78 | 31 (40%) | 4 |
| serial dev (N coins) | 78 | 43 (55%) | 10 |
| DEX paid early / at a low market cap | 64 | 23 (36%) | 6 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 53 | 9 (17%) | 12 |
| RugCheck danger: Low Liquidity | 31 | 16 (52%) | 1 |
| N of top N wallets are < Nh old | 30 | 16 (53%) | 2 |
| N top holders have the same SOL balance | 23 | 6 (26%) | 1 |
| N top holders hold exactly the same % | 15 | 4 (27%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 10 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 4 | 2 (50%) | 1 |
| N top holders funded by the same wallet (cluster) | 2 | 0 (0%) | 1 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| N tracked KOL wallets in it (Hien, Shawty, ban) | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
