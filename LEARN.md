# Scanner learning: which checks predict a rug?

Updated 2026-12-05 09:15 UTC · coins with a 1-hour result: **2207** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **899/2207 rugged (41%)**, 277 went up > 20%.
Coins that passed **every** check: 9, rugged 4, up > 20%: 1.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 799 | 202 (25%) | 77 |
| only N holders | 796 | 210 (26%) | 115 |
| a holder has N% | 737 | 377 (51%) | 131 |
| top N hold N% | 492 | 295 (60%) | 96 |
| N wallets bought in the launch block (bundle) | 479 | 155 (32%) | 53 |
| dev holds N% | 340 | 139 (41%) | 62 |
| first buyers took N% of supply (snipe/bundle) | 253 | 79 (31%) | 34 |
| N insider-network wallets | 241 | 136 (56%) | 33 |
| already dumped N% from its high in the last N min | 232 | 31 (13%) | 10 |
| RugCheck danger: Single holder ownership | 218 | 123 (56%) | 36 |
| bonded in N min (one-candle bundle launch) | 204 | 142 (70%) | 20 |
| RugCheck danger: Top N holders high ownership | 139 | 73 (53%) | 26 |
| ticker already ran Nx before (not OG) | 122 | 24 (20%) | 10 |
| fell N% while being checked | 116 | 3 (3%) | 3 |
| RugCheck danger: Creator history of rugged tokens | 112 | 58 (52%) | 15 |
| serial dev (N coins) | 82 | 45 (55%) | 12 |
| DEX paid early / at a low market cap | 79 | 29 (37%) | 7 |
| RugCheck danger: High ownership | 78 | 33 (42%) | 13 |
| N top wallets first used in the same N min (wallet farm) | 75 | 28 (37%) | 4 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 55 | 9 (16%) | 15 |
| RugCheck danger: Low Liquidity | 29 | 14 (48%) | 1 |
| N of top N wallets are < Nh old | 28 | 13 (46%) | 3 |
| N top holders have the same SOL balance | 25 | 7 (28%) | 2 |
| N top holders hold exactly the same % | 22 | 7 (32%) | 3 |
| bundle check could not run (Solana RPC busy): retry later | 9 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
