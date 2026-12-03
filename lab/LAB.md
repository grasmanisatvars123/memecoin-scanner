# Strategy lab

Updated 2026-12-03 18:10 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 609 checked coins scored (386 forward), 19512 brand-new launches. Smart wallets known: 516.

Read it with care: with 49 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 93 | +9.3% | -4.6% | 45% | -7.8% | -23.4% | 152 | +4.6% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 93 | +4.1% | -5.6% | 34% | -14.1% | -30.1% | 152 | +0.3% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 114 | +3.8% | +20.0% | 59% | +1.8% | -7.4% | 198 | +1.6% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 93 | +3.4% | -4.9% | 44% | -13.4% | -28.2% | 152 | -1.6% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 347 | +3.0% | -6.3% | 39% | -6.7% | -10.3% | 544 | +1.2% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 347 | +2.6% | -6.8% | 38% | -7.0% | -11.3% | 544 | +1.9% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 386 | +1.7% | -7.2% | 37% | -7.0% | -10.6% | 609 | +0.8% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 111 | +1.4% | -4.7% | 43% | -6.7% | -14.1% | 177 | +5.6% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 114 | +1.4% | -5.1% | 46% | -7.5% | -15.6% | 198 | -0.5% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 79 | +1.4% | -9.8% | 42% | -7.9% | -15.3% | 100 | -3.7% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 347 | +1.2% | -6.1% | 30% | -5.5% | -9.3% | 544 | +1.6% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 386 | +1.1% | -7.3% | 28% | -6.4% | -10.3% | 609 | +2.5% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 347 | +1.1% | -5.3% | 42% | -8.6% | -12.4% | 544 | +0.7% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 93 | +1.0% | -4.6% | 46% | -15.8% | -30.8% | 152 | -2.0% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 111 | +0.9% | +14.9% | 53% | -1.8% | -10.6% | 177 | +0.7% |
| all+K | every checked coin | stop -50%, out at +60% | 386 | +0.3% | -9.2% | 36% | -8.4% | -12.5% | 609 | +0.2% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 347 | +0.1% | -17.7% | 31% | -9.6% | -14.4% | 544 | -0.7% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 386 | -0.6% | -5.5% | 40% | -9.3% | -13.0% | 609 | +0.2% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 114 | -0.9% | -5.4% | 46% | -4.1% | -15.5% | 198 | -1.7% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 162 | -1.4% | -5.0% | 41% | -11.3% | -21.2% | 269 | -2.6% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 114 | -1.7% | +14.9% | 60% | -3.1% | -9.4% | 198 | -3.3% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 386 | -1.7% | -22.7% | 30% | -10.5% | -15.0% | 609 | -1.8% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 162 | -3.6% | -5.0% | 43% | -13.2% | -22.3% | 269 | -5.8% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 114 | -3.9% | +16.1% | 60% | -5.4% | -12.1% | 198 | -2.9% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 79 | -3.9% | -2.8% | 48% | -6.7% | -16.8% | 100 | -2.5% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 111 | -4.1% | +5.1% | 52% | -6.4% | -12.1% | 177 | -4.1% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 162 | -5.0% | -11.9% | 32% | -15.4% | -25.9% | 269 | -5.4% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 162 | -5.9% | -4.8% | 44% | -15.5% | -24.8% | 269 | -5.9% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 79 | -6.2% | +1.7% | 51% | -8.1% | -15.2% | 100 | -7.8% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 111 | -6.6% | -19.0% | 40% | -10.2% | -20.9% | 177 | -5.9% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 111 | -6.8% | +10.3% | 54% | -9.2% | -15.4% | 177 | -5.4% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 386 | -7.2% | -16.0% | 24% | -15.3% | -19.0% | 609 | -6.0% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 79 | -7.4% | +5.1% | 53% | -9.3% | -16.8% | 100 | -6.4% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 79 | -9.4% | -24.1% | 37% | -14.0% | -25.5% | 100 | -10.3% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 347 | -9.7% | -14.8% | 25% | -16.5% | -19.6% | 544 | -7.9% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 93 | -11.2% | -6.2% | 32% | -19.8% | -27.4% | 152 | -8.2% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 162 | -12.1% | -7.1% | 30% | -17.1% | -23.3% | 269 | -9.6% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 347 | -14.1% | -55.4% | 20% | -25.6% | -31.6% | 544 | -12.3% |
| all+hold | every checked coin | hold 55 min | 386 | -16.1% | -55.4% | 19% | -26.5% | -32.3% | 609 | -15.5% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 111 | -17.0% | -12.6% | 29% | -22.8% | -28.1% | 177 | -14.2% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 79 | -18.0% | -69.2% | 25% | -36.8% | -46.5% | 100 | -18.1% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 93 | -19.8% | -96.8% | 19% | -47.0% | -58.7% | 152 | -9.9% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 162 | -19.9% | -81.4% | 22% | -35.7% | -45.3% | 269 | -19.7% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 114 | -20.3% | -94.0% | 27% | -35.9% | -47.8% | 198 | -25.1% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 114 | -22.1% | -9.6% | 32% | -26.3% | -32.5% | 198 | -15.1% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 93 | -22.2% | -14.6% | 22% | -27.9% | -34.4% | 152 | -17.8% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 79 | -22.3% | -15.3% | 28% | -25.9% | -32.1% | 100 | -21.3% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 162 | -22.6% | -13.0% | 23% | -26.3% | -31.8% | 269 | -16.8% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 111 | -29.3% | -73.9% | 20% | -45.5% | -54.3% | 177 | -14.5% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 15631 | -8.9% | -5.0% | 3% | 19512 | -8.8% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 2291 | -18.0% | -17.7% | 7% | 2839 | -17.9% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 818 | -36.6% | -60.7% | 20% | 1122 | -32.5% |

## Reality check: paper K vs the lab

316 paper K trades on coins the lab also scored, same entry (within 30 s): paper got -8.2% per trade, the lab's K simulation -15.5%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 316 | -8.2% | -34.6% | 37% |
| notdump | 284 | -5.1% | -25.2% | 39% |
| flow | 101 | +5.0% | +53.0% | 55% |
| swap | 130 | +6.2% | +22.3% | 52% |
| swapflow | 78 | +17.9% | +55.7% | 56% |
| busy | 104 | +6.6% | +53.2% | 58% |
| smart | 67 | +4.0% | +53.0% | 52% |

## Reality check: paper M vs the lab

78 paper M trades on coins the lab also scored, same entry (within 30 s): paper got +2.6% per trade, the lab's K simulation -2.7%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 78 | +2.6% | +33.9% | 53% |
| flow | 72 | +2.7% | +33.9% | 53% |
| busy | 51 | +11.5% | +53.3% | 63% |
| notdump | 77 | +3.3% | +51.1% | 53% |
| swap | 48 | +10.3% | +56.3% | 60% |
| swapflow | 44 | +11.1% | +56.3% | 61% |
| smart | 28 | +16.6% | +53.3% | 64% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
