# Strategy lab

Updated 2026-12-06 19:35 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 2382 checked coins scored (2353 forward), 77712 brand-new launches. Smart wallets known: 1353.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 2086 | +17403.7% | -55.9% | 19% | -13.9% | -17411.6% | 2113 | +17180.7% |
| all+hold | every checked coin | hold 55 min | 2353 | +15447.2% | -55.8% | 19% | -12.5% | -15418.3% | 2382 | +15258.7% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 570 | +83.1% | -73.9% | 24% | -13.8% | -90.8% | 570 | +83.1% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 836 | +50.1% | -83.4% | 23% | -20.0% | -69.4% | 844 | +49.2% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 570 | +10.3% | -8.9% | 40% | +3.6% | -1.2% | 570 | +10.3% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 570 | +6.6% | -26.6% | 45% | +5.0% | -0.4% | 570 | +6.6% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 570 | +3.3% | -11.9% | 36% | -0.5% | -4.7% | 570 | +3.3% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 837 | +2.0% | -13.3% | 36% | -2.5% | -6.6% | 845 | +1.8% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 433 | +1.9% | -39.8% | 43% | +0.3% | -6.0% | 522 | +0.7% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 570 | +0.5% | +55.0% | 54% | +0.1% | -4.7% | 570 | +0.5% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 836 | +0.0% | -40.8% | 43% | -1.1% | -5.7% | 844 | -0.2% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 2353 | -0.1% | -7.7% | 28% | -2.5% | -5.1% | 2382 | +0.1% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 433 | -0.4% | -25.9% | 38% | -7.1% | -12.2% | 522 | -1.9% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 433 | -0.5% | -13.2% | 34% | -5.6% | -9.7% | 522 | -4.6% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 433 | -0.8% | +55.0% | 54% | -1.2% | -6.7% | 522 | +0.2% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 836 | -1.2% | -31.5% | 37% | -5.4% | -10.2% | 844 | -1.2% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2086 | -1.4% | -6.3% | 28% | -3.3% | -5.9% | 2113 | -1.4% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 836 | -1.7% | +55.0% | 54% | -2.0% | -6.0% | 844 | -1.8% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 837 | -2.0% | -42.9% | 40% | -3.1% | -7.6% | 845 | -2.2% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 570 | -2.1% | +25.0% | 65% | -2.5% | -5.6% | 570 | -2.1% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 836 | -2.2% | -13.2% | 33% | -5.8% | -8.8% | 844 | -2.6% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 2353 | -2.7% | -13.1% | 25% | -4.5% | -6.7% | 2382 | -2.6% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 570 | -3.4% | +25.0% | 55% | -3.9% | -6.6% | 570 | -3.4% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 433 | -3.6% | +25.0% | 63% | -3.9% | -7.5% | 522 | -3.3% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 837 | -3.6% | +3.5% | 50% | -4.1% | -7.9% | 845 | -3.6% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 549 | -3.6% | -4.6% | 40% | -4.4% | -8.5% | 557 | -3.9% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 2086 | -4.1% | -12.8% | 25% | -5.8% | -8.1% | 2113 | -4.2% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 549 | -4.1% | -5.0% | 33% | -5.1% | -10.3% | 557 | -4.7% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 837 | -4.3% | +0.0% | 50% | -5.7% | -7.5% | 845 | -4.3% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 549 | -4.3% | -4.5% | 41% | -5.0% | -7.4% | 557 | -4.6% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 433 | -4.3% | +25.0% | 53% | -4.9% | -7.9% | 522 | -3.5% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 837 | -4.5% | +25.0% | 59% | -5.9% | -7.9% | 845 | -4.6% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 836 | -4.6% | +25.0% | 61% | -4.8% | -7.4% | 844 | -4.7% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 836 | -4.7% | +25.0% | 52% | -5.0% | -7.2% | 844 | -4.7% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 837 | -4.8% | -15.0% | 30% | -7.8% | -10.8% | 845 | -5.1% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 2086 | -5.7% | -17.8% | 32% | -6.6% | -8.9% | 2113 | -5.8% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 899 | -5.7% | -4.7% | 40% | -6.1% | -8.1% | 916 | -5.8% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 899 | -5.7% | -5.1% | 32% | -6.6% | -10.6% | 916 | -6.0% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 899 | -5.7% | -4.8% | 40% | -6.3% | -9.6% | 916 | -6.0% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 549 | -5.8% | -4.0% | 46% | -6.5% | -9.3% | 557 | -6.1% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 2353 | -6.1% | -22.0% | 32% | -6.9% | -9.1% | 2382 | -6.2% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 549 | -7.1% | -5.1% | 25% | -9.0% | -12.0% | 557 | -7.4% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 899 | -7.2% | -4.2% | 45% | -7.6% | -9.9% | 916 | -7.3% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 2086 | -7.6% | -5.3% | 39% | -8.4% | -10.2% | 2113 | -7.7% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 2086 | -7.7% | -5.1% | 40% | -8.8% | -9.7% | 2113 | -7.6% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 899 | -7.7% | -5.3% | 25% | -9.0% | -11.7% | 916 | -8.0% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 2353 | -7.8% | -5.3% | 40% | -8.8% | -9.7% | 2382 | -7.8% |
| all+K | every checked coin | stop -50%, out at +60% | 2353 | -7.9% | -5.6% | 39% | -8.7% | -10.4% | 2382 | -8.0% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 2086 | -8.8% | -4.8% | 46% | -9.9% | -10.9% | 2113 | -8.8% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 2353 | -9.0% | -4.9% | 46% | -10.0% | -11.0% | 2382 | -9.0% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 549 | -9.5% | -5.0% | 29% | -13.2% | -16.3% | 557 | -10.1% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 899 | -10.6% | -49.7% | 22% | -22.4% | -27.9% | 916 | -11.3% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 899 | -10.7% | -5.1% | 27% | -14.0% | -16.6% | 916 | -10.9% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 549 | -16.2% | -31.1% | 22% | -28.3% | -38.1% | 557 | -16.9% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 433 | -17.4% | -82.0% | 20% | -42.4% | -50.2% | 522 | -18.2% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 837 | -18.8% | -76.8% | 20% | -31.7% | -37.4% | 845 | -19.2% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 73831 | -8.6% | -5.0% | 4% | 77712 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 11388 | -17.6% | -17.9% | 7% | 11936 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 4043 | -29.7% | -56.2% | 22% | 4347 | -29.1% |

## Reality check: paper M2 vs the lab

289 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -5.2% per trade, the lab's K simulation -9.4%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 289 | -5.2% | -52.7% | 46% |
| flow | 276 | -5.4% | -52.7% | 46% |
| busy | 286 | -4.6% | -52.7% | 46% |
| swap | 163 | +5.2% | +55.6% | 55% |
| swapflow | 155 | +5.9% | +55.7% | 56% |
| notdump | 288 | -5.4% | -52.7% | 46% |
| m2 | 274 | -5.1% | -52.7% | 46% |
| smart | 143 | -2.4% | +8.8% | 50% |

## Reality check: paper S vs the lab

26 paper S trades on coins the lab also scored, same entry (within 30 s): paper got -14.0% per trade, the lab's K simulation -21.0%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 26 | -14.0% | -53.6% | 31% |
| busy | 21 | -17.0% | -53.6% | 29% |
| swap | 11 | +17.5% | +9.4% | 55% |
| notdump | 25 | -12.4% | -53.6% | 32% |
| smart | 26 | -14.0% | -53.6% | 31% |
| flow | 15 | -21.1% | -53.6% | 27% |
| swapflow | 5 | +17.1% | +9.4% | 60% |
| m2 | 14 | -29.1% | -53.9% | 21% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
