# Scanner learning: which checks predict a rug?

Updated 2026-12-03 08:17 UTC · coins with a 1-hour result: **1186** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **510/1186 rugged (43%)**, 133 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 401 | 103 (26%) | 33 |
| only N holders | 395 | 101 (26%) | 49 |
| a holder has N% | 368 | 189 (51%) | 56 |
| N wallets bought in the launch block (bundle) | 261 | 85 (33%) | 24 |
| top N hold N% | 227 | 140 (62%) | 42 |
| dev holds N% | 170 | 82 (48%) | 22 |
| N insider-network wallets | 157 | 93 (59%) | 18 |
| first buyers took N% of supply (snipe/bundle) | 151 | 51 (34%) | 16 |
| already dumped N% from its high in the last N min | 146 | 23 (16%) | 12 |
| bonded in N min (one-candle bundle launch) | 139 | 98 (71%) | 15 |
| RugCheck danger: Single holder ownership | 81 | 54 (67%) | 13 |
| ticker already ran Nx before (not OG) | 79 | 26 (33%) | 4 |
| DEX paid early / at a low market cap | 62 | 25 (40%) | 4 |
| fell N% while being checked | 61 | 2 (3%) | 2 |
| RugCheck danger: Creator history of rugged tokens | 52 | 20 (38%) | 8 |
| RugCheck danger: Top N holders high ownership | 45 | 28 (62%) | 9 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 34 | 6 (18%) | 8 |
| serial dev (N coins) | 28 | 9 (32%) | 3 |
| N top wallets first used in the same N min (wallet farm) | 18 | 2 (11%) | 1 |
| N top holders have the same SOL balance | 17 | 5 (29%) | 2 |
| RugCheck danger: High ownership | 17 | 7 (41%) | 4 |
| N top holders hold exactly the same % | 17 | 4 (24%) | 2 |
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
