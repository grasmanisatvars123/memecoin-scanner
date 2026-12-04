# Scanner learning: which checks predict a rug?

Updated 2026-12-04 18:55 UTC · coins with a 1-hour result: **1913** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **762/1913 rugged (40%)**, 251 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 705 | 176 (25%) | 99 |
| dev wallet has N+ transactions (serial launcher) | 658 | 151 (23%) | 62 |
| a holder has N% | 650 | 324 (50%) | 116 |
| top N hold N% | 440 | 259 (59%) | 90 |
| N wallets bought in the launch block (bundle) | 422 | 128 (30%) | 46 |
| dev holds N% | 299 | 120 (40%) | 53 |
| first buyers took N% of supply (snipe/bundle) | 235 | 71 (30%) | 30 |
| bonded in N min (one-candle bundle launch) | 208 | 144 (69%) | 23 |
| N insider-network wallets | 205 | 111 (54%) | 29 |
| already dumped N% from its high in the last N min | 203 | 29 (14%) | 11 |
| RugCheck danger: Single holder ownership | 167 | 94 (56%) | 27 |
| ticker already ran Nx before (not OG) | 103 | 22 (21%) | 9 |
| RugCheck danger: Top N holders high ownership | 97 | 49 (51%) | 17 |
| fell N% while being checked | 95 | 2 (2%) | 3 |
| RugCheck danger: Creator history of rugged tokens | 91 | 39 (43%) | 16 |
| DEX paid early / at a low market cap | 79 | 28 (35%) | 7 |
| serial dev (N coins) | 57 | 24 (42%) | 10 |
| N top wallets first used in the same N min (wallet farm) | 54 | 18 (33%) | 2 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 52 | 8 (15%) | 14 |
| RugCheck danger: High ownership | 48 | 17 (35%) | 8 |
| N top holders have the same SOL balance | 23 | 5 (22%) | 3 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| N of top N wallets are < Nh old | 22 | 10 (45%) | 3 |
| RugCheck danger: Low Liquidity | 20 | 6 (30%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 6 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N top holders funded by the same wallet (cluster) | 2 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
