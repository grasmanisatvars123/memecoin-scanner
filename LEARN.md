# Scanner learning: which checks predict a rug?

Updated 2026-12-06 01:26 UTC · coins with a 1-hour result: **2281** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **913/2281 rugged (40%)**, 294 went up > 20%.
Coins that passed **every** check: 6, rugged 3, up > 20%: 0.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 861 | 212 (25%) | 86 |
| only N holders | 822 | 236 (29%) | 119 |
| a holder has N% | 814 | 417 (51%) | 138 |
| top N hold N% | 556 | 335 (60%) | 103 |
| N wallets bought in the launch block (bundle) | 497 | 171 (34%) | 60 |
| dev holds N% | 360 | 155 (43%) | 68 |
| RugCheck danger: Single holder ownership | 256 | 145 (57%) | 45 |
| first buyers took N% of supply (snipe/bundle) | 255 | 81 (32%) | 35 |
| already dumped N% from its high in the last N min | 234 | 24 (10%) | 10 |
| N insider-network wallets | 228 | 131 (57%) | 31 |
| RugCheck danger: Top N holders high ownership | 161 | 86 (53%) | 31 |
| bonded in N min (one-candle bundle launch) | 159 | 105 (66%) | 16 |
| fell N% while being checked | 136 | 3 (2%) | 7 |
| ticker already ran Nx before (not OG) | 135 | 28 (21%) | 10 |
| RugCheck danger: Creator history of rugged tokens | 122 | 66 (54%) | 15 |
| RugCheck danger: High ownership | 87 | 40 (46%) | 14 |
| serial dev (N coins) | 85 | 47 (55%) | 12 |
| N top wallets first used in the same N min (wallet farm) | 81 | 35 (43%) | 5 |
| DEX paid early / at a low market cap | 55 | 18 (33%) | 7 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 52 | 11 (21%) | 11 |
| RugCheck danger: Low Liquidity | 34 | 18 (53%) | 1 |
| N of top N wallets are < Nh old | 31 | 18 (58%) | 3 |
| N top holders have the same SOL balance | 23 | 4 (17%) | 2 |
| bundle check could not run (Solana RPC busy): retry later | 12 | 0 (0%) | 1 |
| N top holders hold exactly the same % | 10 | 3 (30%) | 1 |
| bundle not checked (too many trades) | 4 | 2 (50%) | 1 |
| N top holders funded by the same wallet (cluster) | 2 | 0 (0%) | 1 |
| RugCheck danger: Symbol Mismatch | 2 | 2 (100%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 1 (100%) | 0 |
| N tracked KOL wallets in it (Hien, Shawty, ban) | 1 | 1 (100%) | 0 |
| RugCheck danger: Known scammer top token holder | 1 | 1 (100%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
