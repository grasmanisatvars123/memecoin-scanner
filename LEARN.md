# Scanner learning: which checks predict a rug?

Updated 2026-12-04 19:52 UTC · coins with a 1-hour result: **1929** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **769/1929 rugged (40%)**, 256 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 706 | 174 (25%) | 101 |
| dev wallet has N+ transactions (serial launcher) | 666 | 151 (23%) | 66 |
| a holder has N% | 651 | 326 (50%) | 119 |
| top N hold N% | 442 | 262 (59%) | 90 |
| N wallets bought in the launch block (bundle) | 429 | 129 (30%) | 50 |
| dev holds N% | 300 | 122 (41%) | 53 |
| first buyers took N% of supply (snipe/bundle) | 238 | 71 (30%) | 32 |
| bonded in N min (one-candle bundle launch) | 208 | 144 (69%) | 22 |
| already dumped N% from its high in the last N min | 206 | 30 (15%) | 11 |
| N insider-network wallets | 205 | 111 (54%) | 29 |
| RugCheck danger: Single holder ownership | 168 | 94 (56%) | 27 |
| ticker already ran Nx before (not OG) | 105 | 22 (21%) | 9 |
| fell N% while being checked | 98 | 2 (2%) | 4 |
| RugCheck danger: Top N holders high ownership | 98 | 49 (50%) | 17 |
| RugCheck danger: Creator history of rugged tokens | 88 | 39 (44%) | 15 |
| DEX paid early / at a low market cap | 81 | 28 (35%) | 8 |
| serial dev (N coins) | 57 | 24 (42%) | 10 |
| N top wallets first used in the same N min (wallet farm) | 56 | 20 (36%) | 2 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 53 | 8 (15%) | 15 |
| RugCheck danger: High ownership | 49 | 17 (35%) | 8 |
| N top holders have the same SOL balance | 23 | 5 (22%) | 3 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| N of top N wallets are < Nh old | 22 | 10 (45%) | 3 |
| RugCheck danger: Low Liquidity | 20 | 6 (30%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 6 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
