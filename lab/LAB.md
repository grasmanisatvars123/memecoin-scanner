# Strategy lab

Updated 2026-12-05 19:06 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1912 checked coins scored (1693 forward), 59012 brand-new launches. Smart wallets known: 1194.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 427 | +50463.8% | -10.5% | 40% | +2.7% | -50222.1% | 447 | +48204.8% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1490 | +14456.1% | -6.9% | 28% | -4.9% | -14422.4% | 1686 | +12776.0% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1693 | +12724.0% | -8.0% | 27% | -3.7% | -12692.9% | 1912 | +11267.3% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 273 | +85.3% | -26.7% | 40% | -9.0% | -90.7% | 400 | +55.6% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 593 | +38.6% | -31.7% | 38% | -5.8% | -42.9% | 677 | +33.5% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 587 | +37.4% | -12.4% | 37% | -6.7% | -44.7% | 653 | +35.0% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 427 | +7.9% | -25.7% | 44% | +4.0% | -1.6% | 447 | +7.0% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 427 | +5.0% | +5.1% | 52% | +1.0% | -3.0% | 447 | +5.0% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 273 | +4.8% | +19.8% | 54% | +1.5% | -4.0% | 400 | +4.9% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 273 | +4.1% | -25.7% | 45% | -0.1% | -6.8% | 400 | +2.1% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 427 | +3.9% | +17.0% | 61% | +0.5% | -2.3% | 447 | +3.8% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 427 | +3.1% | +3.9% | 52% | -0.3% | -2.9% | 447 | +2.4% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 273 | +2.0% | +19.5% | 62% | +0.2% | -3.9% | 400 | +0.7% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 593 | +1.9% | +16.7% | 54% | -0.0% | -3.9% | 677 | +1.7% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 587 | +1.0% | -1.3% | 49% | -1.6% | -5.3% | 653 | +0.9% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 593 | +0.9% | -33.3% | 43% | -1.5% | -6.5% | 677 | +0.4% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 427 | +0.9% | -12.1% | 35% | -2.8% | -7.0% | 447 | +0.1% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 273 | +0.7% | +4.1% | 52% | -1.2% | -4.9% | 400 | -0.4% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 587 | -0.2% | -1.4% | 49% | -2.4% | -4.8% | 653 | -0.6% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 587 | -0.4% | +11.2% | 57% | -2.6% | -5.3% | 653 | -0.7% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 593 | -0.6% | +3.6% | 51% | -2.0% | -4.5% | 677 | -1.2% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 593 | -0.7% | +16.8% | 59% | -2.0% | -4.9% | 677 | -0.8% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 587 | -1.2% | -33.5% | 40% | -4.1% | -8.7% | 653 | -1.7% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1490 | -1.8% | -5.6% | 38% | -4.0% | -6.4% | 1686 | -1.5% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1490 | -2.5% | -5.4% | 38% | -4.7% | -6.4% | 1686 | -2.5% |
| all+K | every checked coin | stop -50%, out at +60% | 1693 | -2.7% | -6.3% | 37% | -4.6% | -6.9% | 1912 | -2.3% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1693 | -2.9% | -5.9% | 37% | -4.8% | -6.4% | 1912 | -2.6% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1490 | -3.1% | -17.4% | 31% | -5.3% | -8.1% | 1686 | -2.9% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1490 | -3.2% | -5.0% | 43% | -5.4% | -7.2% | 1686 | -2.8% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1693 | -3.5% | -20.8% | 31% | -5.4% | -8.1% | 1912 | -3.2% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1693 | -3.8% | -5.0% | 43% | -5.7% | -7.4% | 1912 | -3.2% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 418 | -4.3% | -4.7% | 41% | -5.6% | -10.2% | 474 | -4.2% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 273 | -4.5% | -11.7% | 33% | -8.0% | -12.7% | 400 | -8.7% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 593 | -4.7% | -86.2% | 24% | -25.5% | -33.4% | 677 | -8.0% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 418 | -5.0% | -4.6% | 41% | -6.1% | -8.9% | 474 | -5.5% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1693 | -5.6% | -13.3% | 25% | -7.8% | -9.8% | 1912 | -5.4% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 688 | -6.0% | -4.8% | 40% | -6.7% | -9.0% | 791 | -6.4% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 587 | -6.2% | -13.3% | 30% | -9.0% | -12.3% | 653 | -6.6% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 688 | -6.4% | -4.9% | 40% | -7.3% | -11.0% | 791 | -6.1% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 418 | -6.5% | -3.8% | 46% | -7.7% | -10.8% | 474 | -6.4% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1490 | -6.6% | -13.0% | 24% | -8.6% | -10.8% | 1686 | -6.4% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 593 | -7.4% | -13.4% | 32% | -9.6% | -13.1% | 677 | -7.1% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 688 | -7.8% | -4.2% | 45% | -8.5% | -11.2% | 791 | -7.5% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 418 | -7.8% | -5.1% | 32% | -9.6% | -15.2% | 474 | -7.6% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 688 | -8.0% | -67.6% | 23% | -23.4% | -30.0% | 791 | -9.4% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 688 | -8.4% | -5.3% | 32% | -9.9% | -14.3% | 791 | -8.2% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 688 | -9.9% | -5.7% | 25% | -11.5% | -14.3% | 791 | -9.5% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 418 | -10.1% | -5.3% | 25% | -12.0% | -15.3% | 474 | -10.2% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 273 | -10.7% | -85.4% | 22% | -50.5% | -60.8% | 400 | -10.8% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 427 | -11.4% | -72.3% | 25% | -26.2% | -33.4% | 447 | -11.6% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 418 | -12.1% | -5.1% | 28% | -16.7% | -20.2% | 474 | -11.0% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 688 | -12.2% | -5.5% | 26% | -16.6% | -19.4% | 791 | -11.2% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1490 | -12.4% | -54.5% | 19% | -20.7% | -24.8% | 1686 | -12.0% |
| all+hold | every checked coin | hold 55 min | 1693 | -13.4% | -55.8% | 19% | -20.7% | -24.7% | 1912 | -13.5% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 418 | -15.0% | -54.0% | 22% | -30.9% | -43.4% | 474 | -12.5% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 587 | -20.1% | -77.6% | 21% | -38.5% | -44.6% | 653 | -17.0% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 55131 | -8.6% | -5.0% | 4% | 59012 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 8387 | -17.6% | -17.7% | 7% | 8935 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 2979 | -30.0% | -55.5% | 21% | 3283 | -29.2% |

## Reality check: paper M2 vs the lab

186 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -5.9% per trade, the lab's K simulation -8.2%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 186 | -5.9% | -52.7% | 45% |
| flow | 177 | -6.3% | -52.7% | 45% |
| busy | 185 | -5.6% | -52.7% | 45% |
| swap | 118 | +4.4% | +56.0% | 54% |
| swapflow | 113 | +5.4% | +56.1% | 55% |
| notdump | 185 | -6.2% | -52.7% | 45% |
| m2 | 176 | -6.0% | -52.7% | 45% |
| smart | 92 | -5.8% | -52.7% | 47% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
