# Strategy lab

Updated 2026-12-03 11:01 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 463 checked coins scored (240 forward), 13732 brand-new launches. Smart wallets known: 432.

Read it with care: with 49 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 72 | +11.8% | +36.4% | 62% | +8.8% | -1.4% | 156 | +4.7% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 62 | +11.6% | +34.2% | 60% | +7.3% | -3.0% | 128 | +5.8% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 213 | +10.1% | -5.4% | 41% | -2.8% | -7.3% | 410 | +5.5% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 213 | +9.4% | -5.4% | 41% | -3.4% | -7.1% | 410 | +3.9% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 213 | +8.6% | -5.6% | 32% | -2.2% | -7.4% | 410 | +5.6% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 43 | +8.5% | -63.3% | 33% | -25.3% | -38.2% | 64 | -0.3% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 213 | +7.6% | -14.5% | 33% | -5.2% | -10.5% | 410 | +3.0% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 213 | +6.8% | -5.3% | 42% | -6.1% | -10.0% | 410 | +3.5% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 240 | +6.1% | -7.2% | 38% | -5.3% | -8.7% | 463 | +2.8% |
| all+K | every checked coin | stop -50%, out at +60% | 240 | +5.8% | -7.0% | 38% | -5.6% | -9.8% | 463 | +3.1% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 43 | +5.6% | -12.2% | 37% | -11.0% | -19.9% | 64 | -3.7% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 72 | +5.5% | -1.0% | 49% | +0.7% | -12.5% | 156 | +1.0% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 43 | +5.0% | +8.9% | 54% | +0.5% | -10.6% | 64 | +4.2% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 240 | +4.8% | -7.5% | 30% | -4.8% | -9.5% | 463 | +4.8% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 240 | +3.7% | -20.4% | 31% | -7.8% | -12.6% | 463 | +1.1% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 240 | +2.9% | -6.5% | 40% | -8.6% | -12.1% | 463 | +2.3% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 72 | +2.8% | -7.3% | 44% | -11.4% | -20.7% | 156 | -0.4% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 72 | +2.5% | +14.4% | 61% | +0.5% | -6.0% | 156 | -1.8% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 54 | +2.5% | +17.5% | 52% | -1.9% | -13.8% | 113 | -0.3% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 62 | +0.9% | -6.6% | 44% | -5.3% | -18.8% | 128 | -2.0% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 62 | +0.6% | -7.3% | 42% | -14.3% | -23.4% | 128 | +6.9% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 43 | +0.2% | +4.8% | 51% | -2.7% | -8.9% | 64 | -4.4% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 72 | +0.1% | +14.4% | 61% | -1.9% | -9.1% | 156 | -0.9% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 43 | -0.1% | -8.0% | 42% | -8.1% | -21.1% | 64 | -4.6% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 213 | -0.3% | -13.1% | 26% | -11.3% | -15.2% | 410 | -2.4% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 62 | -0.9% | +7.9% | 53% | -4.7% | -11.4% | 128 | -2.6% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 94 | -1.7% | -4.8% | 46% | -4.3% | -13.3% | 201 | -3.2% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 240 | -2.4% | -15.0% | 25% | -12.2% | -15.7% | 463 | -3.1% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 43 | -2.7% | +5.1% | 54% | -5.9% | -13.4% | 64 | -2.6% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 62 | -3.1% | +10.5% | 55% | -6.9% | -14.0% | 128 | -3.0% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 94 | -6.2% | -4.9% | 45% | -8.0% | -14.2% | 201 | -7.8% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 54 | -6.2% | -5.4% | 37% | -13.5% | -28.0% | 113 | -6.0% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 94 | -6.5% | -7.5% | 34% | -10.6% | -21.8% | 201 | -6.3% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 94 | -9.0% | -4.8% | 46% | -10.9% | -17.5% | 201 | -7.3% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 213 | -9.0% | -50.2% | 22% | -24.1% | -31.8% | 410 | -9.1% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 54 | -9.4% | -4.8% | 46% | -12.7% | -21.4% | 113 | -9.5% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 94 | -10.6% | -7.4% | 34% | -19.1% | -26.4% | 201 | -8.1% |
| all+hold | every checked coin | hold 55 min | 240 | -11.1% | -49.7% | 20% | -24.5% | -31.9% | 463 | -12.7% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 54 | -11.1% | -2.5% | 48% | -14.4% | -23.3% | 113 | -8.8% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 43 | -11.3% | -8.0% | 30% | -17.3% | -22.4% | 64 | -13.3% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 62 | -12.3% | -10.3% | 27% | -22.1% | -28.4% | 128 | -10.8% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 54 | -13.9% | -11.1% | 32% | -29.3% | -38.4% | 113 | -8.5% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 72 | -14.6% | -6.6% | 33% | -20.9% | -28.0% | 156 | -9.7% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 94 | -15.0% | -12.0% | 26% | -20.2% | -26.6% | 201 | -11.3% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 72 | -15.5% | -86.0% | 28% | -39.8% | -51.2% | 156 | -24.3% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 54 | -16.1% | -13.9% | 24% | -25.0% | -32.7% | 113 | -13.3% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 62 | -21.9% | -81.3% | 26% | -48.5% | -57.5% | 128 | -5.3% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 94 | -25.4% | -70.0% | 22% | -39.6% | -48.5% | 201 | -22.2% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 54 | -39.1% | -96.9% | 20% | -56.7% | -65.9% | 113 | -15.7% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 9851 | -8.6% | -5.0% | 3% | 13732 | -8.7% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 1386 | -17.9% | -17.7% | 7% | 1934 | -17.8% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 518 | -33.7% | -58.7% | 21% | 822 | -29.1% |

## Reality check: paper K vs the lab

217 paper K trades on coins the lab also scored, same entry (within 30 s): paper got -6.4% per trade, the lab's K simulation -14.5%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 217 | -6.4% | -34.5% | 38% |
| notdump | 191 | -2.7% | -25.6% | 41% |
| flow | 69 | +8.2% | +53.1% | 58% |
| swap | 82 | +15.7% | +55.8% | 57% |
| swapflow | 51 | +30.1% | +56.0% | 65% |
| busy | 67 | +8.6% | +53.3% | 60% |
| smart | 38 | +7.4% | +53.1% | 55% |

## Reality check: paper M vs the lab

44 paper M trades on coins the lab also scored, same entry (within 30 s): paper got +6.0% per trade, the lab's K simulation +5.4%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 44 | +6.0% | +53.3% | 57% |
| flow | 40 | +6.5% | +53.3% | 57% |
| busy | 28 | +13.3% | +53.3% | 64% |
| notdump | 44 | +6.0% | +53.3% | 57% |
| swap | 24 | +18.6% | +56.3% | 71% |
| swapflow | 22 | +20.1% | +56.3% | 73% |
| smart | 13 | +25.1% | +53.3% | 69% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
