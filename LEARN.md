# Scanner learning: which checks predict a rug?

Updated 2026-12-06 00:00 UTC · coins with a 1-hour result: **2291** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **918/2291 rugged (40%)**, 292 went up > 20%.
Coins that passed **every** check: 7, rugged 4, up > 20%: 0.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 857 | 210 (25%) | 84 |
| only N holders | 834 | 241 (29%) | 120 |
| a holder has N% | 818 | 422 (52%) | 138 |
| top N hold N% | 560 | 341 (61%) | 103 |
| N wallets bought in the launch block (bundle) | 498 | 170 (34%) | 58 |
| dev holds N% | 366 | 158 (43%) | 69 |
| RugCheck danger: Single holder ownership | 261 | 149 (57%) | 45 |
| first buyers took N% of supply (snipe/bundle) | 257 | 80 (31%) | 34 |
| already dumped N% from its high in the last N min | 236 | 24 (10%) | 10 |
| N insider-network wallets | 228 | 132 (58%) | 32 |
| bonded in N min (one-candle bundle launch) | 163 | 107 (66%) | 16 |
| RugCheck danger: Top N holders high ownership | 163 | 87 (53%) | 31 |
| fell N% while being checked | 135 | 3 (2%) | 7 |
| ticker already ran Nx before (not OG) | 133 | 28 (21%) | 10 |
| RugCheck danger: Creator history of rugged tokens | 126 | 68 (54%) | 16 |
| RugCheck danger: High ownership | 89 | 41 (46%) | 14 |
| serial dev (N coins) | 87 | 48 (55%) | 12 |
| N top wallets first used in the same N min (wallet farm) | 80 | 34 (42%) | 5 |
| DEX paid early / at a low market cap | 57 | 19 (33%) | 7 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 54 | 11 (20%) | 11 |
| RugCheck danger: Low Liquidity | 34 | 18 (53%) | 1 |
| N of top N wallets are < Nh old | 31 | 18 (58%) | 3 |
| N top holders have the same SOL balance | 23 | 4 (17%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 12 | 0 (0%) | 1 |
| N top holders hold exactly the same % | 11 | 3 (27%) | 1 |
| bundle not checked (too many trades) | 4 | 2 (50%) | 1 |
| N top holders funded by the same wallet (cluster) | 2 | 0 (0%) | 1 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| N tracked KOL wallets in it (Hien, Shawty, ban) | 1 | 1 (100%) | 0 |
| RugCheck danger: Known scammer top token holder | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
