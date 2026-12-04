# Strategy lab

Updated 2026-12-04 15:22 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1190 checked coins scored (967 forward), 37110 brand-new launches. Smart wallets known: 864.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 243 | +26230.9% | -5.2% | 34% | -15.8% | -26147.8% | 302 | +21105.6% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 244 | +26131.7% | -10.4% | 42% | -7.6% | -26032.7% | 265 | +24059.1% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 420 | +24607.1% | -6.0% | 30% | -15.3% | -11065.8% | 527 | +19609.8% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 313 | +20372.0% | -7.6% | 42% | -5.1% | -20311.3% | 379 | +16826.6% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 420 | +15201.9% | -71.5% | 24% | +1341.4% | -5021.7% | 527 | +12111.4% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 967 | +12746.7% | -13.2% | 26% | -7.0% | -4265.7% | 1190 | +10357.3% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 420 | +12435.3% | -5.5% | 35% | -5.6% | -7326.2% | 527 | +9909.2% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 420 | +12434.8% | -4.9% | 43% | -6.0% | -7326.7% | 527 | +9909.2% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 420 | +12432.0% | -4.9% | 43% | -8.9% | -7329.5% | 527 | +9906.0% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 420 | +12430.7% | -4.5% | 46% | -10.2% | -7330.8% | 527 | +9905.6% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 420 | +12428.6% | -6.9% | 27% | -13.5% | -7340.2% | 527 | +9903.5% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 967 | +10690.8% | -7.3% | 29% | -4.7% | -4823.0% | 1190 | +8688.3% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 851 | +9827.4% | -12.8% | 26% | -9.3% | -7124.4% | 1048 | +7979.2% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 851 | +7490.6% | -5.9% | 30% | -5.7% | -7488.0% | 1048 | +6083.0% |
| all+hold | every checked coin | hold 55 min | 967 | +6594.7% | -53.2% | 20% | +572.2% | -2202.5% | 1190 | +5356.1% |
| all+K | every checked coin | stop -50%, out at +60% | 967 | +5400.1% | -7.2% | 37% | -3.4% | -3192.1% | 1190 | +4388.2% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 967 | +5399.7% | -6.3% | 38% | -3.8% | -3192.6% | 1190 | +4387.7% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 967 | +5399.4% | -18.3% | 32% | -4.1% | -3192.8% | 1190 | +4387.2% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 967 | +5398.3% | -5.1% | 42% | -5.2% | -3193.9% | 1190 | +4387.0% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 851 | +2812.8% | -52.3% | 20% | -14.1% | -704.9% | 1048 | +2282.3% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 243 | +2308.1% | -60.1% | 23% | -29.4% | -2340.8% | 302 | +1858.3% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 851 | +1483.0% | -6.1% | 38% | -3.4% | -1481.8% | 1048 | +1204.3% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 851 | +1481.7% | -15.1% | 32% | -4.7% | -1483.1% | 1048 | +1202.8% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 851 | +1481.6% | -5.7% | 39% | -4.7% | -1483.1% | 1048 | +1202.7% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 851 | +1480.5% | -5.0% | 43% | -5.9% | -1484.3% | 1048 | +1202.2% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 114 | +13.8% | +6.2% | 53% | +6.5% | -3.7% | 124 | +12.0% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 114 | +12.5% | +25.6% | 60% | +5.0% | -2.7% | 124 | +14.1% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 326 | +5.9% | +19.8% | 58% | +3.2% | -1.8% | 410 | +4.4% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 326 | +5.4% | -4.7% | 48% | +1.8% | -4.4% | 410 | +3.7% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 243 | +4.4% | -4.5% | 46% | -2.2% | -9.3% | 302 | +3.0% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 313 | +3.9% | +7.9% | 52% | +0.9% | -4.3% | 379 | +3.2% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 114 | +3.3% | +16.8% | 66% | -0.7% | -5.6% | 124 | +4.5% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 114 | +3.1% | +9.9% | 58% | -0.9% | -5.1% | 124 | +4.2% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 244 | +2.6% | +4.5% | 51% | -1.3% | -6.6% | 265 | +2.6% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 243 | +2.2% | -5.1% | 37% | -5.2% | -12.9% | 302 | +0.7% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 244 | +1.4% | -16.7% | 43% | -3.1% | -9.7% | 265 | +0.2% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 326 | +0.3% | +12.2% | 57% | -1.1% | -4.5% | 410 | -0.9% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 313 | -0.1% | -15.9% | 43% | -3.0% | -9.5% | 379 | -0.9% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 326 | -0.7% | +17.8% | 62% | -2.1% | -5.9% | 410 | -0.9% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 243 | -0.7% | -4.6% | 44% | -7.1% | -13.3% | 302 | -2.5% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 313 | -1.5% | +0.6% | 51% | -3.0% | -6.4% | 379 | -2.0% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 243 | -1.8% | -0.7% | 49% | -8.2% | -14.6% | 302 | -2.8% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 244 | -2.1% | +3.1% | 51% | -4.4% | -8.0% | 265 | -3.1% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 313 | -2.5% | +11.2% | 57% | -4.0% | -7.8% | 379 | -2.5% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 244 | -2.8% | +13.3% | 57% | -5.1% | -9.0% | 265 | -2.8% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 114 | -4.6% | -6.9% | 37% | -11.9% | -17.1% | 124 | -3.9% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 326 | -5.1% | -15.4% | 41% | -11.5% | -17.2% | 410 | -4.7% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 114 | -5.7% | -11.4% | 43% | -15.1% | -22.6% | 124 | -5.6% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 313 | -8.4% | -11.2% | 32% | -12.2% | -16.1% | 379 | -8.6% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 244 | -8.8% | -11.6% | 34% | -12.8% | -16.9% | 265 | -9.5% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 326 | -11.0% | -9.6% | 35% | -14.0% | -18.1% | 410 | -9.9% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 243 | -11.5% | -5.7% | 28% | -14.3% | -18.6% | 302 | -11.3% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 244 | -14.4% | -70.4% | 25% | -30.7% | -42.5% | 265 | -14.7% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 326 | -17.3% | -88.7% | 26% | -31.8% | -41.2% | 410 | -20.2% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 114 | -21.6% | -86.6% | 24% | -54.0% | -75.4% | 124 | -23.4% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 313 | -22.6% | -74.9% | 23% | -36.0% | -45.5% | 379 | -16.9% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 33229 | -8.8% | -5.0% | 3% | 37110 | -8.8% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 4942 | -18.3% | -18.2% | 7% | 5490 | -18.2% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 1787 | -32.5% | -58.6% | 21% | 2091 | -30.9% |

## Reality check: paper M2 vs the lab

84 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -0.5% per trade, the lab's K simulation -2.8%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 84 | -0.5% | +21.0% | 50% |
| flow | 79 | +0.5% | +46.3% | 51% |
| busy | 83 | +0.1% | +46.3% | 51% |
| swap | 60 | +13.9% | +56.2% | 63% |
| swapflow | 57 | +16.0% | +56.2% | 65% |
| notdump | 83 | -1.2% | -4.4% | 49% |
| m2 | 78 | +1.2% | +49.8% | 51% |
| smart | 45 | -5.5% | -52.7% | 47% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
