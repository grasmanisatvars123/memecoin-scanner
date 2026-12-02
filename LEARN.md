# Scanner learning: which checks predict a rug?

Updated 2026-12-02 23:19 UTC · coins with a 1-hour result: **950** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **424/950 rugged (45%)**, 105 went up > 20%.
Coins that passed **every** check: 4, rugged 1, up > 20%: 1.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 312 | 82 (26%) | 24 |
| only N holders | 294 | 76 (26%) | 37 |
| a holder has N% | 285 | 150 (53%) | 45 |
| N wallets bought in the launch block (bundle) | 198 | 65 (33%) | 16 |
| top N hold N% | 173 | 109 (63%) | 33 |
| dev holds N% | 131 | 65 (50%) | 16 |
| bonded in N min (one-candle bundle launch) | 125 | 91 (73%) | 14 |
| N insider-network wallets | 123 | 71 (58%) | 16 |
| first buyers took N% of supply (snipe/bundle) | 119 | 40 (34%) | 12 |
| already dumped N% from its high in the last N min | 118 | 21 (18%) | 11 |
| ticker already ran Nx before (not OG) | 63 | 22 (35%) | 3 |
| RugCheck danger: Single holder ownership | 57 | 37 (65%) | 11 |
| DEX paid early / at a low market cap | 55 | 23 (42%) | 4 |
| fell N% while being checked | 49 | 2 (4%) | 2 |
| RugCheck danger: Creator history of rugged tokens | 43 | 15 (35%) | 7 |
| RugCheck danger: Top N holders high ownership | 29 | 14 (48%) | 8 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 28 | 5 (18%) | 7 |
| serial dev (N coins) | 22 | 6 (27%) | 3 |
| RugCheck danger: Low Liquidity | 15 | 10 (67%) | 0 |
| N top wallets first used in the same N min (wallet farm) | 14 | 1 (7%) | 1 |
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
