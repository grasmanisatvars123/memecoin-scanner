# Strategy lab

Updated 2026-12-05 09:04 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1664 checked coins scored (1445 forward), 52824 brand-new launches. Smart wallets known: 1033.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 218 | +109.8% | -16.1% | 40% | -8.2% | -110.4% | 345 | +66.4% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 338 | +70.2% | -11.5% | 39% | -5.8% | -72.0% | 358 | +65.0% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 492 | +46.0% | -11.8% | 38% | -6.7% | -51.9% | 558 | +42.1% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 507 | +43.8% | -31.4% | 37% | -8.2% | -51.5% | 591 | +37.2% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1267 | +14.2% | -6.5% | 28% | -6.6% | -24.0% | 1463 | +12.7% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1445 | +14.0% | -7.7% | 27% | -5.0% | -19.8% | 1664 | +13.0% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 218 | +4.6% | +20.8% | 54% | +0.6% | -5.5% | 345 | +4.8% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 218 | +4.0% | -29.2% | 45% | +0.1% | -7.8% | 345 | +1.6% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 338 | +2.0% | -34.9% | 42% | -1.2% | -7.4% | 358 | +1.3% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 507 | +1.5% | +17.3% | 54% | -0.3% | -4.7% | 591 | +1.2% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 218 | +1.1% | +17.2% | 62% | -1.0% | -5.3% | 345 | -0.1% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 492 | +1.1% | -0.8% | 50% | -1.1% | -5.4% | 558 | +1.0% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 507 | +0.0% | -33.7% | 43% | -2.3% | -7.7% | 591 | -0.4% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 338 | -0.2% | -1.6% | 50% | -3.1% | -8.0% | 358 | +0.1% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 218 | -0.3% | +3.8% | 52% | -2.4% | -6.3% | 345 | -1.1% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 507 | -0.4% | -89.7% | 24% | -24.7% | -33.6% | 591 | -4.8% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1267 | -1.2% | -5.6% | 38% | -3.8% | -6.2% | 1463 | -0.9% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 218 | -1.3% | -87.5% | 22% | -51.1% | -63.6% | 345 | -4.9% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 338 | -1.5% | +15.3% | 60% | -3.1% | -6.8% | 358 | -1.4% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 492 | -1.6% | -1.3% | 49% | -2.9% | -5.7% | 558 | -1.9% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 492 | -1.8% | -32.5% | 40% | -3.9% | -9.3% | 558 | -2.2% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 492 | -1.9% | +11.2% | 57% | -3.2% | -6.3% | 558 | -2.0% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 338 | -2.0% | +3.0% | 51% | -3.6% | -6.9% | 358 | -2.6% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 507 | -2.1% | +15.8% | 59% | -3.0% | -6.2% | 591 | -2.1% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 366 | -2.1% | -4.6% | 42% | -3.6% | -8.4% | 422 | -2.3% |
| all+K | every checked coin | stop -50%, out at +60% | 1445 | -2.1% | -6.2% | 37% | -4.3% | -6.6% | 1664 | -1.7% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 507 | -2.1% | +3.6% | 52% | -3.1% | -5.9% | 591 | -2.6% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1267 | -2.4% | -15.9% | 31% | -4.9% | -7.8% | 1463 | -2.2% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1445 | -2.9% | -20.3% | 31% | -5.1% | -7.8% | 1664 | -2.6% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1267 | -2.9% | -5.4% | 38% | -5.5% | -7.1% | 1463 | -2.8% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1445 | -3.4% | -5.9% | 37% | -5.6% | -7.1% | 1664 | -3.0% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 610 | -3.4% | -69.5% | 23% | -20.8% | -28.1% | 713 | -5.7% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1267 | -3.5% | -5.0% | 43% | -6.0% | -7.7% | 1463 | -3.0% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1445 | -4.0% | -5.0% | 43% | -6.2% | -7.8% | 1664 | -3.2% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 366 | -4.1% | -5.1% | 34% | -6.1% | -12.0% | 422 | -4.3% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 338 | -4.6% | -15.4% | 33% | -7.5% | -12.3% | 358 | -5.3% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 366 | -4.7% | -4.5% | 42% | -5.9% | -8.9% | 422 | -5.3% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 610 | -4.8% | -4.9% | 41% | -5.8% | -9.7% | 713 | -4.7% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 366 | -5.4% | -3.4% | 47% | -6.7% | -10.0% | 422 | -5.5% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 610 | -5.6% | -5.3% | 33% | -7.3% | -11.9% | 713 | -5.8% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 610 | -6.0% | -4.8% | 40% | -6.8% | -9.2% | 713 | -6.4% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1445 | -6.3% | -13.6% | 25% | -8.8% | -10.9% | 1664 | -6.0% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 218 | -7.0% | -13.4% | 32% | -11.5% | -16.2% | 345 | -10.9% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 610 | -7.1% | -4.1% | 45% | -8.0% | -10.7% | 713 | -6.9% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1267 | -7.5% | -13.1% | 24% | -9.7% | -11.9% | 1463 | -7.1% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 492 | -9.0% | -14.1% | 30% | -11.5% | -15.0% | 558 | -9.0% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1267 | -9.6% | -53.2% | 20% | -19.3% | -23.7% | 1463 | -9.5% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 366 | -9.9% | -50.8% | 23% | -28.0% | -42.1% | 422 | -7.7% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 338 | -10.1% | -74.3% | 25% | -28.7% | -36.4% | 358 | -10.3% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 507 | -10.2% | -15.0% | 31% | -12.4% | -16.2% | 591 | -9.5% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 366 | -10.2% | -5.4% | 25% | -12.4% | -16.0% | 422 | -10.3% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 366 | -10.3% | -5.1% | 29% | -15.6% | -19.3% | 422 | -9.3% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 610 | -10.3% | -5.9% | 25% | -12.0% | -15.1% | 713 | -9.8% |
| all+hold | every checked coin | hold 55 min | 1445 | -10.6% | -54.5% | 19% | -19.1% | -23.5% | 1664 | -11.0% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 610 | -11.2% | -5.9% | 27% | -16.2% | -19.2% | 713 | -10.3% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 492 | -16.2% | -78.8% | 22% | -38.1% | -45.1% | 558 | -13.0% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 48943 | -8.6% | -5.0% | 4% | 52824 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 7372 | -17.6% | -17.8% | 7% | 7920 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 2671 | -30.2% | -55.0% | 20% | 2975 | -29.3% |

## Reality check: paper M2 vs the lab

151 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -4.3% per trade, the lab's K simulation -7.2%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 151 | -4.3% | -52.7% | 47% |
| flow | 143 | -4.3% | -52.7% | 47% |
| busy | 150 | -4.0% | -52.7% | 47% |
| swap | 105 | +5.0% | +56.1% | 55% |
| swapflow | 100 | +6.1% | +56.1% | 56% |
| notdump | 150 | -4.7% | -52.7% | 47% |
| m2 | 142 | -4.0% | -52.7% | 47% |
| smart | 70 | -4.4% | -52.1% | 49% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
