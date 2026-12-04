# Strategy lab

Updated 2026-12-04 09:25 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1064 checked coins scored (841 forward), 33625 brand-new launches. Smart wallets known: 782.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| swap+hold | already migrated (PumpSwap) | hold 55 min | 375 | +15519.1% | -78.8% | 24% | -15.5% | -6933.6% | 482 | +12069.7% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 375 | +13928.1% | -6.5% | 35% | -5.7% | -8199.8% | 482 | +10834.8% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 375 | +13926.8% | -5.0% | 43% | -7.0% | -8201.0% | 482 | +10834.2% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 375 | +13924.6% | -5.0% | 43% | -9.2% | -8203.2% | 482 | +10831.4% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 375 | +13923.0% | -4.6% | 46% | -10.8% | -8204.9% | 482 | +10831.0% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 375 | +13921.6% | -8.6% | 27% | -13.5% | -8214.4% | 482 | +10829.4% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 375 | +10555.4% | -7.5% | 30% | -17.2% | -10553.0% | 482 | +8210.9% |
| all+hold | every checked coin | hold 55 min | 841 | +6913.9% | -55.4% | 20% | -13.0% | -3111.9% | 1064 | +5461.8% |
| all+K | every checked coin | stop -50%, out at +60% | 841 | +6209.3% | -9.9% | 37% | -3.7% | -3669.0% | 1064 | +4907.9% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 841 | +6209.1% | -22.4% | 31% | -3.9% | -3669.2% | 1064 | +4907.4% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 841 | +6208.6% | -8.0% | 37% | -4.5% | -3669.7% | 1064 | +4907.2% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 841 | +6207.1% | -5.4% | 41% | -5.9% | -3671.2% | 1064 | +4906.6% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 841 | +6206.7% | -14.7% | 25% | -8.3% | -3675.2% | 1064 | +4905.0% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 841 | +4709.9% | -8.3% | 27% | -6.6% | -4709.2% | 1064 | +3723.8% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 736 | +2487.3% | -55.4% | 20% | -16.1% | -1280.0% | 933 | +1960.2% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 736 | +1714.6% | -7.2% | 38% | -4.0% | -1713.1% | 933 | +1352.7% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 736 | +1713.8% | -18.6% | 32% | -4.8% | -1713.9% | 933 | +1351.5% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 736 | +1713.0% | -6.9% | 38% | -5.6% | -1714.7% | 933 | +1350.9% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 736 | +1711.8% | -5.1% | 42% | -6.8% | -1715.9% | 933 | +1350.4% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 736 | +1707.6% | -13.9% | 26% | -10.4% | -1720.1% | 933 | +1346.0% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 83 | +11.6% | -5.9% | 48% | +1.6% | -9.3% | 93 | +9.5% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 83 | +8.0% | +14.3% | 55% | -2.0% | -10.4% | 93 | +10.6% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 283 | +4.8% | -6.1% | 47% | +0.7% | -5.8% | 367 | +3.0% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 283 | +4.6% | +19.1% | 57% | +1.4% | -3.8% | 367 | +3.2% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 210 | +4.2% | -4.6% | 47% | -3.5% | -11.5% | 269 | +2.6% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 210 | +2.6% | -5.3% | 38% | -6.0% | -14.5% | 269 | +0.8% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 266 | +1.8% | +0.5% | 51% | -1.7% | -7.0% | 332 | +1.5% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 202 | +0.9% | +0.1% | 50% | -4.0% | -9.6% | 223 | +1.0% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 210 | -0.1% | -4.7% | 45% | -7.5% | -14.5% | 269 | -2.2% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 202 | -0.4% | -36.3% | 41% | -5.8% | -12.9% | 223 | -1.6% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 83 | -1.3% | -8.4% | 35% | -11.3% | -17.1% | 93 | -0.7% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 210 | -1.7% | -0.4% | 50% | -9.1% | -16.3% | 269 | -2.8% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 283 | -1.8% | +10.3% | 56% | -3.0% | -6.7% | 367 | -2.7% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 266 | -1.9% | -21.8% | 41% | -5.4% | -12.2% | 332 | -2.5% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 83 | -2.3% | +4.5% | 54% | -4.2% | -10.3% | 93 | -0.3% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 83 | -2.3% | +15.8% | 63% | -4.4% | -11.2% | 93 | -0.1% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 283 | -3.2% | +16.6% | 60% | -4.4% | -8.5% | 367 | -2.8% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 266 | -3.4% | -11.1% | 40% | -8.1% | -13.7% | 332 | -0.2% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 736 | -3.6% | -7.3% | 28% | -7.5% | -10.5% | 933 | -2.3% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 202 | -4.1% | -2.1% | 49% | -6.8% | -10.5% | 223 | -5.0% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 266 | -4.5% | -3.4% | 48% | -5.9% | -9.3% | 332 | -4.4% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 202 | -4.9% | +9.9% | 55% | -7.7% | -11.8% | 223 | -4.7% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 283 | -5.0% | -20.2% | 40% | -12.4% | -18.4% | 367 | -4.5% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 202 | -5.0% | -13.4% | 39% | -10.9% | -16.7% | 223 | -6.7% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 266 | -5.6% | +8.0% | 55% | -7.0% | -11.0% | 332 | -5.1% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 83 | -7.1% | -23.9% | 40% | -20.1% | -27.9% | 93 | -6.7% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 266 | -8.5% | -12.8% | 30% | -12.9% | -17.0% | 332 | -8.7% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 202 | -8.6% | -14.5% | 33% | -13.4% | -17.8% | 223 | -9.4% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 202 | -10.2% | -73.3% | 25% | -29.8% | -43.8% | 223 | -10.9% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 283 | -10.2% | -10.8% | 34% | -13.7% | -18.0% | 367 | -9.1% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 210 | -12.2% | -6.3% | 28% | -15.5% | -20.1% | 269 | -11.9% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 83 | -12.4% | -88.3% | 22% | -57.1% | -85.8% | 93 | -15.8% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 210 | -12.4% | -5.9% | 33% | -17.2% | -22.3% | 269 | -10.5% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 283 | -13.0% | -91.7% | 26% | -29.8% | -40.4% | 367 | -17.3% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 266 | -19.8% | -77.3% | 22% | -35.6% | -46.5% | 332 | -13.8% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 210 | -21.6% | -85.9% | 22% | -33.6% | -42.8% | 269 | -15.6% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 29744 | -8.8% | -5.0% | 3% | 33625 | -8.8% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 4387 | -18.3% | -18.5% | 7% | 4935 | -18.2% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 1569 | -33.4% | -59.3% | 21% | 1873 | -31.4% |

## Reality check: paper M2 vs the lab

68 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -5.3% per trade, the lab's K simulation -5.3%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 68 | -5.3% | -52.8% | 46% |
| flow | 64 | -5.2% | -52.8% | 45% |
| busy | 67 | -4.5% | -52.7% | 46% |
| swap | 50 | +8.2% | +56.2% | 58% |
| swapflow | 47 | +10.4% | +56.2% | 60% |
| notdump | 67 | -6.1% | -52.8% | 45% |
| m2 | 63 | -4.4% | -52.7% | 46% |
| smart | 35 | -12.8% | -53.3% | 40% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
