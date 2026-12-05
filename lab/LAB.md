# Strategy lab

Updated 2026-12-05 11:06 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1707 checked coins scored (1488 forward), 53739 brand-new launches. Smart wallets known: 1051.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 228 | +105.6% | -14.0% | 41% | -7.3% | -105.0% | 355 | +64.9% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 347 | +69.1% | -11.2% | 40% | -5.0% | -69.5% | 367 | +64.0% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 505 | +45.1% | -11.8% | 38% | -6.2% | -50.3% | 571 | +41.4% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 519 | +43.0% | -29.7% | 38% | -7.9% | -50.1% | 603 | +36.6% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1307 | +14.4% | -6.2% | 28% | -5.7% | -22.6% | 1503 | +13.0% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1488 | +14.1% | -7.5% | 27% | -4.3% | -18.7% | 1707 | +13.1% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 228 | +4.8% | +22.3% | 54% | +1.0% | -5.0% | 355 | +5.0% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 228 | +4.0% | -29.2% | 46% | +0.3% | -7.5% | 355 | +1.7% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 347 | +2.3% | -34.7% | 42% | -0.8% | -7.0% | 367 | +1.6% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 228 | +2.0% | +19.3% | 64% | +0.1% | -4.2% | 355 | +0.6% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 519 | +1.5% | +17.3% | 54% | -0.2% | -4.6% | 603 | +1.2% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 505 | +1.1% | +0.3% | 50% | -0.9% | -5.2% | 571 | +1.1% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 228 | +0.3% | +4.5% | 54% | -1.7% | -5.5% | 355 | -0.7% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 519 | +0.0% | -33.7% | 43% | -2.3% | -7.6% | 603 | -0.4% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 347 | -0.1% | -0.3% | 50% | -2.9% | -7.7% | 367 | +0.3% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 519 | -0.2% | -88.7% | 25% | -24.0% | -32.7% | 603 | -4.6% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 228 | -0.7% | -86.7% | 23% | -48.2% | -60.4% | 355 | -4.3% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 347 | -0.9% | +15.7% | 60% | -2.4% | -6.1% | 367 | -0.8% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 505 | -1.1% | -0.3% | 50% | -2.3% | -5.1% | 571 | -1.4% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1307 | -1.2% | -5.5% | 38% | -3.6% | -6.0% | 1503 | -0.9% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 505 | -1.2% | +13.3% | 58% | -2.5% | -5.6% | 571 | -1.4% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 505 | -1.6% | -31.6% | 41% | -3.6% | -9.0% | 571 | -2.1% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 347 | -1.6% | +3.7% | 51% | -3.2% | -6.4% | 367 | -2.2% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 519 | -1.7% | +16.6% | 60% | -2.5% | -5.7% | 603 | -1.7% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 519 | -1.9% | +4.5% | 52% | -2.8% | -5.6% | 603 | -2.4% |
| all+K | every checked coin | stop -50%, out at +60% | 1488 | -2.1% | -6.1% | 38% | -4.2% | -6.5% | 1707 | -1.7% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1307 | -2.3% | -15.1% | 31% | -4.8% | -7.6% | 1503 | -2.1% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 373 | -2.4% | -4.6% | 41% | -3.8% | -8.6% | 429 | -2.6% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1307 | -2.7% | -5.4% | 38% | -5.1% | -6.7% | 1503 | -2.6% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1488 | -2.8% | -18.3% | 31% | -5.0% | -7.7% | 1707 | -2.6% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1488 | -3.1% | -5.7% | 38% | -5.2% | -6.8% | 1707 | -2.8% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1307 | -3.1% | -4.9% | 43% | -5.6% | -7.3% | 1503 | -2.7% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1488 | -3.7% | -5.0% | 43% | -5.8% | -7.5% | 1707 | -3.0% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 347 | -3.7% | -15.5% | 33% | -6.5% | -11.4% | 367 | -4.4% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 619 | -3.9% | -66.0% | 23% | -21.0% | -28.3% | 722 | -6.1% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 373 | -4.6% | -4.5% | 41% | -5.8% | -8.8% | 429 | -5.2% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 373 | -4.8% | -5.0% | 33% | -6.8% | -12.6% | 429 | -4.9% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 619 | -4.9% | -4.9% | 40% | -5.9% | -9.8% | 722 | -4.8% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 373 | -5.3% | -3.6% | 46% | -6.7% | -9.9% | 429 | -5.4% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 228 | -5.8% | -13.4% | 32% | -10.0% | -14.9% | 355 | -10.0% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1488 | -5.8% | -13.4% | 25% | -8.2% | -10.3% | 1707 | -5.6% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 619 | -6.0% | -4.8% | 40% | -6.7% | -9.1% | 722 | -6.3% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 619 | -6.0% | -5.3% | 32% | -7.6% | -12.2% | 722 | -6.1% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1307 | -6.9% | -13.1% | 24% | -9.0% | -11.3% | 1503 | -6.6% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 619 | -7.1% | -4.2% | 45% | -7.9% | -10.5% | 722 | -6.8% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 505 | -8.1% | -14.0% | 30% | -10.5% | -14.1% | 571 | -8.2% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 347 | -9.1% | -74.0% | 25% | -27.2% | -34.9% | 367 | -9.4% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1307 | -9.3% | -52.1% | 20% | -18.8% | -23.2% | 1503 | -9.3% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 519 | -9.6% | -15.0% | 31% | -11.8% | -15.6% | 603 | -9.0% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 619 | -10.3% | -5.9% | 25% | -12.0% | -15.0% | 722 | -9.8% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 373 | -10.3% | -5.4% | 25% | -12.4% | -15.9% | 429 | -10.3% |
| all+hold | every checked coin | hold 55 min | 1488 | -10.4% | -53.9% | 19% | -18.7% | -23.0% | 1707 | -10.9% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 373 | -10.6% | -50.0% | 22% | -28.3% | -42.3% | 429 | -8.3% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 373 | -10.6% | -5.1% | 28% | -15.8% | -19.5% | 429 | -9.6% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 619 | -11.3% | -5.8% | 26% | -16.2% | -19.2% | 722 | -10.4% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 505 | -15.9% | -78.7% | 22% | -37.3% | -44.2% | 571 | -12.9% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 49858 | -8.6% | -5.0% | 4% | 53739 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 7491 | -17.6% | -17.7% | 7% | 8039 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 2720 | -29.9% | -53.8% | 20% | 3024 | -29.1% |

## Reality check: paper M2 vs the lab

156 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -3.8% per trade, the lab's K simulation -6.6%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 156 | -3.8% | -52.7% | 47% |
| flow | 148 | -3.8% | -52.7% | 47% |
| busy | 155 | -3.5% | -52.7% | 48% |
| swap | 107 | +4.9% | +56.1% | 55% |
| swapflow | 102 | +6.0% | +56.1% | 56% |
| notdump | 155 | -4.2% | -52.7% | 47% |
| m2 | 147 | -3.5% | -52.7% | 48% |
| smart | 73 | -5.0% | -52.7% | 48% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
