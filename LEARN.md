# Scanner learning: which checks predict a rug?

Updated 2026-12-04 20:49 UTC · coins with a 1-hour result: **1968** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **784/1968 rugged (40%)**, 259 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 718 | 175 (24%) | 104 |
| dev wallet has N+ transactions (serial launcher) | 687 | 157 (23%) | 66 |
| a holder has N% | 664 | 332 (50%) | 123 |
| top N hold N% | 451 | 267 (59%) | 93 |
| N wallets bought in the launch block (bundle) | 438 | 133 (30%) | 50 |
| dev holds N% | 304 | 124 (41%) | 54 |
| first buyers took N% of supply (snipe/bundle) | 241 | 71 (29%) | 32 |
| already dumped N% from its high in the last N min | 213 | 29 (14%) | 11 |
| bonded in N min (one-candle bundle launch) | 211 | 146 (69%) | 22 |
| N insider-network wallets | 204 | 111 (54%) | 29 |
| RugCheck danger: Single holder ownership | 171 | 95 (56%) | 28 |
| ticker already ran Nx before (not OG) | 106 | 21 (20%) | 9 |
| fell N% while being checked | 103 | 2 (2%) | 4 |
| RugCheck danger: Top N holders high ownership | 100 | 49 (49%) | 18 |
| RugCheck danger: Creator history of rugged tokens | 92 | 42 (46%) | 15 |
| DEX paid early / at a low market cap | 82 | 30 (37%) | 8 |
| serial dev (N coins) | 60 | 26 (43%) | 10 |
| N top wallets first used in the same N min (wallet farm) | 57 | 20 (35%) | 2 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 54 | 8 (15%) | 15 |
| RugCheck danger: High ownership | 51 | 17 (33%) | 9 |
| N top holders have the same SOL balance | 24 | 5 (21%) | 3 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| N of top N wallets are < Nh old | 22 | 10 (45%) | 3 |
| RugCheck danger: Low Liquidity | 20 | 6 (30%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 6 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
