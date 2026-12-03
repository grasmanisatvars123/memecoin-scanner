# Scanner learning: which checks predict a rug?

Updated 2026-12-03 03:27 UTC · coins with a 1-hour result: **1055** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **466/1055 rugged (44%)**, 119 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 344 | 89 (26%) | 28 |
| only N holders | 342 | 92 (27%) | 44 |
| a holder has N% | 326 | 171 (52%) | 50 |
| N wallets bought in the launch block (bundle) | 221 | 71 (32%) | 19 |
| top N hold N% | 201 | 127 (63%) | 37 |
| dev holds N% | 153 | 76 (50%) | 19 |
| N insider-network wallets | 136 | 79 (58%) | 17 |
| bonded in N min (one-candle bundle launch) | 133 | 95 (71%) | 14 |
| first buyers took N% of supply (snipe/bundle) | 132 | 44 (33%) | 14 |
| already dumped N% from its high in the last N min | 127 | 22 (17%) | 11 |
| RugCheck danger: Single holder ownership | 72 | 48 (67%) | 12 |
| ticker already ran Nx before (not OG) | 69 | 23 (33%) | 4 |
| DEX paid early / at a low market cap | 60 | 25 (42%) | 4 |
| RugCheck danger: Creator history of rugged tokens | 51 | 20 (39%) | 8 |
| fell N% while being checked | 51 | 2 (4%) | 2 |
| RugCheck danger: Top N holders high ownership | 41 | 24 (59%) | 9 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 32 | 5 (16%) | 8 |
| serial dev (N coins) | 27 | 9 (33%) | 3 |
| RugCheck danger: High ownership | 16 | 6 (38%) | 4 |
| RugCheck danger: Low Liquidity | 15 | 10 (67%) | 0 |
| N top holders have the same SOL balance | 15 | 5 (33%) | 2 |
| N top holders hold exactly the same % | 15 | 4 (27%) | 2 |
| N top wallets first used in the same N min (wallet farm) | 14 | 1 (7%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 5 | 0 (0%) | 0 |
| N of top N wallets are < Nh old | 5 | 0 (0%) | 1 |
| N top holders funded by the same wallet (cluster) | 2 | 1 (50%) | 0 |
| bundle not checked (too many trades) | 2 | 2 (100%) | 0 |
| N tracked KOL wallets in it (Idontpaytaxes, PattyIce, Tally) | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 0 (0%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
