# Strategy lab

Updated 2026-12-06 03:02 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1929 checked coins scored (1900 forward), 66503 brand-new launches. Smart wallets known: 1002.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 401 | +4.7% | -7.9% | 43% | -1.7% | -6.5% | 401 | +4.7% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 401 | +0.8% | -36.4% | 42% | -0.7% | -7.5% | 401 | +0.8% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 401 | -0.7% | -11.6% | 35% | -3.6% | -8.2% | 401 | -0.7% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 323 | -1.6% | -23.9% | 40% | -9.2% | -14.6% | 412 | -3.3% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 401 | -1.9% | +25.0% | 65% | -2.5% | -6.1% | 401 | -1.9% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1900 | -2.1% | -8.1% | 27% | -4.9% | -7.6% | 1929 | -1.8% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 401 | -2.5% | +55.0% | 52% | -3.0% | -8.7% | 401 | -2.5% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 323 | -2.5% | -43.7% | 42% | -3.5% | -11.4% | 412 | -3.1% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 323 | -2.8% | +48.1% | 53% | -3.5% | -9.7% | 412 | -1.1% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 672 | -3.0% | -30.8% | 37% | -8.2% | -12.9% | 680 | -2.9% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 672 | -3.1% | -43.3% | 42% | -4.0% | -9.4% | 680 | -3.3% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 401 | -3.1% | +25.0% | 56% | -3.6% | -6.9% | 401 | -3.1% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 672 | -3.3% | +21.4% | 52% | -3.7% | -8.1% | 680 | -3.4% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 658 | -3.3% | -13.1% | 37% | -7.3% | -11.5% | 666 | -3.5% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 323 | -3.4% | -13.2% | 32% | -9.5% | -14.1% | 412 | -8.0% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 323 | -3.6% | +25.0% | 63% | -4.1% | -8.3% | 412 | -3.3% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 658 | -3.9% | +0.2% | 50% | -5.7% | -7.7% | 666 | -4.0% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1672 | -4.3% | -6.9% | 28% | -6.3% | -8.9% | 1699 | -4.2% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 323 | -4.4% | +25.0% | 53% | -5.0% | -8.6% | 412 | -3.4% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 658 | -4.5% | +25.0% | 59% | -6.3% | -8.6% | 666 | -4.7% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 672 | -4.7% | +25.0% | 52% | -5.0% | -7.5% | 680 | -4.8% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 672 | -4.9% | +25.0% | 61% | -5.2% | -8.1% | 680 | -5.0% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 658 | -5.2% | -0.8% | 50% | -5.9% | -10.1% | 666 | -5.2% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1900 | -5.3% | -13.9% | 24% | -7.6% | -9.7% | 1929 | -5.1% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 465 | -5.3% | -4.8% | 40% | -6.2% | -10.7% | 473 | -5.6% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 465 | -5.3% | -4.5% | 41% | -6.2% | -8.8% | 473 | -5.6% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 658 | -6.0% | -46.7% | 39% | -6.9% | -12.2% | 666 | -6.2% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 765 | -6.6% | -4.8% | 40% | -7.1% | -9.3% | 782 | -6.7% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 658 | -6.8% | -15.0% | 29% | -10.7% | -13.6% | 666 | -7.1% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 465 | -6.8% | -3.7% | 46% | -7.6% | -10.8% | 473 | -7.2% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1672 | -7.2% | -13.6% | 24% | -9.2% | -11.3% | 1699 | -7.2% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 672 | -7.3% | -13.6% | 31% | -10.5% | -13.7% | 680 | -7.7% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 765 | -7.3% | -4.9% | 40% | -8.0% | -11.6% | 782 | -7.6% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 465 | -7.6% | -5.1% | 32% | -8.8% | -14.4% | 473 | -8.1% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 765 | -7.8% | -5.3% | 32% | -8.9% | -13.2% | 782 | -8.2% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1672 | -8.1% | -5.3% | 39% | -9.4% | -10.4% | 1699 | -8.0% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1900 | -8.2% | -5.6% | 39% | -9.4% | -10.4% | 1929 | -8.2% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 765 | -8.3% | -4.2% | 46% | -8.8% | -11.3% | 782 | -8.4% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1672 | -8.4% | -23.9% | 31% | -9.5% | -12.1% | 1699 | -8.6% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1900 | -8.7% | -27.5% | 30% | -9.7% | -12.1% | 1929 | -8.8% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1672 | -9.0% | -5.7% | 38% | -10.1% | -12.0% | 1699 | -9.1% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 672 | -9.2% | -87.7% | 23% | -27.6% | -34.9% | 680 | -9.7% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1672 | -9.3% | -4.9% | 45% | -10.6% | -11.8% | 1699 | -9.2% |
| all+K | every checked coin | stop -50%, out at +60% | 1900 | -9.6% | -6.5% | 38% | -10.5% | -12.4% | 1929 | -9.6% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1900 | -9.6% | -5.0% | 45% | -10.7% | -11.8% | 1929 | -9.5% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 765 | -9.9% | -5.9% | 24% | -11.4% | -14.1% | 782 | -10.2% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1672 | -10.0% | -56.1% | 19% | -19.5% | -23.6% | 1699 | -10.6% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 465 | -10.2% | -5.3% | 24% | -12.4% | -15.4% | 473 | -10.5% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 765 | -10.7% | -67.6% | 22% | -24.5% | -30.7% | 782 | -11.5% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 465 | -11.0% | -5.0% | 29% | -15.3% | -18.6% | 473 | -11.6% |
| all+hold | every checked coin | hold 55 min | 1900 | -11.6% | -56.8% | 18% | -20.0% | -23.9% | 1929 | -12.0% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 765 | -11.7% | -5.3% | 27% | -15.7% | -18.4% | 782 | -12.0% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 401 | -12.4% | -75.4% | 24% | -28.1% | -35.6% | 401 | -12.4% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 323 | -17.6% | -87.0% | 20% | -51.2% | -60.2% | 412 | -18.6% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 465 | -18.6% | -58.5% | 20% | -32.8% | -44.2% | 473 | -19.3% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 658 | -22.8% | -79.3% | 20% | -39.2% | -44.9% | 666 | -23.3% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 62622 | -8.5% | -5.0% | 4% | 66503 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 9514 | -17.6% | -17.9% | 7% | 10062 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 3364 | -29.6% | -55.5% | 22% | 3668 | -28.9% |

## Reality check: paper M2 vs the lab

222 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -5.7% per trade, the lab's K simulation -9.5%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 222 | -5.7% | -52.7% | 46% |
| flow | 212 | -6.4% | -52.8% | 45% |
| busy | 221 | -5.5% | -52.7% | 46% |
| swap | 139 | +3.1% | +55.9% | 53% |
| swapflow | 133 | +3.5% | +55.9% | 53% |
| notdump | 221 | -6.0% | -52.7% | 45% |
| m2 | 211 | -6.2% | -52.7% | 45% |
| smart | 99 | -2.9% | -52.7% | 50% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
