# Strategy lab

Updated 2026-12-05 14:56 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1789 checked coins scored (1570 forward), 55694 brand-new launches. Smart wallets known: 1120.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 244 | +99.4% | -16.1% | 41% | -6.0% | -97.4% | 371 | +62.6% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 384 | +64.0% | -10.7% | 40% | -2.9% | -61.2% | 404 | +59.7% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 535 | +42.3% | -11.8% | 37% | -6.1% | -47.7% | 601 | +39.1% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 546 | +42.0% | -28.5% | 38% | -6.3% | -46.5% | 630 | +36.0% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1382 | +13.3% | -6.3% | 28% | -5.8% | -21.8% | 1578 | +12.0% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1570 | +13.2% | -7.4% | 28% | -4.3% | -17.9% | 1789 | +12.3% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 244 | +6.0% | -21.3% | 46% | +1.4% | -5.5% | 371 | +3.2% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 244 | +4.8% | +16.5% | 54% | +1.3% | -4.6% | 371 | +4.9% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 384 | +3.8% | -33.3% | 43% | +0.4% | -5.3% | 404 | +3.0% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 244 | +1.9% | +17.8% | 63% | +0.0% | -4.2% | 371 | +0.5% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 546 | +1.7% | -31.8% | 44% | -0.7% | -5.9% | 630 | +1.1% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 546 | +1.7% | +17.1% | 54% | +0.1% | -4.2% | 630 | +1.4% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 244 | +0.2% | +3.8% | 52% | -1.6% | -5.4% | 371 | -0.7% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 535 | +0.2% | -1.3% | 49% | -1.7% | -5.9% | 601 | +0.2% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 384 | -0.2% | -1.6% | 50% | -2.7% | -7.4% | 404 | +0.1% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 384 | -0.3% | +14.5% | 60% | -1.7% | -5.2% | 404 | -0.2% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 384 | -0.8% | +3.3% | 52% | -2.2% | -5.4% | 404 | -1.4% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 546 | -1.3% | -86.2% | 25% | -23.8% | -32.2% | 630 | -5.3% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 535 | -1.4% | -31.1% | 41% | -3.7% | -8.7% | 601 | -1.8% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 535 | -1.4% | +11.2% | 57% | -2.5% | -5.6% | 601 | -1.6% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 535 | -1.4% | -1.2% | 49% | -2.6% | -5.2% | 601 | -1.7% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 546 | -1.5% | +16.6% | 60% | -2.4% | -5.5% | 630 | -1.6% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 546 | -1.7% | +4.3% | 52% | -2.5% | -5.3% | 630 | -2.2% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1382 | -2.0% | -5.6% | 38% | -4.3% | -6.6% | 1578 | -1.6% |
| all+K | every checked coin | stop -50%, out at +60% | 1570 | -2.7% | -6.2% | 38% | -4.7% | -6.9% | 1789 | -2.2% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1382 | -2.8% | -16.0% | 31% | -5.1% | -7.9% | 1578 | -2.5% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1570 | -3.0% | -19.8% | 31% | -5.0% | -7.7% | 1789 | -2.7% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 384 | -3.0% | -14.5% | 33% | -5.5% | -10.2% | 404 | -3.7% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1382 | -3.1% | -5.4% | 38% | -5.4% | -7.0% | 1578 | -3.0% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 388 | -3.1% | -4.6% | 41% | -4.5% | -9.2% | 444 | -3.2% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1570 | -3.3% | -5.7% | 38% | -5.4% | -6.8% | 1789 | -3.0% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1382 | -3.6% | -5.0% | 43% | -5.9% | -7.6% | 1578 | -3.2% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 244 | -3.8% | -84.7% | 23% | -48.2% | -59.6% | 371 | -6.2% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1570 | -4.0% | -5.0% | 43% | -6.0% | -7.6% | 1789 | -3.3% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 244 | -4.3% | -13.1% | 33% | -8.2% | -13.1% | 371 | -8.8% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 641 | -4.8% | -57.1% | 23% | -21.3% | -28.4% | 744 | -6.8% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 388 | -5.1% | -4.6% | 41% | -6.2% | -9.1% | 444 | -5.6% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 388 | -5.2% | -5.0% | 33% | -7.1% | -12.8% | 444 | -5.2% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 641 | -5.3% | -4.9% | 40% | -6.2% | -10.0% | 744 | -5.1% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 388 | -5.6% | -3.7% | 46% | -6.9% | -10.1% | 444 | -5.7% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 641 | -5.9% | -5.2% | 33% | -7.6% | -12.0% | 744 | -6.0% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1570 | -6.0% | -13.4% | 25% | -8.3% | -10.3% | 1789 | -5.8% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 641 | -6.1% | -4.8% | 40% | -6.9% | -9.2% | 744 | -6.5% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1382 | -7.2% | -13.1% | 24% | -9.3% | -11.5% | 1578 | -6.9% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 641 | -7.3% | -4.2% | 45% | -8.1% | -10.7% | 744 | -7.0% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 535 | -7.6% | -13.8% | 30% | -9.9% | -13.4% | 601 | -7.8% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 546 | -8.5% | -13.9% | 32% | -10.5% | -14.2% | 630 | -8.0% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 641 | -10.2% | -5.9% | 25% | -11.9% | -14.9% | 744 | -9.8% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 388 | -10.5% | -5.3% | 25% | -12.5% | -16.0% | 444 | -10.5% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 388 | -10.6% | -5.0% | 28% | -15.6% | -19.2% | 444 | -9.6% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 641 | -10.8% | -5.4% | 27% | -15.6% | -18.5% | 744 | -10.0% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1382 | -11.3% | -53.6% | 20% | -20.2% | -24.4% | 1578 | -11.0% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 384 | -11.7% | -72.2% | 25% | -28.1% | -35.2% | 404 | -11.9% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 388 | -11.8% | -48.0% | 22% | -28.8% | -42.2% | 444 | -9.4% |
| all+hold | every checked coin | hold 55 min | 1570 | -12.1% | -54.9% | 19% | -20.0% | -24.1% | 1789 | -12.4% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 535 | -18.2% | -77.3% | 21% | -38.5% | -44.9% | 601 | -15.1% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 51813 | -8.6% | -5.0% | 4% | 55694 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 7822 | -17.6% | -17.7% | 7% | 8370 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 2822 | -30.0% | -55.1% | 21% | 3126 | -29.2% |

## Reality check: paper M2 vs the lab

166 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -5.2% per trade, the lab's K simulation -7.1%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 166 | -5.2% | -52.7% | 46% |
| flow | 158 | -5.3% | -52.7% | 46% |
| busy | 165 | -5.0% | -52.7% | 46% |
| swap | 109 | +5.3% | +56.1% | 55% |
| swapflow | 104 | +6.3% | +56.1% | 56% |
| notdump | 165 | -5.6% | -52.7% | 46% |
| m2 | 157 | -5.0% | -52.7% | 46% |
| smart | 78 | -6.8% | -52.7% | 46% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
