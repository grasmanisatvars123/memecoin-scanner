# Strategy lab

Updated 2026-12-05 21:11 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1779 checked coins scored (1750 forward), 60851 brand-new launches. Smart wallets known: 834.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 351 | +6.4% | -7.9% | 43% | -0.9% | -6.1% | 351 | +6.4% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 351 | +3.7% | +21.1% | 62% | +1.1% | -2.4% | 351 | +3.7% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 351 | +3.2% | -40.6% | 41% | -0.5% | -6.7% | 351 | +3.2% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 351 | +2.3% | +4.4% | 50% | -1.1% | -6.1% | 351 | +2.3% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 351 | +2.3% | +9.0% | 53% | -0.3% | -3.5% | 351 | +2.3% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 285 | +2.0% | +8.2% | 52% | -1.2% | -6.7% | 374 | +2.5% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 285 | +1.1% | +19.5% | 61% | -0.6% | -4.6% | 374 | +0.1% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 285 | +0.7% | -42.9% | 42% | -3.4% | -10.0% | 374 | -0.1% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1541 | +0.6% | -6.2% | 37% | -5.1% | -8.9% | 1568 | +0.5% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 285 | +0.1% | +2.2% | 51% | -1.7% | -5.3% | 374 | -0.1% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 613 | -0.5% | +11.2% | 51% | -2.4% | -6.3% | 621 | -0.8% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 351 | -0.6% | -11.7% | 34% | -3.8% | -8.8% | 351 | -0.6% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 606 | -0.7% | -2.8% | 48% | -2.7% | -5.1% | 614 | -0.8% |
| all+K | every checked coin | stop -50%, out at +60% | 1750 | -0.7% | -7.5% | 36% | -5.7% | -9.1% | 1779 | -0.5% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 606 | -0.9% | +15.8% | 57% | -2.9% | -5.6% | 614 | -1.1% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 606 | -1.0% | -4.7% | 48% | -3.6% | -7.3% | 614 | -1.2% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 613 | -1.2% | +2.2% | 51% | -2.5% | -5.0% | 621 | -1.4% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1541 | -1.2% | -26.2% | 30% | -6.9% | -10.9% | 1568 | -1.3% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 613 | -1.3% | +17.4% | 59% | -2.7% | -5.5% | 621 | -1.6% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 613 | -1.8% | -44.3% | 41% | -4.1% | -9.1% | 621 | -2.0% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1750 | -2.1% | -29.7% | 29% | -7.1% | -10.8% | 1779 | -1.9% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1750 | -3.1% | -8.3% | 27% | -5.8% | -8.6% | 1779 | -2.8% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1541 | -3.1% | -5.5% | 37% | -5.2% | -6.9% | 1568 | -3.1% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1750 | -3.4% | -6.1% | 37% | -5.3% | -6.8% | 1779 | -3.1% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 613 | -3.8% | -33.7% | 36% | -9.5% | -14.2% | 621 | -3.7% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 606 | -3.9% | -47.6% | 38% | -6.7% | -11.2% | 614 | -4.0% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1541 | -3.9% | -5.0% | 43% | -5.9% | -7.7% | 1568 | -3.8% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 606 | -4.0% | -12.8% | 36% | -8.4% | -12.4% | 614 | -4.2% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1750 | -4.3% | -5.0% | 43% | -6.1% | -7.8% | 1779 | -4.0% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 432 | -4.5% | -4.7% | 40% | -5.8% | -10.2% | 440 | -5.2% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 285 | -4.6% | -27.9% | 38% | -12.4% | -18.1% | 374 | -5.7% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1541 | -4.6% | -7.1% | 27% | -6.8% | -9.4% | 1568 | -4.5% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 432 | -5.0% | -4.6% | 40% | -6.1% | -8.8% | 440 | -5.7% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 285 | -5.4% | -13.2% | 32% | -8.8% | -13.3% | 374 | -10.0% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 708 | -6.2% | -4.9% | 39% | -6.9% | -9.1% | 725 | -6.7% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 613 | -6.5% | -86.1% | 24% | -26.6% | -34.3% | 621 | -7.0% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 432 | -6.5% | -4.1% | 45% | -7.6% | -10.7% | 440 | -7.1% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1750 | -6.7% | -14.4% | 24% | -8.7% | -10.8% | 1779 | -6.5% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 708 | -6.8% | -4.9% | 39% | -7.6% | -11.3% | 725 | -7.3% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1541 | -7.8% | -13.8% | 23% | -9.7% | -11.8% | 1568 | -7.8% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 606 | -7.8% | -15.2% | 29% | -10.5% | -13.7% | 614 | -8.1% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 432 | -7.8% | -5.1% | 32% | -9.6% | -15.0% | 440 | -8.4% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 708 | -7.9% | -4.3% | 44% | -8.6% | -11.2% | 725 | -8.4% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 613 | -8.3% | -13.8% | 30% | -10.4% | -13.9% | 621 | -8.8% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 708 | -8.6% | -5.3% | 31% | -10.1% | -14.3% | 725 | -8.9% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 708 | -8.6% | -64.1% | 22% | -23.6% | -30.1% | 725 | -9.5% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1541 | -8.9% | -55.2% | 19% | -19.2% | -23.5% | 1568 | -9.6% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 708 | -10.0% | -5.8% | 24% | -11.5% | -14.3% | 725 | -10.3% |
| all+hold | every checked coin | hold 55 min | 1750 | -10.3% | -56.1% | 19% | -19.4% | -23.6% | 1779 | -10.8% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 432 | -10.4% | -5.3% | 24% | -12.2% | -15.4% | 440 | -10.7% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 351 | -11.4% | -74.1% | 24% | -29.3% | -37.2% | 351 | -11.4% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 432 | -12.0% | -5.0% | 28% | -16.5% | -19.8% | 440 | -12.6% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 285 | -12.1% | -84.7% | 22% | -50.2% | -60.1% | 374 | -14.5% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 708 | -12.1% | -5.4% | 27% | -16.5% | -19.2% | 725 | -12.4% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 432 | -15.6% | -52.5% | 22% | -30.9% | -43.1% | 440 | -16.5% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 606 | -20.8% | -77.5% | 21% | -38.6% | -44.6% | 614 | -21.4% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 56970 | -8.6% | -5.0% | 4% | 60851 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 8698 | -17.6% | -17.8% | 7% | 9246 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 3075 | -30.0% | -55.6% | 21% | 3379 | -29.2% |

## Reality check: paper M2 vs the lab

197 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -6.4% per trade, the lab's K simulation -10.1%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 197 | -6.4% | -52.7% | 45% |
| flow | 188 | -6.9% | -52.8% | 44% |
| busy | 196 | -6.2% | -52.7% | 45% |
| swap | 123 | +2.9% | +55.9% | 53% |
| swapflow | 118 | +3.7% | +55.9% | 53% |
| notdump | 196 | -6.7% | -52.8% | 44% |
| m2 | 187 | -6.6% | -52.7% | 44% |
| smart | 85 | -5.7% | -52.8% | 47% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
