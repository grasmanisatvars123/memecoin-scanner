# Scanner learning: which checks predict a rug?

Updated 2026-12-02 02:02 UTC · coins with a 1-hour result: **465** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **220/465 rugged (47%)**, 42 went up > 20%.
Coins that passed **every** check: 2, rugged 1, up > 20%: 0.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 153 | 45 (29%) | 10 |
| only N holders | 146 | 41 (28%) | 17 |
| a holder has N% | 134 | 73 (54%) | 15 |
| N wallets bought in the launch block (bundle) | 94 | 36 (38%) | 4 |
| top N hold N% | 82 | 55 (67%) | 11 |
| dev holds N% | 63 | 34 (54%) | 6 |
| first buyers took N% of supply (snipe/bundle) | 59 | 20 (34%) | 6 |
| N insider-network wallets | 59 | 39 (66%) | 8 |
| bonded in N min (one-candle bundle launch) | 57 | 41 (72%) | 5 |
| already dumped N% from its high in the last N min | 54 | 8 (15%) | 6 |
| ticker already ran Nx before (not OG) | 36 | 16 (44%) | 1 |
| fell N% while being checked | 24 | 1 (4%) | 1 |
| RugCheck danger: Single holder ownership | 23 | 16 (70%) | 5 |
| DEX paid early / at a low market cap | 22 | 10 (45%) | 1 |
| RugCheck danger: Creator history of rugged tokens | 19 | 7 (37%) | 3 |
| RugCheck danger: Top N holders high ownership | 15 | 9 (60%) | 4 |
| RugCheck danger: Low Liquidity | 13 | 8 (62%) | 0 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 9 | 2 (22%) | 2 |
| serial dev (N coins) | 8 | 2 (25%) | 0 |
| N top holders have the same SOL balance | 8 | 2 (25%) | 1 |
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
