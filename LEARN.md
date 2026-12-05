# Scanner learning: which checks predict a rug?

Updated 2026-12-05 21:07 UTC · coins with a 1-hour result: **2288** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **920/2288 rugged (40%)**, 286 went up > 20%.
Coins that passed **every** check: 8, rugged 4, up > 20%: 1.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 854 | 212 (25%) | 80 |
| only N holders | 850 | 245 (29%) | 122 |
| a holder has N% | 818 | 419 (51%) | 136 |
| top N hold N% | 555 | 338 (61%) | 100 |
| N wallets bought in the launch block (bundle) | 495 | 169 (34%) | 57 |
| dev holds N% | 361 | 154 (43%) | 65 |
| first buyers took N% of supply (snipe/bundle) | 257 | 79 (31%) | 36 |
| RugCheck danger: Single holder ownership | 246 | 138 (56%) | 41 |
| already dumped N% from its high in the last N min | 244 | 28 (11%) | 10 |
| N insider-network wallets | 228 | 132 (58%) | 31 |
| bonded in N min (one-candle bundle launch) | 170 | 116 (68%) | 16 |
| RugCheck danger: Top N holders high ownership | 158 | 86 (54%) | 28 |
| ticker already ran Nx before (not OG) | 137 | 28 (20%) | 9 |
| fell N% while being checked | 134 | 2 (1%) | 7 |
| RugCheck danger: Creator history of rugged tokens | 117 | 64 (55%) | 13 |
| RugCheck danger: High ownership | 86 | 41 (48%) | 13 |
| serial dev (N coins) | 81 | 46 (57%) | 10 |
| N top wallets first used in the same N min (wallet farm) | 77 | 32 (42%) | 4 |
| DEX paid early / at a low market cap | 57 | 18 (32%) | 7 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 54 | 10 (19%) | 11 |
| RugCheck danger: Low Liquidity | 33 | 17 (52%) | 1 |
| N of top N wallets are < Nh old | 28 | 16 (57%) | 2 |
| N top holders have the same SOL balance | 25 | 6 (24%) | 2 |
| N top holders hold exactly the same % | 15 | 4 (27%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 11 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 2 | 0 (0%) | 1 |
| N top holders funded by the same wallet (cluster) | 2 | 0 (0%) | 1 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| N tracked KOL wallets in it (Hien, Shawty, ban) | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
