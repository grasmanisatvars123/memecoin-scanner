# Scanner learning: which checks predict a rug?

Updated 2026-12-05 23:31 UTC · coins with a 1-hour result: **2280** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **913/2280 rugged (40%)**, 287 went up > 20%.
Coins that passed **every** check: 7, rugged 4, up > 20%: 0.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 852 | 209 (25%) | 81 |
| only N holders | 832 | 241 (29%) | 119 |
| a holder has N% | 813 | 418 (51%) | 136 |
| top N hold N% | 555 | 338 (61%) | 101 |
| N wallets bought in the launch block (bundle) | 496 | 169 (34%) | 56 |
| dev holds N% | 363 | 157 (43%) | 67 |
| first buyers took N% of supply (snipe/bundle) | 257 | 79 (31%) | 35 |
| RugCheck danger: Single holder ownership | 256 | 147 (57%) | 43 |
| already dumped N% from its high in the last N min | 237 | 24 (10%) | 10 |
| N insider-network wallets | 228 | 132 (58%) | 32 |
| bonded in N min (one-candle bundle launch) | 162 | 106 (65%) | 16 |
| RugCheck danger: Top N holders high ownership | 159 | 85 (53%) | 30 |
| ticker already ran Nx before (not OG) | 134 | 28 (21%) | 10 |
| fell N% while being checked | 133 | 3 (2%) | 7 |
| RugCheck danger: Creator history of rugged tokens | 122 | 67 (55%) | 14 |
| RugCheck danger: High ownership | 87 | 40 (46%) | 14 |
| serial dev (N coins) | 83 | 47 (57%) | 11 |
| N top wallets first used in the same N min (wallet farm) | 79 | 34 (43%) | 4 |
| DEX paid early / at a low market cap | 58 | 19 (33%) | 7 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 52 | 11 (21%) | 10 |
| RugCheck danger: Low Liquidity | 34 | 18 (53%) | 1 |
| N of top N wallets are < Nh old | 30 | 18 (60%) | 2 |
| N top holders have the same SOL balance | 23 | 4 (17%) | 2 |
| N top holders hold exactly the same % | 13 | 3 (23%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 12 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 4 | 2 (50%) | 1 |
| N top holders funded by the same wallet (cluster) | 2 | 0 (0%) | 1 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| N tracked KOL wallets in it (Hien, Shawty, ban) | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
