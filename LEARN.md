# Scanner learning: which checks predict a rug?

Updated 2026-12-03 21:50 UTC · coins with a 1-hour result: **1468** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **603/1468 rugged (41%)**, 176 went up > 20%.
Coins that passed **every** check: 5, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 503 | 115 (23%) | 46 |
| only N holders | 500 | 116 (23%) | 61 |
| a holder has N% | 467 | 230 (49%) | 76 |
| N wallets bought in the launch block (bundle) | 333 | 101 (30%) | 32 |
| top N hold N% | 290 | 173 (60%) | 57 |
| dev holds N% | 218 | 95 (44%) | 32 |
| first buyers took N% of supply (snipe/bundle) | 185 | 57 (31%) | 21 |
| bonded in N min (one-candle bundle launch) | 177 | 128 (72%) | 18 |
| N insider-network wallets | 174 | 100 (57%) | 24 |
| already dumped N% from its high in the last N min | 167 | 30 (18%) | 12 |
| RugCheck danger: Single holder ownership | 118 | 73 (62%) | 18 |
| ticker already ran Nx before (not OG) | 89 | 26 (29%) | 4 |
| fell N% while being checked | 80 | 2 (2%) | 4 |
| DEX paid early / at a low market cap | 76 | 28 (37%) | 7 |
| RugCheck danger: Top N holders high ownership | 67 | 38 (57%) | 9 |
| RugCheck danger: Creator history of rugged tokens | 66 | 26 (39%) | 10 |
| serial dev (N coins) | 40 | 17 (42%) | 4 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 36 | 6 (17%) | 10 |
| RugCheck danger: High ownership | 29 | 11 (38%) | 5 |
| N top wallets first used in the same N min (wallet farm) | 27 | 4 (15%) | 1 |
| N top holders have the same SOL balance | 22 | 5 (23%) | 2 |
| N top holders hold exactly the same % | 20 | 5 (25%) | 2 |
| RugCheck danger: Low Liquidity | 17 | 7 (41%) | 0 |
| N of top N wallets are < Nh old | 7 | 1 (14%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 6 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N top holders funded by the same wallet (cluster) | 2 | 1 (50%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 0 (0%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
