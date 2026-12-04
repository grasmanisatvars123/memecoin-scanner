# Strategy lab

Updated 2026-12-04 13:33 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1147 checked coins scored (924 forward), 35930 brand-new launches. Smart wallets known: 779.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 228 | +27964.6% | -12.3% | 40% | -9.1% | -27852.4% | 249 | +25604.2% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 230 | +27713.2% | -5.5% | 33% | -16.9% | -27619.5% | 289 | +22054.8% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 402 | +25708.4% | -7.1% | 30% | -16.6% | -11558.0% | 509 | +20302.9% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 299 | +21324.8% | -9.8% | 41% | -6.5% | -21260.3% | 365 | +17471.1% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 402 | +15881.8% | -77.2% | 23% | +1401.2% | -5244.8% | 509 | +12539.1% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 924 | +13340.1% | -14.1% | 25% | -7.1% | -4463.0% | 1147 | +10745.7% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 402 | +12991.4% | -5.9% | 35% | -6.5% | -7653.2% | 509 | +10259.1% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 402 | +12991.2% | -5.0% | 43% | -6.8% | -7653.4% | 509 | +10259.3% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 402 | +12988.5% | -5.0% | 42% | -9.5% | -7656.1% | 509 | +10256.2% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 402 | +12987.2% | -4.6% | 46% | -10.8% | -7657.4% | 509 | +10255.8% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 402 | +12985.4% | -7.6% | 27% | -13.8% | -7666.8% | 509 | +10254.0% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 924 | +11187.9% | -7.7% | 28% | -5.3% | -5047.1% | 1147 | +9013.7% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 810 | +10325.1% | -13.3% | 26% | -9.5% | -7484.1% | 1007 | +8304.2% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 810 | +7869.2% | -6.9% | 29% | -6.5% | -7867.1% | 1007 | +6330.2% |
| all+hold | every checked coin | hold 55 min | 924 | +6902.8% | -53.9% | 20% | +600.1% | -2303.3% | 1147 | +5557.9% |
| all+K | every checked coin | stop -50%, out at +60% | 924 | +5651.3% | -8.3% | 37% | -3.6% | -3340.4% | 1147 | +4552.6% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 924 | +5650.8% | -6.9% | 37% | -4.2% | -3341.0% | 1147 | +4552.0% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 924 | +5650.6% | -20.6% | 31% | -4.4% | -3341.2% | 1147 | +4551.6% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 924 | +5649.4% | -5.3% | 41% | -5.6% | -3342.4% | 1147 | +4551.3% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 810 | +2956.3% | -53.9% | 20% | -13.6% | -739.1% | 1007 | +2376.2% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 230 | +2438.0% | -77.7% | 22% | -31.7% | -2473.2% | 289 | +1941.4% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 810 | +1557.9% | -6.4% | 38% | -3.7% | -1556.8% | 1007 | +1253.2% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 810 | +1556.5% | -6.2% | 38% | -5.1% | -1558.3% | 1007 | +1251.6% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 810 | +1556.5% | -16.6% | 32% | -5.1% | -1558.3% | 1007 | +1251.6% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 810 | +1555.3% | -5.0% | 42% | -6.3% | -1559.5% | 1007 | +1251.0% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 105 | +12.6% | +23.6% | 60% | +4.4% | -3.5% | 115 | +14.3% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 105 | +12.2% | +4.4% | 51% | +4.3% | -6.1% | 115 | +10.5% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 309 | +6.0% | +19.8% | 58% | +3.2% | -2.0% | 393 | +4.5% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 309 | +4.7% | -5.9% | 48% | +0.8% | -5.5% | 393 | +3.0% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 230 | +4.2% | -4.6% | 46% | -2.9% | -10.2% | 289 | +2.8% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 299 | +3.4% | +4.5% | 52% | +0.3% | -4.9% | 365 | +2.8% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 105 | +3.1% | +15.8% | 66% | -1.2% | -6.0% | 115 | +4.5% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 228 | +3.0% | +4.7% | 52% | -1.2% | -6.6% | 249 | +3.0% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 105 | +2.9% | +8.0% | 57% | -1.5% | -5.7% | 115 | +4.0% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 230 | +1.8% | -5.1% | 37% | -6.1% | -14.1% | 289 | +0.2% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 228 | +1.0% | -21.7% | 42% | -3.8% | -10.6% | 249 | -0.3% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 309 | -0.1% | +10.8% | 57% | -1.6% | -5.0% | 393 | -1.2% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 230 | -0.6% | -4.7% | 44% | -7.3% | -13.8% | 289 | -2.4% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 299 | -1.0% | -19.0% | 43% | -4.1% | -10.7% | 365 | -1.7% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 309 | -1.2% | +16.6% | 62% | -2.7% | -6.5% | 393 | -1.3% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 230 | -1.8% | -2.1% | 49% | -8.5% | -15.2% | 289 | -2.8% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 299 | -2.3% | +0.1% | 50% | -3.9% | -7.2% | 365 | -2.6% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 228 | -2.4% | +0.5% | 50% | -4.8% | -8.4% | 249 | -3.3% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 228 | -2.9% | +11.0% | 57% | -5.4% | -9.4% | 249 | -2.9% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 299 | -3.2% | +10.8% | 56% | -4.8% | -8.6% | 365 | -3.2% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 105 | -5.2% | -8.4% | 36% | -13.1% | -18.5% | 115 | -4.4% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 309 | -6.1% | -21.8% | 40% | -12.8% | -18.7% | 393 | -5.4% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 105 | -7.2% | -18.3% | 42% | -17.4% | -25.3% | 115 | -6.9% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 228 | -8.9% | -13.5% | 33% | -13.2% | -17.4% | 249 | -9.6% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 299 | -9.1% | -12.6% | 31% | -13.1% | -17.1% | 365 | -9.2% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 309 | -11.4% | -11.0% | 34% | -14.6% | -18.8% | 393 | -10.2% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 230 | -11.6% | -5.9% | 27% | -14.6% | -19.0% | 289 | -11.5% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 228 | -13.8% | -72.2% | 25% | -31.3% | -43.8% | 249 | -14.2% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 309 | -17.4% | -90.9% | 26% | -32.7% | -42.5% | 393 | -20.4% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 299 | -22.6% | -77.0% | 22% | -36.6% | -46.5% | 365 | -16.6% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 105 | -22.6% | -88.0% | 22% | -57.9% | -80.9% | 115 | -24.5% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 32049 | -8.8% | -5.0% | 3% | 35930 | -8.8% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 4750 | -18.3% | -18.4% | 7% | 5298 | -18.3% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 1714 | -32.8% | -58.7% | 21% | 2018 | -31.1% |

## Reality check: paper M2 vs the lab

78 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -3.4% per trade, the lab's K simulation -4.9%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 78 | -3.4% | -52.7% | 47% |
| flow | 74 | -3.2% | -52.7% | 47% |
| busy | 77 | -2.8% | -52.7% | 48% |
| swap | 56 | +10.9% | +56.2% | 61% |
| swapflow | 53 | +13.0% | +56.2% | 62% |
| notdump | 77 | -4.2% | -52.7% | 47% |
| m2 | 73 | -2.6% | -52.7% | 48% |
| smart | 41 | -8.8% | -52.9% | 44% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
