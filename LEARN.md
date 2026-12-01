# Scanner learning: which checks predict a rug?

Updated 2026-12-01 23:05 UTC · coins with a 1-hour result: **419** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **197/419 rugged (47%)**, 32 went up > 20%.
Coins that passed **every** check: 2, rugged 1, up > 20%: 0.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 142 | 42 (30%) | 8 |
| only N holders | 134 | 39 (29%) | 14 |
| a holder has N% | 117 | 65 (56%) | 9 |
| N wallets bought in the launch block (bundle) | 84 | 32 (38%) | 2 |
| top N hold N% | 71 | 49 (69%) | 7 |
| dev holds N% | 56 | 30 (54%) | 4 |
| first buyers took N% of supply (snipe/bundle) | 53 | 18 (34%) | 4 |
| already dumped N% from its high in the last N min | 52 | 8 (15%) | 6 |
| bonded in N min (one-candle bundle launch) | 50 | 35 (70%) | 5 |
| N insider-network wallets | 49 | 34 (69%) | 6 |
| ticker already ran Nx before (not OG) | 33 | 15 (45%) | 0 |
| fell N% while being checked | 24 | 1 (4%) | 1 |
| DEX paid early / at a low market cap | 20 | 8 (40%) | 1 |
| RugCheck danger: Single holder ownership | 20 | 14 (70%) | 4 |
| RugCheck danger: Creator history of rugged tokens | 17 | 5 (29%) | 3 |
| RugCheck danger: Low Liquidity | 12 | 8 (67%) | 0 |
| RugCheck danger: Top N holders high ownership | 12 | 7 (58%) | 3 |
| serial dev (N coins) | 8 | 2 (25%) | 0 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 8 | 1 (12%) | 2 |
| N top holders have the same SOL balance | 7 | 2 (29%) | 0 |
| RugCheck danger: High ownership | 5 | 2 (40%) | 1 |
| N top wallets first used in the same N min (wallet farm) | 5 | 0 (0%) | 1 |
| bundle check could not run (Solana RPC busy): retry later | 3 | 0 (0%) | 0 |
| N tracked KOL wallets in it (Idontpaytaxes, PattyIce, Tally) | 1 | 0 (0%) | 0 |
| N top holders funded by the same wallet (cluster) | 1 | 1 (100%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 0 (0%) | 0 |
| N of top N wallets are < Nh old | 1 | 0 (0%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
