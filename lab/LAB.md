# Strategy lab

Updated 2026-12-03 22:03 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 716 checked coins scored (493 forward), 23791 brand-new launches. Smart wallets known: 560.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 120 | +6.9% | -4.6% | 46% | -6.5% | -19.0% | 179 | +3.7% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 160 | +3.6% | +19.6% | 58% | +1.4% | -6.3% | 244 | +1.9% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 120 | +1.6% | -4.6% | 45% | -11.3% | -23.1% | 179 | -2.0% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 139 | +1.1% | +10.3% | 53% | -1.8% | -9.7% | 205 | +0.8% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 160 | +0.2% | -6.6% | 46% | -4.0% | -13.0% | 244 | -0.8% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 437 | -0.2% | -7.8% | 38% | -7.9% | -10.9% | 634 | -0.8% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 120 | -0.7% | -4.0% | 48% | -13.6% | -25.6% | 179 | -2.7% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 120 | -0.7% | -9.2% | 34% | -14.8% | -28.0% | 179 | -2.4% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 437 | -1.2% | -10.2% | 37% | -8.9% | -12.6% | 634 | -0.6% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 493 | -1.7% | -9.9% | 36% | -8.5% | -11.4% | 716 | -1.4% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 103 | -2.2% | -2.9% | 48% | -5.8% | -14.0% | 124 | -1.4% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 160 | -2.3% | +14.9% | 57% | -3.4% | -8.8% | 244 | -3.4% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 437 | -2.5% | -5.8% | 41% | -10.2% | -13.4% | 634 | -1.7% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 437 | -3.3% | -7.5% | 28% | -8.6% | -12.1% | 634 | -1.5% |
| all+K | every checked coin | stop -50%, out at +60% | 493 | -3.3% | -13.2% | 35% | -10.2% | -13.7% | 716 | -2.3% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 139 | -3.4% | +5.5% | 53% | -5.2% | -10.4% | 205 | -3.7% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 437 | -3.5% | -22.8% | 30% | -11.2% | -15.3% | 634 | -3.0% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 103 | -3.8% | -11.3% | 39% | -11.3% | -18.2% | 124 | -7.0% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 139 | -3.8% | -7.3% | 40% | -10.3% | -17.2% | 205 | +1.6% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 160 | -3.8% | +17.8% | 60% | -5.2% | -10.9% | 244 | -3.1% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 493 | -4.1% | -6.9% | 39% | -10.9% | -13.9% | 716 | -2.3% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 493 | -4.4% | -8.9% | 27% | -10.3% | -13.7% | 716 | -1.5% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 493 | -4.7% | -28.0% | 29% | -11.6% | -15.6% | 716 | -3.8% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 225 | -5.1% | -5.1% | 40% | -12.3% | -20.0% | 332 | -4.9% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 103 | -5.5% | -22.6% | 38% | -9.6% | -19.8% | 124 | -6.9% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 103 | -6.0% | -2.8% | 48% | -7.5% | -13.5% | 124 | -7.4% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 139 | -6.2% | +10.3% | 55% | -8.1% | -13.7% | 205 | -5.1% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 225 | -6.4% | -5.0% | 41% | -13.3% | -20.1% | 332 | -7.3% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 103 | -7.2% | +4.8% | 52% | -9.1% | -15.4% | 124 | -6.4% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 225 | -7.6% | -24.9% | 31% | -16.2% | -23.8% | 332 | -7.1% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 139 | -8.1% | -22.6% | 40% | -11.4% | -21.1% | 205 | -7.0% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 225 | -8.8% | -5.0% | 43% | -15.8% | -22.7% | 332 | -7.8% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 493 | -9.1% | -17.0% | 23% | -15.5% | -18.7% | 716 | -7.5% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 160 | -9.2% | -21.0% | 39% | -16.6% | -23.5% | 244 | -7.0% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 437 | -10.5% | -15.3% | 25% | -15.9% | -18.7% | 634 | -8.7% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 120 | -14.0% | -7.2% | 31% | -20.7% | -27.3% | 179 | -10.5% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 437 | -15.0% | -53.5% | 20% | -24.2% | -30.3% | 634 | -13.2% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 139 | -15.2% | -11.2% | 30% | -19.9% | -25.0% | 205 | -13.4% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 160 | -17.6% | -10.4% | 32% | -22.1% | -27.2% | 244 | -13.5% |
| all+hold | every checked coin | hold 55 min | 493 | -17.8% | -55.3% | 19% | -26.0% | -31.7% | 716 | -16.8% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 225 | -17.8% | -81.8% | 22% | -31.1% | -39.8% | 332 | -18.3% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 225 | -18.0% | -10.3% | 27% | -22.7% | -27.7% | 332 | -14.1% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 103 | -19.0% | -17.2% | 28% | -23.5% | -28.5% | 124 | -18.8% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 103 | -19.1% | -69.9% | 26% | -34.3% | -43.9% | 124 | -19.0% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 120 | -19.7% | -12.0% | 22% | -24.4% | -29.9% | 179 | -16.7% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 120 | -19.7% | -90.2% | 22% | -40.8% | -51.5% | 179 | -11.3% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 225 | -19.7% | -14.3% | 23% | -23.1% | -27.8% | 332 | -16.0% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 160 | -23.1% | -96.9% | 27% | -34.4% | -46.1% | 244 | -26.1% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 139 | -29.7% | -76.2% | 22% | -42.6% | -51.5% | 205 | -16.8% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 4 | -38.1% | -100.8% | 25% | - | -149.1% | 14 | -42.4% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 4 | +38.0% | +56.0% | 75% | - | -11.7% | 14 | +34.0% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 4 | +12.2% | +28.8% | 75% | - | -22.0% | 14 | +16.7% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 4 | +18.9% | +28.8% | 75% | - | -4.0% | 14 | +17.3% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 4 | +7.6% | +20.1% | 50% | - | -77.7% | 14 | -3.5% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 4 | +28.7% | -7.0% | 25% | - | -44.2% | 14 | +11.3% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 4 | -29.9% | -55.7% | 25% | - | -105.9% | 14 | -11.2% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 19910 | -8.8% | -5.0% | 3% | 23791 | -8.8% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 3014 | -18.0% | -17.8% | 7% | 3562 | -18.0% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 1032 | -34.8% | -59.8% | 20% | 1336 | -31.7% |

## Reality check: paper M2 vs the lab

3 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got +56.3% per trade, the lab's K simulation +65.8%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 3 | +56.3% | +56.3% | 100% |
| flow | 3 | +56.3% | +56.3% | 100% |
| busy | 3 | +56.3% | +56.3% | 100% |
| swap | 3 | +56.3% | +56.3% | 100% |
| swapflow | 3 | +56.3% | +56.3% | 100% |
| notdump | 3 | +56.3% | +56.3% | 100% |
| m2 | 3 | +56.3% | +56.3% | 100% |
| smart | 1 | +56.3% | +56.3% | 100% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
