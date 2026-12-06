# Strategy lab

Updated 2026-12-06 13:06 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 2188 checked coins scored (2159 forward), 72397 brand-new launches. Smart wallets known: 1251.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1907 | +19037.4% | -57.0% | 19% | -15.1% | -19044.9% | 1934 | +18770.9% |
| all+hold | every checked coin | hold 55 min | 2159 | +16812.6% | -56.7% | 18% | -16.0% | -16825.7% | 2188 | +16589.3% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 500 | +8.1% | -8.5% | 41% | +2.4% | -2.4% | 500 | +8.1% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 500 | +6.7% | -26.9% | 45% | +4.9% | -0.8% | 500 | +6.7% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 500 | +2.7% | -11.3% | 36% | -0.4% | -5.0% | 500 | +2.7% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 385 | +1.8% | -40.9% | 44% | +0.1% | -6.7% | 474 | +0.5% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 500 | +0.8% | +55.0% | 55% | +0.4% | -4.7% | 500 | +0.8% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 762 | -0.1% | -12.7% | 37% | -3.5% | -8.0% | 770 | -0.3% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 766 | -0.1% | -40.8% | 43% | -1.3% | -6.1% | 774 | -0.3% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 385 | -0.3% | -12.3% | 35% | -6.0% | -10.4% | 474 | -4.9% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 385 | -0.5% | -23.9% | 40% | -7.3% | -12.6% | 474 | -2.1% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 385 | -0.6% | +55.0% | 54% | -1.1% | -6.9% | 474 | +0.5% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 2159 | -0.6% | -7.9% | 28% | -3.0% | -5.7% | 2188 | -0.4% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 766 | -0.8% | -29.9% | 37% | -5.4% | -10.1% | 774 | -0.8% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 500 | -1.5% | +25.0% | 66% | -1.9% | -5.1% | 500 | -1.5% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 766 | -1.6% | +55.0% | 54% | -1.9% | -6.1% | 774 | -1.7% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1907 | -2.2% | -6.7% | 28% | -4.0% | -6.7% | 1934 | -2.2% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 762 | -2.5% | -44.1% | 40% | -3.7% | -8.4% | 770 | -2.7% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 385 | -2.9% | +25.0% | 64% | -3.3% | -7.0% | 474 | -2.7% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 500 | -3.1% | +25.0% | 56% | -3.5% | -6.4% | 500 | -3.1% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 2159 | -3.5% | -13.2% | 25% | -5.5% | -7.6% | 2188 | -3.3% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 766 | -3.6% | -13.2% | 33% | -6.7% | -10.1% | 774 | -4.0% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 762 | -3.7% | +5.2% | 51% | -4.3% | -8.3% | 770 | -3.8% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 762 | -3.8% | +4.0% | 51% | -5.3% | -7.2% | 770 | -3.9% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 385 | -3.8% | +25.0% | 54% | -4.3% | -7.6% | 474 | -3.0% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 762 | -4.0% | +25.0% | 60% | -5.5% | -7.7% | 770 | -4.1% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 766 | -4.2% | +25.0% | 62% | -4.5% | -7.2% | 774 | -4.3% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 766 | -4.3% | +25.0% | 53% | -4.6% | -7.0% | 774 | -4.4% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 512 | -4.6% | -4.7% | 40% | -5.4% | -9.7% | 520 | -4.9% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 512 | -4.9% | -4.5% | 41% | -5.7% | -8.2% | 520 | -5.2% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1907 | -4.9% | -12.9% | 25% | -6.7% | -8.9% | 1934 | -5.0% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 762 | -5.2% | -14.2% | 31% | -8.5% | -11.6% | 770 | -5.5% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 500 | -5.5% | -74.4% | 24% | -22.1% | -28.6% | 500 | -5.5% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 512 | -5.6% | -5.0% | 33% | -6.6% | -12.1% | 520 | -6.1% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1907 | -5.8% | -18.1% | 32% | -6.8% | -9.2% | 1934 | -5.9% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 843 | -6.1% | -4.8% | 40% | -6.6% | -8.6% | 860 | -6.2% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 2159 | -6.2% | -23.3% | 32% | -7.1% | -9.4% | 2188 | -6.3% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 843 | -6.4% | -4.9% | 40% | -7.1% | -10.5% | 860 | -6.7% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 512 | -6.5% | -3.8% | 46% | -7.2% | -10.2% | 520 | -6.8% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 843 | -6.6% | -5.1% | 32% | -7.5% | -11.7% | 860 | -6.9% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 766 | -7.2% | -85.0% | 23% | -23.3% | -30.3% | 774 | -7.7% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 843 | -7.6% | -4.2% | 46% | -8.1% | -10.5% | 860 | -7.8% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1907 | -7.6% | -5.4% | 39% | -8.6% | -10.4% | 1934 | -7.7% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1907 | -7.6% | -5.2% | 40% | -8.8% | -9.8% | 1934 | -7.6% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 2159 | -7.8% | -5.3% | 40% | -8.9% | -9.8% | 2188 | -7.8% |
| all+K | every checked coin | stop -50%, out at +60% | 2159 | -8.0% | -5.7% | 39% | -8.9% | -10.7% | 2188 | -8.1% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1907 | -8.6% | -4.8% | 46% | -9.8% | -10.9% | 1934 | -8.6% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 512 | -8.7% | -5.3% | 25% | -10.7% | -13.8% | 520 | -9.0% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 843 | -8.9% | -5.5% | 25% | -10.3% | -12.9% | 860 | -9.1% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 2159 | -8.9% | -4.9% | 46% | -10.0% | -11.0% | 2188 | -8.9% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 512 | -10.2% | -5.0% | 30% | -14.1% | -17.3% | 520 | -10.8% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 843 | -10.7% | -5.2% | 27% | -14.3% | -16.9% | 860 | -11.0% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 843 | -10.9% | -63.0% | 22% | -23.4% | -29.2% | 860 | -11.6% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 385 | -13.0% | -84.6% | 21% | -41.1% | -49.9% | 474 | -14.7% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 512 | -17.2% | -53.7% | 21% | -30.2% | -40.7% | 520 | -17.9% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 762 | -19.4% | -77.8% | 20% | -33.6% | -39.2% | 770 | -19.9% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 68516 | -8.5% | -5.0% | 4% | 72397 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 10425 | -17.7% | -17.9% | 7% | 10973 | -17.7% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 3758 | -29.2% | -55.6% | 22% | 4062 | -28.6% |

## Reality check: paper M2 vs the lab

254 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -4.0% per trade, the lab's K simulation -7.5%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 254 | -4.0% | -52.7% | 47% |
| flow | 244 | -4.5% | -52.7% | 47% |
| busy | 252 | -3.6% | -52.7% | 48% |
| swap | 150 | +5.2% | +55.9% | 55% |
| swapflow | 144 | +5.6% | +55.9% | 56% |
| notdump | 253 | -4.2% | -52.7% | 47% |
| m2 | 242 | -4.1% | -52.7% | 47% |
| smart | 122 | -0.6% | +52.7% | 52% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
