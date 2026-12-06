# Strategy lab

Updated 2026-12-06 09:03 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 2074 checked coins scored (2045 forward), 70124 brand-new launches. Smart wallets known: 1195.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1802 | +20146.7% | -56.1% | 19% | -16.0% | -20154.0% | 1829 | +19848.6% |
| all+hold | every checked coin | hold 55 min | 2045 | +17750.0% | -56.3% | 19% | -16.8% | -17763.1% | 2074 | +17501.2% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 457 | +8.2% | -7.3% | 42% | +2.0% | -2.8% | 457 | +8.2% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 457 | +6.4% | -28.2% | 45% | +4.4% | -1.6% | 457 | +6.4% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 457 | +2.7% | -11.0% | 36% | -0.7% | -5.3% | 457 | +2.7% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 359 | +2.6% | -34.7% | 44% | +0.7% | -6.3% | 448 | +1.0% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 359 | +2.0% | -15.4% | 41% | -5.2% | -10.7% | 448 | -0.2% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 722 | +0.8% | -12.1% | 37% | -2.8% | -7.4% | 730 | +0.6% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 457 | +0.6% | +55.0% | 55% | +0.2% | -5.2% | 457 | +0.6% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 359 | +0.6% | -12.1% | 34% | -5.5% | -10.1% | 448 | -4.4% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 726 | -0.2% | -40.4% | 43% | -1.5% | -6.4% | 734 | -0.4% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 2045 | -0.5% | -7.5% | 28% | -3.0% | -5.8% | 2074 | -0.2% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 726 | -0.5% | -27.3% | 38% | -5.3% | -10.2% | 734 | -0.5% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 457 | -0.5% | +25.0% | 66% | -1.0% | -4.3% | 457 | -0.5% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 359 | -0.5% | +55.0% | 54% | -1.1% | -7.0% | 448 | +0.6% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 726 | -1.8% | +55.0% | 54% | -2.2% | -6.4% | 734 | -1.9% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 457 | -2.2% | +25.0% | 57% | -2.6% | -5.6% | 457 | -2.2% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1802 | -2.2% | -6.1% | 28% | -4.0% | -6.8% | 1829 | -2.1% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 359 | -2.4% | +25.0% | 64% | -2.8% | -6.7% | 448 | -2.3% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 722 | -2.5% | -43.3% | 40% | -3.7% | -8.6% | 730 | -2.7% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 722 | -3.6% | +3.3% | 51% | -5.2% | -7.1% | 730 | -3.7% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 359 | -3.7% | +25.0% | 54% | -4.2% | -7.6% | 448 | -2.9% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 722 | -3.8% | +25.0% | 60% | -5.4% | -7.6% | 730 | -3.9% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 2045 | -3.8% | -13.1% | 25% | -5.9% | -8.1% | 2074 | -3.7% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 722 | -3.8% | +4.0% | 51% | -4.5% | -8.5% | 730 | -3.9% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 726 | -3.9% | +25.0% | 62% | -4.2% | -7.0% | 734 | -4.1% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 726 | -4.1% | +25.0% | 53% | -4.3% | -6.8% | 734 | -4.2% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 726 | -4.2% | -13.1% | 32% | -7.5% | -10.8% | 734 | -4.7% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 722 | -4.4% | -13.9% | 30% | -7.9% | -11.1% | 730 | -4.7% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 502 | -4.6% | -4.8% | 40% | -5.4% | -9.7% | 510 | -4.9% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 502 | -4.8% | -4.5% | 41% | -5.6% | -8.1% | 510 | -5.1% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1802 | -5.4% | -12.9% | 24% | -7.3% | -9.5% | 1829 | -5.5% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 726 | -5.8% | -86.1% | 24% | -22.8% | -30.0% | 734 | -6.3% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 825 | -6.0% | -4.8% | 40% | -6.5% | -8.5% | 842 | -6.1% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 502 | -6.0% | -5.0% | 32% | -7.1% | -12.5% | 510 | -6.5% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 502 | -6.3% | -3.8% | 46% | -7.1% | -10.1% | 510 | -6.7% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1802 | -6.4% | -18.9% | 32% | -7.4% | -10.0% | 1829 | -6.5% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 825 | -6.6% | -4.9% | 40% | -7.2% | -10.7% | 842 | -6.9% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 2045 | -6.8% | -23.8% | 31% | -7.8% | -10.2% | 2074 | -6.9% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 825 | -7.1% | -5.2% | 32% | -8.1% | -12.3% | 842 | -7.5% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 825 | -7.6% | -4.2% | 46% | -8.0% | -10.4% | 842 | -7.7% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1802 | -7.6% | -5.2% | 40% | -8.8% | -9.8% | 1829 | -7.5% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 2045 | -7.8% | -5.3% | 39% | -8.9% | -9.8% | 2074 | -7.7% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1802 | -8.0% | -5.4% | 39% | -9.0% | -10.9% | 1829 | -8.1% |
| all+K | every checked coin | stop -50%, out at +60% | 2045 | -8.5% | -5.8% | 38% | -9.3% | -11.2% | 2074 | -8.5% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1802 | -8.6% | -4.7% | 46% | -9.8% | -10.9% | 1829 | -8.5% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 502 | -8.6% | -5.3% | 25% | -10.6% | -13.6% | 510 | -8.9% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 825 | -8.8% | -5.5% | 25% | -10.3% | -12.9% | 842 | -9.1% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 2045 | -8.9% | -4.9% | 46% | -10.0% | -11.0% | 2074 | -8.8% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 359 | -8.9% | -85.4% | 22% | -39.0% | -48.4% | 448 | -11.5% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 502 | -9.8% | -5.0% | 30% | -13.7% | -17.0% | 510 | -10.3% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 457 | -10.4% | -74.4% | 24% | -24.1% | -31.5% | 457 | -10.4% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 825 | -10.8% | -63.5% | 22% | -23.6% | -29.4% | 842 | -11.5% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 825 | -11.1% | -5.2% | 27% | -14.8% | -17.3% | 842 | -11.3% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 502 | -16.4% | -52.5% | 21% | -29.6% | -40.3% | 510 | -17.1% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 722 | -17.6% | -78.4% | 21% | -32.5% | -38.4% | 730 | -18.1% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 66243 | -8.5% | -5.0% | 4% | 70124 | -8.5% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 10040 | -17.6% | -17.9% | 7% | 10588 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 3608 | -29.1% | -55.3% | 22% | 3912 | -28.5% |

## Reality check: paper M2 vs the lab

238 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -4.0% per trade, the lab's K simulation -7.4%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 238 | -4.0% | -52.7% | 47% |
| flow | 228 | -4.5% | -52.7% | 46% |
| busy | 237 | -3.8% | -52.7% | 47% |
| swap | 148 | +5.5% | +55.9% | 55% |
| swapflow | 142 | +6.0% | +55.9% | 56% |
| notdump | 237 | -4.2% | -52.7% | 47% |
| m2 | 227 | -4.3% | -52.7% | 47% |
| smart | 113 | +0.4% | +52.9% | 52% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
