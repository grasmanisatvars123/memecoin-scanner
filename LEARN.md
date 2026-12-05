# Scanner learning: which checks predict a rug?

Updated 2026-12-05 03:33 UTC · coins with a 1-hour result: **2093** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **839/2093 rugged (40%)**, 273 went up > 20%.
Coins that passed **every** check: 8, rugged 3, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 756 | 187 (25%) | 111 |
| dev wallet has N+ transactions (serial launcher) | 747 | 181 (24%) | 73 |
| a holder has N% | 700 | 349 (50%) | 130 |
| top N hold N% | 474 | 281 (59%) | 97 |
| N wallets bought in the launch block (bundle) | 456 | 144 (32%) | 52 |
| dev holds N% | 318 | 127 (40%) | 57 |
| first buyers took N% of supply (snipe/bundle) | 242 | 75 (31%) | 32 |
| already dumped N% from its high in the last N min | 223 | 30 (13%) | 11 |
| N insider-network wallets | 218 | 120 (55%) | 31 |
| bonded in N min (one-candle bundle launch) | 210 | 147 (70%) | 21 |
| RugCheck danger: Single holder ownership | 197 | 108 (55%) | 33 |
| RugCheck danger: Top N holders high ownership | 122 | 61 (50%) | 22 |
| ticker already ran Nx before (not OG) | 114 | 22 (19%) | 9 |
| fell N% while being checked | 110 | 3 (3%) | 3 |
| RugCheck danger: Creator history of rugged tokens | 97 | 47 (48%) | 15 |
| DEX paid early / at a low market cap | 86 | 30 (35%) | 9 |
| serial dev (N coins) | 72 | 37 (51%) | 11 |
| N top wallets first used in the same N min (wallet farm) | 70 | 24 (34%) | 4 |
| RugCheck danger: High ownership | 69 | 25 (36%) | 12 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 56 | 10 (18%) | 14 |
| N of top N wallets are < Nh old | 26 | 11 (42%) | 3 |
| RugCheck danger: Low Liquidity | 24 | 11 (46%) | 1 |
| N top holders have the same SOL balance | 24 | 7 (29%) | 2 |
| N top holders hold exactly the same % | 22 | 7 (32%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 7 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
