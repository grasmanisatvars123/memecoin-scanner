# Strategy lab

Updated 2026-12-06 20:31 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 2411 checked coins scored (2382 forward), 78821 brand-new launches. Smart wallets known: 1375.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 2113 | +17181.0% | -55.8% | 19% | -14.0% | -17189.5% | 2140 | +16963.6% |
| all+hold | every checked coin | hold 55 min | 2382 | +15258.9% | -55.8% | 19% | -12.6% | -15231.0% | 2411 | +15074.9% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 578 | +81.0% | -74.0% | 23% | -14.5% | -90.5% | 578 | +81.0% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 849 | +48.5% | -83.5% | 23% | -20.6% | -69.3% | 857 | +47.5% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 578 | +10.9% | -8.4% | 41% | +4.4% | -0.5% | 578 | +10.9% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 578 | +6.8% | -26.6% | 45% | +5.2% | -0.2% | 578 | +6.8% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 578 | +3.1% | -11.9% | 36% | -0.6% | -4.9% | 578 | +3.1% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 850 | +2.6% | -13.1% | 37% | -1.8% | -5.9% | 858 | +2.4% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 441 | +2.0% | -39.8% | 44% | +0.5% | -5.8% | 530 | +0.8% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 578 | +0.7% | +55.0% | 54% | +0.3% | -4.5% | 578 | +0.7% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 441 | +0.3% | -25.9% | 38% | -6.3% | -11.5% | 530 | -1.3% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 849 | +0.2% | -40.6% | 43% | -0.9% | -5.5% | 857 | -0.0% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 2382 | +0.1% | -7.7% | 28% | -2.3% | -4.9% | 2411 | +0.3% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 441 | -0.8% | +55.0% | 54% | -1.2% | -6.6% | 530 | +0.2% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 849 | -0.8% | -30.3% | 37% | -5.0% | -9.7% | 857 | -0.8% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 441 | -0.9% | -13.6% | 34% | -5.9% | -10.0% | 530 | -4.9% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2113 | -1.2% | -6.3% | 28% | -3.1% | -5.7% | 2140 | -1.2% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 849 | -1.5% | +55.0% | 54% | -1.8% | -5.7% | 857 | -1.5% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 850 | -1.7% | -41.4% | 40% | -2.7% | -7.2% | 858 | -1.8% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 578 | -2.0% | +25.0% | 65% | -2.4% | -5.4% | 578 | -2.0% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 849 | -2.4% | -13.4% | 33% | -5.9% | -8.9% | 857 | -2.8% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 2382 | -2.7% | -13.1% | 25% | -4.5% | -6.7% | 2411 | -2.6% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 578 | -3.2% | +25.0% | 56% | -3.7% | -6.3% | 578 | -3.2% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 850 | -3.3% | +5.2% | 51% | -3.9% | -7.6% | 858 | -3.4% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 441 | -3.5% | +25.0% | 63% | -3.8% | -7.4% | 530 | -3.2% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 559 | -3.6% | -4.7% | 40% | -4.4% | -8.4% | 567 | -3.9% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 559 | -4.1% | -5.0% | 33% | -5.1% | -10.2% | 567 | -4.6% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 2113 | -4.1% | -12.9% | 25% | -5.8% | -8.0% | 2140 | -4.2% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 850 | -4.2% | +0.2% | 50% | -5.5% | -7.3% | 858 | -4.2% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 441 | -4.2% | +25.0% | 53% | -4.8% | -7.8% | 530 | -3.5% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 559 | -4.2% | -4.5% | 41% | -5.0% | -7.3% | 567 | -4.5% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 850 | -4.3% | +25.0% | 59% | -5.7% | -7.7% | 858 | -4.4% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 849 | -4.4% | +25.0% | 61% | -4.7% | -7.2% | 857 | -4.6% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 849 | -4.5% | +25.0% | 52% | -4.8% | -7.0% | 857 | -4.6% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 850 | -4.7% | -15.2% | 30% | -7.7% | -10.6% | 858 | -4.9% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 2113 | -5.4% | -17.4% | 32% | -6.4% | -8.7% | 2140 | -5.6% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 913 | -5.5% | -4.8% | 40% | -6.0% | -7.9% | 930 | -5.7% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 913 | -5.6% | -5.1% | 32% | -6.5% | -10.5% | 930 | -6.0% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 913 | -5.7% | -4.9% | 40% | -6.3% | -9.5% | 930 | -6.0% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 559 | -5.8% | -4.1% | 46% | -6.4% | -9.2% | 567 | -6.1% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 2382 | -5.9% | -21.7% | 32% | -6.7% | -9.0% | 2411 | -6.0% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 913 | -7.1% | -4.2% | 46% | -7.5% | -9.7% | 930 | -7.2% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 559 | -7.1% | -5.1% | 25% | -9.0% | -12.0% | 567 | -7.4% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 2113 | -7.4% | -5.3% | 39% | -8.2% | -10.0% | 2140 | -7.5% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 2113 | -7.6% | -5.1% | 40% | -8.6% | -9.6% | 2140 | -7.5% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 913 | -7.7% | -5.4% | 25% | -9.0% | -11.6% | 930 | -8.0% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 2382 | -7.7% | -5.3% | 40% | -8.6% | -9.5% | 2411 | -7.7% |
| all+K | every checked coin | stop -50%, out at +60% | 2382 | -7.8% | -5.5% | 39% | -8.5% | -10.2% | 2411 | -7.8% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 2113 | -8.7% | -4.8% | 46% | -9.7% | -10.8% | 2140 | -8.6% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 2382 | -8.9% | -4.9% | 46% | -9.8% | -10.8% | 2411 | -8.9% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 559 | -9.5% | -5.0% | 29% | -13.1% | -16.2% | 567 | -10.1% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 913 | -10.6% | -5.1% | 28% | -13.9% | -16.4% | 930 | -10.8% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 913 | -11.2% | -49.7% | 22% | -22.8% | -28.2% | 930 | -11.8% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 559 | -16.5% | -31.1% | 22% | -28.4% | -38.1% | 567 | -17.2% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 441 | -18.1% | -82.4% | 20% | -42.6% | -50.3% | 530 | -18.8% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 850 | -18.5% | -76.7% | 20% | -31.2% | -36.9% | 858 | -19.0% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 74940 | -8.6% | -5.0% | 4% | 78821 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 11551 | -17.6% | -17.9% | 7% | 12099 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 4091 | -29.7% | -56.1% | 22% | 4395 | -29.1% |

## Reality check: paper S vs the lab

29 paper S trades on coins the lab also scored, same entry (within 30 s): paper got -7.8% per trade, the lab's K simulation -16.8%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 29 | -7.8% | -53.6% | 34% |
| busy | 24 | -9.1% | -53.6% | 33% |
| swap | 13 | +29.5% | +95.4% | 62% |
| notdump | 28 | -6.2% | -53.6% | 36% |
| smart | 28 | -6.1% | -53.6% | 36% |
| flow | 18 | -10.0% | -53.6% | 33% |
| swapflow | 7 | +39.5% | +95.4% | 71% |
| m2 | 17 | -15.9% | -53.6% | 29% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
