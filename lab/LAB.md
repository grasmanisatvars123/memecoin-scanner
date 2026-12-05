# Strategy lab

Updated 2026-12-05 03:13 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1558 checked coins scored (1335 forward), 49052 brand-new launches. Smart wallets known: 1099.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 590 | +2213354.2% | -6.0% | 28% | +1096.6% | -2172410.0% | 697 | +1873570.1% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 590 | +2195152.0% | -4.9% | 41% | +1102.9% | -2171533.9% | 697 | +1858162.4% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 590 | +2195151.8% | -5.5% | 33% | +1102.7% | -2171534.2% | 697 | +1858162.0% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 590 | +2195149.4% | -5.0% | 39% | +1100.3% | -2171536.5% | 697 | +1858159.5% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 590 | +2195148.7% | -4.7% | 44% | +1099.6% | -2171537.3% | 697 | +1858159.4% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 590 | +2194052.7% | -7.5% | 25% | -4.8% | -2172636.5% | 697 | +1857231.3% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1335 | +978189.2% | -7.3% | 28% | +486.0% | -961022.2% | 1558 | +838179.5% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1335 | +974978.1% | -14.0% | 25% | +943.4% | -955812.3% | 1558 | +835426.7% |
| all+K | every checked coin | stop -50%, out at +60% | 1335 | +970141.0% | -6.7% | 37% | +485.0% | -960627.5% | 1558 | +831282.6% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1335 | +970140.2% | -6.3% | 37% | +484.2% | -960628.4% | 1558 | +831281.8% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1335 | +970140.1% | -17.4% | 32% | +484.1% | -960628.5% | 1558 | +831281.5% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1335 | +970139.4% | -5.0% | 42% | +483.4% | -960629.2% | 1558 | +831281.4% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 341 | +18724.0% | -5.0% | 31% | -12.3% | -18623.6% | 400 | +15961.7% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 347 | +18374.0% | -9.4% | 40% | -7.0% | -18328.8% | 368 | +17324.2% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 448 | +14235.6% | -9.1% | 40% | -3.3% | -14202.0% | 514 | +12409.3% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 590 | +11651.0% | -74.7% | 24% | +1786.5% | -2843.4% | 697 | +9859.5% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1175 | +7114.0% | -13.3% | 25% | -10.2% | -5166.1% | 1372 | +6091.8% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1175 | +5968.1% | -6.3% | 29% | -4.5% | -4935.5% | 1372 | +5111.5% |
| all+hold | every checked coin | hold 55 min | 1335 | +5139.6% | -55.4% | 20% | +777.7% | -1274.0% | 1558 | +4401.9% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1175 | +2038.1% | -55.3% | 20% | -9.2% | -510.6% | 1372 | +1744.2% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 341 | +1665.6% | -60.1% | 23% | -24.6% | -1649.4% | 400 | +1420.8% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1175 | +1616.2% | -5.8% | 38% | -3.4% | -790.4% | 1372 | +1384.3% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1175 | +1614.9% | -5.7% | 37% | -4.8% | -791.7% | 1372 | +1382.7% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1175 | +1614.7% | -14.9% | 32% | -5.0% | -792.0% | 1372 | +1382.6% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1175 | +1614.3% | -5.0% | 42% | -5.4% | -792.4% | 1372 | +1382.5% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 341 | +32.2% | -4.6% | 43% | -4.3% | -31.6% | 400 | +27.0% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 341 | +31.7% | -5.0% | 36% | -4.9% | -32.3% | 400 | +26.2% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 341 | +28.2% | -4.6% | 42% | -8.3% | -35.4% | 400 | +22.7% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 341 | +27.7% | -3.0% | 47% | -8.9% | -36.0% | 400 | +22.6% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 188 | +6.8% | -4.9% | 49% | +2.3% | -6.0% | 198 | +6.0% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 188 | +6.4% | +17.1% | 57% | +1.8% | -4.6% | 198 | +7.7% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 188 | +2.6% | -10.5% | 43% | -9.2% | -15.7% | 198 | +2.3% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 341 | +2.5% | -5.5% | 26% | -13.3% | -26.2% | 400 | +0.6% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 454 | +2.2% | +14.4% | 54% | +0.2% | -4.3% | 538 | +1.6% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 448 | +1.7% | +0.3% | 50% | -0.6% | -4.9% | 514 | +1.6% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 188 | +0.8% | +15.8% | 63% | -1.6% | -6.1% | 198 | +1.7% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 347 | +0.4% | -0.3% | 50% | -2.4% | -7.0% | 368 | +0.5% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 454 | +0.2% | -14.3% | 44% | -2.4% | -7.8% | 538 | -0.3% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 188 | +0.1% | +6.9% | 55% | -2.4% | -6.5% | 198 | +0.9% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 347 | -0.9% | -24.1% | 42% | -4.0% | -9.7% | 368 | -1.6% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 448 | -1.0% | -16.7% | 42% | -3.3% | -8.7% | 514 | -1.5% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 448 | -1.8% | -1.2% | 49% | -3.2% | -6.0% | 514 | -2.1% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 454 | -1.8% | -90.4% | 25% | -29.0% | -37.1% | 538 | -6.5% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 454 | -2.1% | +4.8% | 53% | -3.2% | -6.2% | 538 | -2.7% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 347 | -2.3% | +11.3% | 57% | -3.9% | -7.5% | 368 | -2.3% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 448 | -2.3% | +9.9% | 56% | -3.7% | -6.9% | 514 | -2.4% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 454 | -2.3% | -17.0% | 40% | -9.0% | -13.7% | 538 | -2.4% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 454 | -2.4% | +14.4% | 59% | -3.4% | -6.7% | 538 | -2.3% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 347 | -2.9% | -2.8% | 49% | -4.5% | -7.7% | 368 | -3.5% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 188 | -5.3% | -88.1% | 22% | -52.9% | -73.2% | 198 | -7.3% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 188 | -7.7% | -13.4% | 34% | -12.9% | -17.8% | 198 | -7.1% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 347 | -8.1% | -15.3% | 33% | -11.0% | -15.0% | 368 | -8.6% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 448 | -8.9% | -13.2% | 30% | -11.6% | -15.3% | 514 | -8.9% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 347 | -11.0% | -73.3% | 23% | -33.6% | -41.7% | 368 | -11.4% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 454 | -11.6% | -14.0% | 32% | -14.1% | -17.8% | 538 | -10.6% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 448 | -17.4% | -78.4% | 21% | -38.1% | -47.4% | 514 | -13.8% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 45171 | -8.6% | -5.0% | 4% | 49052 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 6722 | -17.6% | -17.6% | 7% | 7270 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 2489 | -30.5% | -54.7% | 20% | 2793 | -29.5% |

## Reality check: paper M2 vs the lab

135 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -3.7% per trade, the lab's K simulation -8.1%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 135 | -3.7% | -52.7% | 47% |
| flow | 127 | -3.7% | -52.7% | 47% |
| busy | 134 | -3.3% | -52.7% | 48% |
| swap | 98 | +6.0% | +56.1% | 56% |
| swapflow | 93 | +7.2% | +56.1% | 57% |
| notdump | 134 | -4.1% | -52.7% | 47% |
| m2 | 126 | -3.3% | -52.7% | 48% |
| smart | 68 | -9.4% | -52.8% | 44% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
