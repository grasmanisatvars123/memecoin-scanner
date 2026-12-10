# Scanner learning: which checks predict a rug?

Updated 2026-12-10 04:55 UTC · coins with a 1-hour result: **2320** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **930/2320 rugged (40%)**, 247 went up > 20%.
Coins that passed **every** check: 12, rugged 5, up > 20%: 0.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 949 | 242 (26%) | 69 |
| a holder has N% | 748 | 399 (53%) | 123 |
| only N holders | 729 | 219 (30%) | 71 |
| N wallets bought in the launch block (bundle) | 578 | 221 (38%) | 53 |
| top N hold N% | 523 | 328 (63%) | 98 |
| dev holds N% | 401 | 213 (53%) | 59 |
| RugCheck danger: Single holder ownership | 319 | 173 (54%) | 53 |
| already dumped N% from its high in the last N min | 314 | 36 (11%) | 15 |
| first buyers took N% of supply (snipe/bundle) | 252 | 111 (44%) | 27 |
| RugCheck danger: Top N holders high ownership | 205 | 104 (51%) | 35 |
| ticker already ran Nx before (not OG) | 178 | 39 (22%) | 8 |
| fell N% while being checked | 172 | 14 (8%) | 5 |
| bonded in N min (one-candle bundle launch) | 155 | 95 (61%) | 18 |
| RugCheck danger: Creator history of rugged tokens | 149 | 77 (52%) | 23 |
| N top wallets first used in the same N min (wallet farm) | 114 | 57 (50%) | 9 |
| RugCheck danger: High ownership | 110 | 40 (36%) | 10 |
| DEX paid early / at a low market cap | 84 | 33 (39%) | 9 |
| N insider-network wallets | 81 | 43 (53%) | 11 |
| serial dev (N coins) | 52 | 25 (48%) | 7 |
| N of top N wallets are < Nh old | 47 | 24 (51%) | 4 |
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
