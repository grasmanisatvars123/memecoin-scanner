# Scanner learning: which checks predict a rug?

Updated 2026-12-04 12:44 UTC · coins with a 1-hour result: **1776** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **699/1776 rugged (39%)**, 230 went up > 20%.
Coins that passed **every** check: 5, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 659 | 149 (23%) | 92 |
| dev wallet has N+ transactions (serial launcher) | 617 | 140 (23%) | 58 |
| a holder has N% | 578 | 279 (48%) | 106 |
| N wallets bought in the launch block (bundle) | 406 | 125 (31%) | 43 |
| top N hold N% | 375 | 218 (58%) | 80 |
| dev holds N% | 275 | 110 (40%) | 48 |
| first buyers took N% of supply (snipe/bundle) | 221 | 66 (30%) | 26 |
| bonded in N min (one-candle bundle launch) | 197 | 139 (71%) | 21 |
| already dumped N% from its high in the last N min | 194 | 29 (15%) | 9 |
| N insider-network wallets | 192 | 103 (54%) | 28 |
| RugCheck danger: Single holder ownership | 146 | 84 (58%) | 22 |
| ticker already ran Nx before (not OG) | 102 | 24 (24%) | 7 |
| fell N% while being checked | 95 | 2 (2%) | 4 |
| RugCheck danger: Creator history of rugged tokens | 83 | 35 (42%) | 16 |
| RugCheck danger: Top N holders high ownership | 83 | 42 (51%) | 14 |
| DEX paid early / at a low market cap | 79 | 25 (32%) | 7 |
| serial dev (N coins) | 55 | 23 (42%) | 10 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 47 | 7 (15%) | 13 |
| N top wallets first used in the same N min (wallet farm) | 44 | 11 (25%) | 2 |
| RugCheck danger: High ownership | 43 | 16 (37%) | 7 |
| N top holders have the same SOL balance | 24 | 6 (25%) | 3 |
| RugCheck danger: Low Liquidity | 22 | 7 (32%) | 1 |
| N top holders hold exactly the same % | 22 | 6 (27%) | 2 |
| N of top N wallets are < Nh old | 14 | 4 (29%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 6 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
