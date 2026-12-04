# Strategy lab

Updated 2026-12-04 07:39 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1018 checked coins scored (795 forward), 32361 brand-new launches. Smart wallets known: 779.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| swap+hold | already migrated (PumpSwap) | hold 55 min | 356 | +16348.2% | -80.4% | 23% | -15.5% | -7299.6% | 463 | +12565.6% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 356 | +14671.9% | -6.7% | 35% | -5.5% | -8634.3% | 463 | +11279.8% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 356 | +14670.9% | -5.0% | 44% | -6.5% | -8635.3% | 463 | +11279.4% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 356 | +14668.2% | -5.0% | 43% | -9.3% | -8638.0% | 463 | +11276.2% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 356 | +14666.8% | -4.6% | 46% | -10.6% | -8639.4% | 463 | +11276.0% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 356 | +14664.2% | -10.3% | 26% | -14.7% | -8650.6% | 463 | +11273.5% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 356 | +11119.2% | -7.6% | 30% | -17.7% | -11114.2% | 463 | +8548.2% |
| all+hold | every checked coin | hold 55 min | 795 | +7315.0% | -55.4% | 20% | -12.6% | -3290.2% | 1018 | +5709.4% |
| all+K | every checked coin | stop -50%, out at +60% | 795 | +6569.0% | -10.1% | 37% | -3.5% | -3880.3% | 1018 | +5130.0% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 795 | +6568.8% | -22.4% | 31% | -3.7% | -3880.5% | 1018 | +5129.5% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 795 | +6568.1% | -8.5% | 37% | -4.4% | -3881.2% | 1018 | +5129.2% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 795 | +6566.6% | -5.5% | 41% | -5.9% | -3882.7% | 1018 | +5128.5% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 795 | +6566.0% | -14.9% | 25% | -8.7% | -3887.2% | 1018 | +5126.8% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 795 | +4983.0% | -8.3% | 27% | -6.5% | -4980.9% | 1018 | +3892.5% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 695 | +2635.1% | -55.2% | 20% | -16.0% | -1354.2% | 892 | +2051.1% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 695 | +1816.1% | -7.3% | 38% | -3.9% | -1813.7% | 892 | +1415.1% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 695 | +1815.3% | -18.3% | 32% | -4.7% | -1814.5% | 892 | +1414.0% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 695 | +1814.5% | -6.9% | 38% | -5.5% | -1815.2% | 892 | +1413.3% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 695 | +1813.3% | -5.3% | 42% | -6.7% | -1816.5% | 892 | +1412.8% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 695 | +1808.6% | -14.0% | 25% | -10.7% | -1821.2% | 892 | +1408.1% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 72 | +8.9% | -16.1% | 46% | -2.8% | -14.1% | 82 | +6.9% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 72 | +6.7% | +6.2% | 53% | -4.9% | -13.8% | 82 | +9.9% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 196 | +5.7% | -4.5% | 47% | -2.5% | -10.8% | 255 | +3.7% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 270 | +4.2% | -6.2% | 47% | -0.1% | -6.7% | 354 | +2.5% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 270 | +4.1% | +18.0% | 57% | +0.8% | -4.5% | 354 | +2.8% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 196 | +2.7% | -5.3% | 37% | -6.5% | -15.3% | 255 | +0.8% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 190 | +1.8% | +1.8% | 50% | -3.3% | -9.1% | 211 | +1.9% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 246 | +1.7% | +0.4% | 50% | -2.1% | -7.5% | 312 | +1.4% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 196 | +0.7% | -4.6% | 45% | -7.1% | -14.6% | 255 | -1.6% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 190 | +0.5% | -32.8% | 41% | -5.3% | -12.6% | 211 | -0.9% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 196 | -0.3% | -0.4% | 50% | -8.2% | -15.9% | 255 | -1.8% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 270 | -2.4% | +8.0% | 55% | -3.6% | -7.4% | 354 | -3.1% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 246 | -3.0% | -21.8% | 41% | -6.8% | -13.6% | 312 | -3.4% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 695 | -3.5% | -7.3% | 28% | -7.6% | -10.7% | 892 | -2.2% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 190 | -3.5% | +0.1% | 50% | -6.4% | -10.2% | 211 | -4.6% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 270 | -3.9% | +15.0% | 60% | -5.3% | -9.4% | 354 | -3.4% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 246 | -4.0% | -11.1% | 39% | -9.1% | -14.9% | 312 | -0.4% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 72 | -4.1% | +0.4% | 51% | -6.0% | -12.4% | 82 | -1.6% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 246 | -4.6% | -3.4% | 48% | -6.2% | -9.7% | 312 | -4.5% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 72 | -4.7% | +12.3% | 60% | -6.9% | -14.1% | 82 | -1.9% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 190 | -4.9% | +9.9% | 55% | -7.8% | -12.0% | 211 | -4.6% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 246 | -5.7% | +6.2% | 55% | -7.3% | -11.3% | 312 | -5.1% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 72 | -5.9% | -13.1% | 31% | -15.7% | -21.8% | 82 | -4.7% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 190 | -6.0% | -14.4% | 39% | -12.3% | -18.2% | 211 | -7.6% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 270 | -6.1% | -23.0% | 39% | -13.9% | -20.1% | 354 | -5.4% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 190 | -9.0% | -13.1% | 33% | -13.7% | -18.3% | 211 | -9.9% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 246 | -9.8% | -13.0% | 28% | -14.6% | -18.6% | 312 | -9.8% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 190 | -10.5% | -78.1% | 25% | -31.5% | -46.1% | 211 | -11.3% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 270 | -11.6% | -11.1% | 33% | -15.1% | -19.5% | 354 | -10.2% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 72 | -11.9% | -35.7% | 36% | -27.2% | -34.8% | 82 | -10.9% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 270 | -13.2% | -93.3% | 26% | -30.7% | -41.7% | 354 | -17.6% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 196 | -13.2% | -5.9% | 33% | -18.4% | -23.4% | 255 | -11.0% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 196 | -13.9% | -6.7% | 26% | -16.9% | -21.7% | 255 | -13.2% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 72 | -14.8% | -91.0% | 18% | -66.4% | -98.8% | 82 | -18.4% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 246 | -21.5% | -79.0% | 21% | -38.6% | -49.9% | 312 | -14.8% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 196 | -22.8% | -87.3% | 21% | -35.7% | -45.0% | 255 | -16.2% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 28480 | -8.8% | -5.0% | 3% | 32361 | -8.8% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 4192 | -18.3% | -18.4% | 7% | 4740 | -18.2% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 1509 | -33.4% | -59.4% | 21% | 1813 | -31.4% |

## Reality check: paper M2 vs the lab

58 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -8.1% per trade, the lab's K simulation -8.1%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 58 | -8.1% | -53.0% | 43% |
| flow | 54 | -8.2% | -53.0% | 43% |
| busy | 58 | -8.1% | -53.0% | 43% |
| swap | 42 | +4.5% | +56.2% | 55% |
| swapflow | 39 | +6.9% | +56.2% | 56% |
| notdump | 57 | -9.2% | -53.1% | 42% |
| m2 | 54 | -8.2% | -53.0% | 43% |
| smart | 30 | -17.0% | -53.6% | 37% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
