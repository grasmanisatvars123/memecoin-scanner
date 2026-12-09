# Strategy lab

Updated 2026-12-09 20:58 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 4138 checked coins scored (4109 forward), 133161 brand-new launches. Smart wallets known: 2072.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 1451 | +209781.0% | -75.3% | 19% | -25.2% | -209673.0% | 1459 | +208630.4% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 3642 | +102598.7% | -55.6% | 19% | +20.6% | -66687.8% | 3669 | +101843.3% |
| all+hold | every checked coin | hold 55 min | 4109 | +90947.5% | -55.5% | 18% | +27.7% | -59102.5% | 4138 | +90309.9% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 1169 | +32.7% | -74.3% | 21% | -15.8% | -52.8% | 1169 | +32.7% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 1427 | +19.9% | -82.7% | 22% | -21.6% | -50.7% | 1435 | +19.5% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1169 | +12.8% | -10.9% | 39% | +9.1% | +4.7% | 1169 | +12.8% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1451 | +5.0% | -12.8% | 36% | +0.7% | -2.7% | 1459 | +4.9% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 1169 | +3.2% | -15.7% | 34% | -1.1% | -4.2% | 1169 | +3.2% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 1169 | +3.0% | -34.7% | 43% | +1.9% | -1.8% | 1169 | +3.0% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1427 | +2.7% | -25.9% | 38% | -0.0% | -4.2% | 1435 | +2.7% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 789 | +2.6% | -19.0% | 40% | -1.1% | -5.5% | 878 | +1.4% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 4109 | +2.0% | -7.1% | 28% | +0.2% | -1.9% | 4138 | +2.1% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 789 | +0.9% | -41.2% | 43% | -0.0% | -5.0% | 878 | +0.2% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 3642 | +0.3% | -6.1% | 28% | -1.5% | -3.5% | 3669 | +0.4% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 1451 | -0.5% | -43.7% | 40% | -3.4% | -6.8% | 1459 | -0.6% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 1427 | -1.0% | -42.1% | 42% | -1.6% | -5.3% | 1435 | -1.1% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 1169 | -2.8% | +21.1% | 51% | -3.5% | -6.6% | 1169 | -2.8% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 789 | -2.9% | -15.3% | 34% | -5.7% | -9.2% | 878 | -5.1% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 789 | -3.2% | +48.1% | 52% | -3.6% | -7.7% | 878 | -2.4% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 4109 | -3.4% | -13.8% | 26% | -4.7% | -6.5% | 4138 | -3.3% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 789 | -3.6% | +25.0% | 62% | -3.9% | -6.5% | 878 | -3.4% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 1451 | -3.8% | -16.8% | 30% | -7.2% | -9.5% | 1459 | -3.9% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 1169 | -3.8% | +25.0% | 54% | -4.7% | -6.3% | 1169 | -3.8% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 1169 | -3.8% | +25.0% | 62% | -4.5% | -6.4% | 1169 | -3.8% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 1427 | -3.9% | -14.8% | 33% | -5.9% | -8.5% | 1435 | -4.1% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 1427 | -3.9% | +17.6% | 51% | -4.1% | -7.2% | 1435 | -3.9% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 789 | -4.0% | +25.0% | 53% | -4.4% | -6.7% | 878 | -3.6% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 1427 | -4.4% | +25.0% | 53% | -4.8% | -6.5% | 1435 | -4.5% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 1427 | -4.9% | +25.0% | 60% | -5.1% | -7.1% | 1435 | -5.0% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 3642 | -4.9% | -13.8% | 25% | -6.3% | -8.1% | 3669 | -4.9% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 1451 | -5.1% | -0.4% | 50% | -5.9% | -7.3% | 1459 | -5.1% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 3642 | -5.6% | -20.6% | 32% | -6.9% | -8.7% | 3669 | -5.7% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 4109 | -5.9% | -23.7% | 32% | -7.1% | -8.7% | 4138 | -5.9% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 1451 | -5.9% | +25.0% | 57% | -6.7% | -8.3% | 1459 | -5.9% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 1451 | -5.9% | -4.5% | 48% | -6.3% | -9.2% | 1459 | -5.9% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 911 | -6.3% | -4.7% | 38% | -6.8% | -8.7% | 919 | -6.5% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 1501 | -6.7% | -4.9% | 39% | -7.0% | -8.6% | 1518 | -6.8% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 911 | -7.2% | -4.8% | 38% | -7.7% | -11.0% | 919 | -7.4% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 911 | -7.3% | -5.0% | 28% | -10.0% | -12.6% | 919 | -7.6% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 911 | -7.3% | -5.0% | 31% | -7.9% | -12.0% | 919 | -7.6% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 911 | -7.6% | -4.3% | 43% | -8.0% | -10.2% | 919 | -7.8% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 1501 | -7.8% | -5.1% | 27% | -10.3% | -12.6% | 1518 | -7.9% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 1501 | -7.9% | -4.4% | 44% | -8.2% | -9.9% | 1518 | -8.0% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 1501 | -8.0% | -5.0% | 38% | -8.3% | -10.9% | 1518 | -8.1% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 4109 | -8.1% | -5.3% | 40% | -8.6% | -9.4% | 4138 | -8.1% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 3642 | -8.2% | -5.2% | 40% | -8.8% | -9.6% | 3669 | -8.2% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 1501 | -8.5% | -5.2% | 31% | -9.0% | -12.2% | 1518 | -8.6% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 3642 | -8.8% | -5.7% | 39% | -9.3% | -10.8% | 3669 | -8.8% |
| all+K | every checked coin | stop -50%, out at +60% | 4109 | -9.1% | -6.2% | 38% | -9.6% | -10.9% | 4138 | -9.1% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 4109 | -9.3% | -4.9% | 46% | -9.9% | -10.8% | 4138 | -9.3% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 3642 | -9.4% | -4.8% | 46% | -10.0% | -10.9% | 3669 | -9.4% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 1501 | -10.5% | -5.6% | 24% | -11.2% | -13.6% | 1518 | -10.6% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 911 | -10.7% | -5.3% | 24% | -11.9% | -14.6% | 919 | -10.8% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 1501 | -15.1% | -50.0% | 21% | -22.9% | -26.5% | 1518 | -15.4% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 911 | -18.3% | -28.6% | 21% | -26.0% | -32.3% | 919 | -18.6% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 789 | -20.5% | -80.1% | 20% | -37.0% | -42.5% | 878 | -20.7% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 131729 | -8.6% | -5.0% | 4% | 133161 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 20200 | -18.1% | -18.3% | 7% | 20366 | -18.1% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 7009 | -29.3% | -56.3% | 23% | 7178 | -29.0% |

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
