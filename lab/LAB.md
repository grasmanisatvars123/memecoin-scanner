# Strategy lab

Updated 2026-12-14 14:05 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 6616 checked coins scored (6587 forward), 129335 brand-new launches. Smart wallets known: 2565.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 2304 | +132107.2% | -77.2% | 19% | -23.4% | -132087.9% | 2312 | +131649.8% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 5814 | +64261.9% | -60.2% | 18% | +5.1% | -41790.3% | 5841 | +63964.7% |
| all+hold | every checked coin | hold 55 min | 6587 | +56725.8% | -59.8% | 18% | +9.6% | -36882.4% | 6616 | +56476.9% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 1910 | +13.5% | -76.4% | 20% | -16.7% | -39.4% | 1910 | +13.5% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1910 | +10.9% | -15.2% | 37% | +8.5% | +4.4% | 1910 | +10.9% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2304 | +4.0% | -16.4% | 35% | +0.7% | -2.3% | 2312 | +3.9% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 1311 | +3.0% | -26.8% | 38% | -0.2% | -4.3% | 1400 | +2.3% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 2284 | +2.1% | -84.7% | 21% | -23.8% | -42.4% | 2292 | +1.9% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2284 | +1.4% | -31.7% | 36% | -0.6% | -4.3% | 2292 | +1.4% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 6587 | +1.0% | -8.2% | 27% | -0.3% | -2.1% | 6616 | +1.0% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 5814 | -0.2% | -7.2% | 27% | -1.5% | -3.4% | 5841 | -0.2% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 1910 | -0.2% | -16.8% | 32% | -3.3% | -5.8% | 1910 | -0.2% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 1910 | -0.6% | -42.8% | 41% | -1.3% | -4.3% | 1910 | -0.6% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 1311 | -1.4% | -44.2% | 42% | -2.0% | -6.0% | 1400 | -1.7% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 2304 | -3.3% | -46.4% | 39% | -5.2% | -7.8% | 2312 | -3.4% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 2284 | -3.5% | -45.5% | 41% | -4.0% | -6.9% | 2292 | -3.6% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 1910 | -3.7% | +12.8% | 51% | -4.2% | -6.6% | 1910 | -3.7% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 1311 | -4.3% | +25.0% | 61% | -4.6% | -6.6% | 1400 | -4.2% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 1910 | -4.4% | +25.0% | 52% | -5.0% | -6.3% | 1910 | -4.4% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 1311 | -4.5% | +25.0% | 53% | -4.9% | -6.6% | 1400 | -4.2% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 1910 | -4.6% | +25.0% | 60% | -5.1% | -6.6% | 1910 | -4.6% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 1311 | -4.8% | +22.8% | 51% | -5.1% | -8.2% | 1400 | -4.1% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 6587 | -5.0% | -15.4% | 25% | -5.9% | -7.4% | 6616 | -4.9% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 2284 | -5.0% | +14.3% | 52% | -5.3% | -6.6% | 2292 | -5.0% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 2284 | -5.1% | +10.6% | 51% | -5.3% | -7.7% | 2292 | -5.1% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 2284 | -5.4% | -15.6% | 32% | -6.9% | -9.0% | 2292 | -5.5% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 2304 | -5.4% | -17.4% | 29% | -7.9% | -9.9% | 2312 | -5.5% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 2284 | -5.5% | +25.0% | 60% | -5.8% | -7.3% | 2292 | -5.5% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 2304 | -5.8% | -2.3% | 49% | -6.4% | -7.5% | 2312 | -5.8% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 1311 | -5.8% | -15.9% | 32% | -7.7% | -10.5% | 1400 | -7.0% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 1433 | -6.3% | -5.0% | 28% | -8.8% | -11.3% | 1441 | -6.5% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 1433 | -6.3% | -4.6% | 40% | -6.7% | -8.2% | 1441 | -6.4% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 5814 | -6.5% | -15.4% | 25% | -7.5% | -9.1% | 5841 | -6.6% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 2304 | -6.6% | +25.0% | 57% | -7.2% | -8.5% | 2312 | -6.6% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 2380 | -6.8% | -4.9% | 40% | -7.1% | -8.3% | 2397 | -6.9% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 1433 | -6.9% | -3.8% | 45% | -7.2% | -9.0% | 1441 | -7.0% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 2304 | -7.2% | -5.0% | 48% | -7.6% | -9.8% | 2312 | -7.2% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 1433 | -7.4% | -5.0% | 32% | -7.9% | -11.3% | 1441 | -7.6% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 2380 | -7.6% | -4.3% | 45% | -8.0% | -9.3% | 2397 | -7.7% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 5814 | -7.9% | -25.9% | 31% | -8.8% | -10.2% | 5841 | -8.0% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 6587 | -8.2% | -29.8% | 31% | -9.0% | -10.3% | 6616 | -8.2% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 1433 | -8.3% | -4.8% | 39% | -8.7% | -11.4% | 1441 | -8.4% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 2380 | -8.3% | -5.1% | 27% | -10.1% | -12.4% | 2397 | -8.4% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 6587 | -8.8% | -5.6% | 40% | -9.2% | -9.8% | 6616 | -8.8% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 5814 | -9.0% | -5.4% | 40% | -9.4% | -10.1% | 5841 | -9.0% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 2380 | -9.2% | -5.0% | 38% | -9.5% | -11.5% | 2397 | -9.2% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 2380 | -9.6% | -5.3% | 31% | -10.0% | -12.5% | 2397 | -9.7% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 5814 | -10.2% | -6.4% | 38% | -10.5% | -11.7% | 5841 | -10.2% |
| all+K | every checked coin | stop -50%, out at +60% | 6587 | -10.2% | -7.5% | 38% | -10.6% | -11.7% | 6616 | -10.3% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 6587 | -10.3% | -5.0% | 45% | -10.6% | -11.3% | 6616 | -10.2% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 5814 | -10.3% | -4.9% | 45% | -10.7% | -11.5% | 5841 | -10.3% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 2380 | -10.8% | -5.8% | 24% | -12.0% | -13.6% | 2397 | -10.9% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 1433 | -11.0% | -5.5% | 23% | -12.5% | -14.6% | 1441 | -11.1% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 2380 | -15.4% | -65.6% | 20% | -21.1% | -24.4% | 2397 | -15.7% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 1433 | -15.7% | -51.6% | 21% | -23.5% | -27.3% | 1441 | -16.0% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 1311 | -20.4% | -84.0% | 20% | -31.1% | -36.4% | 1400 | -20.5% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 129335 | -8.5% | -5.0% | 4% | 129335 | -8.5% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 18800 | -18.4% | -18.3% | 7% | 18800 | -18.4% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 6485 | -31.3% | -59.3% | 24% | 6485 | -31.3% |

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
