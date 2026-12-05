# Scanner learning: which checks predict a rug?

Updated 2026-12-05 19:12 UTC · coins with a 1-hour result: **2273** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **914/2273 rugged (40%)**, 276 went up > 20%.
Coins that passed **every** check: 8, rugged 4, up > 20%: 1.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 850 | 211 (25%) | 76 |
| only N holders | 846 | 243 (29%) | 118 |
| a holder has N% | 806 | 412 (51%) | 132 |
| top N hold N% | 548 | 333 (61%) | 98 |
| N wallets bought in the launch block (bundle) | 490 | 166 (34%) | 52 |
| dev holds N% | 352 | 149 (42%) | 62 |
| first buyers took N% of supply (snipe/bundle) | 256 | 80 (31%) | 34 |
| already dumped N% from its high in the last N min | 243 | 26 (11%) | 7 |
| RugCheck danger: Single holder ownership | 238 | 133 (56%) | 39 |
| N insider-network wallets | 228 | 132 (58%) | 31 |
| bonded in N min (one-candle bundle launch) | 175 | 119 (68%) | 17 |
| RugCheck danger: Top N holders high ownership | 152 | 83 (55%) | 26 |
| ticker already ran Nx before (not OG) | 137 | 28 (20%) | 9 |
| fell N% while being checked | 132 | 2 (2%) | 5 |
| RugCheck danger: Creator history of rugged tokens | 111 | 59 (53%) | 13 |
| RugCheck danger: High ownership | 84 | 40 (48%) | 12 |
| serial dev (N coins) | 79 | 44 (56%) | 10 |
| N top wallets first used in the same N min (wallet farm) | 78 | 31 (40%) | 4 |
| DEX paid early / at a low market cap | 61 | 20 (33%) | 6 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 53 | 9 (17%) | 11 |
| RugCheck danger: Low Liquidity | 32 | 17 (53%) | 1 |
| N of top N wallets are < Nh old | 29 | 16 (55%) | 2 |
| N top holders have the same SOL balance | 23 | 6 (26%) | 1 |
| N top holders hold exactly the same % | 15 | 4 (27%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 10 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 1 (33%) | 1 |
| N top holders funded by the same wallet (cluster) | 2 | 0 (0%) | 1 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| N tracked KOL wallets in it (Hien, Shawty, ban) | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
