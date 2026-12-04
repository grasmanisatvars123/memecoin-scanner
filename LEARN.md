# Scanner learning: which checks predict a rug?

Updated 2026-12-04 02:16 UTC · coins with a 1-hour result: **1595** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **658/1595 rugged (41%)**, 197 went up > 20%.
Coins that passed **every** check: 6, rugged 3, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 561 | 130 (23%) | 73 |
| dev wallet has N+ transactions (serial launcher) | 552 | 131 (24%) | 53 |
| a holder has N% | 508 | 253 (50%) | 83 |
| N wallets bought in the launch block (bundle) | 368 | 120 (33%) | 38 |
| top N hold N% | 326 | 195 (60%) | 65 |
| dev holds N% | 234 | 100 (43%) | 34 |
| first buyers took N% of supply (snipe/bundle) | 198 | 62 (31%) | 24 |
| bonded in N min (one-candle bundle launch) | 193 | 138 (72%) | 20 |
| N insider-network wallets | 178 | 100 (56%) | 26 |
| already dumped N% from its high in the last N min | 174 | 31 (18%) | 12 |
| RugCheck danger: Single holder ownership | 127 | 74 (58%) | 19 |
| ticker already ran Nx before (not OG) | 91 | 26 (29%) | 4 |
| fell N% while being checked | 85 | 3 (4%) | 4 |
| DEX paid early / at a low market cap | 77 | 28 (36%) | 8 |
| RugCheck danger: Top N holders high ownership | 73 | 39 (53%) | 10 |
| RugCheck danger: Creator history of rugged tokens | 70 | 28 (40%) | 12 |
| serial dev (N coins) | 46 | 19 (41%) | 6 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 38 | 7 (18%) | 12 |
| RugCheck danger: High ownership | 36 | 13 (36%) | 6 |
| N top wallets first used in the same N min (wallet farm) | 32 | 5 (16%) | 2 |
| N top holders have the same SOL balance | 24 | 6 (25%) | 3 |
| RugCheck danger: Low Liquidity | 20 | 9 (45%) | 0 |
| N top holders hold exactly the same % | 20 | 5 (25%) | 2 |
| N of top N wallets are < Nh old | 8 | 2 (25%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 5 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
