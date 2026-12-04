# Scanner learning: which checks predict a rug?

Updated 2026-12-04 16:04 UTC · coins with a 1-hour result: **1825** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **711/1825 rugged (39%)**, 237 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 675 | 157 (23%) | 94 |
| dev wallet has N+ transactions (serial launcher) | 638 | 144 (23%) | 59 |
| a holder has N% | 600 | 289 (48%) | 111 |
| N wallets bought in the launch block (bundle) | 413 | 126 (31%) | 44 |
| top N hold N% | 394 | 228 (58%) | 85 |
| dev holds N% | 290 | 118 (41%) | 49 |
| first buyers took N% of supply (snipe/bundle) | 229 | 70 (31%) | 26 |
| N insider-network wallets | 200 | 108 (54%) | 29 |
| bonded in N min (one-candle bundle launch) | 197 | 136 (69%) | 21 |
| already dumped N% from its high in the last N min | 197 | 29 (15%) | 10 |
| RugCheck danger: Single holder ownership | 156 | 89 (57%) | 25 |
| ticker already ran Nx before (not OG) | 101 | 22 (22%) | 7 |
| fell N% while being checked | 91 | 2 (2%) | 3 |
| RugCheck danger: Top N holders high ownership | 89 | 44 (49%) | 17 |
| RugCheck danger: Creator history of rugged tokens | 86 | 36 (42%) | 16 |
| DEX paid early / at a low market cap | 81 | 27 (33%) | 7 |
| serial dev (N coins) | 54 | 22 (41%) | 10 |
| N top wallets first used in the same N min (wallet farm) | 50 | 14 (28%) | 2 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 49 | 8 (16%) | 14 |
| RugCheck danger: High ownership | 45 | 16 (36%) | 8 |
| N top holders have the same SOL balance | 22 | 5 (23%) | 3 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| RugCheck danger: Low Liquidity | 19 | 5 (26%) | 1 |
| N of top N wallets are < Nh old | 17 | 6 (35%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 6 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N top holders funded by the same wallet (cluster) | 2 | 0 (0%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
