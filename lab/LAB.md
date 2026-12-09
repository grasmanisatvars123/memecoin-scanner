# Strategy lab

Updated 2026-12-09 04:49 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 3814 checked coins scored (3785 forward), 125432 brand-new launches. Smart wallets known: 2006.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 1341 | +226990.1% | -76.0% | 20% | -26.2% | -226858.2% | 1349 | +225643.6% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 3350 | +101729.1% | -56.1% | 19% | -5.5% | -81268.7% | 3377 | +100915.4% |
| all+hold | every checked coin | hold 55 min | 3785 | +90048.2% | -55.8% | 18% | +5.7% | -71921.6% | 3814 | +89363.3% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 1080 | +36.3% | -74.8% | 21% | -16.3% | -56.2% | 1080 | +36.3% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 1333 | +24.7% | -83.1% | 22% | -19.7% | -50.8% | 1341 | +24.3% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1080 | +12.0% | -10.6% | 39% | +8.1% | +3.6% | 1080 | +12.0% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1341 | +3.8% | -13.0% | 36% | -0.9% | -4.3% | 1349 | +3.6% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 1080 | +3.1% | -33.9% | 43% | +1.9% | -2.0% | 1080 | +3.1% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1333 | +2.6% | -26.0% | 38% | -0.3% | -4.7% | 1341 | +2.6% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 3785 | +2.1% | -7.2% | 28% | +0.1% | -2.2% | 3814 | +2.2% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 1080 | +2.0% | -15.4% | 34% | -1.5% | -4.7% | 1080 | +2.0% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 728 | +1.7% | -19.3% | 40% | -2.3% | -6.8% | 817 | +0.5% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 728 | +0.8% | -41.0% | 43% | -0.2% | -5.3% | 817 | +0.1% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 3350 | +0.1% | -6.3% | 28% | -1.8% | -3.9% | 3377 | +0.2% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 1341 | -0.2% | -42.9% | 40% | -3.4% | -7.0% | 1349 | -0.4% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 1333 | -0.6% | -41.3% | 42% | -1.3% | -5.1% | 1341 | -0.7% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 1080 | -2.6% | +35.6% | 51% | -3.4% | -6.5% | 1080 | -2.6% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 728 | -2.8% | -14.0% | 34% | -5.9% | -9.5% | 817 | -5.2% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 3785 | -3.1% | -13.4% | 26% | -4.3% | -6.3% | 3814 | -3.1% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 728 | -3.5% | +25.0% | 62% | -3.8% | -6.5% | 817 | -3.3% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 1080 | -3.6% | +25.0% | 62% | -4.4% | -6.4% | 1080 | -3.6% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 1333 | -3.6% | -14.1% | 33% | -5.9% | -8.5% | 1341 | -3.9% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 1080 | -3.7% | +25.0% | 54% | -4.7% | -6.4% | 1080 | -3.7% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 728 | -3.8% | +30.5% | 52% | -4.2% | -8.4% | 817 | -2.9% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 1333 | -4.0% | +17.6% | 52% | -4.2% | -7.4% | 1341 | -4.0% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 728 | -4.0% | +25.0% | 54% | -4.4% | -6.8% | 817 | -3.5% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 1333 | -4.3% | +25.0% | 53% | -4.8% | -6.5% | 1341 | -4.4% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 1333 | -4.7% | +25.0% | 61% | -5.0% | -7.0% | 1341 | -4.8% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 3350 | -4.8% | -13.4% | 26% | -5.9% | -7.9% | 3377 | -4.8% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 1341 | -4.8% | +1.3% | 50% | -5.6% | -7.1% | 1349 | -4.8% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 1341 | -4.9% | -16.4% | 30% | -7.5% | -9.9% | 1349 | -5.1% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 3350 | -5.1% | -19.5% | 32% | -6.6% | -8.4% | 3377 | -5.2% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 1341 | -5.4% | +25.0% | 58% | -6.3% | -8.0% | 1349 | -5.5% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 3785 | -5.5% | -23.0% | 32% | -6.8% | -8.5% | 3814 | -5.5% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 1341 | -5.7% | -4.4% | 48% | -6.2% | -9.1% | 1349 | -5.8% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 838 | -5.9% | -4.7% | 39% | -6.4% | -8.4% | 846 | -6.1% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 1399 | -6.5% | -4.9% | 39% | -6.8% | -8.4% | 1416 | -6.6% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 838 | -6.6% | -4.8% | 38% | -7.1% | -10.6% | 846 | -6.8% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 838 | -6.9% | -5.0% | 31% | -7.6% | -11.9% | 846 | -7.2% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 838 | -7.1% | -4.3% | 44% | -7.5% | -9.9% | 846 | -7.3% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 838 | -7.3% | -5.0% | 28% | -10.3% | -12.9% | 846 | -7.7% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 1399 | -7.6% | -4.4% | 44% | -7.9% | -9.8% | 1416 | -7.7% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 1399 | -7.6% | -5.1% | 27% | -10.4% | -12.8% | 1416 | -7.8% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 1399 | -7.7% | -5.0% | 38% | -8.1% | -10.8% | 1416 | -7.8% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 3785 | -7.9% | -5.3% | 40% | -8.5% | -9.2% | 3814 | -7.8% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 3350 | -7.9% | -5.1% | 40% | -8.5% | -9.4% | 3377 | -7.8% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 1399 | -8.1% | -5.2% | 31% | -8.7% | -11.9% | 1416 | -8.2% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 3350 | -8.5% | -5.6% | 39% | -9.1% | -10.5% | 3377 | -8.5% |
| all+K | every checked coin | stop -50%, out at +60% | 3785 | -8.8% | -6.1% | 38% | -9.4% | -10.8% | 3814 | -8.8% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 3350 | -9.1% | -4.8% | 46% | -9.7% | -10.7% | 3377 | -9.0% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 3785 | -9.1% | -4.9% | 46% | -9.7% | -10.5% | 3814 | -9.0% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 1399 | -10.2% | -5.6% | 24% | -11.1% | -13.4% | 1416 | -10.4% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 838 | -10.3% | -5.3% | 24% | -11.6% | -14.4% | 846 | -10.4% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 1399 | -13.6% | -49.7% | 21% | -22.0% | -25.8% | 1416 | -14.0% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 838 | -16.8% | -27.2% | 21% | -25.2% | -32.0% | 846 | -17.2% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 728 | -18.6% | -81.4% | 20% | -36.4% | -42.4% | 817 | -19.0% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 121551 | -8.5% | -5.0% | 4% | 125432 | -8.5% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 18376 | -18.0% | -18.3% | 7% | 18924 | -18.0% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 6462 | -28.7% | -55.8% | 23% | 6766 | -28.4% |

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
