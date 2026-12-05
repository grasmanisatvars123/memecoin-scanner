# Strategy lab

Updated 2026-12-05 05:37 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1588 checked coins scored (1369 forward), 50843 brand-new launches. Smart wallets known: 964.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 200 | +122.8% | -11.9% | 42% | -5.8% | -117.2% | 327 | +71.9% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 315 | +73.4% | -10.5% | 40% | -5.5% | -79.0% | 335 | +67.5% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 468 | +50.3% | -11.1% | 38% | -5.0% | -52.5% | 534 | +45.8% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 478 | +46.0% | -27.3% | 38% | -9.1% | -54.9% | 562 | +38.7% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1206 | +16.4% | -5.9% | 29% | -5.4% | -23.7% | 1402 | +14.6% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1369 | +15.5% | -7.3% | 28% | -4.5% | -20.1% | 1588 | +14.2% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 200 | +7.9% | +33.6% | 57% | +3.6% | -2.8% | 327 | +6.9% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 200 | +7.8% | -6.0% | 48% | +3.6% | -4.7% | 327 | +3.9% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 200 | +5.6% | -87.5% | 24% | -48.7% | -62.3% | 327 | -0.8% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 315 | +3.4% | -33.1% | 43% | -0.0% | -6.4% | 335 | +2.5% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 478 | +2.9% | +20.0% | 55% | +1.0% | -3.5% | 562 | +2.4% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 478 | +2.6% | -89.4% | 26% | -23.2% | -32.4% | 562 | -2.6% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 468 | +2.5% | +4.0% | 51% | +0.2% | -4.2% | 534 | +2.2% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 200 | +2.0% | +18.7% | 64% | -0.3% | -4.7% | 327 | +0.4% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 478 | +1.4% | -29.2% | 44% | -1.1% | -6.6% | 562 | +0.8% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 315 | +1.1% | +2.5% | 50% | -2.0% | -7.0% | 335 | +1.4% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 200 | +0.3% | +4.4% | 53% | -2.0% | -6.0% | 327 | -0.8% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 468 | -0.1% | -27.8% | 42% | -2.2% | -7.8% | 534 | -0.8% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 579 | -0.1% | -54.4% | 24% | -18.4% | -26.1% | 682 | -3.0% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1206 | -0.5% | -5.4% | 39% | -3.1% | -5.6% | 1402 | -0.2% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 468 | -1.4% | -1.3% | 49% | -2.7% | -5.6% | 534 | -1.8% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1206 | -1.4% | -14.2% | 32% | -4.1% | -7.0% | 1402 | -1.4% |
| all+K | every checked coin | stop -50%, out at +60% | 1369 | -1.4% | -5.9% | 38% | -3.8% | -6.1% | 1588 | -1.1% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 468 | -1.6% | +12.4% | 57% | -2.9% | -6.1% | 534 | -1.8% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 315 | -1.7% | +15.7% | 60% | -3.4% | -7.2% | 335 | -1.6% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 478 | -1.9% | +17.0% | 60% | -2.9% | -6.2% | 562 | -1.9% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 348 | -2.0% | -4.5% | 42% | -3.5% | -8.5% | 404 | -2.3% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 478 | -2.1% | +4.3% | 52% | -3.1% | -6.0% | 562 | -2.6% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1369 | -2.1% | -18.1% | 32% | -4.4% | -7.3% | 1588 | -1.9% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 315 | -2.4% | +1.7% | 50% | -4.1% | -7.4% | 335 | -3.0% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1206 | -2.8% | -5.4% | 38% | -5.4% | -7.1% | 1402 | -2.7% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1206 | -3.2% | -4.9% | 43% | -5.9% | -7.7% | 1402 | -2.8% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1369 | -3.2% | -5.9% | 37% | -5.6% | -7.1% | 1588 | -2.9% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 348 | -3.4% | -5.0% | 34% | -5.5% | -11.6% | 404 | -3.7% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1369 | -3.8% | -5.0% | 43% | -6.1% | -7.8% | 1588 | -3.0% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 579 | -4.3% | -4.7% | 42% | -5.3% | -9.3% | 682 | -4.3% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 579 | -4.6% | -5.2% | 34% | -6.4% | -11.0% | 682 | -4.9% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 315 | -4.8% | -15.7% | 33% | -7.9% | -12.9% | 335 | -5.5% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 348 | -5.0% | -4.5% | 42% | -6.3% | -9.4% | 404 | -5.6% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 348 | -5.8% | -3.2% | 47% | -7.2% | -10.6% | 404 | -5.8% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 200 | -5.8% | -13.1% | 33% | -10.6% | -15.7% | 327 | -10.4% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1369 | -5.9% | -13.5% | 25% | -8.5% | -10.7% | 1588 | -5.6% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 579 | -6.4% | -4.8% | 40% | -7.2% | -9.7% | 682 | -6.7% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1206 | -6.9% | -13.1% | 25% | -9.3% | -11.6% | 1402 | -6.7% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 579 | -7.4% | -4.2% | 45% | -8.2% | -11.0% | 682 | -7.1% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1206 | -7.7% | -52.2% | 20% | -17.9% | -22.5% | 1402 | -7.8% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 348 | -8.0% | -50.8% | 24% | -27.0% | -41.9% | 404 | -6.0% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 315 | -8.2% | -73.3% | 26% | -28.2% | -35.8% | 335 | -8.6% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 468 | -8.5% | -13.9% | 30% | -11.1% | -14.8% | 534 | -8.6% |
| all+hold | every checked coin | hold 55 min | 1369 | -8.9% | -53.8% | 20% | -17.9% | -22.5% | 1588 | -9.7% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 348 | -9.5% | -5.1% | 30% | -15.0% | -18.9% | 404 | -8.6% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 579 | -9.6% | -5.5% | 28% | -14.9% | -18.0% | 682 | -8.9% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 579 | -10.2% | -5.9% | 25% | -12.1% | -15.2% | 682 | -9.7% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 478 | -10.4% | -14.4% | 31% | -12.8% | -16.7% | 562 | -9.7% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 348 | -10.6% | -5.6% | 26% | -12.9% | -16.6% | 404 | -10.6% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 468 | -13.2% | -78.5% | 22% | -36.3% | -43.6% | 534 | -10.3% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 46962 | -8.6% | -5.0% | 4% | 50843 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 7032 | -17.6% | -17.7% | 7% | 7580 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 2571 | -30.0% | -49.9% | 20% | 2875 | -29.1% |

## Reality check: paper M2 vs the lab

143 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -2.7% per trade, the lab's K simulation -5.5%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 143 | -2.7% | -51.4% | 48% |
| flow | 135 | -2.7% | -51.4% | 48% |
| busy | 142 | -2.4% | -27.9% | 49% |
| swap | 100 | +5.8% | +56.1% | 56% |
| swapflow | 95 | +7.0% | +56.1% | 57% |
| notdump | 142 | -3.1% | -52.1% | 48% |
| m2 | 134 | -2.3% | -27.9% | 48% |
| smart | 67 | -4.9% | -52.7% | 48% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
