# Scanner learning: which checks predict a rug?

Updated 2026-12-05 04:30 UTC · coins with a 1-hour result: **2122** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **854/2122 rugged (40%)**, 278 went up > 20%.
Coins that passed **every** check: 8, rugged 3, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 769 | 195 (25%) | 115 |
| dev wallet has N+ transactions (serial launcher) | 759 | 187 (25%) | 74 |
| a holder has N% | 714 | 358 (50%) | 134 |
| top N hold N% | 481 | 285 (59%) | 99 |
| N wallets bought in the launch block (bundle) | 459 | 145 (32%) | 52 |
| dev holds N% | 324 | 129 (40%) | 59 |
| first buyers took N% of supply (snipe/bundle) | 245 | 75 (31%) | 33 |
| N insider-network wallets | 228 | 126 (55%) | 33 |
| already dumped N% from its high in the last N min | 226 | 30 (13%) | 11 |
| bonded in N min (one-candle bundle launch) | 208 | 145 (70%) | 22 |
| RugCheck danger: Single holder ownership | 205 | 114 (56%) | 34 |
| RugCheck danger: Top N holders high ownership | 129 | 65 (50%) | 24 |
| ticker already ran Nx before (not OG) | 115 | 22 (19%) | 9 |
| fell N% while being checked | 112 | 3 (3%) | 3 |
| RugCheck danger: Creator history of rugged tokens | 103 | 50 (49%) | 16 |
| DEX paid early / at a low market cap | 86 | 30 (35%) | 9 |
| serial dev (N coins) | 77 | 40 (52%) | 12 |
| RugCheck danger: High ownership | 71 | 26 (37%) | 13 |
| N top wallets first used in the same N min (wallet farm) | 70 | 24 (34%) | 4 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 55 | 10 (18%) | 14 |
| N of top N wallets are < Nh old | 26 | 11 (42%) | 3 |
| RugCheck danger: Low Liquidity | 24 | 11 (46%) | 1 |
| N top holders have the same SOL balance | 24 | 7 (29%) | 2 |
| N top holders hold exactly the same % | 22 | 7 (32%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 8 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
