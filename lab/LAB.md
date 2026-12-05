# Strategy lab

Updated 2026-12-05 20:59 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1967 checked coins scored (1748 forward), 60851 brand-new launches. Smart wallets known: 1191.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 444 | +48531.1% | -11.0% | 40% | +2.1% | -48304.1% | 464 | +46438.2% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1541 | +13977.0% | -7.1% | 28% | -5.4% | -13946.1% | 1737 | +12400.3% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1748 | +12323.0% | -8.2% | 27% | -4.2% | -12294.3% | 1967 | +10951.7% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 285 | +80.0% | -27.5% | 39% | -10.3% | -88.7% | 412 | +52.8% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 611 | +36.2% | -32.8% | 37% | -6.9% | -42.9% | 695 | +31.5% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 606 | +35.6% | -12.8% | 36% | -7.1% | -44.0% | 672 | +33.4% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 444 | +7.0% | -27.2% | 44% | +3.2% | -2.2% | 464 | +6.2% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 285 | +4.2% | +11.8% | 54% | +1.1% | -4.4% | 412 | +4.5% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 444 | +4.2% | +3.5% | 51% | +0.3% | -3.6% | 464 | +4.2% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 444 | +3.7% | +16.7% | 61% | +0.4% | -2.4% | 464 | +3.5% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 285 | +3.0% | -25.7% | 44% | -1.1% | -7.6% | 412 | +1.3% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 444 | +2.7% | +3.9% | 52% | -0.5% | -3.1% | 464 | +2.1% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 285 | +1.9% | +19.1% | 62% | +0.1% | -3.8% | 412 | +0.7% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1541 | +1.7% | -5.7% | 37% | -4.0% | -7.8% | 1737 | +1.7% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 611 | +1.0% | +11.8% | 53% | -0.9% | -4.7% | 695 | +0.9% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 285 | +0.7% | +4.1% | 52% | -1.1% | -4.7% | 412 | -0.3% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 606 | +0.5% | -2.4% | 49% | -2.0% | -5.7% | 672 | +0.5% |
| all+K | every checked coin | stop -50%, out at +60% | 1748 | +0.5% | -6.5% | 37% | -4.6% | -8.0% | 1967 | +0.5% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1541 | +0.4% | -18.1% | 31% | -5.3% | -9.4% | 1737 | +0.2% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 444 | -0.1% | -13.2% | 34% | -3.7% | -7.7% | 464 | -0.8% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 611 | -0.3% | -33.5% | 42% | -2.5% | -7.5% | 695 | -0.5% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 606 | -0.4% | -1.4% | 48% | -2.4% | -4.8% | 672 | -0.8% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1748 | -0.4% | -21.3% | 31% | -5.5% | -9.1% | 1967 | -0.5% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 606 | -0.5% | +11.4% | 57% | -2.6% | -5.2% | 672 | -0.8% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 611 | -1.0% | +16.6% | 59% | -2.4% | -5.1% | 695 | -1.1% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 611 | -1.1% | +3.3% | 51% | -2.4% | -4.9% | 695 | -1.6% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 606 | -1.9% | -33.6% | 40% | -4.7% | -9.2% | 672 | -2.3% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1541 | -3.1% | -5.4% | 37% | -5.1% | -6.8% | 1737 | -2.9% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1748 | -3.3% | -5.9% | 37% | -5.2% | -6.7% | 1967 | -3.0% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1541 | -3.6% | -5.0% | 43% | -5.7% | -7.5% | 1737 | -3.2% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1748 | -4.1% | -5.0% | 43% | -5.9% | -7.6% | 1967 | -3.4% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 431 | -4.7% | -4.8% | 40% | -5.9% | -10.4% | 487 | -4.6% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 285 | -4.8% | -13.1% | 33% | -8.2% | -12.7% | 412 | -8.8% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 431 | -5.1% | -4.6% | 40% | -6.2% | -8.8% | 487 | -5.6% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1748 | -5.9% | -13.4% | 25% | -8.0% | -10.1% | 1967 | -5.7% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 611 | -6.2% | -86.1% | 24% | -26.4% | -34.1% | 695 | -9.3% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 707 | -6.4% | -4.9% | 39% | -7.0% | -9.3% | 810 | -6.7% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 431 | -6.5% | -4.1% | 45% | -7.7% | -10.8% | 487 | -6.5% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 606 | -6.8% | -13.7% | 30% | -9.5% | -12.7% | 672 | -7.1% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 707 | -6.9% | -4.9% | 39% | -7.8% | -11.4% | 810 | -6.5% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1541 | -6.9% | -13.1% | 24% | -8.8% | -11.0% | 1737 | -6.7% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 611 | -7.9% | -13.6% | 31% | -10.0% | -13.4% | 695 | -7.5% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 707 | -8.0% | -4.3% | 44% | -8.7% | -11.3% | 810 | -7.7% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 431 | -8.1% | -5.1% | 32% | -9.8% | -15.2% | 487 | -7.8% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 707 | -8.6% | -63.5% | 22% | -23.6% | -30.0% | 810 | -9.9% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 707 | -8.8% | -5.3% | 31% | -10.3% | -14.5% | 810 | -8.5% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1541 | -9.0% | -55.2% | 19% | -19.4% | -23.6% | 1737 | -9.0% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 707 | -10.0% | -5.7% | 24% | -11.5% | -14.3% | 810 | -9.6% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 431 | -10.2% | -5.3% | 25% | -12.0% | -15.2% | 487 | -10.2% |
| all+hold | every checked coin | hold 55 min | 1748 | -10.4% | -56.1% | 19% | -19.6% | -23.7% | 1967 | -10.9% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 431 | -12.1% | -5.0% | 28% | -16.6% | -20.0% | 487 | -11.0% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 285 | -12.1% | -84.7% | 22% | -50.2% | -60.1% | 412 | -11.7% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 707 | -12.3% | -5.4% | 26% | -16.6% | -19.4% | 810 | -11.4% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 444 | -14.1% | -73.3% | 24% | -28.2% | -35.2% | 464 | -14.1% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 431 | -15.4% | -51.6% | 22% | -30.8% | -42.9% | 487 | -12.9% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 606 | -21.2% | -77.5% | 21% | -39.0% | -45.0% | 672 | -18.1% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 56970 | -8.6% | -5.0% | 4% | 60851 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 8698 | -17.6% | -17.8% | 7% | 9246 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 3075 | -30.0% | -55.6% | 21% | 3379 | -29.2% |

## Reality check: paper M2 vs the lab

197 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -6.4% per trade, the lab's K simulation -7.8%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 197 | -6.4% | -52.7% | 45% |
| flow | 188 | -6.9% | -52.8% | 44% |
| busy | 196 | -6.2% | -52.7% | 45% |
| swap | 123 | +2.9% | +55.9% | 53% |
| swapflow | 118 | +3.7% | +55.9% | 53% |
| notdump | 196 | -6.7% | -52.8% | 44% |
| m2 | 187 | -6.6% | -52.7% | 44% |
| smart | 98 | -6.3% | -52.7% | 46% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
