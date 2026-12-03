# Scanner learning: which checks predict a rug?

Updated 2026-12-03 08:49 UTC · coins with a 1-hour result: **1198** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **513/1198 rugged (43%)**, 135 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 406 | 103 (25%) | 34 |
| only N holders | 396 | 101 (26%) | 49 |
| a holder has N% | 372 | 191 (51%) | 56 |
| N wallets bought in the launch block (bundle) | 264 | 86 (33%) | 25 |
| top N hold N% | 229 | 141 (62%) | 42 |
| dev holds N% | 172 | 82 (48%) | 23 |
| N insider-network wallets | 158 | 94 (59%) | 18 |
| first buyers took N% of supply (snipe/bundle) | 152 | 52 (34%) | 16 |
| already dumped N% from its high in the last N min | 149 | 23 (15%) | 12 |
| bonded in N min (one-candle bundle launch) | 139 | 98 (71%) | 15 |
| RugCheck danger: Single holder ownership | 82 | 55 (67%) | 13 |
| ticker already ran Nx before (not OG) | 81 | 27 (33%) | 4 |
| DEX paid early / at a low market cap | 64 | 26 (41%) | 4 |
| fell N% while being checked | 62 | 2 (3%) | 2 |
| RugCheck danger: Creator history of rugged tokens | 54 | 20 (37%) | 8 |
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
