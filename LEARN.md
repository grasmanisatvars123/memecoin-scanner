# Scanner learning: which checks predict a rug?

Updated 2026-12-02 04:47 UTC · coins with a 1-hour result: **512** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **238/512 rugged (46%)**, 48 went up > 20%.
Coins that passed **every** check: 2, rugged 1, up > 20%: 0.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 167 | 48 (29%) | 12 |
| only N holders | 162 | 47 (29%) | 17 |
| a holder has N% | 152 | 84 (55%) | 16 |
| N wallets bought in the launch block (bundle) | 105 | 39 (37%) | 5 |
| top N hold N% | 95 | 62 (65%) | 13 |
| dev holds N% | 71 | 39 (55%) | 6 |
| first buyers took N% of supply (snipe/bundle) | 67 | 22 (33%) | 6 |
| bonded in N min (one-candle bundle launch) | 63 | 45 (71%) | 6 |
| N insider-network wallets | 63 | 40 (63%) | 9 |
| already dumped N% from its high in the last N min | 58 | 9 (16%) | 6 |
| ticker already ran Nx before (not OG) | 37 | 17 (46%) | 1 |
| fell N% while being checked | 28 | 1 (4%) | 2 |
| RugCheck danger: Single holder ownership | 26 | 18 (69%) | 5 |
| DEX paid early / at a low market cap | 22 | 10 (45%) | 1 |
| RugCheck danger: Creator history of rugged tokens | 22 | 8 (36%) | 3 |
| RugCheck danger: Top N holders high ownership | 16 | 9 (56%) | 4 |
| RugCheck danger: Low Liquidity | 13 | 8 (62%) | 0 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 11 | 2 (18%) | 2 |
| serial dev (N coins) | 9 | 2 (22%) | 0 |
| N top holders have the same SOL balance | 9 | 2 (22%) | 1 |
| RugCheck danger: High ownership | 5 | 2 (40%) | 1 |
| N top wallets first used in the same N min (wallet farm) | 5 | 0 (0%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 3 | 0 (0%) | 0 |
| N tracked KOL wallets in it (Idontpaytaxes, PattyIce, Tally) | 1 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 1 | 1 (100%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 0 (0%) | 0 |
| N of top N wallets are < Nh old | 1 | 0 (0%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| N top holders hold exactly the same % | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
