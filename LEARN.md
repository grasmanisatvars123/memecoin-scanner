# Scanner learning: which checks predict a rug?

Updated 2026-12-04 18:27 UTC · coins with a 1-hour result: **1899** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **752/1899 rugged (40%)**, 249 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 698 | 171 (24%) | 98 |
| dev wallet has N+ transactions (serial launcher) | 652 | 149 (23%) | 61 |
| a holder has N% | 641 | 319 (50%) | 116 |
| top N hold N% | 433 | 254 (59%) | 90 |
| N wallets bought in the launch block (bundle) | 421 | 128 (30%) | 46 |
| dev holds N% | 298 | 120 (40%) | 53 |
| first buyers took N% of supply (snipe/bundle) | 234 | 71 (30%) | 29 |
| N insider-network wallets | 206 | 112 (54%) | 29 |
| bonded in N min (one-candle bundle launch) | 204 | 140 (69%) | 23 |
| already dumped N% from its high in the last N min | 199 | 28 (14%) | 10 |
| RugCheck danger: Single holder ownership | 163 | 93 (57%) | 27 |
| ticker already ran Nx before (not OG) | 102 | 22 (22%) | 8 |
| RugCheck danger: Top N holders high ownership | 94 | 47 (50%) | 17 |
| fell N% while being checked | 93 | 2 (2%) | 3 |
| RugCheck danger: Creator history of rugged tokens | 89 | 39 (44%) | 16 |
| DEX paid early / at a low market cap | 79 | 28 (35%) | 7 |
| serial dev (N coins) | 56 | 24 (43%) | 10 |
| N top wallets first used in the same N min (wallet farm) | 54 | 18 (33%) | 2 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 52 | 8 (15%) | 14 |
| RugCheck danger: High ownership | 47 | 17 (36%) | 8 |
| N top holders have the same SOL balance | 23 | 5 (22%) | 3 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| N of top N wallets are < Nh old | 22 | 10 (45%) | 3 |
| RugCheck danger: Low Liquidity | 21 | 6 (29%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 7 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N top holders funded by the same wallet (cluster) | 2 | 0 (0%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
