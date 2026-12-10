# Scanner learning: which checks predict a rug?

Updated 2026-12-10 07:19 UTC · coins with a 1-hour result: **2332** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **935/2332 rugged (40%)**, 252 went up > 20%.
Coins that passed **every** check: 11, rugged 4, up > 20%: 0.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 947 | 242 (26%) | 72 |
| a holder has N% | 759 | 401 (53%) | 124 |
| only N holders | 741 | 222 (30%) | 71 |
| N wallets bought in the launch block (bundle) | 580 | 223 (38%) | 55 |
| top N hold N% | 527 | 328 (62%) | 98 |
| dev holds N% | 397 | 211 (53%) | 60 |
| RugCheck danger: Single holder ownership | 320 | 175 (55%) | 53 |
| already dumped N% from its high in the last N min | 313 | 38 (12%) | 14 |
| first buyers took N% of supply (snipe/bundle) | 249 | 111 (45%) | 27 |
| RugCheck danger: Top N holders high ownership | 203 | 105 (52%) | 33 |
| ticker already ran Nx before (not OG) | 174 | 38 (22%) | 9 |
| fell N% while being checked | 171 | 14 (8%) | 4 |
| RugCheck danger: Creator history of rugged tokens | 156 | 83 (53%) | 23 |
| bonded in N min (one-candle bundle launch) | 155 | 94 (61%) | 18 |
| N top wallets first used in the same N min (wallet farm) | 116 | 56 (48%) | 11 |
| RugCheck danger: High ownership | 108 | 40 (37%) | 10 |
| N insider-network wallets | 89 | 46 (52%) | 13 |
| DEX paid early / at a low market cap | 84 | 33 (39%) | 9 |
| serial dev (N coins) | 56 | 29 (52%) | 7 |
| N of top N wallets are < Nh old | 47 | 23 (49%) | 5 |
| RugCheck danger: Low Liquidity | 31 | 17 (55%) | 1 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 26 | 9 (35%) | 3 |
| N top holders have the same SOL balance | 20 | 6 (30%) | 3 |
| N top holders hold exactly the same % | 11 | 3 (27%) | 3 |
| bundle check could not run (Solana RPC busy): retry later | 9 | 0 (0%) | 0 |
| bundle not checked (too many trades) | 7 | 5 (71%) | 0 |
| N top holders funded by the same wallet (cluster) | 6 | 1 (17%) | 0 |
| RugCheck danger: Known scammer top token holder | 1 | 1 (100%) | 0 |
| N tracked KOL wallets in it (King, WaiterG, noob mini) | 1 | 0 (0%) | 1 |
| N tracked KOL wallets in it (Hien, King, Shawty) | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
