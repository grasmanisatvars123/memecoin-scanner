# Scanner learning: which checks predict a rug?

Updated 2026-12-01 18:39 UTC · coins with a 1-hour result: **355** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **172/355 rugged (48%)**, 27 went up > 20%.
Coins that passed **every** check: 2, rugged 1, up > 20%: 0.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 122 | 37 (30%) | 7 |
| only N holders | 111 | 30 (27%) | 12 |
| a holder has N% | 98 | 56 (57%) | 9 |
| N wallets bought in the launch block (bundle) | 70 | 27 (39%) | 2 |
| top N hold N% | 59 | 41 (69%) | 7 |
| dev holds N% | 49 | 28 (57%) | 3 |
| first buyers took N% of supply (snipe/bundle) | 45 | 16 (36%) | 3 |
| bonded in N min (one-candle bundle launch) | 42 | 30 (71%) | 4 |
| already dumped N% from its high in the last N min | 41 | 6 (15%) | 5 |
| N insider-network wallets | 40 | 27 (68%) | 5 |
| ticker already ran Nx before (not OG) | 29 | 13 (45%) | 0 |
| fell N% while being checked | 19 | 1 (5%) | 1 |
| RugCheck danger: Single holder ownership | 18 | 14 (78%) | 4 |
| DEX paid early / at a low market cap | 17 | 8 (47%) | 1 |
| RugCheck danger: Creator history of rugged tokens | 12 | 5 (42%) | 2 |
| RugCheck danger: Low Liquidity | 11 | 8 (73%) | 0 |
| RugCheck danger: Top N holders high ownership | 10 | 7 (70%) | 3 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 6 | 0 (0%) | 1 |
| N top holders have the same SOL balance | 6 | 2 (33%) | 0 |
| serial dev (N coins) | 5 | 2 (40%) | 0 |
| N top wallets first used in the same N min (wallet farm) | 4 | 0 (0%) | 1 |
| RugCheck danger: High ownership | 3 | 2 (67%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 2 | 0 (0%) | 0 |
| N tracked KOL wallets in it (Idontpaytaxes, PattyIce, Tally) | 1 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 1 | 1 (100%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 0 (0%) | 0 |
| N of top N wallets are < Nh old | 1 | 0 (0%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
