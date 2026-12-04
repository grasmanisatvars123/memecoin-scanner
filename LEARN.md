# Scanner learning: which checks predict a rug?

Updated 2026-12-04 17:01 UTC · coins with a 1-hour result: **1848** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **720/1848 rugged (39%)**, 242 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 676 | 158 (23%) | 95 |
| dev wallet has N+ transactions (serial launcher) | 643 | 144 (22%) | 59 |
| a holder has N% | 608 | 295 (49%) | 114 |
| N wallets bought in the launch block (bundle) | 413 | 124 (30%) | 44 |
| top N hold N% | 403 | 233 (58%) | 88 |
| dev holds N% | 292 | 117 (40%) | 51 |
| first buyers took N% of supply (snipe/bundle) | 231 | 70 (30%) | 27 |
| N insider-network wallets | 203 | 110 (54%) | 29 |
| bonded in N min (one-candle bundle launch) | 202 | 138 (68%) | 22 |
| already dumped N% from its high in the last N min | 199 | 29 (15%) | 10 |
| RugCheck danger: Single holder ownership | 156 | 88 (56%) | 25 |
| ticker already ran Nx before (not OG) | 102 | 22 (22%) | 7 |
| fell N% while being checked | 91 | 2 (2%) | 3 |
| RugCheck danger: Top N holders high ownership | 91 | 45 (49%) | 17 |
| RugCheck danger: Creator history of rugged tokens | 87 | 37 (43%) | 16 |
| DEX paid early / at a low market cap | 81 | 28 (35%) | 7 |
| serial dev (N coins) | 55 | 23 (42%) | 10 |
| N top wallets first used in the same N min (wallet farm) | 52 | 16 (31%) | 2 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 50 | 8 (16%) | 14 |
| RugCheck danger: High ownership | 46 | 16 (35%) | 8 |
| N top holders have the same SOL balance | 23 | 5 (22%) | 3 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| RugCheck danger: Low Liquidity | 20 | 6 (30%) | 1 |
| N of top N wallets are < Nh old | 19 | 8 (42%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 7 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N top holders funded by the same wallet (cluster) | 2 | 0 (0%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
