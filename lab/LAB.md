# Strategy lab

Updated 2026-12-06 05:17 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1994 checked coins scored (1965 forward), 68172 brand-new launches. Smart wallets known: 1085.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 431 | +6.2% | -7.6% | 42% | -0.4% | -5.0% | 431 | +6.2% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 431 | +3.8% | -33.5% | 44% | +1.7% | -4.4% | 431 | +3.8% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 431 | +2.1% | -11.0% | 36% | -1.1% | -5.7% | 431 | +2.1% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 343 | +1.0% | -22.9% | 40% | -6.6% | -12.2% | 432 | -1.1% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 343 | -0.1% | -12.1% | 34% | -6.6% | -11.1% | 432 | -5.2% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 343 | -0.3% | -41.7% | 43% | -2.3% | -9.4% | 432 | -1.4% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 431 | -1.0% | +55.0% | 53% | -1.5% | -7.0% | 431 | -1.0% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 431 | -1.1% | +25.0% | 66% | -1.6% | -5.0% | 431 | -1.1% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 692 | -1.4% | -12.5% | 37% | -5.2% | -9.6% | 700 | -1.6% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1965 | -1.4% | -7.7% | 27% | -4.1% | -6.9% | 1994 | -1.1% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 699 | -1.7% | -42.3% | 42% | -3.1% | -8.0% | 707 | -2.0% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 699 | -1.9% | -29.7% | 37% | -7.0% | -11.8% | 707 | -1.9% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 343 | -2.4% | +55.0% | 53% | -3.0% | -9.0% | 432 | -0.9% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 431 | -2.4% | +25.0% | 56% | -2.8% | -6.0% | 431 | -2.4% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 699 | -2.9% | +48.1% | 53% | -3.3% | -7.6% | 707 | -3.0% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 343 | -3.0% | +25.0% | 64% | -3.5% | -7.5% | 432 | -2.8% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1730 | -3.4% | -6.3% | 28% | -5.3% | -8.0% | 1757 | -3.3% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 692 | -3.9% | +0.2% | 50% | -5.5% | -7.5% | 700 | -3.9% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 343 | -4.0% | +25.0% | 53% | -4.6% | -8.1% | 432 | -3.1% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 692 | -4.3% | +25.0% | 59% | -6.0% | -8.2% | 700 | -4.4% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 699 | -4.4% | +25.0% | 53% | -4.7% | -7.2% | 707 | -4.5% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 699 | -4.5% | +25.0% | 61% | -4.8% | -7.6% | 707 | -4.6% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1965 | -4.5% | -13.2% | 24% | -6.7% | -8.9% | 1994 | -4.4% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 692 | -4.7% | -45.5% | 39% | -6.0% | -10.9% | 700 | -4.9% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 486 | -4.9% | -4.7% | 40% | -5.8% | -10.2% | 494 | -5.2% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 486 | -4.9% | -4.5% | 41% | -5.7% | -8.3% | 494 | -5.2% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 692 | -5.1% | -1.3% | 50% | -5.8% | -9.9% | 700 | -5.1% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 692 | -5.2% | -13.8% | 30% | -8.9% | -12.0% | 700 | -5.5% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 699 | -5.5% | -13.2% | 32% | -8.6% | -12.0% | 707 | -5.9% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 798 | -6.1% | -4.8% | 40% | -6.6% | -8.7% | 815 | -6.2% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1730 | -6.2% | -13.1% | 24% | -8.2% | -10.4% | 1757 | -6.3% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 486 | -6.4% | -3.7% | 46% | -7.2% | -10.2% | 494 | -6.7% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 798 | -6.8% | -4.9% | 40% | -7.4% | -10.9% | 815 | -7.1% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 486 | -6.9% | -5.1% | 32% | -8.0% | -13.5% | 494 | -7.4% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 798 | -7.3% | -5.3% | 32% | -8.3% | -12.6% | 815 | -7.6% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 699 | -7.4% | -86.9% | 24% | -25.0% | -32.2% | 707 | -7.9% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1730 | -7.5% | -21.7% | 31% | -8.6% | -11.2% | 1757 | -7.6% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 798 | -7.7% | -4.1% | 46% | -8.2% | -10.6% | 815 | -7.8% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1965 | -7.8% | -25.5% | 31% | -8.8% | -11.2% | 1994 | -7.9% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1730 | -7.8% | -5.2% | 39% | -9.1% | -10.1% | 1757 | -7.8% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1965 | -8.0% | -5.4% | 39% | -9.1% | -10.1% | 1994 | -7.9% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1730 | -8.6% | -5.6% | 38% | -9.7% | -11.6% | 1757 | -8.7% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1730 | -8.9% | -4.8% | 45% | -10.2% | -11.4% | 1757 | -8.9% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 486 | -9.1% | -5.3% | 25% | -11.2% | -14.2% | 494 | -9.4% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 798 | -9.1% | -5.6% | 25% | -10.6% | -13.3% | 815 | -9.4% |
| all+K | every checked coin | stop -50%, out at +60% | 1965 | -9.2% | -6.1% | 38% | -10.1% | -11.9% | 1994 | -9.2% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1965 | -9.2% | -4.9% | 45% | -10.3% | -11.4% | 1994 | -9.2% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 431 | -9.3% | -75.4% | 25% | -23.9% | -31.5% | 431 | -9.3% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1730 | -9.4% | -56.1% | 19% | -18.6% | -22.6% | 1757 | -10.0% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 486 | -10.1% | -5.0% | 30% | -14.2% | -17.5% | 494 | -10.7% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 798 | -10.8% | -65.4% | 22% | -24.1% | -30.1% | 815 | -11.6% |
| all+hold | every checked coin | hold 55 min | 1965 | -10.9% | -56.3% | 19% | -19.0% | -22.8% | 1994 | -11.3% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 798 | -11.3% | -5.3% | 27% | -15.2% | -17.8% | 815 | -11.6% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 343 | -12.8% | -86.1% | 22% | -44.4% | -53.4% | 432 | -14.8% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 486 | -17.6% | -54.0% | 21% | -31.3% | -42.3% | 494 | -18.4% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 692 | -19.6% | -79.0% | 21% | -35.2% | -40.9% | 700 | -20.1% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 64291 | -8.5% | -5.0% | 4% | 68172 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 9768 | -17.6% | -17.9% | 7% | 10316 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 3471 | -29.4% | -55.3% | 22% | 3775 | -28.7% |

## Reality check: paper M2 vs the lab

233 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -4.8% per trade, the lab's K simulation -8.1%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 233 | -4.8% | -52.7% | 46% |
| flow | 223 | -5.3% | -52.7% | 46% |
| busy | 232 | -4.5% | -52.7% | 47% |
| swap | 146 | +4.9% | +55.9% | 55% |
| swapflow | 140 | +5.2% | +55.9% | 55% |
| notdump | 232 | -5.0% | -52.7% | 46% |
| m2 | 222 | -5.1% | -52.7% | 46% |
| smart | 109 | -0.6% | +52.9% | 51% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
