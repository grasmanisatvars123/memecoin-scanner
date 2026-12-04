# Scanner learning: which checks predict a rug?

Updated 2026-12-04 14:38 UTC · coins with a 1-hour result: **1804** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **710/1804 rugged (39%)**, 233 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 668 | 155 (23%) | 92 |
| dev wallet has N+ transactions (serial launcher) | 629 | 145 (23%) | 58 |
| a holder has N% | 592 | 287 (48%) | 108 |
| N wallets bought in the launch block (bundle) | 414 | 130 (31%) | 43 |
| top N hold N% | 387 | 226 (58%) | 82 |
| dev holds N% | 282 | 114 (40%) | 48 |
| first buyers took N% of supply (snipe/bundle) | 228 | 71 (31%) | 26 |
| bonded in N min (one-candle bundle launch) | 199 | 138 (69%) | 22 |
| N insider-network wallets | 198 | 107 (54%) | 29 |
| already dumped N% from its high in the last N min | 193 | 29 (15%) | 9 |
| RugCheck danger: Single holder ownership | 151 | 85 (56%) | 24 |
| ticker already ran Nx before (not OG) | 102 | 24 (24%) | 7 |
| fell N% while being checked | 91 | 2 (2%) | 3 |
| RugCheck danger: Top N holders high ownership | 86 | 43 (50%) | 15 |
| RugCheck danger: Creator history of rugged tokens | 84 | 36 (43%) | 16 |
| DEX paid early / at a low market cap | 81 | 26 (32%) | 7 |
| serial dev (N coins) | 53 | 22 (42%) | 10 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 48 | 8 (17%) | 14 |
| N top wallets first used in the same N min (wallet farm) | 45 | 11 (24%) | 2 |
| RugCheck danger: High ownership | 43 | 15 (35%) | 7 |
| N top holders have the same SOL balance | 23 | 6 (26%) | 3 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| RugCheck danger: Low Liquidity | 21 | 6 (29%) | 1 |
| N of top N wallets are < Nh old | 15 | 4 (27%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 6 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
