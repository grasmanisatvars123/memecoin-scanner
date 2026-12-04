# Scanner learning: which checks predict a rug?

Updated 2026-12-04 17:30 UTC · coins with a 1-hour result: **1862** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **726/1862 rugged (39%)**, 245 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 682 | 161 (24%) | 97 |
| dev wallet has N+ transactions (serial launcher) | 644 | 144 (22%) | 59 |
| a holder has N% | 619 | 301 (49%) | 115 |
| N wallets bought in the launch block (bundle) | 416 | 124 (30%) | 44 |
| top N hold N% | 414 | 239 (58%) | 89 |
| dev holds N% | 294 | 118 (40%) | 51 |
| first buyers took N% of supply (snipe/bundle) | 232 | 70 (30%) | 27 |
| N insider-network wallets | 203 | 110 (54%) | 29 |
| bonded in N min (one-candle bundle launch) | 202 | 137 (68%) | 23 |
| already dumped N% from its high in the last N min | 198 | 28 (14%) | 10 |
| RugCheck danger: Single holder ownership | 158 | 89 (56%) | 26 |
| ticker already ran Nx before (not OG) | 102 | 22 (22%) | 7 |
| RugCheck danger: Top N holders high ownership | 92 | 45 (49%) | 17 |
| fell N% while being checked | 90 | 2 (2%) | 3 |
| RugCheck danger: Creator history of rugged tokens | 88 | 37 (42%) | 16 |
| DEX paid early / at a low market cap | 81 | 28 (35%) | 7 |
| serial dev (N coins) | 56 | 23 (41%) | 10 |
| N top wallets first used in the same N min (wallet farm) | 53 | 17 (32%) | 2 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 50 | 8 (16%) | 14 |
| RugCheck danger: High ownership | 46 | 16 (35%) | 8 |
| N top holders have the same SOL balance | 23 | 5 (22%) | 3 |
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
