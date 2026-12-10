# Scanner learning: which checks predict a rug?

Updated 2026-12-10 05:24 UTC · coins with a 1-hour result: **2322** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **930/2322 rugged (40%)**, 249 went up > 20%.
Coins that passed **every** check: 12, rugged 5, up > 20%: 0.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 951 | 243 (26%) | 69 |
| a holder has N% | 749 | 399 (53%) | 124 |
| only N holders | 729 | 218 (30%) | 72 |
| N wallets bought in the launch block (bundle) | 579 | 223 (39%) | 53 |
| top N hold N% | 524 | 328 (63%) | 99 |
| dev holds N% | 399 | 213 (53%) | 59 |
| RugCheck danger: Single holder ownership | 320 | 174 (54%) | 54 |
| already dumped N% from its high in the last N min | 311 | 36 (12%) | 15 |
| first buyers took N% of supply (snipe/bundle) | 253 | 112 (44%) | 27 |
| RugCheck danger: Top N holders high ownership | 204 | 104 (51%) | 35 |
| ticker already ran Nx before (not OG) | 177 | 39 (22%) | 8 |
| fell N% while being checked | 172 | 13 (8%) | 5 |
| bonded in N min (one-candle bundle launch) | 154 | 94 (61%) | 18 |
| RugCheck danger: Creator history of rugged tokens | 150 | 79 (53%) | 23 |
| N top wallets first used in the same N min (wallet farm) | 116 | 57 (49%) | 10 |
| RugCheck danger: High ownership | 109 | 40 (37%) | 10 |
| DEX paid early / at a low market cap | 84 | 33 (39%) | 9 |
| N insider-network wallets | 82 | 43 (52%) | 11 |
| serial dev (N coins) | 54 | 27 (50%) | 7 |
| N of top N wallets are < Nh old | 48 | 24 (50%) | 4 |
| RugCheck danger: Low Liquidity | 31 | 17 (55%) | 1 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 25 | 9 (36%) | 3 |
| N top holders have the same SOL balance | 20 | 6 (30%) | 3 |
| N top holders hold exactly the same % | 12 | 4 (33%) | 3 |
| bundle check could not run (Solana RPC busy): retry later | 9 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 7 | 5 (71%) | 0 |
| N top holders funded by the same wallet (cluster) | 6 | 1 (17%) | 0 |
| RugCheck danger: Known scammer top token holder | 1 | 1 (100%) | 0 |
| N tracked KOL wallets in it (King, WaiterG, noob mini) | 1 | 0 (0%) | 1 |
| N tracked KOL wallets in it (Hien, King, Shawty) | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
