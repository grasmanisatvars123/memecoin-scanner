# Scanner learning: which checks predict a rug?

Updated 2026-12-04 07:01 UTC · coins with a 1-hour result: **1680** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **683/1680 rugged (41%)**, 215 went up > 20%.
Coins that passed **every** check: 5, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| only N holders | 607 | 143 (24%) | 82 |
| dev wallet has N+ transactions (serial launcher) | 578 | 136 (24%) | 58 |
| a holder has N% | 538 | 269 (50%) | 92 |
| N wallets bought in the launch block (bundle) | 386 | 123 (32%) | 42 |
| top N hold N% | 351 | 210 (60%) | 72 |
| dev holds N% | 253 | 107 (42%) | 40 |
| first buyers took N% of supply (snipe/bundle) | 212 | 64 (30%) | 26 |
| bonded in N min (one-candle bundle launch) | 197 | 140 (71%) | 21 |
| N insider-network wallets | 184 | 102 (55%) | 27 |
| already dumped N% from its high in the last N min | 183 | 30 (16%) | 11 |
| RugCheck danger: Single holder ownership | 137 | 80 (58%) | 19 |
| ticker already ran Nx before (not OG) | 96 | 24 (25%) | 5 |
| fell N% while being checked | 88 | 3 (3%) | 4 |
| DEX paid early / at a low market cap | 81 | 28 (35%) | 8 |
| RugCheck danger: Top N holders high ownership | 77 | 39 (51%) | 11 |
| RugCheck danger: Creator history of rugged tokens | 75 | 31 (41%) | 13 |
| serial dev (N coins) | 51 | 21 (41%) | 8 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 44 | 7 (16%) | 12 |
| RugCheck danger: High ownership | 40 | 14 (35%) | 6 |
| N top wallets first used in the same N min (wallet farm) | 36 | 7 (19%) | 2 |
| N top holders have the same SOL balance | 25 | 7 (28%) | 3 |
| RugCheck danger: Low Liquidity | 23 | 8 (35%) | 1 |
| N top holders hold exactly the same % | 20 | 5 (25%) | 2 |
| N of top N wallets are < Nh old | 12 | 2 (17%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 4 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
