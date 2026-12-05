# Scanner learning: which checks predict a rug?

Updated 2026-12-05 15:53 UTC · coins with a 1-hour result: **2284** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **920/2284 rugged (40%)**, 283 went up > 20%.
Coins that passed **every** check: 8, rugged 4, up > 20%: 1.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 851 | 209 (25%) | 82 |
| only N holders | 843 | 232 (28%) | 121 |
| a holder has N% | 778 | 394 (51%) | 134 |
| top N hold N% | 525 | 315 (60%) | 99 |
| N wallets bought in the launch block (bundle) | 493 | 163 (33%) | 55 |
| dev holds N% | 346 | 145 (42%) | 61 |
| first buyers took N% of supply (snipe/bundle) | 254 | 79 (31%) | 35 |
| already dumped N% from its high in the last N min | 245 | 29 (12%) | 9 |
| N insider-network wallets | 242 | 144 (60%) | 32 |
| RugCheck danger: Single holder ownership | 231 | 129 (56%) | 38 |
| bonded in N min (one-candle bundle launch) | 193 | 133 (69%) | 18 |
| RugCheck danger: Top N holders high ownership | 147 | 78 (53%) | 27 |
| fell N% while being checked | 132 | 3 (2%) | 5 |
| ticker already ran Nx before (not OG) | 131 | 27 (21%) | 10 |
| RugCheck danger: Creator history of rugged tokens | 117 | 62 (53%) | 15 |
| RugCheck danger: High ownership | 85 | 38 (45%) | 14 |
| serial dev (N coins) | 83 | 46 (55%) | 12 |
| N top wallets first used in the same N min (wallet farm) | 78 | 29 (37%) | 4 |
| DEX paid early / at a low market cap | 68 | 24 (35%) | 6 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 53 | 9 (17%) | 13 |
| RugCheck danger: Low Liquidity | 30 | 15 (50%) | 1 |
| N of top N wallets are < Nh old | 27 | 13 (48%) | 2 |
| N top holders have the same SOL balance | 26 | 7 (27%) | 2 |
| N top holders hold exactly the same % | 21 | 7 (33%) | 3 |
| bundle check could not run (Solana RPC busy): retry later | 11 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 3 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| N tracked KOL wallets in it (Hien, Shawty, ban) | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
