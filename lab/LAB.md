# Strategy lab

Updated 2026-12-11 23:31 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 5155 checked coins scored (5126 forward), 126615 brand-new launches. Smart wallets known: 2427.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 1787 | +170334.5% | -75.1% | 20% | -23.0% | -170273.9% | 1795 | +169575.1% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 4539 | +82318.5% | -57.9% | 18% | +11.9% | -53518.9% | 4566 | +81831.4% |
| all+hold | every checked coin | hold 55 min | 5126 | +72899.0% | -57.5% | 18% | +17.8% | -47385.3% | 5155 | +72488.7% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 1458 | +26.0% | -74.4% | 21% | -12.9% | -42.8% | 1458 | +26.0% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1458 | +13.3% | -12.1% | 39% | +10.0% | +5.7% | 1458 | +13.3% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 1735 | +11.6% | -82.2% | 22% | -22.6% | -46.6% | 1743 | +11.3% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1787 | +4.3% | -13.6% | 35% | +0.6% | -2.5% | 1795 | +4.2% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 975 | +3.2% | -19.9% | 39% | -0.6% | -4.7% | 1064 | +2.2% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 1458 | +3.1% | -15.9% | 34% | -0.9% | -3.8% | 1458 | +3.1% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 1458 | +2.5% | -37.3% | 43% | +1.5% | -1.9% | 1458 | +2.5% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1735 | +1.7% | -26.8% | 37% | -0.8% | -4.6% | 1743 | +1.7% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 5126 | +1.0% | -7.5% | 28% | -0.5% | -2.5% | 5155 | +1.1% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 975 | +0.4% | -42.2% | 43% | -0.3% | -4.8% | 1064 | -0.1% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 4539 | -0.5% | -6.6% | 28% | -2.0% | -3.8% | 4566 | -0.5% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 1787 | -1.4% | -44.3% | 40% | -3.7% | -6.8% | 1795 | -1.5% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 1735 | -2.4% | -44.0% | 41% | -2.9% | -6.2% | 1743 | -2.5% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 1458 | -2.5% | +37.5% | 52% | -3.1% | -5.8% | 1458 | -2.5% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 975 | -3.2% | +43.3% | 52% | -3.5% | -7.2% | 1064 | -2.5% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 1458 | -3.3% | +25.0% | 54% | -4.1% | -5.5% | 1458 | -3.3% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 1787 | -3.7% | -16.9% | 30% | -6.9% | -9.1% | 1795 | -3.8% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 975 | -3.7% | +25.0% | 62% | -4.0% | -6.3% | 1064 | -3.6% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 1458 | -3.8% | +25.0% | 62% | -4.4% | -6.1% | 1458 | -3.8% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 975 | -4.0% | +25.0% | 53% | -4.4% | -6.3% | 1064 | -3.6% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 975 | -4.0% | -15.5% | 33% | -6.4% | -9.6% | 1064 | -5.8% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 1735 | -4.3% | +11.5% | 51% | -4.5% | -7.3% | 1743 | -4.3% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 5126 | -4.3% | -14.8% | 25% | -5.5% | -7.2% | 5155 | -4.3% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 1735 | -4.4% | +20.7% | 52% | -4.8% | -6.2% | 1743 | -4.4% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 1735 | -4.8% | -15.4% | 32% | -6.5% | -8.9% | 1743 | -5.0% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 1122 | -5.3% | -5.0% | 28% | -8.4% | -10.8% | 1130 | -5.6% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 1735 | -5.3% | +25.0% | 60% | -5.5% | -7.3% | 1743 | -5.3% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 1787 | -5.5% | -1.5% | 49% | -6.2% | -7.5% | 1795 | -5.5% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 4539 | -5.9% | -14.8% | 25% | -7.2% | -8.8% | 4566 | -5.9% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 1787 | -6.3% | -4.8% | 48% | -6.6% | -9.2% | 1795 | -6.3% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 1787 | -6.5% | +25.0% | 57% | -7.1% | -8.6% | 1795 | -6.5% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 1122 | -6.6% | -5.0% | 32% | -7.1% | -10.9% | 1130 | -6.8% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 1122 | -6.7% | -4.7% | 38% | -7.1% | -8.9% | 1130 | -6.8% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 4539 | -6.9% | -23.6% | 31% | -8.0% | -9.6% | 4566 | -7.0% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 1861 | -7.1% | -4.9% | 39% | -7.3% | -8.7% | 1878 | -7.1% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 5126 | -7.3% | -27.1% | 31% | -8.3% | -9.8% | 5155 | -7.4% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 1122 | -7.5% | -4.8% | 38% | -7.9% | -10.9% | 1130 | -7.6% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 1861 | -7.6% | -5.0% | 27% | -10.0% | -12.1% | 1878 | -7.8% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 1122 | -7.7% | -4.3% | 43% | -8.0% | -10.1% | 1130 | -7.8% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 1861 | -8.3% | -4.4% | 44% | -8.6% | -10.2% | 1878 | -8.4% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 5126 | -8.5% | -5.4% | 40% | -9.0% | -9.7% | 5155 | -8.5% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 1861 | -8.7% | -5.0% | 38% | -9.0% | -11.4% | 1878 | -8.8% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 4539 | -8.7% | -5.3% | 40% | -9.2% | -10.0% | 4566 | -8.7% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 1861 | -8.8% | -5.2% | 30% | -9.3% | -12.1% | 1878 | -8.9% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 4539 | -9.6% | -5.9% | 38% | -10.1% | -11.4% | 4566 | -9.7% |
| all+K | every checked coin | stop -50%, out at +60% | 5126 | -9.8% | -6.8% | 38% | -10.2% | -11.5% | 5155 | -9.8% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 1122 | -9.9% | -5.4% | 23% | -11.6% | -14.0% | 1130 | -10.1% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 5126 | -10.1% | -5.0% | 45% | -10.5% | -11.3% | 5155 | -10.1% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 4539 | -10.2% | -4.9% | 45% | -10.7% | -11.5% | 4566 | -10.1% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 1861 | -10.5% | -5.7% | 24% | -11.6% | -13.6% | 1878 | -10.7% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 1122 | -16.1% | -27.5% | 22% | -23.2% | -28.3% | 1130 | -16.5% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 1861 | -16.2% | -52.7% | 21% | -22.4% | -25.8% | 1878 | -16.4% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 975 | -18.9% | -79.2% | 21% | -32.2% | -37.6% | 1064 | -19.2% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 126615 | -8.6% | -5.0% | 4% | 126615 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 19738 | -18.3% | -18.4% | 7% | 19738 | -18.3% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 6458 | -29.8% | -57.2% | 23% | 6458 | -29.8% |

## Reality check: paper S vs the lab

196 paper S trades on coins the lab also scored, same entry (within 30 s): paper got -18.8% per trade, the lab's K simulation -18.9%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 196 | -18.8% | -53.7% | 28% |
| busy | 138 | -15.8% | -53.7% | 31% |
| swap | 96 | -18.7% | -53.8% | 30% |
| notdump | 171 | -16.9% | -53.7% | 30% |
| smart | 185 | -17.8% | -53.7% | 29% |
| flow | 104 | -12.0% | -53.7% | 33% |
| swapflow | 45 | -11.3% | -53.9% | 36% |
| m2 | 79 | -10.8% | -53.7% | 34% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
