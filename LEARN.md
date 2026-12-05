# Scanner learning: which checks predict a rug?

Updated 2026-12-05 02:35 UTC · coins with a 1-hour result: **2065** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **822/2065 rugged (40%)**, 270 went up > 20%.
Coins that passed **every** check: 7, rugged 3, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 749 | 180 (24%) | 111 |
| dev wallet has N+ transactions (serial launcher) | 736 | 176 (24%) | 71 |
| a holder has N% | 693 | 346 (50%) | 128 |
| top N hold N% | 471 | 278 (59%) | 97 |
| N wallets bought in the launch block (bundle) | 455 | 142 (31%) | 52 |
| dev holds N% | 315 | 125 (40%) | 57 |
| first buyers took N% of supply (snipe/bundle) | 245 | 75 (31%) | 32 |
| already dumped N% from its high in the last N min | 219 | 29 (13%) | 11 |
| bonded in N min (one-candle bundle launch) | 210 | 146 (70%) | 22 |
| N insider-network wallets | 209 | 113 (54%) | 30 |
| RugCheck danger: Single holder ownership | 190 | 104 (55%) | 32 |
| RugCheck danger: Top N holders high ownership | 116 | 56 (48%) | 22 |
| ticker already ran Nx before (not OG) | 111 | 22 (20%) | 9 |
| fell N% while being checked | 108 | 3 (3%) | 3 |
| RugCheck danger: Creator history of rugged tokens | 97 | 46 (47%) | 15 |
| DEX paid early / at a low market cap | 86 | 30 (35%) | 9 |
| serial dev (N coins) | 70 | 34 (49%) | 11 |
| N top wallets first used in the same N min (wallet farm) | 68 | 23 (34%) | 3 |
| RugCheck danger: High ownership | 65 | 23 (35%) | 12 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 57 | 10 (18%) | 14 |
| N of top N wallets are < Nh old | 26 | 11 (42%) | 3 |
| N top holders have the same SOL balance | 24 | 6 (25%) | 2 |
| N top holders hold exactly the same % | 23 | 7 (30%) | 2 |
| RugCheck danger: Low Liquidity | 23 | 10 (43%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 7 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
