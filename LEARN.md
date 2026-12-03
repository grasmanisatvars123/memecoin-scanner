# Scanner learning: which checks predict a rug?

Updated 2026-12-03 02:30 UTC · coins with a 1-hour result: **1038** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **459/1038 rugged (44%)**, 115 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 337 | 87 (26%) | 27 |
| only N holders | 336 | 90 (27%) | 43 |
| a holder has N% | 320 | 169 (53%) | 48 |
| N wallets bought in the launch block (bundle) | 217 | 69 (32%) | 19 |
| top N hold N% | 197 | 125 (63%) | 35 |
| dev holds N% | 147 | 74 (50%) | 17 |
| N insider-network wallets | 136 | 79 (58%) | 17 |
| bonded in N min (one-candle bundle launch) | 133 | 95 (71%) | 14 |
| first buyers took N% of supply (snipe/bundle) | 130 | 43 (33%) | 14 |
| already dumped N% from its high in the last N min | 125 | 22 (18%) | 11 |
| ticker already ran Nx before (not OG) | 69 | 23 (33%) | 4 |
| RugCheck danger: Single holder ownership | 69 | 45 (65%) | 12 |
| DEX paid early / at a low market cap | 58 | 24 (41%) | 4 |
| fell N% while being checked | 51 | 2 (4%) | 2 |
| RugCheck danger: Creator history of rugged tokens | 50 | 20 (40%) | 8 |
| RugCheck danger: Top N holders high ownership | 38 | 21 (55%) | 9 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 32 | 5 (16%) | 8 |
| serial dev (N coins) | 26 | 9 (35%) | 3 |
| RugCheck danger: Low Liquidity | 15 | 10 (67%) | 0 |
| N top holders have the same SOL balance | 15 | 5 (33%) | 2 |
| RugCheck danger: High ownership | 15 | 5 (33%) | 4 |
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
