# Strategy lab

Updated 2026-12-10 10:26 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 4425 checked coins scored (4396 forward), 132662 brand-new launches. Smart wallets known: 2147.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 1555 | +195748.2% | -75.4% | 20% | -26.0% | -195661.4% | 1563 | +194745.9% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 3894 | +95957.0% | -56.2% | 19% | +17.2% | -62376.2% | 3921 | +95295.9% |
| all+hold | every checked coin | hold 55 min | 4396 | +85007.9% | -56.1% | 18% | +24.0% | -55247.5% | 4425 | +84450.5% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 1250 | +29.3% | -74.7% | 21% | -16.2% | -50.8% | 1250 | +29.3% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 1521 | +16.1% | -82.7% | 22% | -22.8% | -50.1% | 1529 | +15.8% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1250 | +11.7% | -11.0% | 39% | +8.3% | +4.0% | 1250 | +11.7% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1555 | +3.5% | -12.8% | 35% | -0.5% | -3.7% | 1563 | +3.4% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 1250 | +2.5% | -36.5% | 43% | +1.4% | -2.3% | 1250 | +2.5% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 1250 | +2.2% | -16.0% | 34% | -1.8% | -4.8% | 1250 | +2.2% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1521 | +1.7% | -24.9% | 38% | -0.9% | -4.9% | 1529 | +1.7% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 849 | +1.2% | -17.9% | 40% | -2.3% | -6.5% | 938 | +0.2% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 4396 | +1.1% | -7.3% | 28% | -0.6% | -2.6% | 4425 | +1.2% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 849 | +0.1% | -41.9% | 42% | -0.8% | -5.5% | 938 | -0.4% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 3894 | -0.5% | -6.4% | 28% | -2.1% | -4.1% | 3921 | -0.4% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 1555 | -1.3% | -44.2% | 40% | -4.0% | -7.3% | 1563 | -1.4% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 1521 | -1.5% | -42.5% | 42% | -2.1% | -5.7% | 1529 | -1.6% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 1250 | -3.0% | +20.8% | 51% | -3.7% | -6.7% | 1250 | -3.0% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 849 | -3.4% | +42.4% | 52% | -3.8% | -7.7% | 938 | -2.6% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 849 | -3.5% | -15.5% | 34% | -6.2% | -9.5% | 938 | -5.6% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 849 | -3.7% | +25.0% | 62% | -4.0% | -6.5% | 938 | -3.6% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 1250 | -3.8% | +25.0% | 54% | -4.6% | -6.2% | 1250 | -3.8% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 1250 | -3.9% | +25.0% | 62% | -4.5% | -6.4% | 1250 | -3.9% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 1521 | -3.9% | +17.6% | 52% | -4.2% | -7.1% | 1529 | -4.0% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 4396 | -4.1% | -14.0% | 26% | -5.3% | -7.1% | 4425 | -4.0% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 849 | -4.3% | +25.0% | 53% | -4.6% | -6.9% | 938 | -3.9% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 1555 | -4.3% | -16.8% | 30% | -7.5% | -9.7% | 1563 | -4.5% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 1521 | -4.5% | +25.0% | 52% | -4.9% | -6.4% | 1529 | -4.5% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 1521 | -4.6% | -15.3% | 33% | -6.5% | -9.0% | 1529 | -4.8% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 1521 | -4.9% | +25.0% | 60% | -5.1% | -7.0% | 1529 | -5.0% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 1555 | -5.4% | -0.9% | 50% | -6.2% | -7.5% | 1563 | -5.4% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 3894 | -5.6% | -14.0% | 25% | -6.8% | -8.6% | 3921 | -5.6% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 3894 | -5.9% | -21.7% | 32% | -7.2% | -8.9% | 3921 | -6.0% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 1555 | -6.2% | +25.0% | 57% | -6.9% | -8.5% | 1563 | -6.2% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 974 | -6.3% | -4.7% | 39% | -6.7% | -8.6% | 982 | -6.4% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 4396 | -6.3% | -24.7% | 31% | -7.4% | -9.0% | 4425 | -6.4% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 1555 | -6.4% | -4.8% | 48% | -6.8% | -9.6% | 1563 | -6.4% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 1600 | -6.6% | -4.9% | 39% | -6.9% | -8.4% | 1617 | -6.7% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 974 | -7.2% | -5.0% | 31% | -7.8% | -11.8% | 982 | -7.5% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 974 | -7.2% | -4.8% | 38% | -7.7% | -10.9% | 982 | -7.4% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 974 | -7.4% | -4.3% | 44% | -7.8% | -10.0% | 982 | -7.6% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 974 | -7.5% | -5.0% | 28% | -10.0% | -12.5% | 982 | -7.8% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 1600 | -7.8% | -4.4% | 44% | -8.1% | -9.8% | 1617 | -7.9% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 1600 | -8.1% | -5.1% | 27% | -10.5% | -12.8% | 1617 | -8.3% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 1600 | -8.2% | -5.0% | 38% | -8.5% | -11.0% | 1617 | -8.3% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 4396 | -8.2% | -5.3% | 40% | -8.7% | -9.4% | 4425 | -8.2% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 3894 | -8.3% | -5.2% | 40% | -8.9% | -9.7% | 3921 | -8.3% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 1600 | -8.5% | -5.2% | 31% | -9.0% | -12.1% | 1617 | -8.7% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 3894 | -9.1% | -5.8% | 38% | -9.6% | -11.0% | 3921 | -9.1% |
| all+K | every checked coin | stop -50%, out at +60% | 4396 | -9.4% | -6.5% | 38% | -9.8% | -11.2% | 4425 | -9.4% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 4396 | -9.5% | -4.9% | 46% | -10.0% | -10.9% | 4425 | -9.5% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 3894 | -9.6% | -4.9% | 46% | -10.2% | -11.0% | 3921 | -9.6% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 974 | -10.4% | -5.3% | 24% | -11.5% | -14.2% | 982 | -10.5% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 1600 | -10.7% | -5.6% | 24% | -11.5% | -13.7% | 1617 | -10.8% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 1600 | -15.4% | -49.6% | 21% | -22.7% | -26.2% | 1617 | -15.7% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 974 | -17.7% | -25.5% | 22% | -24.9% | -30.9% | 982 | -18.0% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 849 | -22.2% | -80.4% | 20% | -37.5% | -42.7% | 938 | -22.2% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 132662 | -8.6% | -5.0% | 4% | 132662 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 20587 | -18.2% | -18.4% | 7% | 20587 | -18.2% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 7018 | -29.2% | -56.3% | 23% | 7018 | -29.2% |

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
