# Scanner learning: which checks predict a rug?

Updated 2026-12-03 05:05 UTC · coins with a 1-hour result: **1097** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **473/1097 rugged (43%)**, 128 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 362 | 91 (25%) | 31 |
| only N holders | 359 | 92 (26%) | 48 |
| a holder has N% | 335 | 174 (52%) | 52 |
| N wallets bought in the launch block (bundle) | 233 | 73 (31%) | 22 |
| top N hold N% | 208 | 129 (62%) | 39 |
| dev holds N% | 158 | 77 (49%) | 22 |
| N insider-network wallets | 139 | 80 (58%) | 17 |
| first buyers took N% of supply (snipe/bundle) | 138 | 45 (33%) | 15 |
| bonded in N min (one-candle bundle launch) | 136 | 96 (71%) | 15 |
| already dumped N% from its high in the last N min | 132 | 22 (17%) | 11 |
| RugCheck danger: Single holder ownership | 75 | 49 (65%) | 13 |
| ticker already ran Nx before (not OG) | 72 | 23 (32%) | 4 |
| DEX paid early / at a low market cap | 61 | 25 (41%) | 4 |
| fell N% while being checked | 55 | 2 (4%) | 2 |
| RugCheck danger: Creator history of rugged tokens | 52 | 20 (38%) | 8 |
| RugCheck danger: Top N holders high ownership | 41 | 24 (59%) | 9 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 32 | 5 (16%) | 8 |
| serial dev (N coins) | 28 | 9 (32%) | 3 |
| N top holders hold exactly the same % | 17 | 4 (24%) | 2 |
| N top holders have the same SOL balance | 16 | 5 (31%) | 2 |
| RugCheck danger: High ownership | 16 | 6 (38%) | 4 |
| N top wallets first used in the same N min (wallet farm) | 16 | 1 (6%) | 1 |
| RugCheck danger: Low Liquidity | 15 | 10 (67%) | 0 |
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
