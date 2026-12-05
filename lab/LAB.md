# Strategy lab

Updated 2026-12-05 01:39 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1494 checked coins scored (1271 forward), 47133 brand-new launches. Smart wallets known: 1048.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 554 | +2357182.9% | -6.5% | 29% | +1168.9% | -2313314.7% | 661 | +1975610.8% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 554 | +2337798.0% | -5.5% | 34% | +1175.7% | -2312384.8% | 661 | +1959363.8% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 554 | +2337797.6% | -5.0% | 42% | +1175.3% | -2312385.2% | 661 | +1959363.7% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 554 | +2337795.3% | -5.0% | 40% | +1173.0% | -2312387.5% | 661 | +1959361.0% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 554 | +2337794.2% | -4.7% | 45% | +1171.9% | -2312388.6% | 661 | +1959360.6% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 554 | +2336627.7% | -7.8% | 26% | -3.9% | -2313558.8% | 661 | +1958382.6% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1271 | +1027445.4% | -7.5% | 29% | +510.9% | -1009374.1% | 1494 | +874085.8% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1271 | +1024072.9% | -13.6% | 26% | +991.8% | -1003901.6% | 1494 | +871215.4% |
| all+K | every checked coin | stop -50%, out at +60% | 1271 | +1018991.8% | -7.1% | 38% | +509.7% | -1008960.2% | 1494 | +866893.3% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1271 | +1018991.3% | -17.8% | 32% | +509.2% | -1008960.7% | 1494 | +866892.6% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1271 | +1018991.3% | -6.3% | 38% | +509.2% | -1008960.7% | 1494 | +866892.7% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1271 | +1018990.3% | -5.0% | 42% | +508.2% | -1008961.7% | 1494 | +866892.3% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 316 | +20206.0% | -5.3% | 33% | -12.5% | -20091.6% | 375 | +17026.4% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 326 | +19559.5% | -8.8% | 41% | -5.5% | -19504.0% | 347 | +18374.4% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 429 | +14866.6% | -9.0% | 40% | -3.0% | -14829.0% | 495 | +12886.0% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 554 | +12404.0% | -75.6% | 24% | +1899.1% | -3030.1% | 661 | +10393.0% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1119 | +7470.8% | -13.2% | 26% | -10.0% | -5423.5% | 1316 | +6351.7% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1119 | +6267.0% | -6.9% | 29% | -4.4% | -5181.9% | 1316 | +5329.3% |
| all+hold | every checked coin | hold 55 min | 1271 | +5397.4% | -54.0% | 20% | +816.0% | -1338.8% | 1494 | +4589.6% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1119 | +2138.5% | -54.0% | 21% | -11.3% | -537.6% | 1316 | +1817.0% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 316 | +1800.2% | -72.5% | 24% | -23.7% | -1776.6% | 375 | +1517.9% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1119 | +1697.3% | -5.9% | 38% | -3.4% | -829.7% | 1316 | +1443.3% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1119 | +1696.3% | -5.8% | 38% | -4.5% | -830.7% | 1316 | +1442.0% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1119 | +1696.2% | -15.1% | 32% | -4.6% | -830.8% | 1316 | +1442.0% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1119 | +1695.5% | -5.0% | 43% | -5.2% | -831.5% | 1316 | +1441.7% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 316 | +35.5% | -5.0% | 38% | -3.9% | -33.4% | 375 | +29.0% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 316 | +35.4% | -4.6% | 45% | -4.0% | -33.4% | 375 | +29.4% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 316 | +31.5% | -4.7% | 44% | -7.9% | -37.1% | 375 | +25.1% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 316 | +30.7% | -1.3% | 49% | -8.8% | -38.0% | 375 | +24.8% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 177 | +8.0% | +0.2% | 50% | +3.3% | -5.4% | 187 | +7.1% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 177 | +6.2% | +19.8% | 58% | +1.3% | -5.4% | 187 | +7.5% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 316 | +4.9% | -5.6% | 28% | -12.2% | -26.1% | 375 | +2.4% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 177 | +4.0% | -9.9% | 44% | -8.5% | -15.3% | 187 | +3.6% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 432 | +2.1% | +14.6% | 55% | +0.1% | -4.6% | 516 | +1.6% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 432 | +1.8% | -7.3% | 46% | -1.0% | -6.5% | 516 | +1.0% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 429 | +1.6% | +0.5% | 51% | -0.8% | -5.3% | 495 | +1.4% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 326 | +0.9% | +0.4% | 50% | -2.1% | -6.9% | 347 | +1.0% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 177 | +0.4% | +15.8% | 64% | -2.1% | -6.9% | 187 | +1.4% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 326 | +0.2% | -17.4% | 42% | -3.1% | -9.0% | 347 | -0.6% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 177 | -0.3% | +6.5% | 55% | -2.9% | -7.2% | 187 | +0.6% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 429 | -0.8% | -18.3% | 43% | -3.1% | -8.8% | 495 | -1.3% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 432 | -1.3% | -16.1% | 40% | -8.3% | -13.2% | 516 | -1.6% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 177 | -1.4% | -86.4% | 23% | -51.9% | -73.4% | 187 | -3.7% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 429 | -1.9% | -0.3% | 50% | -3.3% | -6.3% | 495 | -2.2% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 326 | -2.1% | +12.5% | 58% | -3.8% | -7.5% | 347 | -2.1% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 432 | -2.2% | +5.3% | 54% | -3.3% | -6.4% | 516 | -2.7% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 429 | -2.5% | +10.8% | 57% | -3.9% | -7.2% | 495 | -2.5% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 432 | -2.6% | +14.4% | 60% | -3.7% | -7.1% | 516 | -2.4% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 326 | -2.6% | +0.4% | 50% | -4.3% | -7.6% | 347 | -3.2% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 177 | -5.7% | -10.5% | 35% | -11.2% | -16.2% | 187 | -5.2% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 432 | -6.9% | -89.4% | 26% | -29.1% | -39.4% | 516 | -10.9% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 326 | -6.9% | -12.6% | 34% | -9.9% | -14.1% | 347 | -7.5% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 429 | -8.1% | -13.1% | 31% | -10.9% | -14.7% | 495 | -8.3% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 432 | -10.5% | -13.0% | 32% | -13.2% | -17.0% | 516 | -9.7% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 429 | -15.3% | -77.6% | 22% | -36.9% | -46.5% | 495 | -11.8% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 326 | -18.2% | -72.2% | 24% | -32.0% | -40.7% | 347 | -18.2% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 43252 | -8.6% | -5.0% | 4% | 47133 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 6363 | -17.7% | -17.8% | 7% | 6911 | -17.7% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 2381 | -30.9% | -55.4% | 20% | 2685 | -29.8% |

## Reality check: paper M2 vs the lab

127 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -4.3% per trade, the lab's K simulation -9.5%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 127 | -4.3% | -52.7% | 47% |
| flow | 119 | -4.3% | -52.7% | 47% |
| busy | 126 | -3.9% | -52.7% | 48% |
| swap | 91 | +5.3% | +56.1% | 56% |
| swapflow | 86 | +6.6% | +56.1% | 57% |
| notdump | 126 | -4.7% | -52.7% | 47% |
| m2 | 118 | -3.9% | -52.7% | 48% |
| smart | 65 | -8.8% | -52.7% | 45% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
