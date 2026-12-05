# Strategy lab

Updated 2026-12-05 05:16 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1622 checked coins scored (1399 forward), 50596 brand-new launches. Smart wallets known: 1190.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 615 | +2123392.8% | -6.0% | 29% | +1064.2% | -2084235.9% | 722 | +1808706.3% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 615 | +2105927.2% | -4.9% | 41% | +1066.9% | -2083397.0% | 722 | +1793829.3% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 615 | +2105926.9% | -5.4% | 33% | +1066.6% | -2083397.4% | 722 | +1793828.8% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 615 | +2105924.8% | -5.0% | 39% | +1064.5% | -2083399.5% | 722 | +1793826.5% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 615 | +2105924.0% | -4.7% | 44% | +1063.7% | -2083400.2% | 722 | +1793826.4% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 615 | +2104872.4% | -7.1% | 25% | +4.3% | -2084454.8% | 722 | +1792930.3% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1399 | +933452.4% | -7.3% | 29% | +476.1% | -917078.3% | 1622 | +805117.7% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1399 | +930379.7% | -13.6% | 25% | +904.1% | -912115.1% | 1622 | +802466.3% |
| all+K | every checked coin | stop -50%, out at +60% | 1399 | +925764.2% | -6.5% | 38% | +466.9% | -916709.5% | 1622 | +798485.9% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1399 | +925763.3% | -6.3% | 37% | +466.0% | -916710.4% | 1622 | +798485.0% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1399 | +925763.2% | -16.1% | 32% | +465.9% | -916710.5% | 1622 | +798484.8% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1399 | +925762.7% | -5.0% | 42% | +465.4% | -916711.0% | 1622 | +798484.8% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 359 | +17791.1% | -5.0% | 32% | -7.5% | -17686.5% | 418 | +15279.4% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 375 | +17007.1% | -9.8% | 40% | -5.0% | -16958.9% | 396 | +16104.0% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 472 | +13516.7% | -8.8% | 40% | -0.5% | -13476.4% | 538 | +11860.1% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 615 | +11180.4% | -69.1% | 24% | +1716.5% | -2726.1% | 722 | +9520.6% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1226 | +6818.1% | -13.1% | 25% | -9.7% | -4951.4% | 1423 | +5873.6% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1226 | +5721.3% | -6.3% | 29% | -3.4% | -4728.9% | 1423 | +4929.6% |
| all+hold | every checked coin | hold 55 min | 1399 | +4906.2% | -55.2% | 20% | +743.8% | -1214.3% | 1622 | +4229.7% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1226 | +1955.8% | -54.9% | 21% | -6.4% | -487.0% | 1423 | +1683.7% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 359 | +1586.6% | -54.0% | 24% | -18.8% | -1562.3% | 418 | +1363.5% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1226 | +1549.2% | -5.9% | 38% | -3.1% | -757.4% | 1423 | +1334.8% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1226 | +1547.9% | -5.9% | 37% | -4.5% | -758.8% | 1423 | +1333.3% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1226 | +1547.8% | -13.9% | 32% | -4.5% | -758.9% | 1423 | +1333.2% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1226 | +1547.3% | -5.0% | 42% | -5.0% | -759.3% | 1423 | +1333.1% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 359 | +30.1% | -4.7% | 43% | -4.5% | -30.4% | 418 | +25.5% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 359 | +29.4% | -5.0% | 36% | -5.3% | -31.3% | 418 | +24.5% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 359 | +26.6% | -4.7% | 42% | -8.1% | -33.8% | 418 | +21.5% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 359 | +26.1% | -3.5% | 46% | -8.7% | -34.4% | 418 | +21.4% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 202 | +14.6% | -9.0% | 44% | -2.8% | -10.4% | 212 | +13.8% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 202 | +12.9% | -86.3% | 25% | -40.6% | -55.5% | 212 | +10.2% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 202 | +7.5% | -3.1% | 50% | +3.4% | -4.5% | 212 | +6.8% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 202 | +6.8% | +14.3% | 57% | +2.5% | -3.6% | 212 | +8.0% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 478 | +5.5% | -88.1% | 26% | -20.3% | -29.9% | 562 | -0.1% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 478 | +2.2% | +12.2% | 54% | +0.3% | -4.0% | 562 | +1.7% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 359 | +2.1% | -5.7% | 26% | -12.9% | -25.2% | 418 | +0.3% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 478 | +2.0% | -18.2% | 40% | -6.6% | -11.4% | 562 | +1.2% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 472 | +1.8% | +0.3% | 50% | -0.3% | -4.6% | 538 | +1.7% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 202 | +1.5% | +15.8% | 63% | -0.7% | -5.1% | 212 | +2.3% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 478 | +0.2% | -10.5% | 44% | -2.2% | -7.5% | 562 | -0.2% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 202 | +0.0% | +4.5% | 54% | -2.3% | -6.2% | 212 | +0.8% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 375 | -0.3% | -0.8% | 50% | -2.9% | -7.5% | 396 | -0.2% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 472 | -0.8% | -14.0% | 42% | -2.9% | -8.2% | 538 | -1.2% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 375 | -1.6% | -22.6% | 42% | -4.5% | -10.0% | 396 | -2.2% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 472 | -1.9% | -2.5% | 48% | -3.2% | -6.0% | 538 | -2.2% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 478 | -2.0% | +14.2% | 59% | -3.0% | -6.2% | 562 | -1.9% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 478 | -2.0% | +4.0% | 52% | -3.0% | -5.9% | 562 | -2.5% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 472 | -2.1% | +9.6% | 56% | -3.5% | -6.6% | 538 | -2.2% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 375 | -2.3% | +11.2% | 56% | -3.8% | -7.2% | 396 | -2.3% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 375 | -3.0% | -3.5% | 48% | -4.5% | -7.5% | 396 | -3.6% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 375 | -3.3% | -73.9% | 24% | -27.5% | -35.1% | 396 | -4.1% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 202 | -6.0% | -12.4% | 33% | -10.8% | -15.9% | 212 | -5.5% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 375 | -7.4% | -15.0% | 33% | -10.0% | -14.1% | 396 | -7.9% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 472 | -8.2% | -13.1% | 30% | -10.8% | -14.5% | 538 | -8.4% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 472 | -10.1% | -77.3% | 22% | -32.9% | -40.7% | 538 | -7.5% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 478 | -10.7% | -13.4% | 32% | -13.1% | -16.8% | 562 | -10.0% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 46715 | -8.6% | -5.0% | 4% | 50596 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 6979 | -17.5% | -17.7% | 7% | 7527 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 2556 | -30.0% | -50.1% | 20% | 2860 | -29.1% |

## Reality check: paper M2 vs the lab

142 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -2.4% per trade, the lab's K simulation -6.8%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 142 | -2.4% | -28.5% | 49% |
| flow | 134 | -2.3% | -28.5% | 48% |
| busy | 141 | -2.0% | -4.4% | 49% |
| swap | 100 | +5.8% | +56.1% | 56% |
| swapflow | 95 | +7.0% | +56.1% | 57% |
| notdump | 141 | -2.8% | -52.7% | 48% |
| m2 | 133 | -1.9% | -4.4% | 49% |
| smart | 73 | -6.5% | -52.7% | 47% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
