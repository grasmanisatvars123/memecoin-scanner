# Strategy lab

Updated 2026-12-03 20:09 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 651 checked coins scored (428 forward), 21879 brand-new launches. Smart wallets known: 546.

Read it with care: with 49 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 105 | +5.5% | -4.9% | 44% | -9.9% | -23.8% | 164 | +2.5% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 105 | +1.7% | -7.3% | 34% | -14.4% | -29.0% | 164 | -1.0% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 105 | +1.6% | -4.7% | 44% | -13.2% | -26.5% | 164 | -2.4% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 385 | +0.9% | -6.9% | 38% | -7.9% | -11.3% | 582 | -0.1% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 133 | +0.8% | +17.6% | 57% | -1.2% | -9.9% | 217 | -0.0% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 385 | -0.3% | -9.9% | 37% | -9.1% | -13.1% | 582 | -0.0% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 428 | -0.6% | -9.5% | 37% | -8.5% | -11.7% | 651 | -0.7% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 105 | -0.8% | -4.6% | 46% | -15.7% | -29.1% | 164 | -2.9% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 385 | -1.2% | -5.4% | 41% | -10.0% | -13.5% | 582 | -0.8% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 89 | -1.6% | -10.4% | 40% | -9.8% | -16.8% | 110 | -5.6% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 133 | -1.9% | -6.3% | 46% | -4.7% | -15.6% | 217 | -2.3% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 385 | -2.1% | -21.4% | 31% | -10.9% | -15.4% | 582 | -2.1% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 123 | -2.2% | +1.3% | 51% | -4.9% | -13.4% | 189 | -1.3% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 385 | -2.5% | -7.3% | 28% | -8.5% | -12.1% | 582 | -0.8% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 123 | -2.6% | -5.1% | 41% | -10.0% | -17.0% | 189 | +2.8% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 428 | -2.7% | -8.6% | 27% | -9.6% | -13.2% | 651 | -0.1% |
| all+K | every checked coin | stop -50%, out at +60% | 428 | -2.8% | -13.1% | 35% | -10.7% | -14.5% | 651 | -1.8% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 428 | -3.1% | -6.5% | 40% | -11.0% | -14.3% | 651 | -1.5% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 133 | -4.0% | +10.8% | 57% | -5.4% | -11.3% | 217 | -4.5% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 89 | -4.2% | -6.3% | 47% | -7.1% | -16.5% | 110 | -2.9% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 428 | -4.2% | -28.5% | 29% | -12.1% | -16.4% | 651 | -3.4% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 190 | -5.1% | -5.1% | 40% | -13.7% | -22.4% | 297 | -4.9% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 123 | -5.5% | +1.3% | 51% | -7.6% | -13.2% | 189 | -5.1% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 190 | -6.0% | -5.0% | 42% | -14.2% | -22.1% | 297 | -7.1% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 133 | -6.4% | +14.0% | 59% | -7.9% | -14.2% | 217 | -4.6% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 190 | -7.1% | -18.4% | 32% | -16.0% | -25.5% | 297 | -6.7% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 89 | -7.1% | -2.8% | 48% | -8.8% | -15.3% | 110 | -8.4% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 133 | -7.2% | -12.4% | 41% | -14.9% | -22.5% | 217 | -5.6% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 89 | -8.0% | -32.5% | 37% | -12.0% | -23.3% | 110 | -9.1% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 428 | -8.1% | -16.9% | 24% | -15.4% | -19.0% | 651 | -6.7% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 123 | -8.3% | -22.6% | 40% | -11.6% | -22.0% | 189 | -7.0% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 123 | -8.4% | +5.1% | 53% | -10.6% | -16.6% | 189 | -6.5% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 190 | -8.5% | -4.9% | 44% | -16.8% | -24.9% | 297 | -7.6% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 89 | -9.3% | +1.7% | 51% | -11.0% | -18.1% | 110 | -8.0% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 385 | -10.1% | -15.3% | 25% | -16.2% | -19.3% | 582 | -8.3% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 105 | -13.4% | -7.3% | 30% | -21.1% | -28.1% | 164 | -9.9% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 385 | -13.6% | -56.2% | 20% | -24.1% | -30.6% | 582 | -12.1% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 89 | -14.9% | -69.2% | 27% | -32.5% | -42.8% | 110 | -15.6% |
| all+hold | every checked coin | hold 55 min | 428 | -16.2% | -56.6% | 19% | -25.7% | -31.8% | 651 | -15.6% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 190 | -16.6% | -8.5% | 28% | -21.1% | -26.9% | 297 | -12.8% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 190 | -16.9% | -83.9% | 23% | -32.6% | -41.6% | 297 | -17.8% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 105 | -16.9% | -96.2% | 22% | -41.0% | -52.8% | 164 | -8.8% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 123 | -18.2% | -12.9% | 28% | -23.4% | -28.3% | 189 | -15.2% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 133 | -20.6% | -10.8% | 32% | -25.7% | -31.1% | 217 | -14.8% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 190 | -20.8% | -14.5% | 23% | -24.8% | -29.9% | 297 | -16.2% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 89 | -22.1% | -17.2% | 27% | -25.5% | -31.3% | 110 | -21.3% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 105 | -22.3% | -14.6% | 21% | -27.2% | -33.2% | 164 | -18.1% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 133 | -23.6% | -96.9% | 26% | -37.0% | -48.7% | 217 | -26.8% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 123 | -28.1% | -74.7% | 21% | -42.6% | -52.2% | 189 | -14.6% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 17998 | -8.8% | -5.0% | 3% | 21879 | -8.8% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 2677 | -17.7% | -17.5% | 7% | 3225 | -17.7% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 939 | -35.4% | -60.0% | 20% | 1243 | -31.9% |

## Reality check: paper K vs the lab

354 paper K trades on coins the lab also scored, same entry (within 30 s): paper got -7.7% per trade, the lab's K simulation -17.5%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 354 | -7.7% | -37.6% | 37% |
| notdump | 318 | -4.3% | -28.7% | 39% |
| flow | 110 | +2.4% | +34.4% | 53% |
| swap | 156 | +7.2% | +5.5% | 51% |
| swapflow | 89 | +14.0% | +55.2% | 55% |
| busy | 120 | +5.7% | +53.1% | 57% |
| smart | 75 | +2.4% | +53.0% | 51% |

## Reality check: paper M vs the lab

87 paper M trades on coins the lab also scored, same entry (within 30 s): paper got -0.1% per trade, the lab's K simulation -6.3%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 87 | -0.1% | +3.2% | 51% |
| flow | 81 | -0.2% | +3.2% | 51% |
| busy | 56 | +9.6% | +53.3% | 61% |
| notdump | 86 | +0.5% | +9.8% | 51% |
| swap | 55 | +7.2% | +56.3% | 58% |
| swapflow | 51 | +7.6% | +56.3% | 59% |
| smart | 30 | +19.3% | +54.8% | 67% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
