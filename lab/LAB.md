# Strategy lab

Updated 2026-12-04 11:11 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1091 checked coins scored (868 forward), 34427 brand-new launches. Smart wallets known: 797.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 212 | +30075.0% | -13.4% | 39% | -9.9% | -29944.6% | 233 | +27362.4% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 217 | +29374.5% | -5.9% | 33% | -17.0% | -29265.5% | 276 | +23094.4% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 385 | +26844.5% | -7.3% | 30% | -16.4% | -12063.4% | 492 | +21005.1% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 279 | +22852.7% | -11.0% | 40% | -7.8% | -22779.6% | 345 | +18483.3% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 385 | +15114.6% | -78.7% | 23% | -16.5% | -6756.4% | 492 | +11823.2% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 868 | +14201.7% | -14.4% | 26% | -6.6% | -4748.5% | 1091 | +11298.1% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 385 | +13565.6% | -5.9% | 35% | -6.3% | -7988.7% | 492 | +10614.0% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 385 | +13564.4% | -5.0% | 43% | -7.5% | -7989.9% | 492 | +10613.4% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 385 | +13562.5% | -4.9% | 42% | -9.4% | -7991.8% | 492 | +10610.9% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 385 | +13560.9% | -4.7% | 46% | -11.0% | -7993.4% | 492 | +10610.4% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 385 | +13559.6% | -8.1% | 27% | -13.7% | -8002.7% | 492 | +10608.9% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 868 | +11909.8% | -8.2% | 28% | -5.5% | -5371.4% | 1091 | +9476.5% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 762 | +10976.4% | -13.6% | 26% | -9.1% | -7953.6% | 959 | +8720.6% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 762 | +8364.9% | -7.2% | 29% | -6.9% | -8362.0% | 959 | +6647.1% |
| all+hold | every checked coin | hold 55 min | 868 | +6697.9% | -54.9% | 20% | -13.5% | -3016.4% | 1091 | +5325.9% |
| all+K | every checked coin | stop -50%, out at +60% | 868 | +6015.8% | -9.5% | 37% | -3.9% | -3555.5% | 1091 | +4786.2% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 868 | +6015.3% | -22.0% | 31% | -4.4% | -3556.0% | 1091 | +4785.4% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 868 | +6015.2% | -7.5% | 37% | -4.6% | -3556.1% | 1091 | +4785.5% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 868 | +6013.8% | -5.3% | 42% | -6.0% | -3557.6% | 1091 | +4784.9% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 762 | +2401.5% | -54.9% | 20% | -16.6% | -1237.5% | 959 | +1906.3% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 762 | +1655.8% | -7.0% | 38% | -4.2% | -1655.1% | 959 | +1315.8% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 762 | +1654.6% | -18.2% | 32% | -5.3% | -1656.2% | 959 | +1314.3% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 762 | +1654.3% | -6.6% | 38% | -5.7% | -1656.5% | 959 | +1314.0% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 762 | +1653.1% | -5.1% | 42% | -6.9% | -1657.7% | 959 | +1313.5% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 89 | +8.0% | -13.8% | 47% | -1.4% | -12.1% | 99 | +6.4% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 89 | +6.6% | +14.3% | 55% | -2.8% | -11.1% | 99 | +9.2% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 289 | +4.2% | +19.1% | 57% | +1.1% | -4.1% | 373 | +2.9% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 289 | +3.8% | -6.3% | 47% | -0.3% | -6.6% | 373 | +2.3% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 217 | +3.4% | -4.7% | 46% | -4.1% | -11.9% | 276 | +2.0% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 217 | +1.7% | -5.3% | 37% | -6.7% | -15.0% | 276 | +0.1% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 279 | +1.5% | +0.4% | 50% | -1.8% | -7.0% | 345 | +1.3% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 212 | +1.3% | +0.1% | 50% | -3.3% | -8.9% | 233 | +1.4% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 217 | -0.5% | -4.7% | 45% | -7.6% | -14.4% | 276 | -2.4% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 212 | -0.9% | -35.6% | 41% | -6.1% | -13.0% | 233 | -2.1% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 289 | -1.8% | +10.8% | 56% | -2.9% | -6.7% | 373 | -2.6% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 217 | -2.1% | -0.4% | 49% | -9.2% | -16.3% | 276 | -3.1% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 89 | -2.1% | +4.9% | 55% | -4.1% | -10.1% | 99 | -0.3% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 89 | -2.4% | +15.8% | 63% | -4.5% | -11.1% | 99 | -0.2% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 279 | -2.6% | -22.6% | 41% | -6.0% | -12.6% | 345 | -3.0% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 89 | -2.8% | -8.4% | 35% | -12.2% | -17.9% | 99 | -2.1% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 289 | -3.1% | +16.6% | 61% | -4.4% | -8.5% | 373 | -2.8% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 212 | -3.8% | -2.1% | 49% | -6.4% | -10.1% | 233 | -4.7% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 279 | -4.1% | -1.3% | 49% | -5.4% | -8.9% | 345 | -4.1% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 212 | -4.8% | +9.9% | 55% | -7.4% | -11.5% | 233 | -4.6% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 279 | -5.3% | +10.3% | 55% | -6.7% | -10.6% | 345 | -4.8% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 289 | -6.2% | -22.4% | 39% | -13.5% | -19.5% | 373 | -5.5% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 279 | -8.2% | -12.6% | 30% | -12.4% | -16.5% | 345 | -8.4% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 212 | -8.4% | -14.5% | 33% | -13.0% | -17.4% | 233 | -9.2% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 289 | -10.5% | -10.8% | 34% | -13.9% | -18.2% | 373 | -9.4% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 89 | -11.0% | -26.7% | 38% | -23.3% | -30.8% | 99 | -10.3% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 212 | -11.2% | -72.4% | 25% | -29.9% | -43.3% | 233 | -11.8% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 217 | -12.1% | -6.1% | 28% | -15.3% | -19.9% | 276 | -11.8% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 289 | -14.2% | -91.0% | 26% | -30.6% | -41.0% | 373 | -18.2% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 89 | -16.3% | -88.2% | 21% | -58.0% | -84.8% | 99 | -19.1% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 279 | -21.2% | -77.0% | 22% | -36.3% | -46.7% | 345 | -15.2% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 217 | -22.5% | -84.1% | 22% | -34.0% | -43.0% | 276 | -16.4% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 30546 | -8.8% | -5.0% | 3% | 34427 | -8.8% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 4523 | -18.3% | -18.5% | 7% | 5071 | -18.2% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 1625 | -32.7% | -58.8% | 21% | 1929 | -31.0% |

## Reality check: paper M2 vs the lab

72 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -5.3% per trade, the lab's K simulation -5.5%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 72 | -5.3% | -52.8% | 46% |
| flow | 68 | -5.2% | -52.8% | 46% |
| busy | 71 | -4.6% | -52.7% | 46% |
| swap | 53 | +8.3% | +56.2% | 58% |
| swapflow | 50 | +10.4% | +56.2% | 60% |
| notdump | 71 | -6.1% | -52.8% | 45% |
| m2 | 67 | -4.5% | -52.7% | 46% |
| smart | 39 | -12.1% | -53.3% | 41% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
