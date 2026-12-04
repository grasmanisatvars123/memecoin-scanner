# Strategy lab

Updated 2026-12-04 19:21 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1322 checked coins scored (1099 forward), 41070 brand-new launches. Smart wallets known: 931.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 476 | +2742078.4% | -6.0% | 31% | -12.6% | -2692938.9% | 583 | +2238814.2% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 476 | +2719519.2% | -5.5% | 36% | -2.4% | -2691864.2% | 583 | +2220395.4% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 476 | +2719518.5% | -4.9% | 43% | -3.1% | -2691864.9% | 583 | +2220395.0% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 476 | +2719516.2% | -4.9% | 43% | -5.4% | -2691867.2% | 583 | +2220392.4% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 476 | +2719515.0% | -4.5% | 47% | -6.6% | -2691868.4% | 583 | +2220392.0% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 476 | +2719513.1% | -7.5% | 27% | -11.9% | -2691870.4% | 583 | +2220390.0% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1099 | +1187654.5% | -7.4% | 29% | -2.7% | -1167792.5% | 1322 | +987317.2% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1099 | +1184343.4% | -13.2% | 26% | +1144.5% | -1160873.8% | 1322 | +984563.2% |
| all+K | every checked coin | stop -50%, out at +60% | 1099 | +1177879.8% | -7.2% | 38% | -2.2% | -1167313.6% | 1322 | +979190.6% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1099 | +1177879.5% | -6.2% | 38% | -2.5% | -1167313.9% | 1322 | +979190.2% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1099 | +1177879.2% | -18.3% | 32% | -2.7% | -1167314.2% | 1322 | +979189.8% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1099 | +1177878.4% | -5.0% | 42% | -3.5% | -1167315.0% | 1322 | +979189.7% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 275 | +23177.4% | -5.1% | 34% | -15.0% | -23117.4% | 334 | +19082.6% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 282 | +22612.5% | -9.6% | 42% | -5.2% | -22535.1% | 303 | +21043.8% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 372 | +17141.0% | -8.7% | 41% | -4.7% | -17098.6% | 438 | +14560.0% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 476 | +14416.1% | -75.2% | 25% | +2191.7% | -3540.3% | 583 | +11766.8% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 968 | +8638.5% | -13.0% | 26% | -9.2% | -6265.8% | 1165 | +7176.9% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 968 | +6584.7% | -6.2% | 30% | -5.5% | -6584.4% | 1165 | +5471.7% |
| all+hold | every checked coin | hold 55 min | 1099 | +6233.8% | -54.0% | 20% | +935.6% | -1555.5% | 1322 | +5179.8% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 968 | +2468.4% | -54.0% | 21% | -16.8% | -624.6% | 1165 | +2049.4% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 275 | +2036.9% | -75.6% | 25% | -28.6% | -2072.1% | 334 | +1678.1% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 968 | +1303.4% | -5.9% | 39% | -3.4% | -1303.3% | 1165 | +1083.1% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 968 | +1302.4% | -14.7% | 33% | -4.3% | -1304.2% | 1165 | +1081.8% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 968 | +1302.2% | -5.7% | 39% | -4.5% | -1304.4% | 1165 | +1081.6% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 968 | +1301.4% | -5.0% | 43% | -5.3% | -1305.2% | 1165 | +1081.3% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 146 | +9.9% | +0.3% | 51% | +4.2% | -5.0% | 156 | +8.8% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 146 | +9.3% | +24.2% | 59% | +3.4% | -3.6% | 156 | +10.7% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 375 | +4.7% | +19.4% | 57% | +2.3% | -2.5% | 459 | +3.6% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 375 | +4.2% | -5.9% | 47% | +1.0% | -4.8% | 459 | +2.9% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 275 | +3.3% | -4.4% | 46% | -3.4% | -9.4% | 334 | +2.2% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 146 | +3.1% | +16.8% | 65% | +0.1% | -4.4% | 156 | +4.1% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 372 | +2.7% | +2.5% | 51% | -0.1% | -4.8% | 438 | +2.3% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 146 | +2.4% | +9.0% | 57% | -0.7% | -4.7% | 156 | +3.3% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 282 | +2.1% | +1.8% | 51% | -1.4% | -6.3% | 303 | +2.1% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 275 | +2.1% | -5.1% | 38% | -5.1% | -11.9% | 334 | +0.7% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 282 | +1.3% | -15.0% | 43% | -2.6% | -8.8% | 303 | +0.2% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 275 | -0.1% | -4.4% | 46% | -6.6% | -11.5% | 334 | -1.8% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 375 | -0.2% | +10.3% | 56% | -1.5% | -4.6% | 459 | -1.2% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 372 | -0.4% | -18.6% | 43% | -3.1% | -9.0% | 438 | -1.0% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 372 | -0.8% | +0.4% | 51% | -2.5% | -5.5% | 438 | -1.3% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 146 | -0.8% | -10.5% | 44% | -10.5% | -17.2% | 156 | -1.0% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 375 | -0.9% | +16.6% | 61% | -2.1% | -5.6% | 459 | -1.0% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 275 | -1.3% | +0.3% | 50% | -7.8% | -13.0% | 334 | -2.3% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 282 | -1.4% | +2.5% | 51% | -3.4% | -6.8% | 303 | -2.3% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 372 | -1.5% | +11.2% | 57% | -3.1% | -6.6% | 438 | -1.7% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 282 | -1.8% | +12.5% | 57% | -3.8% | -7.6% | 303 | -1.9% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 375 | -3.3% | -14.6% | 42% | -9.2% | -14.6% | 459 | -3.3% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 146 | -4.4% | -6.9% | 36% | -10.3% | -15.2% | 156 | -3.9% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 282 | -6.6% | -10.7% | 34% | -10.0% | -14.2% | 303 | -7.3% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 372 | -7.2% | -11.5% | 32% | -10.4% | -14.3% | 438 | -7.5% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 275 | -9.0% | -5.7% | 29% | -11.9% | -16.2% | 334 | -9.3% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 375 | -10.4% | -10.1% | 34% | -13.0% | -16.9% | 459 | -9.5% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 282 | -17.2% | -71.4% | 25% | -31.4% | -41.9% | 303 | -17.3% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 375 | -19.6% | -88.0% | 27% | -32.2% | -40.6% | 459 | -21.8% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 372 | -25.5% | -76.8% | 23% | -36.8% | -45.1% | 438 | -20.1% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 146 | -26.7% | -86.6% | 25% | -51.9% | -69.2% | 156 | -27.8% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 37189 | -8.8% | -5.0% | 3% | 41070 | -8.8% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 5504 | -18.0% | -18.1% | 7% | 6052 | -18.0% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 2074 | -31.9% | -57.4% | 20% | 2378 | -30.5% |

## Reality check: paper M2 vs the lab

105 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -2.4% per trade, the lab's K simulation -6.2%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 105 | -2.4% | -52.7% | 49% |
| flow | 99 | -2.3% | -52.7% | 48% |
| busy | 104 | -1.9% | -28.5% | 49% |
| swap | 75 | +10.1% | +56.2% | 60% |
| swapflow | 71 | +11.0% | +56.2% | 61% |
| notdump | 104 | -3.0% | -52.7% | 48% |
| m2 | 98 | -1.8% | -28.5% | 49% |
| smart | 55 | -7.4% | -52.7% | 46% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
