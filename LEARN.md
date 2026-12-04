# Scanner learning: which checks predict a rug?

Updated 2026-12-04 17:58 UTC · coins with a 1-hour result: **1878** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **739/1878 rugged (39%)**, 247 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 691 | 168 (24%) | 97 |
| dev wallet has N+ transactions (serial launcher) | 648 | 147 (23%) | 60 |
| a holder has N% | 631 | 311 (49%) | 116 |
| top N hold N% | 425 | 248 (58%) | 90 |
| N wallets bought in the launch block (bundle) | 418 | 126 (30%) | 45 |
| dev holds N% | 296 | 119 (40%) | 52 |
| first buyers took N% of supply (snipe/bundle) | 232 | 71 (31%) | 28 |
| bonded in N min (one-candle bundle launch) | 203 | 138 (68%) | 23 |
| N insider-network wallets | 203 | 110 (54%) | 29 |
| already dumped N% from its high in the last N min | 197 | 28 (14%) | 10 |
| RugCheck danger: Single holder ownership | 161 | 91 (57%) | 27 |
| ticker already ran Nx before (not OG) | 102 | 22 (22%) | 7 |
| RugCheck danger: Top N holders high ownership | 94 | 47 (50%) | 17 |
| fell N% while being checked | 91 | 2 (2%) | 3 |
| RugCheck danger: Creator history of rugged tokens | 89 | 38 (43%) | 16 |
| DEX paid early / at a low market cap | 80 | 28 (35%) | 7 |
| serial dev (N coins) | 57 | 24 (42%) | 10 |
| N top wallets first used in the same N min (wallet farm) | 53 | 17 (32%) | 2 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 51 | 8 (16%) | 14 |
| RugCheck danger: High ownership | 47 | 17 (36%) | 8 |
| N top holders have the same SOL balance | 22 | 5 (23%) | 3 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| N of top N wallets are < Nh old | 21 | 9 (43%) | 3 |
| RugCheck danger: Low Liquidity | 20 | 6 (30%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 7 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N top holders funded by the same wallet (cluster) | 2 | 0 (0%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
