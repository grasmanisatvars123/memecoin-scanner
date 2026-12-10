# Scanner learning: which checks predict a rug?

Updated 2026-12-10 08:43 UTC · coins with a 1-hour result: **2330** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **931/2330 rugged (40%)**, 253 went up > 20%.
Coins that passed **every** check: 11, rugged 4, up > 20%: 0.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 948 | 240 (25%) | 75 |
| a holder has N% | 753 | 401 (53%) | 121 |
| only N holders | 737 | 219 (30%) | 73 |
| N wallets bought in the launch block (bundle) | 576 | 220 (38%) | 57 |
| top N hold N% | 519 | 326 (63%) | 94 |
| dev holds N% | 394 | 212 (54%) | 57 |
| RugCheck danger: Single holder ownership | 319 | 174 (55%) | 53 |
| already dumped N% from its high in the last N min | 315 | 38 (12%) | 14 |
| first buyers took N% of supply (snipe/bundle) | 246 | 107 (43%) | 28 |
| RugCheck danger: Top N holders high ownership | 202 | 104 (51%) | 33 |
| fell N% while being checked | 173 | 14 (8%) | 4 |
| ticker already ran Nx before (not OG) | 171 | 38 (22%) | 11 |
| RugCheck danger: Creator history of rugged tokens | 158 | 86 (54%) | 23 |
| bonded in N min (one-candle bundle launch) | 155 | 94 (61%) | 18 |
| N top wallets first used in the same N min (wallet farm) | 118 | 54 (46%) | 13 |
| RugCheck danger: High ownership | 108 | 40 (37%) | 10 |
| N insider-network wallets | 89 | 47 (53%) | 13 |
| DEX paid early / at a low market cap | 85 | 33 (39%) | 9 |
| serial dev (N coins) | 59 | 32 (54%) | 7 |
| N of top N wallets are < Nh old | 47 | 23 (49%) | 5 |
| RugCheck danger: Low Liquidity | 29 | 16 (55%) | 1 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 27 | 9 (33%) | 3 |
| N top holders have the same SOL balance | 20 | 6 (30%) | 3 |
| N top holders hold exactly the same % | 11 | 3 (27%) | 3 |
| bundle check could not run (Solana RPC busy): retry later | 9 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 7 | 5 (71%) | 0 |
| N top holders funded by the same wallet (cluster) | 6 | 1 (17%) | 0 |
| RugCheck danger: Known scammer top token holder | 1 | 1 (100%) | 0 |
| N tracked KOL wallets in it (King, WaiterG, noob mini) | 1 | 0 (0%) | 1 |
| N tracked KOL wallets in it (Hien, King, Shawty) | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
