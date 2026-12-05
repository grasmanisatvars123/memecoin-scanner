# Strategy lab

Updated 2026-12-05 17:00 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1850 checked coins scored (1631 forward), 57293 brand-new launches. Smart wallets known: 1158.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 403 | +53467.3% | -10.5% | 40% | +1.0% | -53207.3% | 423 | +50938.1% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1437 | +14989.3% | -6.8% | 28% | -5.1% | -14954.0% | 1633 | +13190.6% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1631 | +13207.8% | -7.7% | 27% | -3.7% | -13175.0% | 1850 | +11645.0% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 261 | +90.9% | -23.9% | 40% | -7.7% | -93.2% | 388 | +58.5% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 561 | +40.2% | -12.0% | 37% | -5.9% | -45.7% | 627 | +37.4% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 570 | +39.7% | -30.6% | 38% | -6.6% | -45.1% | 654 | +34.3% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 403 | +7.4% | -30.3% | 44% | +3.2% | -2.4% | 423 | +6.5% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 261 | +5.3% | -21.6% | 46% | +0.9% | -5.9% | 388 | +2.8% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 261 | +5.3% | +19.8% | 54% | +1.8% | -3.9% | 388 | +5.2% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 403 | +4.0% | +3.3% | 51% | -0.2% | -4.2% | 423 | +4.1% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 403 | +3.5% | +16.6% | 61% | -0.1% | -3.0% | 423 | +3.4% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 403 | +2.8% | +3.9% | 52% | -0.8% | -3.5% | 423 | +2.1% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 570 | +2.5% | +17.1% | 54% | +0.4% | -3.5% | 654 | +2.1% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 261 | +2.0% | +17.9% | 62% | +0.1% | -4.1% | 388 | +0.7% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 570 | +1.9% | -32.2% | 43% | -0.5% | -5.6% | 654 | +1.3% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 561 | +1.3% | -1.3% | 49% | -1.5% | -5.3% | 627 | +1.2% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 403 | +0.8% | -13.1% | 34% | -3.1% | -7.4% | 423 | -0.1% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 261 | +0.2% | +3.3% | 52% | -1.7% | -5.5% | 388 | -0.7% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 561 | -0.2% | +11.2% | 57% | -2.4% | -5.1% | 627 | -0.5% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 561 | -0.2% | -1.4% | 49% | -2.4% | -4.9% | 627 | -0.6% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 570 | -0.5% | +16.6% | 60% | -1.9% | -4.8% | 654 | -0.7% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 561 | -0.8% | -31.6% | 40% | -3.8% | -8.4% | 627 | -1.3% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 570 | -0.8% | +3.9% | 52% | -2.2% | -4.8% | 654 | -1.4% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1437 | -1.7% | -5.6% | 38% | -3.9% | -6.4% | 1633 | -1.3% |
| all+K | every checked coin | stop -50%, out at +60% | 1631 | -2.5% | -6.3% | 38% | -4.4% | -6.7% | 1850 | -2.1% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1437 | -2.7% | -5.4% | 38% | -4.9% | -6.6% | 1633 | -2.6% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1437 | -2.9% | -17.2% | 31% | -5.1% | -8.0% | 1633 | -2.7% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1631 | -2.9% | -5.9% | 38% | -4.9% | -6.5% | 1850 | -2.6% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1631 | -3.2% | -20.6% | 31% | -5.1% | -7.9% | 1850 | -2.9% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1437 | -3.2% | -5.0% | 43% | -5.5% | -7.3% | 1633 | -2.8% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 570 | -3.4% | -86.3% | 25% | -25.0% | -33.1% | 654 | -7.0% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1631 | -3.7% | -5.0% | 43% | -5.6% | -7.4% | 1850 | -3.0% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 261 | -3.9% | -11.7% | 33% | -7.5% | -12.3% | 388 | -8.4% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 400 | -4.1% | -4.7% | 41% | -5.4% | -10.1% | 456 | -4.1% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 400 | -5.3% | -4.6% | 41% | -6.5% | -9.3% | 456 | -5.8% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1631 | -5.5% | -13.3% | 25% | -7.8% | -9.9% | 1850 | -5.4% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 662 | -5.9% | -4.9% | 40% | -6.8% | -10.5% | 765 | -5.6% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 561 | -6.2% | -13.3% | 31% | -9.1% | -12.4% | 627 | -6.5% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 662 | -6.2% | -63.9% | 23% | -22.1% | -29.0% | 765 | -7.9% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 400 | -6.3% | -3.8% | 46% | -7.6% | -10.8% | 456 | -6.3% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 662 | -6.3% | -4.8% | 40% | -7.0% | -9.3% | 765 | -6.6% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 400 | -6.6% | -5.1% | 32% | -8.5% | -14.1% | 456 | -6.5% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1437 | -6.7% | -13.1% | 25% | -8.7% | -10.9% | 1633 | -6.4% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 662 | -7.2% | -5.3% | 32% | -8.7% | -13.1% | 765 | -7.1% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 570 | -7.2% | -13.5% | 32% | -9.5% | -13.1% | 654 | -6.9% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 261 | -7.6% | -84.9% | 22% | -49.1% | -59.9% | 388 | -8.7% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 662 | -7.6% | -4.2% | 45% | -8.4% | -11.0% | 765 | -7.3% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 662 | -9.9% | -5.7% | 25% | -11.6% | -14.5% | 765 | -9.5% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 400 | -10.1% | -5.3% | 26% | -12.0% | -15.4% | 456 | -10.1% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 403 | -11.3% | -72.3% | 25% | -26.9% | -34.0% | 423 | -11.5% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 400 | -11.5% | -5.1% | 28% | -16.4% | -19.9% | 456 | -10.5% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 662 | -11.7% | -5.5% | 26% | -16.3% | -19.1% | 765 | -10.8% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1437 | -12.3% | -54.5% | 19% | -20.9% | -25.0% | 1633 | -11.9% |
| all+hold | every checked coin | hold 55 min | 1631 | -13.1% | -56.0% | 19% | -20.7% | -24.7% | 1850 | -13.2% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 400 | -13.7% | -53.4% | 22% | -30.2% | -43.3% | 456 | -11.2% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 561 | -18.9% | -77.6% | 21% | -38.2% | -44.6% | 627 | -15.9% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 53412 | -8.6% | -5.0% | 4% | 57293 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 8093 | -17.6% | -17.7% | 7% | 8641 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 2905 | -29.8% | -55.1% | 21% | 3209 | -29.0% |

## Reality check: paper M2 vs the lab

177 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -5.9% per trade, the lab's K simulation -7.8%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 177 | -5.9% | -52.7% | 45% |
| flow | 169 | -5.9% | -52.7% | 45% |
| busy | 176 | -5.6% | -52.7% | 46% |
| swap | 113 | +5.1% | +56.1% | 55% |
| swapflow | 108 | +6.1% | +56.1% | 56% |
| notdump | 176 | -6.2% | -52.7% | 45% |
| m2 | 168 | -5.7% | -52.7% | 45% |
| smart | 85 | -6.9% | -52.7% | 46% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
