# Scanner learning: which checks predict a rug?

Updated 2026-12-04 23:43 UTC · coins with a 1-hour result: **2017** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **801/2017 rugged (40%)**, 268 went up > 20%.
Coins that passed **every** check: 7, rugged 3, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 720 | 173 (24%) | 107 |
| dev wallet has N+ transactions (serial launcher) | 718 | 168 (23%) | 70 |
| a holder has N% | 674 | 334 (50%) | 127 |
| top N hold N% | 457 | 268 (59%) | 97 |
| N wallets bought in the launch block (bundle) | 450 | 141 (31%) | 52 |
| dev holds N% | 303 | 122 (40%) | 56 |
| first buyers took N% of supply (snipe/bundle) | 243 | 73 (30%) | 32 |
| already dumped N% from its high in the last N min | 219 | 30 (14%) | 11 |
| bonded in N min (one-candle bundle launch) | 215 | 150 (70%) | 22 |
| N insider-network wallets | 199 | 107 (54%) | 29 |
| RugCheck danger: Single holder ownership | 170 | 95 (56%) | 29 |
| fell N% while being checked | 109 | 3 (3%) | 4 |
| ticker already ran Nx before (not OG) | 108 | 23 (21%) | 8 |
| RugCheck danger: Top N holders high ownership | 99 | 49 (49%) | 19 |
| RugCheck danger: Creator history of rugged tokens | 92 | 42 (46%) | 15 |
| DEX paid early / at a low market cap | 87 | 31 (36%) | 9 |
| N top wallets first used in the same N min (wallet farm) | 65 | 22 (34%) | 3 |
| serial dev (N coins) | 62 | 27 (44%) | 11 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 53 | 7 (13%) | 14 |
| RugCheck danger: High ownership | 51 | 18 (35%) | 10 |
| N of top N wallets are < Nh old | 26 | 11 (42%) | 3 |
| N top holders have the same SOL balance | 25 | 6 (24%) | 3 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| RugCheck danger: Low Liquidity | 20 | 7 (35%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 7 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| RugCheck danger: Symbol Mismatch | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
