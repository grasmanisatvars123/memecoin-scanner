# Strategy lab

Updated 2026-12-06 11:03 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 2138 checked coins scored (2109 forward), 71140 brand-new launches. Smart wallets known: 1266.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1863 | +19488.2% | -56.1% | 19% | -14.3% | -19493.3% | 1890 | +19209.1% |
| all+hold | every checked coin | hold 55 min | 2109 | +17212.3% | -56.2% | 19% | -15.4% | -17223.4% | 2138 | +16978.3% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 482 | +9.8% | -7.4% | 42% | +3.9% | -1.0% | 482 | +9.8% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 482 | +7.5% | -24.2% | 46% | +5.6% | -0.3% | 482 | +7.5% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 482 | +3.1% | -11.0% | 37% | -0.0% | -4.6% | 482 | +3.1% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 369 | +2.2% | -37.5% | 44% | +0.4% | -6.5% | 458 | +0.7% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 369 | +1.8% | -16.7% | 41% | -5.2% | -10.6% | 458 | -0.3% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 482 | +1.6% | +55.0% | 55% | +1.2% | -4.0% | 482 | +1.6% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 742 | +1.4% | -11.9% | 38% | -2.2% | -6.7% | 750 | +1.1% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 369 | +0.7% | -12.1% | 35% | -5.3% | -9.8% | 458 | -4.3% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 743 | +0.4% | -26.7% | 38% | -4.3% | -9.1% | 751 | +0.4% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 743 | +0.3% | -39.9% | 43% | -1.0% | -5.8% | 751 | +0.0% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 2109 | -0.1% | -7.5% | 28% | -2.6% | -5.4% | 2138 | +0.1% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 369 | -0.3% | +55.0% | 55% | -0.9% | -6.7% | 458 | +0.7% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 482 | -0.4% | +25.0% | 67% | -0.9% | -4.1% | 482 | -0.4% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 743 | -1.1% | +55.0% | 54% | -1.5% | -5.7% | 751 | -1.2% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1863 | -1.8% | -6.2% | 28% | -3.6% | -6.3% | 1890 | -1.8% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 482 | -2.1% | +25.0% | 56% | -2.6% | -5.5% | 482 | -2.1% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 742 | -2.3% | -42.3% | 40% | -3.5% | -8.3% | 750 | -2.5% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 369 | -2.5% | +25.0% | 64% | -2.9% | -6.7% | 458 | -2.4% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 482 | -2.9% | -74.1% | 24% | -20.2% | -26.9% | 482 | -2.9% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 743 | -3.4% | -12.8% | 33% | -6.6% | -9.9% | 751 | -3.9% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 742 | -3.5% | +7.1% | 51% | -4.1% | -8.1% | 750 | -3.5% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 369 | -3.5% | +25.0% | 54% | -4.0% | -7.3% | 458 | -2.8% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 742 | -3.5% | +4.3% | 51% | -5.1% | -7.0% | 750 | -3.6% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 2109 | -3.6% | -13.1% | 25% | -5.7% | -7.8% | 2138 | -3.5% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 743 | -3.7% | +25.0% | 62% | -4.0% | -6.8% | 751 | -3.9% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 742 | -3.7% | +25.0% | 60% | -5.3% | -7.5% | 750 | -3.9% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 743 | -3.9% | +25.0% | 53% | -4.2% | -6.6% | 751 | -4.0% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 510 | -4.5% | -4.7% | 40% | -5.3% | -9.6% | 518 | -4.8% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 742 | -4.6% | -13.8% | 31% | -8.0% | -11.1% | 750 | -4.9% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 510 | -4.8% | -4.5% | 41% | -5.6% | -8.1% | 518 | -5.1% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 743 | -5.0% | -85.4% | 24% | -21.6% | -28.7% | 751 | -5.5% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1863 | -5.2% | -12.8% | 25% | -7.1% | -9.2% | 1890 | -5.3% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 510 | -5.6% | -5.0% | 32% | -6.6% | -12.1% | 518 | -6.1% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1863 | -5.6% | -17.4% | 32% | -6.7% | -9.1% | 1890 | -5.8% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 839 | -5.9% | -4.8% | 40% | -6.4% | -8.4% | 856 | -6.0% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 2109 | -6.2% | -22.4% | 32% | -7.1% | -9.4% | 2138 | -6.2% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 510 | -6.4% | -3.8% | 46% | -7.1% | -10.1% | 518 | -6.7% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 839 | -6.4% | -4.9% | 40% | -7.0% | -10.4% | 856 | -6.7% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 839 | -6.6% | -5.1% | 32% | -7.6% | -11.7% | 856 | -6.9% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1863 | -7.4% | -5.1% | 40% | -8.6% | -9.6% | 1890 | -7.4% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 839 | -7.4% | -4.2% | 46% | -7.9% | -10.3% | 856 | -7.6% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1863 | -7.5% | -5.3% | 39% | -8.5% | -10.3% | 1890 | -7.6% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 2109 | -7.6% | -5.3% | 40% | -8.7% | -9.6% | 2138 | -7.6% |
| all+K | every checked coin | stop -50%, out at +60% | 2109 | -7.9% | -5.6% | 39% | -8.8% | -10.6% | 2138 | -8.0% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 510 | -8.3% | -5.3% | 25% | -10.3% | -13.4% | 518 | -8.6% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1863 | -8.5% | -4.7% | 46% | -9.7% | -10.8% | 1890 | -8.4% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 839 | -8.5% | -5.4% | 25% | -9.9% | -12.6% | 856 | -8.8% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 2109 | -8.7% | -4.9% | 46% | -9.8% | -10.8% | 2138 | -8.7% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 510 | -9.8% | -5.0% | 30% | -13.8% | -17.0% | 518 | -10.4% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 369 | -10.1% | -84.7% | 22% | -39.5% | -48.6% | 458 | -12.5% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 839 | -10.5% | -5.2% | 27% | -14.1% | -16.7% | 856 | -10.8% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 839 | -10.6% | -62.4% | 22% | -23.2% | -28.9% | 856 | -11.3% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 510 | -16.9% | -53.4% | 21% | -29.9% | -40.5% | 518 | -17.6% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 742 | -18.6% | -77.6% | 21% | -33.2% | -38.9% | 750 | -19.1% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 67259 | -8.5% | -5.0% | 4% | 71140 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 10213 | -17.6% | -17.9% | 7% | 10761 | -17.7% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 3687 | -29.1% | -55.4% | 22% | 3991 | -28.5% |

## Reality check: paper M2 vs the lab

242 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -4.1% per trade, the lab's K simulation -7.5%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 242 | -4.1% | -52.7% | 47% |
| flow | 232 | -4.6% | -52.7% | 47% |
| busy | 241 | -3.9% | -52.7% | 47% |
| swap | 149 | +4.9% | +55.9% | 55% |
| swapflow | 143 | +5.2% | +55.9% | 55% |
| notdump | 241 | -4.3% | -52.7% | 47% |
| m2 | 231 | -4.4% | -52.7% | 47% |
| smart | 116 | -0.5% | +52.9% | 52% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
