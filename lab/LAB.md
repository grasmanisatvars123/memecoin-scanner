# Strategy lab

Updated 2026-12-03 02:36 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 299 checked coins scored (76 forward), 8001 brand-new launches. Smart wallets known: 151.

Read it with care: with 49 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 66 | +15.2% | -7.3% | 42% | -12.4% | -22.5% | 263 | +4.2% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 66 | +13.2% | -23.8% | 35% | -14.5% | -25.8% | 263 | +1.8% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 66 | +13.2% | -13.2% | 32% | -12.0% | -19.8% | 263 | -0.2% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 66 | +12.4% | -8.8% | 30% | -17.3% | -27.0% | 263 | +4.9% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 66 | +12.2% | -7.3% | 42% | -15.5% | -24.4% | 263 | +1.5% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 66 | +10.9% | -5.3% | 44% | -16.9% | -25.9% | 263 | +2.7% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 76 | +8.1% | -14.7% | 28% | -13.9% | -20.8% | 299 | -0.9% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 76 | +7.7% | -8.8% | 30% | -18.1% | -26.7% | 299 | +5.6% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 76 | +7.3% | -12.4% | 38% | -16.9% | -24.7% | 299 | +1.3% |
| all+K | every checked coin | stop -50%, out at +60% | 76 | +6.8% | -17.1% | 37% | -17.4% | -26.3% | 299 | +1.8% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 76 | +5.1% | -36.0% | 30% | -19.1% | -29.2% | 299 | -0.0% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 76 | +4.7% | -9.8% | 40% | -19.6% | -27.7% | 299 | +2.4% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 22 | -2.8% | +24.4% | 55% | -15.1% | -30.5% | 88 | -0.4% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 22 | -3.6% | -10.6% | 36% | -24.6% | -34.7% | 88 | -8.0% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 18 | -4.0% | +24.4% | 56% | -19.4% | -35.3% | 77 | -3.1% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 22 | -4.4% | +4.1% | 50% | -17.6% | -31.2% | 106 | -2.0% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 18 | -4.6% | -9.2% | 39% | -25.3% | -33.4% | 77 | -9.3% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 31 | -6.8% | -11.0% | 32% | -18.1% | -24.5% | 138 | -7.7% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 66 | -9.4% | -69.0% | 20% | -46.6% | -64.1% | 263 | -9.2% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 31 | -9.8% | -5.3% | 42% | -18.7% | -30.9% | 138 | -5.7% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 22 | -10.7% | +8.1% | 55% | -18.2% | -31.0% | 88 | -5.8% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 22 | -11.6% | -6.3% | 36% | -23.0% | -31.2% | 106 | -6.8% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 22 | -12.2% | +2.9% | 55% | -19.7% | -31.5% | 106 | -6.9% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 22 | -12.2% | -47.2% | 41% | -32.0% | -49.0% | 88 | -6.6% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 22 | -13.0% | +8.1% | 55% | -20.9% | -33.7% | 88 | -5.4% |
| all+hold | every checked coin | hold 55 min | 76 | -13.1% | -64.6% | 18% | -45.4% | -60.8% | 299 | -14.1% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 22 | -13.6% | +2.9% | 55% | -21.3% | -33.1% | 106 | -4.2% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 18 | -14.1% | -32.4% | 39% | -39.5% | -56.2% | 77 | -7.7% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 18 | -14.6% | +8.1% | 56% | -24.6% | -38.9% | 77 | -10.7% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 18 | -15.0% | +8.1% | 56% | -25.1% | -39.4% | 77 | -8.7% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 22 | -15.1% | -44.7% | 36% | -35.5% | -50.6% | 106 | -5.4% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 31 | -15.3% | -5.3% | 42% | -21.2% | -31.2% | 138 | -10.6% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 22 | -15.7% | -16.7% | 32% | -43.1% | -54.4% | 88 | +5.7% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 31 | -16.1% | -39.9% | 29% | -30.1% | -43.7% | 138 | -8.4% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 31 | -17.3% | -5.3% | 42% | -23.4% | -33.7% | 138 | -8.4% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 31 | -25.3% | -17.7% | 29% | -39.1% | -47.8% | 138 | -10.2% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 18 | -37.6% | -30.0% | 28% | -59.5% | -69.4% | 77 | -11.5% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 22 | -38.6% | -59.3% | 23% | -60.8% | -67.5% | 106 | -10.4% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 31 | -50.8% | -96.6% | 16% | -68.0% | -75.7% | 138 | -26.4% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 22 | -60.7% | -95.6% | 18% | -85.7% | -91.7% | 88 | -7.4% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 18 | -66.3% | -100.3% | 17% | -89.7% | -95.3% | 77 | -11.1% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 22 | -80.4% | -100.1% | 9% | -96.0% | -98.6% | 106 | -41.9% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 6 | -47.8% | -68.1% | 17% | - | -92.1% | 27 | -24.9% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 6 | -32.0% | -39.2% | 17% | - | -64.6% | 27 | -5.2% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 6 | -31.4% | -29.0% | 17% | - | -55.5% | 27 | -8.9% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 6 | -25.2% | -19.7% | 17% | - | -48.2% | 27 | -16.4% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 6 | -2.8% | -39.2% | 33% | - | -65.3% | 27 | -11.3% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 6 | -14.9% | -16.5% | 17% | - | -24.5% | 27 | -17.0% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 6 | -37.6% | -34.0% | 0% | - | -62.0% | 27 | -25.9% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 4120 | -8.4% | -5.0% | 3% | 8001 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 514 | -16.9% | -17.3% | 7% | 1062 | -17.3% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 223 | -34.2% | -58.6% | 19% | 527 | -26.8% |

## Reality check: paper K vs the lab

112 paper K trades on coins the lab also scored, same entry (within 30 s): paper got -12.2% per trade, the lab's K simulation -18.4%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 112 | -12.2% | -45.1% | 37% |
| notdump | 98 | -7.3% | -32.3% | 41% |
| flow | 40 | +4.1% | +34.4% | 55% |
| swap | 49 | +2.4% | +16.0% | 53% |
| swapflow | 31 | +11.4% | +55.8% | 61% |
| busy | 37 | +2.5% | +16.0% | 54% |
| smart | 16 | +7.0% | +53.3% | 56% |

## Reality check: paper M vs the lab

14 paper M trades on coins the lab also scored, same entry (within 30 s): paper got -11.0% per trade, the lab's K simulation -21.6%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 14 | -11.0% | -52.7% | 43% |
| flow | 12 | -12.9% | -52.7% | 42% |
| busy | 9 | -10.4% | -52.7% | 44% |
| notdump | 14 | -11.0% | -52.7% | 43% |
| swap | 8 | -4.6% | -18.2% | 50% |
| swapflow | 7 | +2.2% | +16.4% | 57% |
| smart | 2 | +1.8% | +1.8% | 50% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
