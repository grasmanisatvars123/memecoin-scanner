# Strategy lab

Updated 2026-12-04 21:00 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1386 checked coins scored (1163 forward), 43706 brand-new launches. Smart wallets known: 1009.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 508 | +2570628.5% | -6.2% | 30% | +1275.3% | -2522364.1% | 615 | +2123380.0% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 508 | +2549489.9% | -5.4% | 35% | +1284.4% | -2521353.5% | 615 | +2105919.1% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 508 | +2549489.8% | -4.9% | 43% | +1284.2% | -2521353.6% | 615 | +2105919.2% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 508 | +2549486.8% | -4.9% | 41% | +1281.2% | -2521356.6% | 615 | +2105916.0% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 508 | +2549485.8% | -4.6% | 46% | +1280.3% | -2521357.5% | 615 | +2105915.8% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 508 | +2548213.9% | -7.8% | 26% | -2.4% | -2522633.9% | 615 | +2104864.8% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1163 | +1122857.3% | -7.4% | 29% | +558.4% | -1103025.2% | 1386 | +942196.4% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1163 | +1119172.8% | -13.5% | 26% | +1085.2% | -1097043.5% | 1386 | +939103.2% |
| all+K | every checked coin | stop -50%, out at +60% | 1163 | +1113619.8% | -6.8% | 38% | +558.2% | -1102572.7% | 1386 | +934444.3% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1163 | +1113619.1% | -17.8% | 32% | +557.5% | -1102573.4% | 1386 | +934443.4% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1163 | +1113618.9% | -6.3% | 38% | +557.3% | -1102573.6% | 1386 | +934443.5% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1163 | +1113618.0% | -5.0% | 42% | +556.4% | -1102574.5% | 1386 | +934443.1% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 288 | +22167.5% | -5.2% | 34% | -14.2% | -22041.1% | 347 | +18397.8% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 297 | +21470.6% | -8.0% | 42% | -4.8% | -21400.7% | 318 | +20051.2% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 393 | +16225.8% | -9.0% | 41% | -4.4% | -16186.5% | 459 | +13894.5% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 508 | +13520.4% | -73.9% | 25% | +2065.2% | -3307.8% | 615 | +11164.7% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1023 | +8172.9% | -13.2% | 25% | -9.8% | -5930.6% | 1220 | +6852.4% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1023 | +6855.2% | -6.4% | 29% | -4.7% | -5667.5% | 1220 | +5748.7% |
| all+hold | every checked coin | hold 55 min | 1163 | +5896.1% | -54.0% | 21% | +889.5% | -1465.0% | 1386 | +4945.1% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1023 | +2336.3% | -54.0% | 21% | -15.2% | -590.6% | 1220 | +1957.6% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 288 | +1961.2% | -72.5% | 25% | -25.7% | -1962.6% | 347 | +1628.8% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1023 | +1857.5% | -5.9% | 38% | -2.9% | -906.5% | 1220 | +1557.6% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1023 | +1856.3% | -5.8% | 38% | -4.1% | -907.6% | 1220 | +1556.2% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1023 | +1856.1% | -15.1% | 32% | -4.2% | -907.8% | 1220 | +1556.1% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1023 | +1855.5% | -5.0% | 43% | -4.8% | -908.4% | 1220 | +1555.9% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 288 | +39.6% | -4.5% | 46% | -3.7% | -35.8% | 347 | +32.4% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 288 | +38.7% | -5.1% | 38% | -4.5% | -36.9% | 347 | +31.1% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 288 | +35.6% | -4.6% | 45% | -7.6% | -39.6% | 347 | +28.0% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 288 | +35.0% | -0.4% | 50% | -8.3% | -40.3% | 347 | +27.9% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 155 | +7.6% | -1.5% | 50% | +2.2% | -6.8% | 165 | +6.6% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 288 | +6.8% | -5.7% | 28% | -11.9% | -27.1% | 347 | +3.8% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 155 | +6.7% | +19.8% | 57% | +1.1% | -5.9% | 165 | +8.2% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 398 | +3.9% | +18.0% | 56% | +1.7% | -3.1% | 482 | +3.0% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 398 | +3.0% | -7.0% | 46% | +0.0% | -5.7% | 482 | +2.0% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 155 | +1.3% | +15.8% | 64% | -1.7% | -6.4% | 165 | +2.3% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 393 | +1.0% | +0.2% | 50% | -1.7% | -6.3% | 459 | +0.9% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 297 | +0.8% | +0.2% | 50% | -2.5% | -7.4% | 318 | +0.9% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 297 | +0.5% | -18.1% | 42% | -3.1% | -9.2% | 318 | -0.4% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 155 | +0.1% | +7.3% | 56% | -2.8% | -7.1% | 165 | +1.1% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 398 | -1.5% | +7.6% | 55% | -2.7% | -5.9% | 482 | -2.2% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 398 | -1.8% | +15.1% | 60% | -2.9% | -6.4% | 482 | -1.8% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 155 | -1.8% | -9.9% | 44% | -10.9% | -17.4% | 165 | -1.9% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 393 | -1.9% | -20.6% | 42% | -4.5% | -10.3% | 459 | -2.3% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 393 | -2.1% | -0.3% | 50% | -3.7% | -6.7% | 459 | -2.4% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 297 | -2.3% | +12.0% | 58% | -4.2% | -8.1% | 318 | -2.3% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 297 | -2.5% | +0.6% | 51% | -4.4% | -7.8% | 318 | -3.3% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 398 | -2.6% | -15.4% | 41% | -8.8% | -14.0% | 482 | -2.7% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 393 | -2.8% | +9.6% | 56% | -4.4% | -7.8% | 459 | -2.8% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 155 | -4.4% | -8.4% | 36% | -10.7% | -15.7% | 165 | -3.9% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 297 | -6.2% | -11.7% | 34% | -9.5% | -14.0% | 318 | -7.0% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 393 | -7.7% | -13.1% | 31% | -10.8% | -14.7% | 459 | -8.0% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 398 | -9.5% | -11.7% | 33% | -12.3% | -16.3% | 482 | -8.8% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 297 | -18.4% | -72.1% | 25% | -31.9% | -42.0% | 318 | -18.4% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 398 | -19.0% | -88.7% | 26% | -32.2% | -39.8% | 482 | -21.2% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 393 | -24.3% | -76.2% | 23% | -35.4% | -43.4% | 459 | -19.3% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 155 | -27.1% | -87.0% | 24% | -51.1% | -67.5% | 165 | -28.1% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 39825 | -8.7% | -5.0% | 4% | 43706 | -8.7% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 5873 | -17.9% | -17.9% | 7% | 6421 | -17.8% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 2258 | -31.0% | -55.5% | 20% | 2562 | -29.8% |

## Reality check: paper M2 vs the lab

111 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -4.5% per trade, the lab's K simulation -8.0%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 111 | -4.5% | -52.7% | 47% |
| flow | 104 | -4.0% | -52.7% | 47% |
| busy | 110 | -4.1% | -52.7% | 47% |
| swap | 81 | +6.3% | +56.2% | 57% |
| swapflow | 76 | +7.8% | +56.2% | 58% |
| notdump | 110 | -5.0% | -52.7% | 46% |
| m2 | 103 | -3.5% | -52.7% | 48% |
| smart | 59 | -9.0% | -52.7% | 44% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
