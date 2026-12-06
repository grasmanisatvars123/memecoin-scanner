# Strategy lab

Updated 2026-12-06 07:26 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 2041 checked coins scored (2012 forward), 69352 brand-new launches. Smart wallets known: 1171.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1773 | +20476.3% | -57.0% | 19% | -16.2% | -20483.4% | 1800 | +20168.4% |
| all+hold | every checked coin | hold 55 min | 2012 | +18041.3% | -56.9% | 19% | -16.9% | -18054.1% | 2041 | +17784.4% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 448 | +7.6% | -7.3% | 42% | +1.3% | -3.4% | 448 | +7.6% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 448 | +5.2% | -31.8% | 44% | +3.1% | -2.9% | 448 | +5.2% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 355 | +2.0% | -16.7% | 40% | -5.4% | -10.9% | 444 | -0.2% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 448 | +1.5% | -11.1% | 36% | -1.5% | -6.1% | 448 | +1.5% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 355 | +1.5% | -40.9% | 44% | -0.4% | -7.4% | 444 | +0.1% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 355 | +0.6% | -12.1% | 34% | -5.6% | -10.2% | 444 | -4.5% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 448 | -0.1% | +55.0% | 54% | -0.5% | -5.9% | 448 | -0.1% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 710 | -0.2% | -12.3% | 37% | -4.0% | -8.4% | 718 | -0.5% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 448 | -0.7% | +25.0% | 66% | -1.2% | -4.5% | 448 | -0.7% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 2012 | -1.0% | -7.6% | 28% | -3.6% | -6.4% | 2041 | -0.8% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 718 | -1.0% | -41.1% | 42% | -2.4% | -7.2% | 726 | -1.3% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 355 | -1.1% | +55.0% | 54% | -1.7% | -7.7% | 444 | +0.1% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 718 | -1.2% | -27.5% | 38% | -6.1% | -10.9% | 726 | -1.2% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 448 | -2.1% | +25.0% | 57% | -2.5% | -5.6% | 448 | -2.1% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 718 | -2.2% | +55.0% | 53% | -2.7% | -6.9% | 726 | -2.4% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 355 | -2.6% | +25.0% | 64% | -3.0% | -6.9% | 444 | -2.5% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1773 | -2.8% | -6.2% | 28% | -4.7% | -7.4% | 1800 | -2.8% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 710 | -3.5% | -45.0% | 40% | -4.8% | -9.7% | 718 | -3.7% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 355 | -3.7% | +25.0% | 54% | -4.2% | -7.6% | 444 | -2.9% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 710 | -3.8% | +1.8% | 50% | -5.4% | -7.3% | 718 | -3.8% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 718 | -4.0% | +25.0% | 53% | -4.3% | -6.8% | 726 | -4.1% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 710 | -4.0% | +25.0% | 59% | -5.7% | -7.9% | 718 | -4.2% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 718 | -4.0% | +25.0% | 62% | -4.3% | -7.1% | 726 | -4.2% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 710 | -4.4% | +0.8% | 50% | -5.1% | -9.1% | 718 | -4.4% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 2012 | -4.4% | -13.2% | 24% | -6.5% | -8.7% | 2041 | -4.2% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 494 | -4.8% | -4.7% | 40% | -5.7% | -10.1% | 502 | -5.1% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 494 | -4.9% | -4.5% | 41% | -5.7% | -8.2% | 502 | -5.2% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 710 | -4.9% | -14.1% | 30% | -8.5% | -11.7% | 718 | -5.2% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 718 | -5.0% | -13.1% | 32% | -8.1% | -11.5% | 726 | -5.5% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 813 | -6.0% | -4.8% | 40% | -6.5% | -8.6% | 830 | -6.2% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1773 | -6.0% | -13.1% | 24% | -8.0% | -10.1% | 1800 | -6.1% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 718 | -6.2% | -86.3% | 24% | -23.3% | -30.6% | 726 | -6.7% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 494 | -6.4% | -5.0% | 32% | -7.5% | -13.0% | 502 | -6.9% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 494 | -6.5% | -3.6% | 46% | -7.2% | -10.3% | 502 | -6.8% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 813 | -6.8% | -4.9% | 40% | -7.4% | -10.9% | 830 | -7.1% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1773 | -7.0% | -21.0% | 32% | -8.1% | -10.6% | 1800 | -7.1% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 813 | -7.2% | -5.3% | 32% | -8.2% | -12.4% | 830 | -7.5% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 2012 | -7.4% | -25.3% | 31% | -8.4% | -10.8% | 2041 | -7.5% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 813 | -7.6% | -4.1% | 46% | -8.1% | -10.5% | 830 | -7.8% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1773 | -7.7% | -5.2% | 39% | -9.0% | -10.0% | 1800 | -7.7% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 2012 | -7.9% | -5.4% | 39% | -9.0% | -9.9% | 2041 | -7.8% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1773 | -8.4% | -5.5% | 38% | -9.4% | -11.3% | 1800 | -8.5% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 494 | -8.7% | -5.3% | 25% | -10.8% | -13.8% | 502 | -9.0% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1773 | -8.8% | -4.8% | 46% | -10.0% | -11.2% | 1800 | -8.7% |
| all+K | every checked coin | stop -50%, out at +60% | 2012 | -8.8% | -6.0% | 38% | -9.7% | -11.6% | 2041 | -8.9% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 813 | -8.9% | -5.7% | 25% | -10.3% | -13.0% | 830 | -9.2% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 2012 | -9.1% | -4.9% | 45% | -10.2% | -11.3% | 2041 | -9.0% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 355 | -9.8% | -86.0% | 22% | -40.3% | -49.7% | 444 | -12.3% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 494 | -10.0% | -5.0% | 30% | -14.0% | -17.3% | 502 | -10.6% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 448 | -10.2% | -75.4% | 24% | -24.2% | -31.6% | 448 | -10.2% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 813 | -11.2% | -67.6% | 22% | -24.2% | -30.1% | 830 | -11.9% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 813 | -11.2% | -5.3% | 27% | -15.0% | -17.5% | 830 | -11.5% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 494 | -17.5% | -54.2% | 21% | -30.9% | -41.8% | 502 | -18.2% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 710 | -18.4% | -78.8% | 21% | -33.7% | -39.6% | 718 | -19.0% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 65471 | -8.5% | -5.0% | 4% | 69352 | -8.5% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 9923 | -17.6% | -17.9% | 7% | 10471 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 3560 | -29.1% | -55.2% | 22% | 3864 | -28.5% |

## Reality check: paper M2 vs the lab

237 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -4.2% per trade, the lab's K simulation -7.6%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 237 | -4.2% | -52.7% | 47% |
| flow | 227 | -4.8% | -52.7% | 46% |
| busy | 236 | -4.0% | -52.7% | 47% |
| swap | 147 | +5.2% | +55.9% | 55% |
| swapflow | 141 | +5.6% | +55.9% | 55% |
| notdump | 236 | -4.5% | -52.7% | 47% |
| m2 | 226 | -4.5% | -52.7% | 46% |
| smart | 112 | -0.1% | +52.9% | 52% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
