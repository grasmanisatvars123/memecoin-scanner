# Scanner learning: which checks predict a rug?

Updated 2026-12-02 22:49 UTC · coins with a 1-hour result: **932** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **416/932 rugged (45%)**, 103 went up > 20%.
Coins that passed **every** check: 4, rugged 1, up > 20%: 1.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 307 | 81 (26%) | 24 |
| only N holders | 288 | 76 (26%) | 35 |
| a holder has N% | 281 | 148 (53%) | 43 |
| N wallets bought in the launch block (bundle) | 195 | 64 (33%) | 16 |
| top N hold N% | 170 | 107 (63%) | 32 |
| dev holds N% | 129 | 64 (50%) | 15 |
| bonded in N min (one-candle bundle launch) | 120 | 86 (72%) | 14 |
| N insider-network wallets | 120 | 71 (59%) | 15 |
| first buyers took N% of supply (snipe/bundle) | 118 | 40 (34%) | 12 |
| already dumped N% from its high in the last N min | 115 | 20 (17%) | 11 |
| ticker already ran Nx before (not OG) | 63 | 22 (35%) | 3 |
| RugCheck danger: Single holder ownership | 56 | 36 (64%) | 11 |
| DEX paid early / at a low market cap | 55 | 23 (42%) | 4 |
| fell N% while being checked | 48 | 2 (4%) | 2 |
| RugCheck danger: Creator history of rugged tokens | 43 | 15 (35%) | 7 |
| RugCheck danger: Top N holders high ownership | 28 | 13 (46%) | 8 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 27 | 5 (19%) | 7 |
| serial dev (N coins) | 22 | 6 (27%) | 3 |
| RugCheck danger: Low Liquidity | 15 | 10 (67%) | 0 |
| N top wallets first used in the same N min (wallet farm) | 13 | 1 (8%) | 1 |
| N top holders have the same SOL balance | 12 | 3 (25%) | 2 |
| RugCheck danger: High ownership | 12 | 3 (25%) | 4 |
| N top holders hold exactly the same % | 10 | 3 (30%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 5 | 0 (0%) | 0 |
| N of top N wallets are < Nh old | 5 | 0 (0%) | 1 |
| N top holders funded by the same wallet (cluster) | 2 | 1 (50%) | 0 |
| bundle not checked (too many trades) | 2 | 2 (100%) | 0 |
| N tracked KOL wallets in it (Idontpaytaxes, PattyIce, Tally) | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 0 (0%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
