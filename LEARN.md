# Scanner learning: which checks predict a rug?

Updated 2026-12-05 13:30 UTC · coins with a 1-hour result: **2262** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **915/2262 rugged (40%)**, 282 went up > 20%.
Coins that passed **every** check: 8, rugged 4, up > 20%: 1.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 837 | 228 (27%) | 121 |
| dev wallet has N+ transactions (serial launcher) | 832 | 208 (25%) | 77 |
| a holder has N% | 760 | 382 (50%) | 134 |
| top N hold N% | 512 | 302 (59%) | 99 |
| N wallets bought in the launch block (bundle) | 488 | 161 (33%) | 53 |
| dev holds N% | 342 | 141 (41%) | 63 |
| first buyers took N% of supply (snipe/bundle) | 254 | 79 (31%) | 33 |
| N insider-network wallets | 247 | 144 (58%) | 34 |
| already dumped N% from its high in the last N min | 239 | 29 (12%) | 10 |
| RugCheck danger: Single holder ownership | 230 | 129 (56%) | 38 |
| bonded in N min (one-candle bundle launch) | 199 | 139 (70%) | 19 |
| RugCheck danger: Top N holders high ownership | 144 | 76 (53%) | 27 |
| ticker already ran Nx before (not OG) | 131 | 26 (20%) | 10 |
| fell N% while being checked | 125 | 3 (2%) | 4 |
| RugCheck danger: Creator history of rugged tokens | 114 | 59 (52%) | 15 |
| serial dev (N coins) | 82 | 45 (55%) | 12 |
| RugCheck danger: High ownership | 81 | 35 (43%) | 14 |
| N top wallets first used in the same N min (wallet farm) | 77 | 29 (38%) | 4 |
| DEX paid early / at a low market cap | 73 | 27 (37%) | 6 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 54 | 9 (17%) | 13 |
| RugCheck danger: Low Liquidity | 30 | 15 (50%) | 1 |
| N of top N wallets are < Nh old | 27 | 13 (48%) | 2 |
| N top holders have the same SOL balance | 26 | 7 (27%) | 2 |
| N top holders hold exactly the same % | 22 | 7 (32%) | 3 |
| bundle check could not run (Solana RPC busy): retry later | 10 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| N tracked KOL wallets in it (Hien, Shawty, ban) | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
