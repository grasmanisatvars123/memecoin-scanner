# Scanner learning: which checks predict a rug?

Updated 2026-12-05 17:18 UTC · coins with a 1-hour result: **2268** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **907/2268 rugged (40%)**, 277 went up > 20%.
Coins that passed **every** check: 8, rugged 4, up > 20%: 1.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 854 | 208 (24%) | 80 |
| only N holders | 843 | 236 (28%) | 120 |
| a holder has N% | 786 | 399 (51%) | 130 |
| top N hold N% | 529 | 322 (61%) | 94 |
| N wallets bought in the launch block (bundle) | 490 | 161 (33%) | 55 |
| dev holds N% | 349 | 146 (42%) | 61 |
| first buyers took N% of supply (snipe/bundle) | 253 | 78 (31%) | 34 |
| already dumped N% from its high in the last N min | 246 | 27 (11%) | 9 |
| RugCheck danger: Single holder ownership | 235 | 130 (55%) | 38 |
| N insider-network wallets | 232 | 137 (59%) | 32 |
| bonded in N min (one-candle bundle launch) | 182 | 124 (68%) | 17 |
| RugCheck danger: Top N holders high ownership | 151 | 80 (53%) | 27 |
| fell N% while being checked | 135 | 3 (2%) | 5 |
| ticker already ran Nx before (not OG) | 135 | 28 (21%) | 10 |
| RugCheck danger: Creator history of rugged tokens | 114 | 58 (51%) | 15 |
| RugCheck danger: High ownership | 85 | 39 (46%) | 13 |
| serial dev (N coins) | 80 | 42 (52%) | 11 |
| N top wallets first used in the same N min (wallet farm) | 78 | 30 (38%) | 4 |
| DEX paid early / at a low market cap | 65 | 24 (37%) | 6 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 51 | 8 (16%) | 12 |
| RugCheck danger: Low Liquidity | 30 | 15 (50%) | 1 |
| N of top N wallets are < Nh old | 28 | 15 (54%) | 2 |
| N top holders have the same SOL balance | 23 | 6 (26%) | 1 |
| N top holders hold exactly the same % | 18 | 5 (28%) | 3 |
| bundle check could not run (Solana RPC busy): retry later | 11 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 4 | 2 (50%) | 1 |
| N top holders funded by the same wallet (cluster) | 2 | 0 (0%) | 1 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| N tracked KOL wallets in it (Hien, Shawty, ban) | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
