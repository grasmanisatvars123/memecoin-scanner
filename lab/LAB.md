# Strategy lab

Updated 2026-12-05 22:56 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1828 checked coins scored (1799 forward), 62774 brand-new launches. Smart wallets known: 835.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 362 | +6.6% | -7.5% | 44% | -0.5% | -5.6% | 362 | +6.6% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 362 | -0.4% | -37.6% | 42% | -2.0% | -9.1% | 362 | -0.4% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 362 | -1.0% | -11.7% | 34% | -4.1% | -9.0% | 362 | -1.0% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 296 | -2.1% | -27.1% | 39% | -10.3% | -15.9% | 385 | -3.7% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 296 | -2.1% | -13.6% | 32% | -8.7% | -13.7% | 385 | -7.3% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 362 | -2.3% | +25.0% | 65% | -3.0% | -6.7% | 362 | -2.3% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 630 | -2.5% | -32.1% | 37% | -8.1% | -13.0% | 638 | -2.4% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1799 | -2.9% | -8.3% | 27% | -5.5% | -8.4% | 1828 | -2.6% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 296 | -2.9% | -43.3% | 42% | -4.0% | -12.1% | 385 | -3.5% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 362 | -3.1% | +43.0% | 51% | -3.7% | -9.6% | 362 | -3.1% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 296 | -3.2% | +15.7% | 52% | -4.0% | -10.4% | 385 | -1.3% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 623 | -3.3% | -12.9% | 36% | -7.5% | -11.8% | 631 | -3.5% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 630 | -3.4% | -43.3% | 41% | -4.4% | -9.9% | 638 | -3.6% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 362 | -3.5% | +25.0% | 55% | -3.9% | -7.4% | 362 | -3.5% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 630 | -3.6% | +17.5% | 52% | -4.1% | -8.6% | 638 | -3.7% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 296 | -3.7% | +25.0% | 62% | -4.3% | -8.5% | 385 | -3.3% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 623 | -3.9% | -0.1% | 50% | -5.7% | -7.8% | 631 | -4.0% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1582 | -4.2% | -7.1% | 28% | -6.3% | -9.0% | 1609 | -4.1% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 296 | -4.3% | +23.9% | 52% | -4.9% | -8.6% | 385 | -3.3% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 623 | -4.6% | +25.0% | 58% | -6.4% | -8.8% | 631 | -4.7% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 630 | -4.7% | +21.4% | 52% | -4.9% | -7.6% | 638 | -4.8% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 630 | -5.0% | +25.0% | 60% | -5.4% | -8.3% | 638 | -5.2% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 443 | -5.1% | -4.5% | 41% | -5.9% | -8.6% | 451 | -5.4% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 443 | -5.1% | -4.8% | 40% | -6.1% | -10.7% | 451 | -5.5% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 623 | -5.5% | -1.9% | 49% | -6.3% | -10.6% | 631 | -5.6% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 623 | -6.3% | -15.2% | 29% | -10.4% | -13.4% | 631 | -6.6% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1799 | -6.4% | -14.8% | 24% | -8.6% | -10.7% | 1828 | -6.2% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 630 | -6.5% | -86.9% | 24% | -26.1% | -33.7% | 638 | -7.0% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 726 | -6.5% | -4.8% | 40% | -7.0% | -9.2% | 743 | -6.6% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 623 | -6.7% | -46.8% | 38% | -7.6% | -13.0% | 631 | -6.9% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 443 | -6.7% | -3.7% | 46% | -7.6% | -10.8% | 451 | -7.1% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 630 | -6.8% | -13.9% | 30% | -10.3% | -13.6% | 638 | -7.3% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 443 | -7.2% | -5.0% | 32% | -8.5% | -14.2% | 451 | -7.8% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 726 | -7.3% | -4.9% | 40% | -8.0% | -11.6% | 743 | -7.6% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1582 | -7.3% | -14.0% | 23% | -9.5% | -11.6% | 1609 | -7.4% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 726 | -7.6% | -5.2% | 32% | -8.7% | -13.1% | 743 | -7.9% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1582 | -8.2% | -5.3% | 39% | -9.6% | -10.7% | 1609 | -8.1% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 726 | -8.3% | -4.1% | 46% | -8.8% | -11.4% | 743 | -8.4% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1799 | -8.4% | -5.7% | 38% | -9.7% | -10.7% | 1828 | -8.4% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1582 | -8.7% | -24.7% | 30% | -9.8% | -12.5% | 1609 | -8.8% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 726 | -9.0% | -66.8% | 22% | -23.5% | -30.0% | 743 | -9.8% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1582 | -9.1% | -5.7% | 38% | -10.2% | -12.2% | 1609 | -9.2% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1799 | -9.1% | -28.5% | 30% | -10.2% | -12.6% | 1828 | -9.2% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1582 | -9.3% | -55.8% | 19% | -19.4% | -23.6% | 1609 | -9.9% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1582 | -9.4% | -4.9% | 45% | -10.8% | -12.0% | 1609 | -9.4% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1799 | -9.8% | -5.0% | 44% | -11.1% | -12.2% | 1828 | -9.8% |
| all+K | every checked coin | stop -50%, out at +60% | 1799 | -9.9% | -6.9% | 37% | -10.9% | -12.8% | 1828 | -10.0% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 726 | -10.4% | -5.9% | 24% | -11.9% | -14.6% | 743 | -10.7% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 443 | -10.8% | -5.3% | 24% | -12.7% | -15.8% | 451 | -11.1% |
| all+hold | every checked coin | hold 55 min | 1799 | -10.9% | -56.2% | 19% | -19.7% | -23.8% | 1828 | -11.3% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 443 | -11.7% | -5.0% | 29% | -16.1% | -19.4% | 451 | -12.3% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 726 | -11.8% | -5.4% | 27% | -16.0% | -18.6% | 743 | -12.0% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 362 | -11.9% | -74.9% | 24% | -29.2% | -37.0% | 362 | -11.9% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 296 | -14.2% | -85.9% | 21% | -50.9% | -60.5% | 385 | -16.1% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 443 | -17.4% | -54.0% | 21% | -32.4% | -44.2% | 451 | -18.2% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 623 | -22.0% | -79.0% | 20% | -39.4% | -45.2% | 631 | -22.6% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 58893 | -8.6% | -5.0% | 4% | 62774 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 8949 | -17.6% | -17.8% | 7% | 9497 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 3170 | -30.0% | -55.6% | 21% | 3474 | -29.3% |

## Reality check: paper M2 vs the lab

206 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -6.6% per trade, the lab's K simulation -10.8%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 206 | -6.6% | -52.8% | 45% |
| flow | 197 | -7.0% | -52.8% | 44% |
| busy | 205 | -6.4% | -52.7% | 45% |
| swap | 131 | +2.4% | +55.9% | 53% |
| swapflow | 126 | +3.1% | +55.9% | 53% |
| notdump | 205 | -6.9% | -52.8% | 44% |
| m2 | 196 | -6.8% | -52.8% | 44% |
| smart | 89 | -5.4% | -52.8% | 47% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
