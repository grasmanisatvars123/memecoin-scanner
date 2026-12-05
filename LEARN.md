# Scanner learning: which checks predict a rug?

Updated 2026-12-05 01:38 UTC · coins with a 1-hour result: **2049** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **810/2049 rugged (40%)**, 268 went up > 20%.
Coins that passed **every** check: 7, rugged 3, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 738 | 176 (24%) | 71 |
| only N holders | 732 | 174 (24%) | 108 |
| a holder has N% | 684 | 342 (50%) | 126 |
| top N hold N% | 463 | 274 (59%) | 96 |
| N wallets bought in the launch block (bundle) | 457 | 143 (31%) | 52 |
| dev holds N% | 306 | 122 (40%) | 56 |
| first buyers took N% of supply (snipe/bundle) | 244 | 75 (31%) | 31 |
| already dumped N% from its high in the last N min | 223 | 30 (13%) | 11 |
| bonded in N min (one-candle bundle launch) | 209 | 145 (69%) | 22 |
| N insider-network wallets | 208 | 110 (53%) | 30 |
| RugCheck danger: Single holder ownership | 175 | 97 (55%) | 30 |
| fell N% while being checked | 112 | 3 (3%) | 4 |
| ticker already ran Nx before (not OG) | 111 | 23 (21%) | 9 |
| RugCheck danger: Top N holders high ownership | 105 | 51 (49%) | 21 |
| RugCheck danger: Creator history of rugged tokens | 97 | 45 (46%) | 15 |
| DEX paid early / at a low market cap | 86 | 30 (35%) | 9 |
| N top wallets first used in the same N min (wallet farm) | 67 | 22 (33%) | 3 |
| serial dev (N coins) | 66 | 30 (45%) | 11 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 55 | 8 (15%) | 14 |
| RugCheck danger: High ownership | 54 | 18 (33%) | 11 |
| N of top N wallets are < Nh old | 26 | 11 (42%) | 3 |
| N top holders have the same SOL balance | 24 | 6 (25%) | 2 |
| N top holders hold exactly the same % | 23 | 7 (30%) | 2 |
| RugCheck danger: Low Liquidity | 23 | 10 (43%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 7 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| RugCheck danger: Symbol Mismatch | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
