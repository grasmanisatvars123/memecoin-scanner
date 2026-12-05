# Strategy lab

Updated 2026-12-05 13:17 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1755 checked coins scored (1536 forward), 54905 brand-new launches. Smart wallets known: 1101.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 237 | +103.1% | -12.6% | 42% | -5.4% | -99.5% | 364 | +64.3% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 365 | +67.3% | -11.0% | 40% | -3.1% | -64.5% | 385 | +62.5% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 520 | +44.2% | -11.8% | 38% | -5.6% | -48.4% | 586 | +40.8% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 534 | +42.8% | -28.5% | 38% | -6.6% | -47.7% | 618 | +36.6% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1353 | +13.9% | -6.2% | 28% | -5.6% | -21.9% | 1549 | +12.6% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1536 | +13.7% | -7.5% | 28% | -4.2% | -18.1% | 1755 | +12.8% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 237 | +6.2% | -25.7% | 46% | +1.4% | -5.6% | 364 | +3.2% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 237 | +5.2% | +22.8% | 55% | +1.6% | -4.4% | 364 | +5.2% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 365 | +4.2% | -33.7% | 43% | +0.7% | -5.1% | 385 | +3.4% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 237 | +2.4% | +19.5% | 64% | +0.5% | -3.8% | 364 | +0.8% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 534 | +1.9% | +18.0% | 54% | +0.2% | -4.2% | 618 | +1.6% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 534 | +1.5% | -32.4% | 44% | -0.9% | -6.2% | 618 | +0.9% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 520 | +1.0% | -0.0% | 50% | -1.0% | -5.2% | 586 | +0.9% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 365 | +0.5% | +0.6% | 50% | -2.1% | -6.9% | 385 | +0.8% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 237 | +0.5% | +4.5% | 53% | -1.4% | -5.3% | 364 | -0.6% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 365 | -0.0% | +16.6% | 61% | -1.5% | -5.2% | 385 | -0.0% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 520 | -0.8% | -32.5% | 41% | -3.2% | -8.3% | 586 | -1.4% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 365 | -0.9% | +3.9% | 52% | -2.4% | -5.6% | 385 | -1.5% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 534 | -1.0% | -87.7% | 25% | -24.1% | -32.6% | 618 | -5.2% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 520 | -1.1% | +13.1% | 57% | -2.3% | -5.5% | 586 | -1.3% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 520 | -1.2% | -1.2% | 49% | -2.4% | -5.2% | 586 | -1.6% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 534 | -1.5% | +17.0% | 60% | -2.3% | -5.5% | 618 | -1.5% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1353 | -1.6% | -5.6% | 38% | -3.9% | -6.3% | 1549 | -1.2% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 534 | -1.8% | +4.5% | 52% | -2.6% | -5.5% | 618 | -2.3% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1353 | -2.3% | -15.8% | 32% | -4.7% | -7.5% | 1549 | -2.1% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 382 | -2.3% | -4.6% | 42% | -3.7% | -8.4% | 438 | -2.5% |
| all+K | every checked coin | stop -50%, out at +60% | 1536 | -2.4% | -6.2% | 38% | -4.4% | -6.7% | 1755 | -1.9% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 237 | -2.4% | -85.6% | 23% | -48.1% | -59.9% | 364 | -5.4% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1536 | -2.7% | -19.2% | 31% | -4.8% | -7.5% | 1755 | -2.5% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1353 | -2.8% | -5.4% | 38% | -5.2% | -6.8% | 1549 | -2.7% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1536 | -3.2% | -5.9% | 38% | -5.3% | -6.8% | 1755 | -2.9% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 365 | -3.2% | -15.3% | 34% | -5.9% | -10.7% | 385 | -4.0% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1353 | -3.3% | -4.9% | 43% | -5.6% | -7.4% | 1549 | -2.9% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1536 | -3.8% | -5.0% | 43% | -5.9% | -7.5% | 1755 | -3.1% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 634 | -4.3% | -59.7% | 24% | -20.9% | -28.1% | 737 | -6.3% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 382 | -4.4% | -5.0% | 34% | -6.3% | -12.1% | 438 | -4.6% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 237 | -4.6% | -13.1% | 33% | -8.6% | -13.6% | 364 | -9.1% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 382 | -4.6% | -4.5% | 41% | -5.8% | -8.7% | 438 | -5.2% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 634 | -4.9% | -4.8% | 41% | -5.9% | -9.7% | 737 | -4.8% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 382 | -5.2% | -3.5% | 47% | -6.5% | -9.7% | 438 | -5.3% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 634 | -5.7% | -5.2% | 33% | -7.3% | -11.8% | 737 | -5.8% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1536 | -5.9% | -13.4% | 25% | -8.3% | -10.3% | 1755 | -5.7% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 634 | -6.0% | -4.8% | 40% | -6.7% | -9.0% | 737 | -6.3% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1353 | -7.0% | -13.1% | 24% | -9.0% | -11.3% | 1549 | -6.7% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 634 | -7.1% | -4.1% | 45% | -7.9% | -10.5% | 737 | -6.9% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 520 | -7.7% | -13.9% | 31% | -10.0% | -13.6% | 586 | -7.9% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 534 | -9.0% | -14.0% | 32% | -11.2% | -14.9% | 618 | -8.5% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 382 | -10.1% | -5.3% | 25% | -12.1% | -15.6% | 438 | -10.1% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 634 | -10.1% | -5.9% | 25% | -11.8% | -14.8% | 737 | -9.7% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1353 | -10.7% | -53.2% | 20% | -19.8% | -24.0% | 1549 | -10.4% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 382 | -10.8% | -5.1% | 28% | -15.8% | -19.5% | 438 | -9.8% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 365 | -10.8% | -72.3% | 25% | -28.1% | -35.4% | 385 | -11.0% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 634 | -11.1% | -5.5% | 26% | -15.9% | -18.8% | 737 | -10.2% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 382 | -11.1% | -48.0% | 23% | -28.4% | -42.0% | 438 | -8.8% |
| all+hold | every checked coin | hold 55 min | 1536 | -11.6% | -54.2% | 19% | -19.6% | -23.8% | 1755 | -11.9% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 520 | -17.0% | -77.3% | 22% | -37.8% | -44.5% | 586 | -13.9% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 51024 | -8.6% | -5.0% | 4% | 54905 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 7689 | -17.6% | -17.7% | 7% | 8237 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 2782 | -29.9% | -54.7% | 21% | 3086 | -29.1% |

## Reality check: paper M2 vs the lab

161 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -4.0% per trade, the lab's K simulation -6.6%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 161 | -4.0% | -52.7% | 47% |
| flow | 153 | -4.0% | -52.7% | 47% |
| busy | 160 | -3.7% | -52.7% | 48% |
| swap | 108 | +5.4% | +56.1% | 56% |
| swapflow | 103 | +6.5% | +56.1% | 56% |
| notdump | 160 | -4.4% | -52.7% | 47% |
| m2 | 152 | -3.7% | -52.7% | 47% |
| smart | 76 | -5.5% | -52.7% | 47% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
