# Strategy lab

Updated 2026-12-04 23:09 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1440 checked coins scored (1217 forward), 45125 brand-new launches. Smart wallets known: 999.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 531 | +2459283.7% | -6.2% | 30% | +1220.4% | -2413320.2% | 638 | +2046832.3% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 531 | +2439058.7% | -5.5% | 35% | +1227.1% | -2412352.7% | 638 | +2029999.3% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 531 | +2439058.3% | -4.9% | 42% | +1226.7% | -2412353.1% | 638 | +2029999.2% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 531 | +2439056.0% | -5.0% | 40% | +1224.3% | -2412355.5% | 638 | +2029996.4% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 531 | +2439054.9% | -4.7% | 45% | +1223.2% | -2412356.6% | 638 | +2029996.1% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 531 | +2437838.1% | -7.7% | 26% | -3.5% | -2413577.3% | 638 | +2028983.1% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1217 | +1073034.9% | -7.4% | 29% | +534.0% | -1054123.3% | 1440 | +906864.3% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1217 | +1069513.0% | -13.6% | 26% | +1036.4% | -1048407.9% | 1440 | +903886.4% |
| all+K | every checked coin | stop -50%, out at +60% | 1217 | +1064206.1% | -7.1% | 38% | +532.6% | -1053691.6% | 1440 | +899402.0% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1217 | +1064205.6% | -6.2% | 38% | +532.1% | -1053692.1% | 1440 | +899401.4% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1217 | +1064205.6% | -18.0% | 32% | +532.1% | -1053692.1% | 1440 | +899401.3% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1217 | +1064204.7% | -5.0% | 42% | +531.2% | -1053693.0% | 1440 | +899401.0% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 303 | +21073.1% | -5.2% | 33% | -12.9% | -20950.6% | 362 | +17638.0% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 310 | +20569.3% | -8.5% | 41% | -5.6% | -20507.1% | 331 | +19262.8% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 412 | +15479.8% | -9.1% | 40% | -3.2% | -15439.5% | 478 | +13344.2% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 531 | +12943.5% | -74.9% | 25% | +1984.0% | -3157.5% | 638 | +10769.5% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1071 | +7806.1% | -13.2% | 26% | -9.9% | -5665.7% | 1268 | +6592.6% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1071 | +6548.4% | -6.4% | 29% | -4.2% | -5413.4% | 1268 | +5531.4% |
| all+hold | every checked coin | hold 55 min | 1217 | +5638.0% | -54.0% | 20% | +853.4% | -1396.8% | 1440 | +4762.6% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1071 | +2235.4% | -54.0% | 21% | -10.8% | -560.6% | 1268 | +1886.6% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 303 | +1880.0% | -60.1% | 25% | -22.2% | -1850.0% | 362 | +1574.5% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1071 | +1773.5% | -6.1% | 38% | -3.5% | -866.7% | 1268 | +1498.0% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1071 | +1772.6% | -5.7% | 38% | -4.4% | -867.6% | 1268 | +1496.9% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1071 | +1772.4% | -15.3% | 32% | -4.6% | -867.8% | 1268 | +1496.7% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1071 | +1771.9% | -5.0% | 43% | -5.1% | -868.3% | 1268 | +1496.6% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 303 | +36.4% | -4.6% | 45% | -4.7% | -35.2% | 362 | +30.0% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 303 | +36.1% | -5.1% | 38% | -5.0% | -35.8% | 362 | +29.3% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 303 | +33.0% | -4.6% | 44% | -8.2% | -38.6% | 362 | +26.1% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 303 | +32.1% | -1.2% | 49% | -9.0% | -39.4% | 362 | +25.8% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 169 | +6.6% | -4.8% | 49% | +1.6% | -7.2% | 179 | +5.8% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 303 | +5.4% | -5.7% | 28% | -12.4% | -26.9% | 362 | +2.8% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 169 | +5.1% | +19.8% | 57% | -0.0% | -6.8% | 179 | +6.6% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 169 | +4.5% | -9.9% | 43% | -8.6% | -15.6% | 179 | +4.0% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 418 | +2.3% | +16.7% | 55% | +0.1% | -4.6% | 502 | +1.7% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 418 | +1.7% | -7.7% | 46% | -1.1% | -6.8% | 502 | +0.9% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 169 | +1.3% | -88.0% | 24% | -51.6% | -74.1% | 179 | -1.2% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 412 | +0.6% | -0.1% | 50% | -1.9% | -6.5% | 478 | +0.5% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 169 | +0.2% | +15.8% | 64% | -2.5% | -7.3% | 179 | +1.2% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 310 | +0.1% | -0.1% | 50% | -3.0% | -7.9% | 331 | +0.3% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 310 | -0.3% | -21.7% | 42% | -3.9% | -9.9% | 331 | -1.2% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 169 | -0.6% | +7.3% | 56% | -3.4% | -7.7% | 179 | +0.3% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 418 | -1.0% | -16.1% | 40% | -8.3% | -13.3% | 502 | -1.4% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 412 | -1.9% | -20.8% | 42% | -4.4% | -10.1% | 478 | -2.3% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 412 | -2.3% | -0.4% | 50% | -3.8% | -6.8% | 478 | -2.5% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 418 | -2.4% | +5.3% | 54% | -3.5% | -6.7% | 502 | -2.9% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 310 | -2.5% | +12.5% | 58% | -4.3% | -8.1% | 331 | -2.5% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 418 | -2.8% | +14.5% | 60% | -3.9% | -7.4% | 502 | -2.6% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 310 | -2.8% | +0.4% | 50% | -4.6% | -8.0% | 331 | -3.5% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 412 | -3.0% | +10.5% | 56% | -4.5% | -7.9% | 478 | -3.0% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 169 | -4.9% | -8.8% | 36% | -10.6% | -15.8% | 179 | -4.4% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 310 | -7.1% | -13.1% | 34% | -10.3% | -14.6% | 331 | -7.8% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 418 | -7.5% | -89.8% | 26% | -30.6% | -40.7% | 502 | -11.6% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 412 | -8.2% | -13.1% | 31% | -11.1% | -15.0% | 478 | -8.3% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 418 | -10.0% | -12.3% | 33% | -12.7% | -16.7% | 502 | -9.2% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 412 | -13.2% | -77.3% | 23% | -35.7% | -45.7% | 478 | -9.9% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 310 | -20.2% | -72.2% | 25% | -33.1% | -42.8% | 331 | -20.1% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 41244 | -8.7% | -5.0% | 4% | 45125 | -8.7% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 6077 | -17.9% | -17.9% | 7% | 6625 | -17.9% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 2311 | -31.1% | -55.6% | 20% | 2615 | -30.0% |

## Reality check: paper M2 vs the lab

121 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -6.2% per trade, the lab's K simulation -10.9%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 121 | -6.2% | -52.7% | 46% |
| flow | 114 | -5.9% | -52.7% | 46% |
| busy | 120 | -5.9% | -52.7% | 46% |
| swap | 89 | +4.1% | +56.1% | 55% |
| swapflow | 84 | +5.4% | +56.2% | 56% |
| notdump | 120 | -6.8% | -52.7% | 45% |
| m2 | 113 | -5.5% | -52.7% | 46% |
| smart | 62 | -11.9% | -52.8% | 42% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
