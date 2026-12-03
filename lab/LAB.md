# Strategy lab

Updated 2026-12-03 23:57 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 784 checked coins scored (561 forward), 25836 brand-new launches. Smart wallets known: 612.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 16 | +108.1% | -100.7% | 12% | -99.8% | -252.5% | 26 | +49.5% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 16 | +30.7% | -33.0% | 44% | -13.7% | -37.9% | 26 | +15.8% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 16 | +30.6% | +14.8% | 50% | -12.2% | -36.6% | 26 | +31.3% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 16 | +15.2% | -7.8% | 31% | -28.9% | -40.1% | 26 | +11.0% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 135 | +5.9% | -4.7% | 45% | -6.0% | -17.3% | 194 | +3.3% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 181 | +5.1% | +18.4% | 56% | +0.8% | -5.7% | 265 | +3.0% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 16 | +4.9% | -47.4% | 31% | -42.9% | -61.8% | 26 | +1.6% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 112 | +4.2% | -71.2% | 26% | -31.3% | -52.6% | 133 | +0.7% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 181 | +3.2% | -6.9% | 45% | -2.4% | -10.1% | 265 | +1.3% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 159 | +1.6% | +1.3% | 51% | -3.5% | -10.1% | 225 | +1.2% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 16 | +1.2% | +16.5% | 62% | -6.3% | -16.2% | 26 | +7.2% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 135 | +1.0% | -4.7% | 44% | -10.4% | -21.0% | 194 | -2.2% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 135 | +0.5% | -7.3% | 35% | -12.0% | -24.1% | 194 | -1.4% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 112 | +0.1% | -3.9% | 46% | -7.0% | -14.2% | 133 | +0.5% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 135 | -0.9% | -3.6% | 48% | -12.4% | -23.1% | 194 | -2.6% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 181 | -1.0% | -21.8% | 39% | -12.5% | -20.1% | 265 | -1.6% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 112 | -1.1% | -12.3% | 38% | -10.7% | -17.0% | 133 | -4.5% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 495 | -1.1% | -7.5% | 28% | -6.9% | -10.5% | 692 | -0.1% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 495 | -1.8% | -8.6% | 37% | -8.6% | -11.3% | 692 | -1.9% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 495 | -1.8% | -11.1% | 36% | -8.6% | -12.3% | 692 | -1.1% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 159 | -2.1% | -8.5% | 40% | -9.6% | -15.7% | 225 | +2.3% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 181 | -2.4% | +11.2% | 56% | -3.5% | -8.5% | 265 | -3.4% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 561 | -2.7% | -9.0% | 26% | -8.8% | -12.2% | 784 | -0.6% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 112 | -2.8% | -28.3% | 37% | -9.9% | -18.9% | 133 | -4.6% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 561 | -3.2% | -11.3% | 36% | -9.3% | -11.9% | 784 | -2.5% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 495 | -3.7% | -5.8% | 41% | -10.5% | -13.4% | 692 | -2.7% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 495 | -3.7% | -22.8% | 30% | -10.5% | -14.5% | 692 | -3.2% |
| all+K | every checked coin | stop -50%, out at +60% | 561 | -4.0% | -14.7% | 35% | -10.0% | -13.4% | 784 | -2.8% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 181 | -4.2% | +16.6% | 59% | -5.5% | -10.8% | 265 | -3.4% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 16 | -4.5% | +16.5% | 62% | -13.3% | -24.2% | 26 | +4.4% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 159 | -4.9% | +1.3% | 51% | -6.5% | -11.4% | 225 | -4.7% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 561 | -4.9% | -28.6% | 29% | -10.9% | -14.8% | 784 | -4.0% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 159 | -5.2% | -24.1% | 40% | -10.3% | -18.6% | 225 | -5.0% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 253 | -5.2% | -5.1% | 40% | -11.7% | -18.7% | 360 | -5.0% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 561 | -5.2% | -6.7% | 39% | -11.3% | -14.0% | 784 | -3.3% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 253 | -6.4% | -21.3% | 32% | -14.0% | -21.1% | 360 | -6.3% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 253 | -6.5% | -5.1% | 40% | -12.7% | -18.9% | 360 | -7.3% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 181 | -6.6% | -99.3% | 25% | -32.9% | -46.9% | 265 | -14.6% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 112 | -6.8% | -4.0% | 46% | -8.2% | -13.9% | 133 | -8.0% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 159 | -7.5% | +6.9% | 54% | -9.1% | -14.4% | 225 | -6.1% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 112 | -8.2% | +0.7% | 50% | -10.1% | -16.0% | 133 | -7.3% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 253 | -8.7% | -5.0% | 44% | -14.9% | -21.2% | 360 | -7.8% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 495 | -9.6% | -55.4% | 20% | -21.6% | -28.2% | 692 | -9.4% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 561 | -9.6% | -17.2% | 23% | -15.2% | -18.2% | 784 | -8.0% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 495 | -10.6% | -15.3% | 24% | -15.4% | -18.2% | 692 | -8.9% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 253 | -12.9% | -10.3% | 27% | -20.8% | -25.8% | 360 | -10.8% |
| all+hold | every checked coin | hold 55 min | 561 | -13.5% | -57.4% | 19% | -24.2% | -30.2% | 784 | -13.8% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 159 | -13.9% | -12.6% | 28% | -19.3% | -24.0% | 225 | -12.6% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 135 | -14.2% | -7.3% | 30% | -20.1% | -26.2% | 194 | -10.9% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 159 | -14.5% | -79.0% | 21% | -40.8% | -56.0% | 225 | -7.2% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 181 | -14.8% | -11.2% | 32% | -20.2% | -25.0% | 265 | -11.9% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 112 | -16.2% | -18.2% | 28% | -22.9% | -27.5% | 133 | -16.5% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 253 | -18.2% | -88.3% | 21% | -32.4% | -40.1% | 360 | -18.6% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 253 | -19.0% | -14.0% | 23% | -22.2% | -26.7% | 360 | -15.7% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 135 | -19.2% | -11.4% | 22% | -23.3% | -28.6% | 194 | -16.6% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 135 | -23.0% | -92.3% | 22% | -41.8% | -51.6% | 194 | -14.2% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 21955 | -8.8% | -5.0% | 3% | 25836 | -8.8% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 3341 | -18.0% | -17.8% | 7% | 3889 | -17.9% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 1146 | -34.5% | -59.8% | 21% | 1450 | -31.8% |

## Reality check: paper M2 vs the lab

15 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got +3.8% per trade, the lab's K simulation +5.3%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 15 | +3.8% | +56.3% | 53% |
| flow | 14 | -0.0% | +1.8% | 50% |
| busy | 15 | +3.8% | +56.3% | 53% |
| swap | 13 | +12.6% | +56.3% | 62% |
| swapflow | 12 | +8.9% | +56.3% | 58% |
| notdump | 15 | +3.8% | +56.3% | 53% |
| m2 | 14 | -0.0% | +1.8% | 50% |
| smart | 4 | +1.6% | +1.8% | 50% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
