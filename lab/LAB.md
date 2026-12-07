# Strategy lab

Updated 2026-12-07 03:32 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 2608 checked coins scored (2579 forward), 85689 brand-new launches. Smart wallets known: 1580.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 2290 | +15891.0% | -54.6% | 19% | -9.3% | -15823.6% | 2317 | +15705.2% |
| all+hold | every checked coin | hold 55 min | 2579 | +14126.9% | -54.5% | 19% | -3.2% | -14034.5% | 2608 | +13969.4% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 637 | +72.5% | -73.9% | 24% | -14.2% | -83.2% | 637 | +72.5% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 909 | +44.7% | -83.1% | 24% | -19.8% | -65.3% | 917 | +43.8% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 637 | +12.4% | -8.1% | 41% | +6.4% | +1.3% | 637 | +12.4% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 637 | +7.2% | -25.7% | 45% | +5.7% | +0.5% | 637 | +7.2% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 637 | +3.0% | -12.1% | 36% | -0.3% | -4.5% | 637 | +3.0% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 905 | +2.8% | -12.8% | 37% | -1.4% | -5.4% | 913 | +2.6% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 476 | +2.8% | -36.2% | 44% | +1.3% | -4.8% | 565 | +1.5% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 476 | +0.8% | -23.5% | 39% | -5.4% | -10.4% | 565 | -0.8% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 2579 | +0.7% | -7.3% | 28% | -1.5% | -4.1% | 2608 | +0.9% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 909 | +0.6% | -39.9% | 43% | -0.5% | -4.9% | 917 | +0.4% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 637 | +0.5% | +55.0% | 54% | +0.2% | -4.4% | 637 | +0.5% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 909 | +0.4% | -28.2% | 37% | -3.4% | -8.3% | 917 | +0.5% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 476 | -0.8% | -13.4% | 34% | -5.4% | -9.5% | 565 | -4.6% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2290 | -0.8% | -5.9% | 28% | -2.5% | -5.1% | 2317 | -0.8% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 476 | -0.8% | +55.0% | 54% | -1.2% | -6.4% | 565 | +0.1% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 905 | -1.2% | -41.1% | 41% | -2.2% | -6.6% | 913 | -1.4% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 909 | -1.6% | +55.0% | 54% | -1.9% | -5.7% | 917 | -1.6% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 909 | -2.1% | -13.4% | 33% | -5.4% | -8.4% | 917 | -2.5% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 637 | -2.7% | +25.0% | 64% | -3.0% | -5.9% | 637 | -2.7% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 2579 | -2.8% | -12.9% | 26% | -4.5% | -6.6% | 2608 | -2.7% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 637 | -3.0% | +25.0% | 55% | -3.9% | -6.2% | 637 | -3.0% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 905 | -3.5% | +3.5% | 50% | -4.0% | -7.6% | 913 | -3.5% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 476 | -3.8% | +25.0% | 62% | -4.1% | -7.5% | 565 | -3.5% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 602 | -4.1% | -4.7% | 40% | -4.8% | -8.7% | 610 | -4.3% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 476 | -4.2% | +25.0% | 53% | -4.7% | -7.6% | 565 | -3.5% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 2290 | -4.2% | -12.8% | 25% | -5.8% | -7.9% | 2317 | -4.3% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 905 | -4.2% | -0.1% | 50% | -5.5% | -7.2% | 913 | -4.3% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 909 | -4.3% | +25.0% | 52% | -4.9% | -6.9% | 917 | -4.4% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 602 | -4.4% | -5.0% | 33% | -5.3% | -10.3% | 610 | -4.8% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 905 | -4.5% | -15.2% | 30% | -7.3% | -10.3% | 913 | -4.8% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 905 | -4.6% | +25.0% | 59% | -5.9% | -7.9% | 913 | -4.7% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 602 | -4.8% | -4.6% | 40% | -5.5% | -7.8% | 610 | -5.1% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 909 | -4.9% | +25.0% | 61% | -5.1% | -7.6% | 917 | -5.0% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 2290 | -5.0% | -15.8% | 32% | -5.9% | -8.1% | 2317 | -5.1% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 2579 | -5.4% | -20.7% | 32% | -6.2% | -8.4% | 2608 | -5.5% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 996 | -5.7% | -5.1% | 32% | -6.5% | -10.3% | 1013 | -6.0% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 996 | -5.8% | -4.9% | 40% | -6.3% | -9.5% | 1013 | -6.1% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 996 | -6.0% | -4.8% | 40% | -6.4% | -8.2% | 1013 | -6.1% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 602 | -6.3% | -4.2% | 45% | -6.9% | -9.6% | 610 | -6.6% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 2290 | -7.3% | -5.3% | 39% | -8.1% | -9.8% | 2317 | -7.4% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 996 | -7.4% | -4.3% | 45% | -7.8% | -10.0% | 1013 | -7.5% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 2290 | -7.5% | -5.1% | 40% | -8.5% | -9.5% | 2317 | -7.5% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 2579 | -7.6% | -5.3% | 40% | -8.5% | -9.4% | 2608 | -7.6% |
| all+K | every checked coin | stop -50%, out at +60% | 2579 | -7.7% | -5.6% | 39% | -8.4% | -10.1% | 2608 | -7.8% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 996 | -8.3% | -5.4% | 25% | -9.4% | -12.0% | 1013 | -8.5% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 602 | -8.4% | -5.1% | 24% | -10.1% | -13.0% | 610 | -8.6% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 2290 | -8.9% | -4.8% | 45% | -9.8% | -10.9% | 2317 | -8.8% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 2579 | -9.0% | -4.9% | 46% | -9.9% | -10.9% | 2608 | -9.0% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 602 | -9.3% | -5.0% | 29% | -12.6% | -15.6% | 610 | -9.8% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 996 | -10.2% | -5.1% | 28% | -13.3% | -15.7% | 1013 | -10.5% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 996 | -11.5% | -49.5% | 22% | -22.1% | -27.2% | 1013 | -12.1% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 602 | -16.5% | -26.9% | 22% | -27.5% | -36.7% | 610 | -17.1% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 476 | -17.1% | -81.8% | 21% | -39.9% | -47.3% | 565 | -17.9% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 905 | -18.9% | -76.6% | 21% | -30.8% | -36.3% | 913 | -19.3% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 81808 | -8.5% | -5.0% | 4% | 85689 | -8.5% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 12473 | -17.7% | -17.9% | 7% | 13021 | -17.7% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 4413 | -29.3% | -55.8% | 22% | 4717 | -28.7% |

## Reality check: paper S vs the lab

61 paper S trades on coins the lab also scored, same entry (within 30 s): paper got -7.8% per trade, the lab's K simulation -13.2%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 61 | -7.8% | -53.6% | 34% |
| busy | 48 | -5.8% | -52.8% | 35% |
| swap | 35 | +7.5% | -52.7% | 46% |
| notdump | 55 | -8.3% | -53.6% | 34% |
| smart | 60 | -7.0% | -53.4% | 35% |
| flow | 33 | -6.4% | -53.6% | 36% |
| swapflow | 17 | +14.7% | +9.4% | 53% |
| m2 | 29 | -8.2% | -53.6% | 34% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
