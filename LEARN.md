# Scanner learning: which checks predict a rug?

Updated 2026-12-03 01:26 UTC · coins with a 1-hour result: **1006** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **446/1006 rugged (44%)**, 112 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 329 | 85 (26%) | 27 |
| only N holders | 322 | 86 (27%) | 41 |
| a holder has N% | 308 | 162 (53%) | 46 |
| N wallets bought in the launch block (bundle) | 210 | 67 (32%) | 19 |
| top N hold N% | 188 | 119 (63%) | 33 |
| dev holds N% | 140 | 70 (50%) | 16 |
| N insider-network wallets | 131 | 76 (58%) | 16 |
| bonded in N min (one-candle bundle launch) | 130 | 95 (73%) | 14 |
| first buyers took N% of supply (snipe/bundle) | 127 | 42 (33%) | 14 |
| already dumped N% from its high in the last N min | 123 | 22 (18%) | 11 |
| ticker already ran Nx before (not OG) | 67 | 22 (33%) | 4 |
| RugCheck danger: Single holder ownership | 64 | 42 (66%) | 11 |
| DEX paid early / at a low market cap | 57 | 23 (40%) | 4 |
| fell N% while being checked | 51 | 2 (4%) | 2 |
| RugCheck danger: Creator history of rugged tokens | 48 | 19 (40%) | 7 |
| RugCheck danger: Top N holders high ownership | 34 | 19 (56%) | 8 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 30 | 5 (17%) | 8 |
| serial dev (N coins) | 26 | 9 (35%) | 3 |
| RugCheck danger: Low Liquidity | 15 | 10 (67%) | 0 |
| N top holders have the same SOL balance | 15 | 5 (33%) | 2 |
| N top holders hold exactly the same % | 15 | 4 (27%) | 2 |
| RugCheck danger: High ownership | 14 | 5 (36%) | 4 |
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
