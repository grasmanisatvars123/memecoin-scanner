# Strategy lab

Updated 2026-12-13 06:28 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 5909 checked coins scored (5880 forward), 129127 brand-new launches. Smart wallets known: 2598.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 2048 | +148623.2% | -76.3% | 19% | -23.7% | -148588.2% | 2056 | +148044.6% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 5206 | +71769.0% | -59.6% | 18% | +7.7% | -46667.1% | 5233 | +71398.5% |
| all+hold | every checked coin | hold 55 min | 5880 | +63548.5% | -59.5% | 18% | +12.9% | -41313.5% | 5909 | +63236.5% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 1694 | +19.9% | -75.4% | 21% | -14.1% | -39.6% | 1694 | +19.9% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1694 | +12.4% | -13.7% | 38% | +9.7% | +5.4% | 1694 | +12.4% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 2023 | +6.7% | -83.7% | 21% | -22.6% | -43.4% | 2031 | +6.5% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2048 | +4.2% | -15.2% | 35% | +0.9% | -2.2% | 2056 | +4.1% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 1150 | +3.0% | -24.2% | 38% | -0.7% | -4.7% | 1239 | +2.1% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2023 | +1.8% | -30.4% | 36% | -0.5% | -4.3% | 2031 | +1.8% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 1694 | +0.9% | -41.3% | 42% | +0.1% | -3.1% | 1694 | +0.9% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 1694 | +0.6% | -16.1% | 33% | -2.8% | -5.4% | 1694 | +0.6% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 5880 | +0.4% | -7.8% | 27% | -0.9% | -2.8% | 5909 | +0.5% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 5206 | -0.9% | -6.9% | 28% | -2.2% | -4.0% | 5233 | -0.9% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 1150 | -1.7% | -45.1% | 42% | -2.3% | -6.5% | 1239 | -1.9% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 2048 | -2.9% | -45.9% | 39% | -5.0% | -7.8% | 2056 | -3.0% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 1694 | -3.3% | +17.3% | 51% | -3.8% | -6.4% | 1694 | -3.3% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 2023 | -3.6% | -45.5% | 40% | -4.1% | -7.2% | 2031 | -3.7% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 1694 | -3.9% | +25.0% | 53% | -4.6% | -5.9% | 1694 | -3.9% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 1694 | -4.4% | +25.0% | 61% | -4.9% | -6.5% | 1694 | -4.4% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 1150 | -4.7% | +25.0% | 52% | -5.1% | -7.0% | 1239 | -4.4% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 1150 | -4.9% | +25.0% | 61% | -5.1% | -7.3% | 1239 | -4.7% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 2023 | -4.9% | +15.2% | 52% | -5.3% | -6.6% | 2031 | -5.0% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 2048 | -5.1% | -17.4% | 29% | -7.9% | -10.0% | 2056 | -5.2% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 2023 | -5.3% | -15.6% | 32% | -7.0% | -9.2% | 2031 | -5.5% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 2023 | -5.3% | +3.1% | 50% | -5.5% | -8.1% | 2031 | -5.3% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 1150 | -5.3% | +4.0% | 51% | -5.6% | -9.0% | 1239 | -4.6% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 5880 | -5.3% | -15.2% | 25% | -6.3% | -7.9% | 5909 | -5.3% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 1279 | -5.4% | -5.0% | 28% | -8.2% | -10.6% | 1287 | -5.6% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 2023 | -5.8% | +25.0% | 60% | -5.9% | -7.6% | 2031 | -5.8% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 2048 | -5.8% | -2.5% | 49% | -6.5% | -7.7% | 2056 | -5.9% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 1150 | -5.9% | -16.0% | 32% | -8.1% | -11.0% | 1239 | -7.3% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 1279 | -6.6% | -4.7% | 39% | -7.0% | -8.7% | 1287 | -6.7% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 2048 | -6.9% | +25.0% | 57% | -7.5% | -8.9% | 2056 | -6.9% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 5206 | -6.9% | -15.3% | 25% | -8.0% | -9.6% | 5233 | -7.0% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 2134 | -7.1% | -4.9% | 39% | -7.4% | -8.7% | 2151 | -7.2% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 2048 | -7.4% | -5.4% | 48% | -7.7% | -10.2% | 2056 | -7.4% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 1279 | -7.5% | -5.0% | 32% | -8.0% | -11.6% | 1287 | -7.7% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 2134 | -7.6% | -5.1% | 26% | -9.7% | -12.0% | 2151 | -7.8% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 5206 | -7.6% | -25.5% | 31% | -8.6% | -10.1% | 5233 | -7.7% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 1279 | -7.6% | -4.3% | 44% | -7.9% | -9.9% | 1287 | -7.8% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 5880 | -8.2% | -29.3% | 31% | -9.0% | -10.4% | 5909 | -8.2% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 2134 | -8.3% | -4.4% | 44% | -8.5% | -10.1% | 2151 | -8.4% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 1279 | -8.5% | -4.9% | 38% | -8.8% | -11.8% | 1287 | -8.6% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 5880 | -8.9% | -5.5% | 40% | -9.2% | -9.9% | 5909 | -8.8% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 5206 | -9.1% | -5.3% | 40% | -9.5% | -10.2% | 5233 | -9.0% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 2134 | -9.3% | -5.0% | 38% | -9.6% | -11.8% | 2151 | -9.4% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 2134 | -9.8% | -5.3% | 30% | -10.2% | -12.9% | 2151 | -9.9% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 5206 | -10.2% | -6.2% | 38% | -10.6% | -11.8% | 5233 | -10.2% |
| all+K | every checked coin | stop -50%, out at +60% | 5880 | -10.4% | -7.3% | 38% | -10.7% | -11.9% | 5909 | -10.4% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 5880 | -10.4% | -5.0% | 45% | -10.8% | -11.6% | 5909 | -10.4% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 5206 | -10.5% | -4.9% | 45% | -10.9% | -11.7% | 5233 | -10.5% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 1279 | -10.7% | -5.5% | 23% | -12.4% | -14.6% | 1287 | -10.8% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 2134 | -10.7% | -5.8% | 24% | -12.0% | -13.8% | 2151 | -10.8% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 2134 | -13.8% | -58.0% | 21% | -20.1% | -23.6% | 2151 | -14.1% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 1279 | -14.4% | -39.8% | 21% | -23.1% | -27.0% | 1287 | -14.7% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 1150 | -20.4% | -82.8% | 20% | -32.6% | -37.9% | 1239 | -20.5% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 129127 | -8.5% | -5.0% | 4% | 129127 | -8.5% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 19390 | -18.4% | -18.3% | 7% | 19390 | -18.4% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 6562 | -30.6% | -58.4% | 24% | 6562 | -30.6% |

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
