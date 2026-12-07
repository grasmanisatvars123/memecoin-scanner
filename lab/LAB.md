# Strategy lab

Updated 2026-12-07 15:22 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 2926 checked coins scored (2897 forward), 94332 brand-new launches. Smart wallets known: 1699.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 2570 | +14156.7% | -55.3% | 19% | -11.2% | -14103.3% | 2597 | +14009.0% |
| all+hold | every checked coin | hold 55 min | 2897 | +12573.4% | -54.9% | 18% | -5.6% | -12497.2% | 2926 | +12448.4% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 769 | +54.2% | -73.2% | 22% | -17.6% | -74.8% | 769 | +54.2% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 1032 | +37.1% | -81.8% | 23% | -19.7% | -59.8% | 1040 | +36.5% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 769 | +13.5% | -9.1% | 40% | +7.9% | +3.1% | 769 | +13.5% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 769 | +5.3% | -28.8% | 44% | +4.1% | -0.7% | 769 | +5.3% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 769 | +3.1% | -13.2% | 36% | +0.3% | -3.8% | 769 | +3.1% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 546 | +3.0% | -34.8% | 44% | +1.8% | -4.1% | 635 | +1.8% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1033 | +2.7% | -12.4% | 36% | -1.0% | -4.7% | 1041 | +2.5% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1032 | +2.5% | -25.9% | 38% | -1.2% | -5.9% | 1040 | +2.5% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 546 | +2.1% | -18.9% | 40% | -3.3% | -8.1% | 635 | +0.5% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 2897 | +1.4% | -7.2% | 28% | -0.6% | -3.1% | 2926 | +1.5% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 1032 | +0.7% | -39.9% | 43% | -0.2% | -4.5% | 1040 | +0.5% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2570 | -0.1% | -6.0% | 28% | -1.8% | -4.3% | 2597 | -0.1% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 546 | -0.6% | -13.1% | 35% | -4.6% | -8.7% | 635 | -4.0% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 769 | -0.8% | +55.0% | 53% | -1.1% | -5.3% | 769 | -0.8% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 1032 | -1.3% | -13.1% | 34% | -4.2% | -7.2% | 1040 | -1.7% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 546 | -1.4% | +55.0% | 54% | -1.8% | -6.7% | 635 | -0.5% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 1033 | -1.7% | -41.7% | 40% | -2.6% | -6.7% | 1041 | -1.8% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 1032 | -2.3% | +55.0% | 53% | -2.6% | -6.2% | 1040 | -2.3% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 546 | -2.8% | +25.0% | 63% | -3.0% | -6.2% | 635 | -2.7% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 2897 | -2.9% | -13.1% | 26% | -4.4% | -6.4% | 2926 | -2.8% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 546 | -3.1% | +25.0% | 55% | -3.6% | -6.3% | 635 | -2.6% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 769 | -3.4% | +25.0% | 63% | -3.7% | -6.4% | 769 | -3.4% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 769 | -3.7% | +25.0% | 55% | -4.4% | -6.6% | 769 | -3.7% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 1033 | -3.9% | +5.6% | 51% | -5.1% | -6.7% | 1041 | -4.0% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 1032 | -4.0% | +25.0% | 53% | -4.5% | -6.4% | 1040 | -4.0% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 1033 | -4.0% | +0.3% | 50% | -4.4% | -7.8% | 1041 | -4.0% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 1033 | -4.4% | +25.0% | 59% | -5.5% | -7.4% | 1041 | -4.5% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 659 | -4.5% | -4.8% | 39% | -5.2% | -9.0% | 667 | -4.8% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 1032 | -4.5% | +25.0% | 61% | -4.8% | -7.1% | 1040 | -4.6% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 659 | -4.5% | -4.6% | 40% | -5.2% | -7.4% | 667 | -4.8% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 2570 | -4.5% | -12.8% | 26% | -5.9% | -8.0% | 2597 | -4.6% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 1033 | -4.8% | -15.3% | 31% | -7.2% | -10.1% | 1041 | -5.0% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 659 | -5.0% | -5.0% | 32% | -5.9% | -10.7% | 667 | -5.5% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 2570 | -5.2% | -16.6% | 32% | -5.9% | -8.1% | 2597 | -5.3% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 2897 | -5.5% | -20.8% | 32% | -6.2% | -8.3% | 2926 | -5.6% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 1088 | -5.8% | -4.8% | 40% | -6.2% | -8.0% | 1105 | -5.9% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 659 | -5.9% | -4.2% | 45% | -6.5% | -9.1% | 667 | -6.2% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 1088 | -6.0% | -4.9% | 40% | -6.5% | -9.4% | 1105 | -6.2% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 1088 | -6.0% | -5.1% | 32% | -6.8% | -10.4% | 1105 | -6.3% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 1088 | -7.1% | -4.3% | 45% | -7.5% | -9.6% | 1105 | -7.2% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 2570 | -7.3% | -5.1% | 40% | -8.2% | -9.1% | 2597 | -7.3% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 2897 | -7.5% | -5.3% | 40% | -8.3% | -9.2% | 2926 | -7.5% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 2570 | -7.6% | -5.4% | 39% | -8.3% | -9.9% | 2597 | -7.6% |
| all+K | every checked coin | stop -50%, out at +60% | 2897 | -8.0% | -5.7% | 39% | -8.6% | -10.2% | 2926 | -8.0% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 659 | -8.0% | -5.0% | 29% | -11.0% | -14.1% | 667 | -8.5% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 1088 | -8.2% | -5.1% | 28% | -11.7% | -14.1% | 1105 | -8.4% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 1088 | -8.5% | -5.4% | 25% | -9.6% | -12.2% | 1105 | -8.8% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 659 | -8.6% | -5.2% | 24% | -10.2% | -13.2% | 667 | -8.8% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 2570 | -8.6% | -4.8% | 46% | -9.5% | -10.5% | 2597 | -8.6% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 2897 | -8.9% | -4.9% | 46% | -9.7% | -10.6% | 2926 | -8.9% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 1088 | -11.4% | -47.1% | 22% | -21.1% | -26.1% | 1105 | -12.0% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 659 | -15.5% | -22.5% | 21% | -25.9% | -34.2% | 667 | -16.1% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 546 | -17.9% | -78.8% | 21% | -37.7% | -44.5% | 635 | -18.5% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 1033 | -20.8% | -75.6% | 20% | -31.2% | -36.2% | 1041 | -21.1% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 90451 | -8.5% | -5.0% | 4% | 94332 | -8.5% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 13706 | -17.8% | -18.0% | 7% | 14254 | -17.8% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 4875 | -29.4% | -56.2% | 23% | 5179 | -28.9% |

## Reality check: paper S vs the lab

125 paper S trades on coins the lab also scored, same entry (within 30 s): paper got -15.5% per trade, the lab's K simulation -19.1%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 125 | -15.5% | -53.6% | 30% |
| busy | 88 | -12.1% | -53.6% | 33% |
| swap | 54 | -8.7% | -52.7% | 37% |
| notdump | 110 | -13.3% | -53.6% | 32% |
| smart | 122 | -14.6% | -53.6% | 30% |
| flow | 68 | -12.6% | -53.7% | 31% |
| swapflow | 24 | -3.5% | -52.8% | 42% |
| m2 | 50 | -9.9% | -53.6% | 34% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
