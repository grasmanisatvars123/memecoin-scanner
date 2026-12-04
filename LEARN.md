# Scanner learning: which checks predict a rug?

Updated 2026-12-04 23:15 UTC · coins with a 1-hour result: **2010** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **801/2010 rugged (40%)**, 264 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 714 | 171 (24%) | 105 |
| dev wallet has N+ transactions (serial launcher) | 709 | 167 (24%) | 68 |
| a holder has N% | 670 | 333 (50%) | 125 |
| top N hold N% | 455 | 267 (59%) | 96 |
| N wallets bought in the launch block (bundle) | 445 | 140 (31%) | 52 |
| dev holds N% | 302 | 123 (41%) | 54 |
| first buyers took N% of supply (snipe/bundle) | 242 | 72 (30%) | 32 |
| bonded in N min (one-candle bundle launch) | 219 | 153 (70%) | 22 |
| already dumped N% from its high in the last N min | 219 | 30 (14%) | 11 |
| N insider-network wallets | 204 | 108 (53%) | 30 |
| RugCheck danger: Single holder ownership | 169 | 94 (56%) | 29 |
| fell N% while being checked | 109 | 3 (3%) | 4 |
| ticker already ran Nx before (not OG) | 108 | 23 (21%) | 8 |
| RugCheck danger: Top N holders high ownership | 98 | 48 (49%) | 19 |
| RugCheck danger: Creator history of rugged tokens | 91 | 41 (45%) | 15 |
| DEX paid early / at a low market cap | 87 | 31 (36%) | 9 |
| N top wallets first used in the same N min (wallet farm) | 63 | 22 (35%) | 2 |
| serial dev (N coins) | 61 | 26 (43%) | 11 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 53 | 7 (13%) | 14 |
| RugCheck danger: High ownership | 50 | 17 (34%) | 10 |
| N of top N wallets are < Nh old | 26 | 11 (42%) | 3 |
| N top holders have the same SOL balance | 25 | 6 (24%) | 3 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| RugCheck danger: Low Liquidity | 20 | 6 (30%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 7 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| RugCheck danger: Symbol Mismatch | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
