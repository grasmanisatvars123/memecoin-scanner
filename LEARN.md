# Scanner learning: which checks predict a rug?

Updated 2026-12-05 17:47 UTC · coins with a 1-hour result: **2261** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **908/2261 rugged (40%)**, 277 went up > 20%.
Coins that passed **every** check: 8, rugged 4, up > 20%: 1.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 852 | 210 (25%) | 81 |
| only N holders | 838 | 235 (28%) | 119 |
| a holder has N% | 790 | 400 (51%) | 131 |
| top N hold N% | 530 | 322 (61%) | 94 |
| N wallets bought in the launch block (bundle) | 490 | 163 (33%) | 56 |
| dev holds N% | 348 | 145 (42%) | 61 |
| first buyers took N% of supply (snipe/bundle) | 257 | 79 (31%) | 35 |
| already dumped N% from its high in the last N min | 246 | 28 (11%) | 9 |
| RugCheck danger: Single holder ownership | 235 | 129 (55%) | 39 |
| N insider-network wallets | 228 | 134 (59%) | 32 |
| bonded in N min (one-candle bundle launch) | 182 | 124 (68%) | 17 |
| RugCheck danger: Top N holders high ownership | 151 | 79 (52%) | 27 |
| ticker already ran Nx before (not OG) | 134 | 28 (21%) | 10 |
| fell N% while being checked | 133 | 3 (2%) | 5 |
| RugCheck danger: Creator history of rugged tokens | 112 | 58 (52%) | 15 |
| RugCheck danger: High ownership | 86 | 39 (45%) | 13 |
| serial dev (N coins) | 79 | 42 (53%) | 11 |
| N top wallets first used in the same N min (wallet farm) | 76 | 30 (39%) | 4 |
| DEX paid early / at a low market cap | 65 | 24 (37%) | 6 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 53 | 9 (17%) | 12 |
| RugCheck danger: Low Liquidity | 31 | 16 (52%) | 1 |
| N of top N wallets are < Nh old | 28 | 15 (54%) | 2 |
| N top holders have the same SOL balance | 23 | 6 (26%) | 1 |
| N top holders hold exactly the same % | 16 | 5 (31%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 10 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 4 | 2 (50%) | 1 |
| N top holders funded by the same wallet (cluster) | 2 | 0 (0%) | 1 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| N tracked KOL wallets in it (Hien, Shawty, ban) | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
