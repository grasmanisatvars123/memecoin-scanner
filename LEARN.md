# Scanner learning: which checks predict a rug?

Updated 2026-12-05 20:10 UTC · coins with a 1-hour result: **2284** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **919/2284 rugged (40%)**, 283 went up > 20%.
Coins that passed **every** check: 8, rugged 4, up > 20%: 1.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 854 | 213 (25%) | 79 |
| only N holders | 848 | 243 (29%) | 121 |
| a holder has N% | 813 | 414 (51%) | 135 |
| top N hold N% | 552 | 335 (61%) | 100 |
| N wallets bought in the launch block (bundle) | 493 | 168 (34%) | 54 |
| dev holds N% | 357 | 151 (42%) | 64 |
| first buyers took N% of supply (snipe/bundle) | 257 | 80 (31%) | 34 |
| already dumped N% from its high in the last N min | 246 | 27 (11%) | 10 |
| RugCheck danger: Single holder ownership | 241 | 135 (56%) | 40 |
| N insider-network wallets | 230 | 133 (58%) | 31 |
| bonded in N min (one-candle bundle launch) | 174 | 119 (68%) | 17 |
| RugCheck danger: Top N holders high ownership | 154 | 84 (55%) | 27 |
| ticker already ran Nx before (not OG) | 137 | 28 (20%) | 9 |
| fell N% while being checked | 133 | 2 (2%) | 7 |
| RugCheck danger: Creator history of rugged tokens | 113 | 61 (54%) | 13 |
| RugCheck danger: High ownership | 84 | 40 (48%) | 12 |
| serial dev (N coins) | 79 | 45 (57%) | 10 |
| N top wallets first used in the same N min (wallet farm) | 76 | 31 (41%) | 4 |
| DEX paid early / at a low market cap | 59 | 19 (32%) | 6 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 53 | 10 (19%) | 11 |
| RugCheck danger: Low Liquidity | 32 | 17 (53%) | 1 |
| N of top N wallets are < Nh old | 28 | 16 (57%) | 2 |
| N top holders have the same SOL balance | 25 | 6 (24%) | 2 |
| N top holders hold exactly the same % | 15 | 4 (27%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 11 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 2 | 0 (0%) | 1 |
| N top holders funded by the same wallet (cluster) | 2 | 0 (0%) | 1 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| N tracked KOL wallets in it (Hien, Shawty, ban) | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
