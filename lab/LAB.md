# Strategy lab

Updated 2026-12-03 14:28 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 522 checked coins scored (299 forward), 16122 brand-new launches. Smart wallets known: 488.

Read it with care: with 49 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 81 | +9.2% | +21.2% | 57% | +5.8% | -3.6% | 147 | +5.2% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 87 | +9.2% | +31.5% | 61% | +6.7% | -3.1% | 171 | +4.0% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 269 | +6.0% | -5.3% | 40% | -4.1% | -8.1% | 466 | +3.7% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 269 | +5.8% | -5.3% | 41% | -4.4% | -7.6% | 466 | +2.4% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 269 | +5.4% | -5.3% | 32% | -3.1% | -7.5% | 466 | +4.2% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 58 | +5.3% | -7.1% | 43% | -7.3% | -15.7% | 79 | -2.1% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 269 | +3.5% | -5.0% | 43% | -6.8% | -10.0% | 466 | +1.9% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 81 | +3.1% | -4.7% | 43% | -8.1% | -16.1% | 147 | +7.5% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 299 | +2.9% | -6.8% | 38% | -6.2% | -9.2% | 522 | +1.4% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 269 | +2.7% | -14.7% | 33% | -7.5% | -12.1% | 466 | +0.7% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 66 | +2.7% | -0.8% | 48% | -0.8% | -11.5% | 125 | +0.1% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 58 | +2.5% | +11.8% | 53% | -1.1% | -12.1% | 79 | +2.5% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 87 | +2.4% | -2.8% | 47% | -1.7% | -14.2% | 171 | -0.2% |
| all+K | every checked coin | stop -50%, out at +60% | 299 | +2.3% | -6.9% | 38% | -6.9% | -10.7% | 522 | +1.3% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 299 | +1.9% | -6.7% | 30% | -5.8% | -9.8% | 522 | +3.2% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 87 | +1.8% | +14.0% | 61% | +0.2% | -5.9% | 171 | -1.7% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 58 | +1.6% | -58.5% | 33% | -23.3% | -35.3% | 79 | -3.7% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 87 | +1.0% | -4.7% | 46% | -10.7% | -19.4% | 171 | -1.0% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 81 | +0.6% | +10.3% | 54% | -2.2% | -8.0% | 147 | -1.5% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 87 | +0.3% | +17.3% | 62% | -1.4% | -8.0% | 171 | -0.7% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 299 | +0.2% | -5.3% | 41% | -9.0% | -12.1% | 522 | +0.8% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 58 | -0.2% | +8.0% | 55% | -2.4% | -8.9% | 79 | -3.8% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 299 | -0.7% | -20.9% | 31% | -10.0% | -14.3% | 522 | -1.2% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 81 | -1.7% | +10.8% | 56% | -4.7% | -10.9% | 147 | -2.3% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 81 | -2.1% | -6.9% | 41% | -6.9% | -18.8% | 147 | -3.2% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 58 | -2.5% | +12.4% | 57% | -4.8% | -12.1% | 79 | -2.5% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 269 | -3.1% | -13.1% | 26% | -11.8% | -15.3% | 466 | -3.8% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 119 | -3.9% | -4.7% | 43% | -6.1% | -14.3% | 226 | -4.2% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 58 | -4.7% | -23.4% | 40% | -10.8% | -23.5% | 79 | -7.1% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 299 | -5.1% | -15.2% | 24% | -13.0% | -16.2% | 522 | -4.6% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 66 | -5.5% | -5.1% | 35% | -11.3% | -24.5% | 125 | -5.6% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 66 | -7.3% | -4.5% | 46% | -9.8% | -17.3% | 125 | -8.3% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 119 | -7.5% | -4.7% | 44% | -8.9% | -14.8% | 226 | -8.3% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 66 | -7.9% | -0.8% | 48% | -10.4% | -18.2% | 125 | -7.3% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 119 | -8.8% | -7.1% | 32% | -12.0% | -22.3% | 226 | -7.5% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 119 | -9.7% | -4.6% | 45% | -11.2% | -17.4% | 226 | -7.8% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 119 | -10.5% | -6.2% | 32% | -17.2% | -23.8% | 226 | -8.3% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 66 | -10.6% | -6.7% | 32% | -22.9% | -31.2% | 125 | -7.2% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 269 | -11.8% | -50.2% | 22% | -23.7% | -30.7% | 466 | -10.7% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 81 | -12.2% | -10.7% | 27% | -19.5% | -25.0% | 147 | -10.9% |
| all+hold | every checked coin | hold 55 min | 299 | -13.9% | -51.3% | 20% | -24.7% | -31.4% | 522 | -14.2% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 58 | -14.6% | -9.6% | 29% | -19.2% | -24.6% | 79 | -15.4% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 66 | -16.2% | -12.9% | 21% | -23.4% | -30.1% | 125 | -13.6% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 87 | -16.9% | -87.9% | 29% | -36.9% | -47.7% | 171 | -24.2% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 119 | -17.3% | -11.4% | 23% | -21.4% | -27.4% | 226 | -12.9% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 87 | -17.5% | -9.2% | 30% | -22.8% | -29.2% | 171 | -11.6% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 119 | -25.3% | -69.9% | 22% | -36.5% | -45.3% | 226 | -22.5% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 81 | -27.6% | -70.1% | 22% | -47.9% | -55.5% | 147 | -10.6% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 66 | -37.6% | -90.4% | 20% | -51.7% | -60.5% | 125 | -17.1% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 12241 | -8.6% | -5.0% | 3% | 16122 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 1715 | -18.3% | -18.1% | 7% | 2263 | -18.1% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 621 | -34.5% | -59.4% | 21% | 925 | -30.2% |

## Reality check: paper K vs the lab

261 paper K trades on coins the lab also scored, same entry (within 30 s): paper got -5.1% per trade, the lab's K simulation -14.0%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 261 | -5.1% | -31.9% | 39% |
| notdump | 232 | -1.3% | -18.7% | 42% |
| flow | 82 | +10.1% | +53.1% | 58% |
| swap | 99 | +14.1% | +55.8% | 56% |
| swapflow | 60 | +27.3% | +56.0% | 62% |
| busy | 81 | +11.8% | +53.3% | 62% |
| smart | 51 | +11.9% | +53.1% | 59% |

## Reality check: paper M vs the lab

57 paper M trades on coins the lab also scored, same entry (within 30 s): paper got +7.5% per trade, the lab's K simulation +2.5%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 57 | +7.5% | +53.3% | 56% |
| flow | 52 | +9.2% | +53.3% | 58% |
| busy | 34 | +17.6% | +54.8% | 68% |
| notdump | 56 | +8.6% | +53.3% | 57% |
| swap | 33 | +15.3% | +56.3% | 64% |
| swapflow | 30 | +18.5% | +56.3% | 67% |
| smart | 19 | +29.1% | +53.3% | 74% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
