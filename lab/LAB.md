# Strategy lab

Updated 2026-12-12 14:48 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 5492 checked coins scored (5463 forward), 126142 brand-new launches. Smart wallets known: 2506.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 1896 | +160541.4% | -75.3% | 20% | -22.3% | -160490.8% | 1904 | +159866.6% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 4845 | +77118.6% | -58.4% | 18% | +10.3% | -50140.9% | 4872 | +76690.9% |
| all+hold | every checked coin | hold 55 min | 5463 | +68401.1% | -57.9% | 18% | +15.7% | -44464.2% | 5492 | +68039.7% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 1561 | +24.0% | -74.4% | 21% | -12.9% | -40.5% | 1561 | +24.0% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1561 | +12.8% | -12.8% | 39% | +9.8% | +5.5% | 1561 | +12.8% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 1842 | +9.9% | -82.5% | 21% | -22.2% | -45.0% | 1850 | +9.7% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1896 | +4.9% | -13.7% | 36% | +1.4% | -1.7% | 1904 | +4.8% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 1047 | +3.0% | -22.9% | 39% | -0.5% | -4.6% | 1136 | +2.1% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 1561 | +2.2% | -16.0% | 33% | -1.5% | -4.3% | 1561 | +2.2% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 1561 | +1.8% | -37.7% | 42% | +1.0% | -2.3% | 1561 | +1.8% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1842 | +1.6% | -28.1% | 37% | -0.8% | -4.5% | 1850 | +1.6% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 5463 | +0.8% | -7.5% | 28% | -0.6% | -2.5% | 5492 | +0.9% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 4845 | -0.5% | -6.7% | 28% | -1.9% | -3.7% | 4872 | -0.5% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 1047 | -1.0% | -43.4% | 42% | -1.7% | -6.0% | 1136 | -1.4% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 1896 | -1.8% | -45.1% | 39% | -4.0% | -6.9% | 1904 | -1.8% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 1561 | -2.5% | +38.2% | 52% | -3.0% | -5.7% | 1561 | -2.5% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 1842 | -3.1% | -45.2% | 40% | -3.6% | -6.9% | 1850 | -3.2% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 1896 | -3.5% | -16.9% | 30% | -6.5% | -8.7% | 1904 | -3.6% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 1561 | -3.6% | +25.0% | 54% | -4.3% | -5.7% | 1561 | -3.6% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 1047 | -3.9% | -15.8% | 32% | -6.4% | -9.4% | 1136 | -5.6% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 1561 | -4.1% | +25.0% | 61% | -4.6% | -6.3% | 1561 | -4.1% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 1047 | -4.3% | +11.8% | 51% | -4.6% | -8.2% | 1136 | -3.6% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 5463 | -4.4% | -14.8% | 25% | -5.5% | -7.1% | 5492 | -4.3% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 1047 | -4.4% | +23.8% | 52% | -4.8% | -6.7% | 1136 | -4.0% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 1047 | -4.6% | +25.0% | 61% | -4.8% | -7.1% | 1136 | -4.4% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 1184 | -4.6% | -5.0% | 28% | -7.6% | -10.1% | 1192 | -4.9% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 1842 | -4.7% | +13.2% | 52% | -5.1% | -6.5% | 1850 | -4.8% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 1842 | -4.7% | -15.5% | 32% | -6.4% | -8.7% | 1850 | -4.9% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 1842 | -4.9% | +3.5% | 50% | -5.1% | -7.8% | 1850 | -4.9% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 1896 | -5.6% | -1.6% | 49% | -6.2% | -7.5% | 1904 | -5.6% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 1842 | -5.8% | +25.0% | 59% | -5.9% | -7.7% | 1850 | -5.8% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 4845 | -5.9% | -14.9% | 25% | -7.1% | -8.7% | 4872 | -5.9% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 1896 | -6.4% | -4.8% | 48% | -6.7% | -9.3% | 1904 | -6.4% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 1896 | -6.6% | +25.0% | 57% | -7.2% | -8.7% | 1904 | -6.6% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 1184 | -6.6% | -4.7% | 38% | -7.0% | -8.8% | 1192 | -6.8% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 1184 | -7.0% | -5.0% | 32% | -7.5% | -11.2% | 1192 | -7.2% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 1968 | -7.0% | -4.9% | 39% | -7.3% | -8.6% | 1985 | -7.1% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 4845 | -7.1% | -23.9% | 31% | -8.1% | -9.6% | 4872 | -7.1% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 1968 | -7.5% | -5.1% | 27% | -9.6% | -11.8% | 1985 | -7.6% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 5463 | -7.6% | -27.5% | 31% | -8.5% | -9.9% | 5492 | -7.6% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 1184 | -7.7% | -4.3% | 43% | -8.0% | -10.1% | 1192 | -7.8% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 1184 | -7.8% | -4.8% | 38% | -8.2% | -11.1% | 1192 | -7.9% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 1968 | -8.4% | -4.4% | 43% | -8.6% | -10.2% | 1985 | -8.4% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 5463 | -8.7% | -5.5% | 40% | -9.1% | -9.8% | 5492 | -8.7% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 4845 | -8.8% | -5.3% | 39% | -9.3% | -10.1% | 4872 | -8.8% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 1968 | -8.9% | -5.0% | 37% | -9.2% | -11.5% | 1985 | -9.0% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 1968 | -9.2% | -5.2% | 30% | -9.6% | -12.4% | 1985 | -9.3% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 1184 | -9.4% | -5.3% | 23% | -11.3% | -13.6% | 1192 | -9.6% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 4845 | -9.7% | -5.9% | 38% | -10.2% | -11.4% | 4872 | -9.8% |
| all+K | every checked coin | stop -50%, out at +60% | 5463 | -10.0% | -6.8% | 38% | -10.3% | -11.6% | 5492 | -10.0% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 1968 | -10.2% | -5.6% | 24% | -11.3% | -13.2% | 1985 | -10.3% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 5463 | -10.2% | -5.0% | 45% | -10.7% | -11.4% | 5492 | -10.2% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 4845 | -10.3% | -4.9% | 45% | -10.8% | -11.6% | 4872 | -10.3% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 1184 | -13.0% | -25.1% | 22% | -22.4% | -26.5% | 1192 | -13.4% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 1968 | -14.4% | -51.8% | 21% | -21.2% | -24.5% | 1985 | -14.7% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 1047 | -18.0% | -79.4% | 20% | -31.4% | -37.1% | 1136 | -18.4% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 126142 | -8.6% | -5.0% | 4% | 126142 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 19448 | -18.4% | -18.4% | 7% | 19448 | -18.4% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 6474 | -30.2% | -57.9% | 24% | 6474 | -30.2% |

## Reality check: paper S vs the lab

196 paper S trades on coins the lab also scored, same entry (within 30 s): paper got -18.8% per trade, the lab's K simulation -18.9%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 196 | -18.8% | -53.7% | 28% |
| busy | 138 | -15.8% | -53.7% | 31% |
| swap | 96 | -18.7% | -53.8% | 30% |
| notdump | 171 | -16.9% | -53.7% | 30% |
| smart | 185 | -17.8% | -53.7% | 29% |
| flow | 104 | -12.0% | -53.7% | 33% |
| swapflow | 45 | -11.3% | -53.9% | 36% |
| m2 | 79 | -10.8% | -53.7% | 34% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
