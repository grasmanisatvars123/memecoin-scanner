# Scanner learning: which checks predict a rug?

Updated 2026-12-05 22:34 UTC · coins with a 1-hour result: **2279** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **909/2279 rugged (40%)**, 292 went up > 20%.
Coins that passed **every** check: 8, rugged 4, up > 20%: 1.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 853 | 211 (25%) | 83 |
| only N holders | 841 | 244 (29%) | 121 |
| a holder has N% | 817 | 418 (51%) | 137 |
| top N hold N% | 555 | 337 (61%) | 101 |
| N wallets bought in the launch block (bundle) | 499 | 170 (34%) | 59 |
| dev holds N% | 365 | 156 (43%) | 67 |
| first buyers took N% of supply (snipe/bundle) | 258 | 80 (31%) | 36 |
| RugCheck danger: Single holder ownership | 255 | 144 (56%) | 43 |
| already dumped N% from its high in the last N min | 235 | 23 (10%) | 10 |
| N insider-network wallets | 227 | 131 (58%) | 32 |
| bonded in N min (one-candle bundle launch) | 161 | 105 (65%) | 16 |
| RugCheck danger: Top N holders high ownership | 160 | 86 (54%) | 30 |
| ticker already ran Nx before (not OG) | 136 | 28 (21%) | 10 |
| fell N% while being checked | 131 | 2 (2%) | 7 |
| RugCheck danger: Creator history of rugged tokens | 120 | 66 (55%) | 14 |
| RugCheck danger: High ownership | 88 | 41 (47%) | 14 |
| serial dev (N coins) | 84 | 48 (57%) | 11 |
| N top wallets first used in the same N min (wallet farm) | 78 | 33 (42%) | 4 |
| DEX paid early / at a low market cap | 57 | 19 (33%) | 7 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 52 | 10 (19%) | 11 |
| RugCheck danger: Low Liquidity | 33 | 17 (52%) | 1 |
| N of top N wallets are < Nh old | 29 | 17 (59%) | 2 |
| N top holders have the same SOL balance | 25 | 6 (24%) | 2 |
| N top holders hold exactly the same % | 15 | 4 (27%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 11 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 1 (33%) | 1 |
| N top holders funded by the same wallet (cluster) | 2 | 0 (0%) | 1 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| N tracked KOL wallets in it (Hien, Shawty, ban) | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
