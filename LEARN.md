# Scanner learning: which checks predict a rug?

Updated 2026-12-04 19:23 UTC · coins with a 1-hour result: **1918** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **764/1918 rugged (40%)**, 255 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 704 | 172 (24%) | 101 |
| dev wallet has N+ transactions (serial launcher) | 661 | 150 (23%) | 65 |
| a holder has N% | 649 | 323 (50%) | 119 |
| top N hold N% | 438 | 258 (59%) | 90 |
| N wallets bought in the launch block (bundle) | 425 | 128 (30%) | 49 |
| dev holds N% | 299 | 121 (40%) | 53 |
| first buyers took N% of supply (snipe/bundle) | 237 | 71 (30%) | 32 |
| bonded in N min (one-candle bundle launch) | 210 | 145 (69%) | 23 |
| already dumped N% from its high in the last N min | 205 | 30 (15%) | 12 |
| N insider-network wallets | 205 | 111 (54%) | 29 |
| RugCheck danger: Single holder ownership | 167 | 94 (56%) | 27 |
| ticker already ran Nx before (not OG) | 104 | 22 (21%) | 9 |
| RugCheck danger: Top N holders high ownership | 97 | 49 (51%) | 17 |
| fell N% while being checked | 95 | 2 (2%) | 3 |
| RugCheck danger: Creator history of rugged tokens | 89 | 39 (44%) | 15 |
| DEX paid early / at a low market cap | 80 | 28 (35%) | 8 |
| serial dev (N coins) | 56 | 24 (43%) | 10 |
| N top wallets first used in the same N min (wallet farm) | 54 | 19 (35%) | 2 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 53 | 8 (15%) | 15 |
| RugCheck danger: High ownership | 48 | 17 (35%) | 8 |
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
