# Strategy lab

Updated 2026-12-03 06:35 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 374 checked coins scored (151 forward), 10135 brand-new launches. Smart wallets known: 244.

Read it with care: with 49 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 131 | +18.6% | -5.1% | 43% | -2.3% | -8.3% | 328 | +7.8% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 131 | +18.1% | -5.1% | 42% | -2.7% | -8.0% | 328 | +6.0% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 131 | +15.4% | -5.1% | 44% | -5.6% | -10.9% | 328 | +6.1% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 131 | +14.0% | -5.4% | 30% | -3.6% | -10.5% | 328 | +7.0% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 151 | +13.2% | -6.6% | 38% | -4.9% | -9.6% | 374 | +4.9% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 131 | +13.0% | -13.0% | 34% | -8.0% | -14.7% | 328 | +4.0% |
| all+K | every checked coin | stop -50%, out at +60% | 151 | +12.7% | -6.1% | 39% | -5.5% | -10.9% | 374 | +5.2% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 34 | +10.6% | +26.3% | 59% | +4.2% | -8.7% | 93 | +2.1% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 151 | +10.2% | -5.3% | 40% | -8.0% | -12.8% | 374 | +5.1% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 49 | +10.1% | +21.2% | 61% | +5.5% | -5.5% | 133 | +2.9% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 151 | +8.8% | -7.4% | 28% | -6.4% | -12.5% | 374 | +6.5% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 151 | +8.1% | -17.4% | 31% | -10.1% | -16.1% | 374 | +2.2% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 40 | +7.9% | +26.3% | 60% | +2.3% | -10.1% | 106 | +3.2% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 131 | +7.4% | -8.9% | 29% | -10.5% | -14.9% | 328 | +0.1% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 151 | +4.2% | -11.4% | 26% | -11.3% | -15.2% | 374 | -0.7% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 57 | +1.4% | -4.7% | 47% | -2.8% | -12.7% | 164 | -2.5% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 26 | +1.0% | -12.8% | 27% | -26.6% | -37.0% | 47 | -9.5% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 49 | +0.4% | +10.3% | 57% | -2.6% | -10.1% | 133 | -3.3% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 49 | -0.6% | -12.4% | 39% | -22.1% | -31.7% | 133 | -2.1% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 40 | -1.4% | +10.5% | 55% | -5.2% | -13.9% | 106 | -3.1% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 26 | -1.6% | -5.4% | 46% | -6.5% | -13.4% | 47 | -7.0% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 40 | -1.7% | -11.0% | 38% | -24.1% | -34.3% | 106 | +7.3% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 49 | -1.7% | +10.3% | 57% | -4.8% | -12.7% | 133 | -1.7% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 26 | -2.1% | -5.4% | 46% | -10.7% | -22.2% | 47 | -0.1% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 49 | -2.3% | -6.1% | 45% | -10.0% | -23.4% | 133 | -2.7% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 34 | -4.2% | +0.4% | 50% | -9.0% | -18.6% | 93 | -7.6% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 131 | -4.2% | -55.3% | 24% | -28.9% | -38.0% | 328 | -7.2% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 40 | -4.7% | +10.5% | 55% | -8.8% | -18.0% | 106 | -3.6% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 34 | -5.4% | -5.2% | 38% | -16.9% | -33.1% | 93 | -5.6% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 26 | -5.6% | -5.4% | 46% | -11.1% | -19.0% | 47 | -4.2% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 34 | -5.9% | +5.2% | 53% | -10.9% | -20.8% | 93 | -6.5% |
| all+hold | every checked coin | hold 55 min | 151 | -6.0% | -52.9% | 22% | -27.4% | -36.2% | 374 | -11.1% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 57 | -6.2% | -5.0% | 42% | -9.2% | -16.1% | 164 | -8.1% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 57 | -7.8% | -6.9% | 33% | -14.6% | -26.6% | 164 | -6.7% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 40 | -7.8% | -20.8% | 40% | -17.6% | -32.4% | 106 | -5.8% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 57 | -8.3% | -7.1% | 28% | -14.3% | -21.4% | 164 | -8.1% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 57 | -8.4% | -5.0% | 44% | -11.5% | -18.9% | 164 | -6.7% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 49 | -8.8% | -6.9% | 37% | -15.6% | -22.9% | 133 | -6.7% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 26 | -9.6% | -10.1% | 31% | -19.9% | -25.1% | 47 | -13.2% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 57 | -10.9% | -5.3% | 33% | -24.0% | -33.1% | 164 | -7.6% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 40 | -11.6% | -10.3% | 30% | -24.1% | -32.0% | 106 | -10.3% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 34 | -12.0% | -9.1% | 29% | -22.8% | -31.9% | 93 | -11.2% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 26 | -12.4% | -44.8% | 35% | -27.3% | -38.3% | 47 | -13.0% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 34 | -13.4% | -12.3% | 32% | -36.5% | -47.6% | 93 | -7.1% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 26 | -15.1% | -69.5% | 27% | -53.6% | -67.3% | 47 | -16.6% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 49 | -25.5% | -93.1% | 29% | -56.6% | -66.9% | 133 | -29.5% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 57 | -31.4% | -47.8% | 23% | -47.8% | -57.9% | 164 | -23.6% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 40 | -39.8% | -93.3% | 22% | -68.0% | -80.0% | 106 | -8.6% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 34 | -54.4% | -96.9% | 18% | -69.1% | -77.1% | 93 | -16.2% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 6254 | -8.5% | -5.0% | 3% | 10135 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 877 | -17.4% | -17.5% | 7% | 1425 | -17.5% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 344 | -32.6% | -59.2% | 22% | 648 | -27.4% |

## Reality check: paper K vs the lab

157 paper K trades on coins the lab also scored, same entry (within 30 s): paper got -10.9% per trade, the lab's K simulation -16.2%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 157 | -10.9% | -36.4% | 37% |
| notdump | 134 | -7.5% | -27.5% | 40% |
| flow | 52 | +7.4% | +53.1% | 58% |
| swap | 60 | +6.8% | +55.8% | 57% |
| swapflow | 40 | +17.0% | +56.0% | 65% |
| busy | 51 | +7.4% | +53.1% | 59% |
| smart | 25 | +2.5% | +53.1% | 52% |

## Reality check: paper M vs the lab

27 paper M trades on coins the lab also scored, same entry (within 30 s): paper got -1.0% per trade, the lab's K simulation -4.6%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 27 | -1.0% | +16.4% | 52% |
| flow | 24 | +1.1% | +16.6% | 54% |
| busy | 20 | +7.0% | +35.0% | 60% |
| notdump | 27 | -1.0% | +16.4% | 52% |
| swap | 15 | +13.3% | +56.3% | 67% |
| swapflow | 14 | +18.0% | +56.3% | 71% |
| smart | 5 | +11.9% | +53.3% | 60% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
