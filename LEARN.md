# Scanner learning: which checks predict a rug?

Updated 2026-12-04 22:17 UTC · coins with a 1-hour result: **1999** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **799/1999 rugged (40%)**, 265 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 713 | 171 (24%) | 106 |
| dev wallet has N+ transactions (serial launcher) | 706 | 165 (23%) | 69 |
| a holder has N% | 669 | 334 (50%) | 126 |
| top N hold N% | 453 | 268 (59%) | 96 |
| N wallets bought in the launch block (bundle) | 446 | 139 (31%) | 53 |
| dev holds N% | 303 | 123 (41%) | 54 |
| first buyers took N% of supply (snipe/bundle) | 245 | 73 (30%) | 32 |
| bonded in N min (one-candle bundle launch) | 219 | 153 (70%) | 22 |
| already dumped N% from its high in the last N min | 217 | 29 (13%) | 11 |
| N insider-network wallets | 206 | 110 (53%) | 30 |
| RugCheck danger: Single holder ownership | 171 | 95 (56%) | 30 |
| fell N% while being checked | 108 | 2 (2%) | 4 |
| ticker already ran Nx before (not OG) | 107 | 23 (21%) | 9 |
| RugCheck danger: Top N holders high ownership | 100 | 49 (49%) | 20 |
| RugCheck danger: Creator history of rugged tokens | 91 | 41 (45%) | 15 |
| DEX paid early / at a low market cap | 88 | 32 (36%) | 9 |
| serial dev (N coins) | 61 | 26 (43%) | 11 |
| N top wallets first used in the same N min (wallet farm) | 57 | 20 (35%) | 2 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 54 | 8 (15%) | 14 |
| RugCheck danger: High ownership | 50 | 17 (34%) | 10 |
| N top holders have the same SOL balance | 25 | 6 (24%) | 3 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| N of top N wallets are < Nh old | 22 | 10 (45%) | 3 |
| RugCheck danger: Low Liquidity | 20 | 6 (30%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 7 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| RugCheck danger: Symbol Mismatch | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
