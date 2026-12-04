# Scanner learning: which checks predict a rug?

Updated 2026-12-04 15:36 UTC · coins with a 1-hour result: **1813** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **709/1813 rugged (39%)**, 236 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 671 | 156 (23%) | 94 |
| dev wallet has N+ transactions (serial launcher) | 630 | 142 (23%) | 59 |
| a holder has N% | 598 | 289 (48%) | 111 |
| N wallets bought in the launch block (bundle) | 407 | 125 (31%) | 43 |
| top N hold N% | 392 | 227 (58%) | 85 |
| dev holds N% | 288 | 117 (41%) | 49 |
| first buyers took N% of supply (snipe/bundle) | 226 | 69 (31%) | 26 |
| N insider-network wallets | 200 | 109 (55%) | 29 |
| bonded in N min (one-candle bundle launch) | 198 | 137 (69%) | 21 |
| already dumped N% from its high in the last N min | 196 | 29 (15%) | 10 |
| RugCheck danger: Single holder ownership | 156 | 89 (57%) | 25 |
| ticker already ran Nx before (not OG) | 100 | 22 (22%) | 7 |
| fell N% while being checked | 91 | 2 (2%) | 3 |
| RugCheck danger: Top N holders high ownership | 89 | 44 (49%) | 17 |
| RugCheck danger: Creator history of rugged tokens | 84 | 36 (43%) | 16 |
| DEX paid early / at a low market cap | 80 | 26 (32%) | 7 |
| serial dev (N coins) | 53 | 22 (42%) | 10 |
| N top wallets first used in the same N min (wallet farm) | 48 | 12 (25%) | 2 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 48 | 8 (17%) | 14 |
| RugCheck danger: High ownership | 45 | 16 (36%) | 8 |
| N top holders have the same SOL balance | 22 | 5 (23%) | 3 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| RugCheck danger: Low Liquidity | 19 | 5 (26%) | 1 |
| N of top N wallets are < Nh old | 16 | 5 (31%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 6 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N top holders funded by the same wallet (cluster) | 2 | 0 (0%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
