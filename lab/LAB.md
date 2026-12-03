# Strategy lab

Updated 2026-12-03 10:51 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 457 checked coins scored (234 forward), 13498 brand-new launches. Smart wallets known: 435.

Read it with care: with 49 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 72 | +11.8% | +36.4% | 62% | +8.8% | -1.4% | 156 | +4.7% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 60 | +11.1% | +34.2% | 60% | +7.4% | -3.4% | 126 | +5.4% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 207 | +10.4% | -5.4% | 41% | -2.8% | -7.4% | 404 | +5.6% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 207 | +9.6% | -5.4% | 41% | -3.6% | -7.5% | 404 | +3.9% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 43 | +8.5% | -63.3% | 33% | -25.3% | -38.2% | 64 | -0.3% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 207 | +7.9% | -16.1% | 33% | -5.3% | -10.7% | 404 | +3.1% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 207 | +7.9% | -5.7% | 31% | -3.2% | -8.5% | 404 | +5.2% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 207 | +6.8% | -5.1% | 42% | -6.5% | -10.4% | 404 | +3.4% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 234 | +6.1% | -7.2% | 38% | -5.6% | -9.0% | 457 | +2.8% |
| all+K | every checked coin | stop -50%, out at +60% | 234 | +6.0% | -7.0% | 38% | -5.7% | -9.9% | 457 | +3.1% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 43 | +5.6% | -12.2% | 37% | -11.0% | -19.9% | 64 | -3.7% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 72 | +5.5% | -1.0% | 49% | +0.7% | -12.5% | 156 | +1.0% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 51 | +5.3% | +21.2% | 55% | +0.8% | -11.5% | 110 | +0.9% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 43 | +5.0% | +8.9% | 54% | +0.5% | -10.6% | 64 | +4.2% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 234 | +4.1% | -7.8% | 30% | -5.8% | -10.5% | 457 | +4.5% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 234 | +3.8% | -20.8% | 31% | -7.9% | -12.8% | 457 | +1.1% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 234 | +2.8% | -6.5% | 40% | -8.9% | -12.5% | 457 | +2.2% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 72 | +2.8% | -7.3% | 44% | -11.4% | -20.7% | 156 | -0.4% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 72 | +2.5% | +14.4% | 61% | +0.5% | -6.0% | 156 | -1.8% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 207 | +0.5% | -13.1% | 27% | -10.8% | -14.8% | 404 | -2.0% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 43 | +0.2% | +4.8% | 51% | -2.7% | -8.9% | 64 | -4.4% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 72 | +0.1% | +14.4% | 61% | -1.9% | -9.1% | 156 | -0.9% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 60 | -0.1% | -6.6% | 43% | -6.2% | -19.9% | 126 | -2.5% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 43 | -0.1% | -8.0% | 42% | -8.1% | -21.1% | 64 | -4.6% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 91 | -0.2% | -2.8% | 47% | -2.9% | -12.0% | 198 | -2.6% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 60 | -0.5% | -7.3% | 42% | -16.0% | -24.9% | 126 | +6.5% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 234 | -1.7% | -15.0% | 25% | -11.7% | -15.3% | 457 | -2.8% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 60 | -2.1% | +7.9% | 53% | -4.6% | -11.9% | 126 | -3.2% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 43 | -2.7% | +5.1% | 54% | -5.9% | -13.4% | 64 | -2.6% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 51 | -3.9% | -5.1% | 39% | -11.5% | -26.7% | 110 | -4.9% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 60 | -4.3% | +10.5% | 55% | -6.9% | -14.7% | 126 | -3.6% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 91 | -5.2% | -7.1% | 35% | -9.4% | -20.9% | 198 | -5.7% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 91 | -5.4% | -4.7% | 46% | -7.2% | -13.5% | 198 | -7.4% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 51 | -8.2% | -0.3% | 49% | -11.5% | -20.7% | 110 | -8.9% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 91 | -8.3% | -2.8% | 47% | -10.2% | -17.0% | 198 | -7.0% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 207 | -8.9% | -48.1% | 22% | -24.4% | -32.2% | 404 | -9.0% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 51 | -10.0% | +2.3% | 51% | -13.5% | -22.8% | 110 | -8.3% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 60 | -10.2% | -8.9% | 28% | -20.1% | -26.4% | 126 | -9.8% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 91 | -10.2% | -7.6% | 35% | -19.0% | -26.6% | 198 | -7.9% |
| all+hold | every checked coin | hold 55 min | 234 | -11.0% | -48.7% | 20% | -24.8% | -32.2% | 457 | -12.7% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 43 | -11.3% | -8.0% | 30% | -17.3% | -22.4% | 64 | -13.3% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 51 | -13.5% | -12.2% | 33% | -29.8% | -39.3% | 110 | -8.1% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 72 | -14.6% | -6.6% | 33% | -20.9% | -28.0% | 156 | -9.7% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 91 | -14.7% | -11.4% | 26% | -20.0% | -26.6% | 198 | -11.1% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 72 | -15.5% | -86.0% | 28% | -39.8% | -51.2% | 156 | -24.3% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 51 | -15.7% | -13.1% | 26% | -25.1% | -33.1% | 110 | -13.0% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 60 | -19.2% | -74.6% | 27% | -46.5% | -55.7% | 126 | -3.7% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 91 | -26.4% | -69.9% | 22% | -41.1% | -49.5% | 198 | -22.6% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 51 | -41.8% | -96.8% | 20% | -58.4% | -67.8% | 110 | -16.2% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 9617 | -8.6% | -5.0% | 3% | 13498 | -8.7% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 1360 | -17.7% | -17.4% | 7% | 1908 | -17.7% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 501 | -34.3% | -59.1% | 20% | 805 | -29.4% |

## Reality check: paper K vs the lab

213 paper K trades on coins the lab also scored, same entry (within 30 s): paper got -6.0% per trade, the lab's K simulation -14.1%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 213 | -6.0% | -34.4% | 38% |
| notdump | 187 | -2.2% | -24.8% | 41% |
| flow | 68 | +9.1% | +53.1% | 59% |
| swap | 80 | +17.4% | +55.9% | 59% |
| swapflow | 49 | +33.5% | +56.0% | 67% |
| busy | 67 | +8.6% | +53.3% | 60% |
| smart | 38 | +7.4% | +53.1% | 55% |

## Reality check: paper M vs the lab

44 paper M trades on coins the lab also scored, same entry (within 30 s): paper got +6.0% per trade, the lab's K simulation +5.4%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 44 | +6.0% | +53.3% | 57% |
| flow | 40 | +6.5% | +53.3% | 57% |
| busy | 28 | +13.3% | +53.3% | 64% |
| notdump | 44 | +6.0% | +53.3% | 57% |
| swap | 24 | +18.6% | +56.3% | 71% |
| swapflow | 22 | +20.1% | +56.3% | 73% |
| smart | 13 | +25.1% | +53.3% | 69% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
