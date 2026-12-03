# Scanner learning: which checks predict a rug?

Updated 2026-12-03 14:00 UTC · coins with a 1-hour result: **1307** · rug = market cap 1 h later < 30% of the check MC · up = > +20% after 1 h

Overall: **543/1307 rugged (42%)**, 156 went up > 20%.
Coins that passed **every** check: 6, rugged 2, up > 20%: 2.

| Failed check | Coins | Rugged | Up > 20% |
|---|---|---|---|
| dev wallet has N+ transactions (serial launcher) | 446 | 111 (25%) | 41 |
| only N holders | 439 | 104 (24%) | 56 |
| a holder has N% | 411 | 206 (50%) | 64 |
| N wallets bought in the launch block (bundle) | 291 | 92 (32%) | 28 |
| top N hold N% | 254 | 155 (61%) | 49 |
| dev holds N% | 189 | 85 (45%) | 27 |
| N insider-network wallets | 171 | 98 (57%) | 22 |
| first buyers took N% of supply (snipe/bundle) | 169 | 54 (32%) | 19 |
| already dumped N% from its high in the last N min | 157 | 24 (15%) | 13 |
| bonded in N min (one-candle bundle launch) | 148 | 102 (69%) | 17 |
| RugCheck danger: Single holder ownership | 94 | 61 (65%) | 16 |
| ticker already ran Nx before (not OG) | 86 | 29 (34%) | 4 |
| DEX paid early / at a low market cap | 70 | 27 (39%) | 6 |
| fell N% while being checked | 69 | 2 (3%) | 3 |
| RugCheck danger: Creator history of rugged tokens | 59 | 21 (36%) | 10 |
| RugCheck danger: Top N holders high ownership | 50 | 30 (60%) | 9 |
| bundle/first-buyer wallets still hold N% (Terminal 'Bundles %') | 36 | 6 (17%) | 10 |
| serial dev (N coins) | 30 | 9 (30%) | 3 |
| N top wallets first used in the same N min (wallet farm) | 20 | 2 (10%) | 1 |
| RugCheck danger: High ownership | 19 | 7 (37%) | 4 |
| N top holders have the same SOL balance | 18 | 5 (28%) | 2 |
| N top holders hold exactly the same % | 17 | 4 (24%) | 2 |
| RugCheck danger: Low Liquidity | 15 | 10 (67%) | 0 |
| bundle check could not run (Solana RPC busy): retry later | 6 | 0 (0%) | 0 |
| N of top N wallets are < Nh old | 5 | 0 (0%) | 1 |
| bundle not checked (too many trades) | 3 | 2 (67%) | 0 |
| N top holders funded by the same wallet (cluster) | 2 | 1 (50%) | 0 |
| N tracked KOL wallets in it (Idontpaytaxes, PattyIce, Tally) | 1 | 0 (0%) | 0 |
| RugCheck danger: Large Amount of LP Unlocked | 1 | 0 (0%) | 0 |
| N tracked KOL wallets in it (Lynk, decu, trunoest) | 1 | 1 (100%) | 0 |
| already dumped N% from its high in the last N min (DexScreener) | 1 | 0 (0%) | 0 |
| dev wallet still holds N% | 1 | 0 (0%) | 0 |

A check is useful when coins that FAIL it rug much more often than coins that pass everything.
