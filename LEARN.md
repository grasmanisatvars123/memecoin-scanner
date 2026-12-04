# Scanner learning: which checks predict a rug?

Updated 2026-12-04 13:12 UTC · coins with a 1-hour result: **1788** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **707/1788 rugged (40%)**, 230 went up > 20%.
Coins that passed **every** check: 5, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 665 | 152 (23%) | 92 |
| dev wallet has N+ transactions (serial launcher) | 624 | 143 (23%) | 58 |
| a holder has N% | 585 | 285 (49%) | 106 |
| N wallets bought in the launch block (bundle) | 408 | 127 (31%) | 43 |
| top N hold N% | 379 | 222 (59%) | 80 |
| dev holds N% | 279 | 114 (41%) | 48 |
| first buyers took N% of supply (snipe/bundle) | 224 | 69 (31%) | 26 |
| bonded in N min (one-candle bundle launch) | 198 | 139 (70%) | 21 |
| already dumped N% from its high in the last N min | 194 | 29 (15%) | 9 |
| N insider-network wallets | 192 | 103 (54%) | 28 |
| RugCheck danger: Single holder ownership | 147 | 85 (58%) | 22 |
| ticker already ran Nx before (not OG) | 101 | 23 (23%) | 7 |
| fell N% while being checked | 95 | 2 (2%) | 4 |
| RugCheck danger: Top N holders high ownership | 85 | 44 (52%) | 14 |
| RugCheck danger: Creator history of rugged tokens | 83 | 36 (43%) | 16 |
| DEX paid early / at a low market cap | 79 | 25 (32%) | 7 |
| serial dev (N coins) | 54 | 23 (43%) | 10 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 48 | 8 (17%) | 13 |
| N top wallets first used in the same N min (wallet farm) | 44 | 11 (25%) | 2 |
| RugCheck danger: High ownership | 43 | 16 (37%) | 7 |
| N top holders have the same SOL balance | 24 | 6 (25%) | 3 |
| RugCheck danger: Low Liquidity | 22 | 7 (32%) | 1 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| N of top N wallets are < Nh old | 14 | 4 (29%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 6 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
