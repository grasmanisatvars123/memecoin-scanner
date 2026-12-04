# Scanner learning: which checks predict a rug?

Updated 2026-12-04 09:51 UTC · coins with a 1-hour result: **1731** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **695/1731 rugged (40%)**, 223 went up > 20%.
Coins that passed **every** check: 5, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 629 | 146 (23%) | 86 |
| dev wallet has N+ transactions (serial launcher) | 603 | 142 (24%) | 61 |
| a holder has N% | 565 | 276 (49%) | 100 |
| N wallets bought in the launch block (bundle) | 399 | 127 (32%) | 42 |
| top N hold N% | 361 | 214 (59%) | 75 |
| dev holds N% | 268 | 111 (41%) | 43 |
| first buyers took N% of supply (snipe/bundle) | 217 | 66 (30%) | 27 |
| bonded in N min (one-candle bundle launch) | 196 | 138 (70%) | 21 |
| N insider-network wallets | 188 | 102 (54%) | 26 |
| already dumped N% from its high in the last N min | 186 | 29 (16%) | 11 |
| RugCheck danger: Single holder ownership | 144 | 84 (58%) | 21 |
| ticker already ran Nx before (not OG) | 99 | 24 (24%) | 7 |
| fell N% while being checked | 92 | 3 (3%) | 4 |
| DEX paid early / at a low market cap | 83 | 27 (33%) | 8 |
| RugCheck danger: Top N holders high ownership | 82 | 42 (51%) | 13 |
| RugCheck danger: Creator history of rugged tokens | 80 | 33 (41%) | 15 |
| serial dev (N coins) | 53 | 22 (42%) | 9 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 44 | 7 (16%) | 13 |
| RugCheck danger: High ownership | 43 | 16 (37%) | 7 |
| N top wallets first used in the same N min (wallet farm) | 39 | 9 (23%) | 2 |
| N top holders have the same SOL balance | 25 | 6 (24%) | 3 |
| RugCheck danger: Low Liquidity | 22 | 7 (32%) | 1 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| N of top N wallets are < Nh old | 13 | 3 (23%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 5 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
