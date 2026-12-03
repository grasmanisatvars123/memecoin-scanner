# Strategy lab

Updated 2026-12-03 00:11 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 242 checked coins scored (19 forward), 5399 brand-new launches. Smart wallets known: 133.

Read it with care: with 49 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 15 | +49.8% | -3.6% | 40% | -12.8% | -42.9% | 212 | -0.9% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 15 | +41.3% | +48.6% | 67% | +9.9% | -7.6% | 212 | +3.5% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 19 | +32.8% | -14.5% | 32% | -17.3% | -41.9% | 242 | -1.1% |
| all+K | every checked coin | stop -50%, out at +60% | 19 | +21.3% | +31.5% | 53% | -6.0% | -21.2% | 242 | +1.8% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 15 | +21.0% | +8.1% | 60% | -7.6% | -25.8% | 212 | -0.5% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 15 | +19.8% | +8.1% | 60% | -9.0% | -27.3% | 212 | +1.3% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 15 | +17.6% | -14.5% | 40% | -23.1% | -40.1% | 212 | -0.6% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 10 | +13.8% | +39.0% | 60% | -8.4% | -19.0% | 117 | -3.0% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 19 | +11.9% | +5.5% | 53% | -11.2% | -26.3% | 242 | +0.3% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 10 | +10.0% | -9.1% | 40% | -21.8% | -23.0% | 117 | -6.5% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 19 | +9.4% | +5.5% | 53% | -14.2% | -29.6% | 242 | +2.2% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 19 | +2.6% | -40.0% | 32% | -30.7% | -44.9% | 242 | -1.5% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 10 | -0.7% | +6.8% | 60% | -14.8% | -19.9% | 117 | -8.5% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 10 | -3.6% | +6.8% | 60% | -19.0% | -25.4% | 117 | -5.6% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 10 | -17.6% | -44.8% | 30% | -63.4% | -64.4% | 117 | -7.1% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 19 | -30.6% | -20.2% | 32% | -43.9% | -53.4% | 242 | +2.1% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 10 | -35.9% | -39.6% | 40% | -64.5% | -72.3% | 117 | -8.4% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 15 | -37.3% | -21.7% | 20% | -56.1% | -64.0% | 212 | -0.4% |
| all+hold | every checked coin | hold 55 min | 19 | -39.4% | -73.0% | 21% | -73.2% | -85.5% | 242 | -16.4% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 15 | -40.6% | -78.3% | 20% | -83.8% | -97.3% | 212 | -11.4% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 10 | -60.8% | -100.0% | 20% | -94.1% | -96.8% | 117 | -22.9% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 5 | -102.7% | -104.7% | 0% | - | -106.3% | 71 | +2.4% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 5 | +25.9% | +46.5% | 80% | - | -30.6% | 71 | +2.1% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 5 | +1.6% | +27.3% | 80% | - | -42.4% | 71 | -2.6% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 5 | +1.6% | +27.3% | 80% | - | -42.4% | 71 | -3.8% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 5 | -25.9% | -94.4% | 40% | - | -108.6% | 71 | -6.2% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 5 | +7.8% | -2.6% | 40% | - | -51.6% | 71 | -8.2% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 5 | -67.7% | -104.3% | 20% | - | -129.2% | 71 | +7.1% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 7 | -98.5% | -104.6% | 0% | -104.7% | -106.8% | 91 | -36.9% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 7 | +36.3% | +48.6% | 86% | +8.1% | -6.3% | 91 | +1.5% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 7 | +5.8% | +24.6% | 86% | -14.1% | -26.2% | 91 | -1.1% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 7 | +5.8% | +24.6% | 86% | -14.1% | -26.2% | 91 | -4.6% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 7 | -16.2% | -49.5% | 43% | -88.2% | -80.7% | 91 | -3.9% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 7 | +5.1% | -2.6% | 43% | -29.1% | -37.5% | 91 | -4.7% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 7 | -67.7% | -94.5% | 14% | -102.0% | -111.7% | 91 | -8.0% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 6 | -69.9% | -104.6% | 17% | - | -111.8% | 65 | -1.2% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 6 | +41.7% | +48.8% | 83% | - | +13.4% | 65 | +1.3% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 6 | +17.1% | +26.1% | 83% | - | -0.3% | 65 | -4.6% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 6 | +16.7% | +26.1% | 83% | - | -1.4% | 65 | -7.1% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 6 | +5.6% | +25.1% | 50% | - | -66.2% | 65 | -4.7% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 6 | +34.5% | +22.1% | 50% | - | -9.3% | 65 | -6.6% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 6 | -41.8% | -62.2% | 33% | - | -97.3% | 65 | -7.0% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 0 | - | - | - | - | - | 21 | -18.3% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 0 | - | - | - | - | - | 21 | +2.5% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 0 | - | - | - | - | - | 21 | -2.5% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 0 | - | - | - | - | - | 21 | -13.8% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 0 | - | - | - | - | - | 21 | -13.8% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 21 | -17.6% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 21 | -22.6% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 1518 | -7.8% | -5.0% | 3% | 5399 | -8.5% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 150 | -17.9% | -17.9% | 5% | 698 | -17.7% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 74 | -26.8% | -16.0% | 18% | 378 | -22.5% |

## Reality check: paper K vs the lab

74 paper K trades on coins the lab also scored, same entry (within 30 s): paper got -9.9% per trade, the lab's K simulation -14.8%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 74 | -9.9% | -37.6% | 38% |
| notdump | 62 | -1.9% | -22.0% | 45% |
| flow | 27 | +10.0% | +53.3% | 59% |
| swap | 34 | +3.6% | +32.3% | 53% |
| swapflow | 21 | +18.6% | +56.1% | 67% |
| busy | 26 | +7.1% | +53.3% | 58% |
| smart | 14 | +7.8% | +53.3% | 57% |

## Reality check: paper M vs the lab

2 paper M trades on coins the lab also scored, same entry (within 30 s): paper got -0.1% per trade, the lab's K simulation -18.5%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 2 | -0.1% | -0.1% | 50% |
| flow | 1 | -53.6% | -53.6% | 0% |
| busy | 1 | -53.6% | -53.6% | 0% |
| notdump | 2 | -0.1% | -0.1% | 50% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
