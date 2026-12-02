# Scanner learning: which checks predict a rug?

Updated 2026-12-02 07:31 UTC · coins with a 1-hour result: **554** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **254/554 rugged (46%)**, 55 went up > 20%.
Coins that passed **every** check: 2, rugged 1, up > 20%: 0.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 178 | 50 (28%) | 14 |
| only N holders | 177 | 49 (28%) | 21 |
| a holder has N% | 171 | 94 (55%) | 21 |
| N wallets bought in the launch block (bundle) | 110 | 41 (37%) | 6 |
| top N hold N% | 108 | 70 (65%) | 17 |
| dev holds N% | 80 | 44 (55%) | 7 |
| first buyers took N% of supply (snipe/bundle) | 69 | 23 (33%) | 6 |
| bonded in N min (one-candle bundle launch) | 69 | 48 (70%) | 7 |
| N insider-network wallets | 69 | 42 (61%) | 10 |
| already dumped N% from its high in the last N min | 61 | 9 (15%) | 7 |
| ticker already ran Nx before (not OG) | 38 | 17 (45%) | 1 |
| RugCheck danger: Single holder ownership | 29 | 19 (66%) | 6 |
| fell N% while being checked | 28 | 1 (4%) | 2 |
| DEX paid early / at a low market cap | 24 | 11 (46%) | 2 |
| RugCheck danger: Creator history of rugged tokens | 24 | 8 (33%) | 4 |
| RugCheck danger: Top N holders high ownership | 18 | 9 (50%) | 5 |
| RugCheck danger: Low Liquidity | 13 | 8 (62%) | 0 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 13 | 2 (15%) | 2 |
| serial dev (N coins) | 11 | 2 (18%) | 1 |
| N top holders have the same SOL balance | 9 | 2 (22%) | 1 |
| RugCheck danger: High ownership | 6 | 2 (33%) | 1 |
| N top wallets first used in the same N min (wallet farm) | 6 | 0 (0%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 3 | 0 (0%) | 0 |
| N top holders hold exactly the same % | 2 | 0 (0%) | 0 |
| N tracked KOL wallets in it (Idontpaytaxes, PattyIce, Tally) | 1 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 1 | 1 (100%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 0 (0%) | 0 |
| N of top N wallets are < Nh old | 1 | 0 (0%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
