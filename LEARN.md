# Scanner learning: which checks predict a rug?

Updated 2026-12-04 21:18 UTC · coins with a 1-hour result: **1978** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **789/1978 rugged (40%)**, 265 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 718 | 174 (24%) | 106 |
| dev wallet has N+ transactions (serial launcher) | 689 | 157 (23%) | 68 |
| a holder has N% | 666 | 333 (50%) | 125 |
| top N hold N% | 454 | 268 (59%) | 96 |
| N wallets bought in the launch block (bundle) | 440 | 134 (30%) | 52 |
| dev holds N% | 305 | 125 (41%) | 54 |
| first buyers took N% of supply (snipe/bundle) | 241 | 71 (29%) | 32 |
| already dumped N% from its high in the last N min | 214 | 29 (14%) | 11 |
| bonded in N min (one-candle bundle launch) | 214 | 149 (70%) | 22 |
| N insider-network wallets | 203 | 109 (54%) | 30 |
| RugCheck danger: Single holder ownership | 172 | 95 (55%) | 29 |
| ticker already ran Nx before (not OG) | 106 | 21 (20%) | 9 |
| fell N% while being checked | 104 | 2 (2%) | 4 |
| RugCheck danger: Top N holders high ownership | 101 | 49 (49%) | 19 |
| RugCheck danger: Creator history of rugged tokens | 92 | 42 (46%) | 15 |
| DEX paid early / at a low market cap | 84 | 30 (36%) | 9 |
| serial dev (N coins) | 60 | 26 (43%) | 10 |
| N top wallets first used in the same N min (wallet farm) | 57 | 20 (35%) | 2 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 54 | 8 (15%) | 15 |
| RugCheck danger: High ownership | 51 | 17 (33%) | 9 |
| N top holders have the same SOL balance | 25 | 6 (24%) | 3 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| N of top N wallets are < Nh old | 22 | 10 (45%) | 3 |
| RugCheck danger: Low Liquidity | 20 | 6 (30%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 6 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| RugCheck danger: Symbol Mismatch | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
