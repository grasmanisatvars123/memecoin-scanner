# Scanner learning: which checks predict a rug?

Updated 2026-12-02 10:55 UTC · coins with a 1-hour result: **598** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **269/598 rugged (45%)**, 66 went up > 20%.
Coins that passed **every** check: 3, rugged 1, up > 20%: 1.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 192 | 53 (28%) | 15 |
| only N holders | 188 | 51 (27%) | 22 |
| a holder has N% | 185 | 97 (52%) | 27 |
| N wallets bought in the launch block (bundle) | 120 | 44 (37%) | 7 |
| top N hold N% | 113 | 72 (64%) | 20 |
| dev holds N% | 85 | 46 (54%) | 8 |
| first buyers took N% of supply (snipe/bundle) | 77 | 25 (32%) | 7 |
| N insider-network wallets | 77 | 46 (60%) | 12 |
| bonded in N min (one-candle bundle launch) | 74 | 51 (69%) | 9 |
| already dumped N% from its high in the last N min | 67 | 9 (13%) | 7 |
| ticker already ran Nx before (not OG) | 45 | 19 (42%) | 2 |
| DEX paid early / at a low market cap | 31 | 12 (39%) | 3 |
| RugCheck danger: Single holder ownership | 31 | 19 (61%) | 8 |
| fell N% while being checked | 31 | 1 (3%) | 2 |
| RugCheck danger: Creator history of rugged tokens | 24 | 8 (33%) | 4 |
| RugCheck danger: Top N holders high ownership | 19 | 9 (47%) | 6 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 15 | 3 (20%) | 2 |
| RugCheck danger: Low Liquidity | 13 | 8 (62%) | 0 |
| serial dev (N coins) | 11 | 2 (18%) | 1 |
| N top holders have the same SOL balance | 9 | 2 (22%) | 1 |
| RugCheck danger: High ownership | 7 | 2 (29%) | 2 |
| N top wallets first used in the same N min (wallet farm) | 7 | 1 (14%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 4 | 0 (0%) | 0 |
| N top holders hold exactly the same % | 3 | 0 (0%) | 0 |
| N tracked KOL wallets in it (Idontpaytaxes, PattyIce, Tally) | 1 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 1 | 1 (100%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 0 (0%) | 0 |
| N of top N wallets are < Nh old | 1 | 0 (0%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
