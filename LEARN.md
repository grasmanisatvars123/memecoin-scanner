# Scanner learning: which checks predict a rug?

Updated 2026-12-10 06:50 UTC · coins with a 1-hour result: **2330** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **932/2330 rugged (40%)**, 251 went up > 20%.
Coins that passed **every** check: 12, rugged 5, up > 20%: 0.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 950 | 242 (25%) | 71 |
| a holder has N% | 758 | 399 (53%) | 125 |
| only N holders | 738 | 219 (30%) | 70 |
| N wallets bought in the launch block (bundle) | 578 | 223 (39%) | 52 |
| top N hold N% | 527 | 326 (62%) | 100 |
| dev holds N% | 395 | 209 (53%) | 60 |
| RugCheck danger: Single holder ownership | 320 | 174 (54%) | 54 |
| already dumped N% from its high in the last N min | 316 | 38 (12%) | 15 |
| first buyers took N% of supply (snipe/bundle) | 250 | 111 (44%) | 26 |
| RugCheck danger: Top N holders high ownership | 205 | 105 (51%) | 35 |
| ticker already ran Nx before (not OG) | 174 | 38 (22%) | 8 |
| fell N% while being checked | 173 | 14 (8%) | 5 |
| bonded in N min (one-candle bundle launch) | 155 | 94 (61%) | 18 |
| RugCheck danger: Creator history of rugged tokens | 154 | 81 (53%) | 23 |
| N top wallets first used in the same N min (wallet farm) | 116 | 57 (49%) | 11 |
| RugCheck danger: High ownership | 108 | 40 (37%) | 10 |
| N insider-network wallets | 87 | 46 (53%) | 12 |
| DEX paid early / at a low market cap | 84 | 32 (38%) | 9 |
| serial dev (N coins) | 55 | 28 (51%) | 7 |
| N of top N wallets are < Nh old | 48 | 24 (50%) | 5 |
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
