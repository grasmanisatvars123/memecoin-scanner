# Strategy lab

Updated 2026-12-05 07:27 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1630 checked coins scored (1411 forward), 51914 brand-new launches. Smart wallets known: 962.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 210 | +116.0% | -11.9% | 41% | -6.5% | -112.6% | 337 | +69.2% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 325 | +71.5% | -9.8% | 40% | -5.0% | -76.3% | 345 | +65.9% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 481 | +48.2% | -11.3% | 38% | -5.6% | -51.9% | 547 | +44.0% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 493 | +44.1% | -27.4% | 38% | -9.3% | -53.7% | 577 | +37.3% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1239 | +15.2% | -6.2% | 28% | -6.0% | -23.9% | 1435 | +13.6% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1411 | +14.3% | -7.5% | 28% | -5.2% | -20.3% | 1630 | +13.2% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 210 | +6.5% | -14.0% | 47% | +2.5% | -5.5% | 337 | +3.2% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 210 | +6.4% | +26.3% | 56% | +2.3% | -4.0% | 337 | +5.9% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 325 | +3.5% | -33.1% | 43% | +0.2% | -6.1% | 345 | +2.7% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 210 | +2.5% | +18.7% | 64% | +0.3% | -4.0% | 337 | +0.8% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 493 | +2.4% | +19.8% | 54% | +0.6% | -3.9% | 577 | +2.0% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 481 | +1.6% | +0.3% | 50% | -0.5% | -4.9% | 547 | +1.4% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 210 | +1.6% | -87.5% | 23% | -50.1% | -63.1% | 337 | -3.1% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 325 | +1.4% | +2.8% | 51% | -1.6% | -6.6% | 345 | +1.6% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 493 | +0.9% | -32.1% | 44% | -1.5% | -6.9% | 577 | +0.4% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 210 | +0.7% | +4.4% | 53% | -1.5% | -5.4% | 337 | -0.5% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 493 | +0.1% | -88.7% | 25% | -24.9% | -33.9% | 577 | -4.6% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 481 | -0.8% | -28.6% | 41% | -2.9% | -8.4% | 547 | -1.3% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 325 | -0.9% | +16.6% | 60% | -2.5% | -6.3% | 345 | -0.8% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1239 | -1.1% | -5.5% | 38% | -3.6% | -6.1% | 1435 | -0.7% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 481 | -1.3% | -1.2% | 49% | -2.6% | -5.4% | 547 | -1.7% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 481 | -1.5% | +11.6% | 57% | -2.8% | -6.0% | 547 | -1.7% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 493 | -1.5% | +17.3% | 60% | -2.5% | -5.7% | 577 | -1.6% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 325 | -1.6% | +3.3% | 51% | -3.3% | -6.6% | 345 | -2.3% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 493 | -1.8% | +4.4% | 52% | -2.7% | -5.6% | 577 | -2.3% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 357 | -1.9% | -4.4% | 42% | -3.4% | -8.3% | 413 | -2.2% |
| all+K | every checked coin | stop -50%, out at +60% | 1411 | -2.0% | -6.1% | 38% | -4.2% | -6.5% | 1630 | -1.6% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1239 | -2.0% | -15.5% | 32% | -4.6% | -7.5% | 1435 | -1.9% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 596 | -2.1% | -64.5% | 24% | -19.8% | -27.3% | 699 | -4.5% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1411 | -2.7% | -19.5% | 31% | -5.0% | -7.7% | 1630 | -2.5% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1239 | -2.8% | -5.4% | 38% | -5.4% | -7.0% | 1435 | -2.7% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1411 | -3.2% | -5.9% | 37% | -5.5% | -7.0% | 1630 | -2.8% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1239 | -3.3% | -4.9% | 43% | -5.8% | -7.6% | 1435 | -2.8% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 357 | -3.6% | -5.0% | 34% | -5.6% | -11.6% | 413 | -3.8% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1411 | -3.7% | -5.0% | 43% | -6.0% | -7.7% | 1630 | -3.0% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 325 | -4.3% | -15.4% | 34% | -7.3% | -12.2% | 345 | -5.0% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 596 | -4.5% | -4.8% | 41% | -5.5% | -9.5% | 699 | -4.5% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 357 | -4.7% | -4.4% | 42% | -5.9% | -9.0% | 413 | -5.3% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 596 | -5.1% | -5.3% | 33% | -6.9% | -11.5% | 699 | -5.3% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 357 | -5.2% | -2.9% | 47% | -6.6% | -9.9% | 413 | -5.3% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 210 | -6.0% | -12.4% | 33% | -10.6% | -15.5% | 337 | -10.4% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 596 | -6.0% | -4.8% | 41% | -6.8% | -9.2% | 699 | -6.4% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1411 | -6.1% | -13.6% | 25% | -8.7% | -10.8% | 1630 | -5.9% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 596 | -7.0% | -4.1% | 46% | -7.8% | -10.6% | 699 | -6.7% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1239 | -7.3% | -13.1% | 24% | -9.6% | -11.9% | 1435 | -7.0% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 481 | -8.7% | -14.0% | 30% | -11.2% | -14.8% | 547 | -8.8% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1239 | -9.1% | -53.2% | 20% | -19.0% | -23.5% | 1435 | -9.0% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 357 | -9.1% | -51.6% | 23% | -27.7% | -42.2% | 413 | -7.0% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 357 | -9.8% | -5.1% | 29% | -15.2% | -19.1% | 413 | -8.9% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 493 | -10.1% | -14.0% | 31% | -12.4% | -16.2% | 577 | -9.3% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 325 | -10.1% | -73.9% | 26% | -29.5% | -36.9% | 345 | -10.4% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 596 | -10.3% | -5.9% | 25% | -12.1% | -15.2% | 699 | -9.8% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 357 | -10.4% | -5.5% | 26% | -12.6% | -16.2% | 413 | -10.4% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 596 | -10.4% | -5.7% | 27% | -15.6% | -18.6% | 699 | -9.6% |
| all+hold | every checked coin | hold 55 min | 1411 | -10.5% | -54.5% | 19% | -19.3% | -23.7% | 1630 | -11.0% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 481 | -15.0% | -79.0% | 22% | -37.5% | -44.6% | 547 | -11.9% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 48033 | -8.6% | -5.0% | 4% | 51914 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 7212 | -17.6% | -17.7% | 7% | 7760 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 2629 | -30.1% | -53.6% | 20% | 2933 | -29.2% |

## Reality check: paper M2 vs the lab

150 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -3.7% per trade, the lab's K simulation -6.6%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 150 | -3.7% | -52.7% | 47% |
| flow | 142 | -3.7% | -52.7% | 47% |
| busy | 149 | -3.4% | -52.7% | 48% |
| swap | 105 | +5.0% | +56.1% | 55% |
| swapflow | 100 | +6.1% | +56.1% | 56% |
| notdump | 149 | -4.1% | -52.7% | 47% |
| m2 | 141 | -3.4% | -52.7% | 48% |
| smart | 69 | -3.1% | -51.4% | 49% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
