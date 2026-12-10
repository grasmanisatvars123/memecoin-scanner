# Scanner learning: which checks predict a rug?

Updated 2026-12-10 04:27 UTC · coins with a 1-hour result: **2323** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **934/2323 rugged (40%)**, 249 went up > 20%.
Coins that passed **every** check: 11, rugged 4, up > 20%: 0.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 947 | 242 (26%) | 70 |
| a holder has N% | 748 | 401 (54%) | 122 |
| only N holders | 734 | 221 (30%) | 74 |
| N wallets bought in the launch block (bundle) | 579 | 224 (39%) | 53 |
| top N hold N% | 523 | 329 (63%) | 97 |
| dev holds N% | 406 | 216 (53%) | 60 |
| RugCheck danger: Single holder ownership | 322 | 176 (55%) | 53 |
| already dumped N% from its high in the last N min | 313 | 36 (12%) | 15 |
| first buyers took N% of supply (snipe/bundle) | 253 | 113 (45%) | 27 |
| RugCheck danger: Top N holders high ownership | 212 | 108 (51%) | 37 |
| ticker already ran Nx before (not OG) | 178 | 40 (22%) | 8 |
| fell N% while being checked | 172 | 14 (8%) | 5 |
| bonded in N min (one-candle bundle launch) | 155 | 95 (61%) | 18 |
| RugCheck danger: Creator history of rugged tokens | 152 | 78 (51%) | 25 |
| RugCheck danger: High ownership | 115 | 42 (37%) | 12 |
| N top wallets first used in the same N min (wallet farm) | 111 | 57 (51%) | 9 |
| DEX paid early / at a low market cap | 85 | 33 (39%) | 9 |
| N insider-network wallets | 82 | 43 (52%) | 12 |
| serial dev (N coins) | 55 | 27 (49%) | 9 |
| N of top N wallets are < Nh old | 46 | 24 (52%) | 4 |
| RugCheck danger: Low Liquidity | 32 | 18 (56%) | 1 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 25 | 9 (36%) | 3 |
| N top holders have the same SOL balance | 20 | 6 (30%) | 3 |
| N top holders hold exactly the same % | 13 | 4 (31%) | 3 |
| bundle check could not run (Solana RPC busy): retry later | 9 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 6 | 1 (17%) | 0 |
| bundle not checked (too many trades) | 6 | 5 (83%) | 0 |
| RugCheck danger: Known scammer top token holder | 1 | 1 (100%) | 0 |
| N tracked KOL wallets in it (King, WaiterG, noob mini) | 1 | 0 (0%) | 1 |
| N tracked KOL wallets in it (Hien, King, Shawty) | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
