# Strategy lab

Updated 2026-12-04 05:25 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 961 checked coins scored (738 forward), 30383 brand-new launches. Smart wallets known: 702.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| swap+hold | already migrated (PumpSwap) | hold 55 min | 334 | +15696.8% | -82.0% | 23% | -20.3% | -9279.6% | 441 | +11883.6% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 334 | +15637.5% | -9.8% | 34% | -6.7% | -9200.2% | 441 | +11841.9% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 334 | +15636.6% | -5.0% | 42% | -7.6% | -9201.1% | 441 | +11841.6% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 334 | +15634.0% | -5.0% | 42% | -10.2% | -9203.7% | 441 | +11838.5% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 334 | +15632.7% | -4.7% | 45% | -11.5% | -9205.0% | 441 | +11838.4% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 334 | +15630.2% | -11.3% | 25% | -15.6% | -9216.8% | 441 | +11835.9% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 334 | +11852.2% | -8.5% | 29% | -18.3% | -11843.5% | 441 | +8975.1% |
| all+hold | every checked coin | hold 55 min | 738 | +7100.0% | -56.0% | 20% | -15.2% | -4218.4% | 961 | +5449.1% |
| all+K | every checked coin | stop -50%, out at +60% | 738 | +7076.3% | -11.3% | 36% | -3.8% | -4179.2% | 961 | +5434.3% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 738 | +7076.3% | -8.8% | 37% | -3.9% | -4179.2% | 961 | +5434.1% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 738 | +7076.0% | -23.7% | 31% | -4.1% | -4179.5% | 961 | +5433.6% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 738 | +7074.7% | -5.9% | 40% | -5.5% | -4180.8% | 961 | +5433.4% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 738 | +7073.8% | -15.2% | 24% | -8.7% | -4185.9% | 961 | +5431.4% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 738 | +5369.0% | -8.4% | 27% | -5.7% | -5363.8% | 961 | +4124.3% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 645 | +1956.5% | -9.2% | 37% | -4.5% | -1954.4% | 842 | +1498.9% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 645 | +1955.9% | -7.2% | 38% | -5.2% | -1955.1% | 842 | +1497.8% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 645 | +1955.6% | -20.3% | 31% | -5.5% | -1955.3% | 842 | +1497.6% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 645 | +1954.5% | -5.4% | 41% | -6.6% | -1956.4% | 842 | +1497.2% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 645 | +1949.3% | -14.7% | 24% | -11.0% | -1961.6% | 842 | +1492.1% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 645 | +1947.0% | -55.3% | 20% | -17.1% | -1964.0% | 842 | +1489.3% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 52 | +5.6% | -19.4% | 44% | -8.3% | -22.3% | 62 | +3.5% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 181 | +4.8% | -4.7% | 46% | -4.2% | -13.1% | 240 | +2.9% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 52 | +4.5% | -2.2% | 50% | -9.7% | -21.2% | 62 | +9.0% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 52 | +4.2% | -93.7% | 19% | -67.3% | -111.3% | 62 | -3.5% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 242 | +3.9% | -6.6% | 46% | -1.0% | -7.6% | 326 | +2.2% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 242 | +3.7% | +18.0% | 56% | +0.3% | -5.4% | 326 | +2.4% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 217 | +1.5% | -0.3% | 50% | -2.7% | -8.3% | 283 | +1.2% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 181 | +0.7% | -5.7% | 36% | -9.3% | -18.6% | 240 | -0.9% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 167 | +0.4% | -2.8% | 48% | -5.2% | -11.3% | 188 | +0.7% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 181 | -0.0% | -4.7% | 44% | -8.6% | -16.6% | 240 | -2.4% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 167 | -0.8% | -33.1% | 40% | -7.4% | -14.7% | 188 | -2.2% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 181 | -1.4% | -3.6% | 48% | -10.0% | -18.2% | 240 | -2.7% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 242 | -1.8% | +9.2% | 55% | -3.2% | -7.2% | 326 | -2.8% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 645 | -2.4% | -7.3% | 28% | -6.8% | -10.1% | 842 | -1.3% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 167 | -2.5% | -0.3% | 50% | -5.8% | -9.7% | 188 | -3.8% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 217 | -2.7% | -11.1% | 39% | -8.5% | -14.7% | 283 | +0.9% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 242 | -3.1% | +16.2% | 60% | -4.6% | -8.9% | 326 | -2.7% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 52 | -3.1% | +0.4% | 52% | -5.7% | -12.4% | 62 | +0.1% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 52 | -3.5% | +9.6% | 60% | -6.5% | -14.1% | 62 | +0.1% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 217 | -3.9% | -3.1% | 48% | -5.7% | -9.3% | 283 | -4.0% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 167 | -4.1% | +8.0% | 54% | -7.4% | -11.8% | 188 | -4.0% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 217 | -4.3% | -22.6% | 40% | -8.5% | -15.6% | 283 | -4.4% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 167 | -4.5% | -13.2% | 40% | -11.7% | -17.6% | 188 | -6.5% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 242 | -5.0% | -23.0% | 39% | -13.7% | -20.3% | 326 | -4.5% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 52 | -5.1% | -13.1% | 27% | -18.8% | -25.3% | 62 | -3.5% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 217 | -5.3% | +5.1% | 54% | -7.1% | -11.3% | 283 | -4.8% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 167 | -7.5% | -73.9% | 25% | -31.4% | -47.2% | 188 | -8.7% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 217 | -9.7% | -13.1% | 27% | -15.1% | -19.4% | 283 | -9.6% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 167 | -9.9% | -13.9% | 31% | -15.3% | -20.0% | 188 | -10.8% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 52 | -10.1% | -35.7% | 36% | -31.3% | -39.4% | 62 | -9.1% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 242 | -10.6% | -94.5% | 26% | -30.1% | -41.9% | 326 | -16.0% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 242 | -12.3% | -11.3% | 32% | -16.2% | -20.7% | 326 | -10.5% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 181 | -13.7% | -7.1% | 32% | -19.2% | -24.4% | 240 | -11.2% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 181 | -15.0% | -7.2% | 24% | -18.2% | -23.2% | 240 | -13.9% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 217 | -16.0% | -79.2% | 22% | -35.3% | -48.0% | 283 | -9.8% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 181 | -21.3% | -88.3% | 22% | -35.2% | -45.1% | 240 | -14.6% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 26502 | -8.7% | -5.0% | 3% | 30383 | -8.7% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 3894 | -18.0% | -17.9% | 7% | 4442 | -18.0% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 1387 | -32.6% | -58.9% | 22% | 1691 | -30.6% |

## Reality check: paper M2 vs the lab

46 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -9.1% per trade, the lab's K simulation -8.4%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 46 | -9.1% | -53.1% | 44% |
| flow | 42 | -9.3% | -53.1% | 43% |
| busy | 46 | -9.1% | -53.1% | 44% |
| swap | 35 | -1.0% | +56.2% | 51% |
| swapflow | 32 | +1.5% | +56.2% | 53% |
| notdump | 45 | -10.5% | -53.3% | 42% |
| m2 | 42 | -9.3% | -53.1% | 43% |
| smart | 21 | -21.8% | -53.6% | 33% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
