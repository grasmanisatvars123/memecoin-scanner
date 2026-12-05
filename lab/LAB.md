# Strategy lab

Updated 2026-12-05 21:23 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1793 checked coins scored (1764 forward), 61452 brand-new launches. Smart wallets known: 836.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 356 | +6.5% | -7.8% | 44% | -0.7% | -5.8% | 356 | +6.5% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 356 | -0.4% | -39.2% | 42% | -2.1% | -9.2% | 356 | -0.4% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 356 | -0.8% | -11.7% | 35% | -4.0% | -8.9% | 356 | -0.8% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 356 | -2.7% | +25.0% | 64% | -3.3% | -7.1% | 356 | -2.7% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 287 | -2.7% | -42.9% | 42% | -3.9% | -12.0% | 376 | -3.4% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 287 | -3.0% | +11.4% | 52% | -3.8% | -10.3% | 376 | -1.2% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1764 | -3.2% | -8.3% | 27% | -5.9% | -8.7% | 1793 | -2.9% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 356 | -3.5% | +26.9% | 51% | -4.1% | -10.0% | 356 | -3.5% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 618 | -3.6% | -33.3% | 37% | -9.3% | -14.0% | 626 | -3.5% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 287 | -3.7% | +25.0% | 62% | -4.2% | -8.5% | 376 | -3.3% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 610 | -3.7% | -0.2% | 50% | -5.6% | -7.7% | 618 | -3.8% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 356 | -3.7% | +25.0% | 55% | -4.2% | -7.8% | 356 | -3.7% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 618 | -3.8% | -43.7% | 41% | -4.8% | -10.3% | 626 | -4.0% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 618 | -3.8% | +11.9% | 52% | -4.3% | -8.8% | 626 | -3.9% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 610 | -4.1% | -12.8% | 36% | -8.5% | -12.4% | 618 | -4.3% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 610 | -4.4% | +25.0% | 58% | -6.3% | -8.6% | 618 | -4.5% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 287 | -4.4% | +22.8% | 52% | -5.0% | -8.8% | 376 | -3.3% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 287 | -4.6% | -27.9% | 38% | -12.4% | -18.0% | 376 | -5.7% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1552 | -4.6% | -7.1% | 28% | -6.8% | -9.4% | 1579 | -4.5% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 618 | -4.7% | +23.9% | 52% | -4.9% | -7.6% | 626 | -4.8% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 435 | -4.9% | -4.7% | 40% | -5.9% | -10.5% | 443 | -5.3% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 435 | -5.0% | -4.5% | 41% | -5.8% | -8.6% | 443 | -5.3% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 618 | -5.1% | +25.0% | 60% | -5.5% | -8.5% | 626 | -5.3% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 287 | -5.3% | -13.2% | 32% | -8.6% | -13.1% | 376 | -9.9% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 610 | -5.4% | -2.4% | 49% | -6.2% | -10.5% | 618 | -5.5% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 712 | -6.4% | -4.7% | 40% | -6.9% | -9.2% | 729 | -6.6% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 610 | -6.7% | -46.7% | 38% | -7.6% | -13.1% | 618 | -6.9% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1764 | -6.8% | -14.7% | 24% | -8.8% | -10.8% | 1793 | -6.5% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 435 | -6.8% | -3.7% | 46% | -7.6% | -10.8% | 443 | -7.1% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 435 | -6.9% | -5.0% | 32% | -8.1% | -13.9% | 443 | -7.5% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 618 | -6.9% | -86.3% | 24% | -26.9% | -34.5% | 626 | -7.5% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 712 | -7.4% | -4.9% | 39% | -8.2% | -11.9% | 729 | -7.8% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 610 | -7.7% | -15.2% | 29% | -10.4% | -13.6% | 618 | -8.0% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1552 | -7.8% | -14.0% | 23% | -9.7% | -11.8% | 1579 | -7.8% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 712 | -7.8% | -5.2% | 32% | -9.0% | -13.4% | 729 | -8.2% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1552 | -8.1% | -5.3% | 39% | -9.6% | -10.6% | 1579 | -8.1% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1764 | -8.3% | -5.7% | 38% | -9.6% | -10.6% | 1793 | -8.3% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 618 | -8.4% | -13.8% | 31% | -10.4% | -13.9% | 626 | -8.9% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 712 | -8.4% | -4.1% | 45% | -8.9% | -11.6% | 729 | -8.6% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1552 | -9.0% | -25.3% | 30% | -10.2% | -12.8% | 1579 | -9.1% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1552 | -9.2% | -55.4% | 19% | -19.4% | -23.7% | 1579 | -9.8% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1552 | -9.2% | -5.9% | 38% | -10.4% | -12.4% | 1579 | -9.3% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 712 | -9.3% | -66.8% | 22% | -24.2% | -30.6% | 729 | -10.2% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1764 | -9.4% | -28.6% | 30% | -10.4% | -12.9% | 1793 | -9.4% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1552 | -9.4% | -4.9% | 44% | -10.8% | -12.0% | 1579 | -9.3% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1764 | -9.8% | -5.0% | 44% | -11.0% | -12.2% | 1793 | -9.7% |
| all+K | every checked coin | stop -50%, out at +60% | 1764 | -10.0% | -6.9% | 37% | -11.0% | -13.0% | 1793 | -10.1% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 712 | -10.1% | -5.8% | 24% | -11.6% | -14.4% | 729 | -10.4% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 435 | -10.3% | -5.3% | 24% | -12.1% | -15.3% | 443 | -10.6% |
| all+hold | every checked coin | hold 55 min | 1764 | -10.7% | -56.2% | 18% | -19.7% | -23.8% | 1793 | -11.2% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 435 | -11.9% | -5.0% | 28% | -16.4% | -19.8% | 443 | -12.6% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 356 | -12.0% | -74.9% | 24% | -29.7% | -37.5% | 356 | -12.0% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 712 | -12.1% | -5.4% | 27% | -16.4% | -19.1% | 729 | -12.4% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 287 | -12.8% | -84.9% | 22% | -50.6% | -60.4% | 376 | -15.0% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 435 | -16.3% | -53.5% | 21% | -31.5% | -43.6% | 443 | -17.1% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 610 | -21.3% | -78.0% | 20% | -39.1% | -45.0% | 618 | -21.9% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 57571 | -8.6% | -5.0% | 4% | 61452 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 8771 | -17.6% | -17.8% | 7% | 9319 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 3103 | -30.1% | -55.7% | 21% | 3407 | -29.3% |

## Reality check: paper M2 vs the lab

199 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -6.4% per trade, the lab's K simulation -10.3%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 199 | -6.4% | -52.7% | 45% |
| flow | 190 | -6.8% | -52.8% | 44% |
| busy | 198 | -6.1% | -52.7% | 45% |
| swap | 125 | +2.8% | +55.9% | 53% |
| swapflow | 120 | +3.6% | +55.9% | 53% |
| notdump | 198 | -6.7% | -52.8% | 44% |
| m2 | 189 | -6.6% | -52.7% | 44% |
| smart | 87 | -5.6% | -52.8% | 47% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
