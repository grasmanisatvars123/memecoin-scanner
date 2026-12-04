# Scanner learning: which checks predict a rug?

Updated 2026-12-04 00:41 UTC · coins with a 1-hour result: **1559** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **646/1559 rugged (41%)**, 189 went up > 20%.
Coins that passed **every** check: 6, rugged 3, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 549 | 129 (23%) | 70 |
| dev wallet has N+ transactions (serial launcher) | 536 | 131 (24%) | 51 |
| a holder has N% | 501 | 250 (50%) | 79 |
| N wallets bought in the launch block (bundle) | 357 | 117 (33%) | 36 |
| top N hold N% | 317 | 190 (60%) | 61 |
| dev holds N% | 232 | 100 (43%) | 32 |
| first buyers took N% of supply (snipe/bundle) | 193 | 63 (33%) | 23 |
| bonded in N min (one-candle bundle launch) | 186 | 133 (72%) | 19 |
| N insider-network wallets | 178 | 101 (57%) | 25 |
| already dumped N% from its high in the last N min | 168 | 29 (17%) | 12 |
| RugCheck danger: Single holder ownership | 126 | 74 (59%) | 18 |
| ticker already ran Nx before (not OG) | 91 | 28 (31%) | 4 |
| fell N% while being checked | 80 | 3 (4%) | 4 |
| DEX paid early / at a low market cap | 79 | 31 (39%) | 8 |
| RugCheck danger: Top N holders high ownership | 73 | 40 (55%) | 9 |
| RugCheck danger: Creator history of rugged tokens | 70 | 28 (40%) | 11 |
| serial dev (N coins) | 46 | 19 (41%) | 6 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 36 | 7 (19%) | 11 |
| RugCheck danger: High ownership | 34 | 12 (35%) | 5 |
| N top wallets first used in the same N min (wallet farm) | 32 | 4 (12%) | 3 |
| N top holders have the same SOL balance | 23 | 6 (26%) | 3 |
| N top holders hold exactly the same % | 20 | 5 (25%) | 2 |
| RugCheck danger: Low Liquidity | 19 | 7 (37%) | 0 |
| N of top N wallets are < Nh old | 8 | 2 (25%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 6 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N top holders funded by the same wallet (cluster) | 2 | 1 (50%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 0 (0%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
