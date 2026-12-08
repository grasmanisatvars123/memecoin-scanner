# Strategy lab

Updated 2026-12-08 18:26 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 3561 checked coins scored (3532 forward), 115201 brand-new launches. Smart wallets known: 1844.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 1249 | +243707.1% | -76.3% | 19% | -30.2% | -243557.8% | 1257 | +242155.6% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 3122 | +109157.2% | -57.0% | 18% | -7.1% | -87202.3% | 3149 | +108220.8% |
| all+hold | every checked coin | hold 55 min | 3532 | +96497.3% | -56.2% | 18% | +5.0% | -77072.5% | 3561 | +95711.2% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 999 | +34.5% | -74.4% | 21% | -20.8% | -65.0% | 999 | +34.5% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 1248 | +24.8% | -83.3% | 22% | -22.2% | -55.6% | 1256 | +24.3% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 999 | +12.3% | -10.5% | 39% | +8.0% | +3.4% | 999 | +12.3% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1249 | +4.4% | -12.5% | 36% | -0.6% | -4.2% | 1257 | +4.2% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 999 | +3.1% | -33.7% | 43% | +2.1% | -2.1% | 999 | +3.1% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1248 | +3.0% | -26.2% | 38% | -0.1% | -4.7% | 1256 | +3.0% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 3532 | +2.4% | -7.3% | 28% | +0.3% | -2.0% | 3561 | +2.5% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 674 | +2.0% | -19.3% | 40% | -2.4% | -7.1% | 763 | +0.7% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 674 | +1.4% | -41.0% | 43% | +0.4% | -4.9% | 763 | +0.6% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 3122 | +0.5% | -6.2% | 28% | -1.6% | -3.8% | 3149 | +0.5% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 1249 | +0.5% | -42.6% | 40% | -2.9% | -6.7% | 1257 | +0.3% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 999 | +0.4% | -15.1% | 34% | -1.7% | -5.5% | 999 | +0.4% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 1248 | -0.5% | -41.7% | 42% | -1.3% | -5.2% | 1256 | -0.7% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 999 | -2.6% | +55.0% | 52% | -2.8% | -6.5% | 999 | -2.6% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 674 | -2.7% | -13.9% | 34% | -6.0% | -9.7% | 763 | -5.3% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 1248 | -3.3% | -14.1% | 33% | -5.7% | -8.4% | 1256 | -3.6% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 674 | -3.6% | +31.0% | 52% | -3.9% | -8.4% | 763 | -2.6% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 674 | -3.6% | +25.0% | 62% | -3.8% | -6.7% | 763 | -3.4% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 3532 | -3.7% | -13.3% | 26% | -4.9% | -6.8% | 3561 | -3.6% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 999 | -3.7% | +25.0% | 62% | -3.9% | -6.3% | 999 | -3.7% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 1248 | -3.8% | +19.2% | 52% | -4.0% | -7.3% | 1256 | -3.8% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 999 | -3.8% | +25.0% | 54% | -4.4% | -6.3% | 999 | -3.8% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 674 | -3.9% | +25.0% | 54% | -4.3% | -6.8% | 763 | -3.4% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 1249 | -4.3% | +4.1% | 51% | -5.2% | -6.8% | 1257 | -4.3% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 1248 | -4.3% | +25.0% | 53% | -4.8% | -6.5% | 1256 | -4.4% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 1248 | -4.8% | +25.0% | 60% | -5.0% | -7.1% | 1256 | -4.9% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 3122 | -4.9% | -19.0% | 32% | -6.4% | -8.3% | 3149 | -5.0% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 1249 | -4.9% | +25.0% | 58% | -5.9% | -7.6% | 1257 | -5.0% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 3122 | -5.1% | -13.2% | 25% | -6.3% | -8.2% | 3149 | -5.1% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 3532 | -5.3% | -23.0% | 32% | -6.7% | -8.5% | 3561 | -5.4% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 1249 | -5.3% | -4.2% | 49% | -5.7% | -8.8% | 1257 | -5.3% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 1249 | -5.5% | -16.0% | 30% | -7.5% | -10.3% | 1257 | -5.6% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 771 | -5.7% | -4.7% | 39% | -6.3% | -8.3% | 779 | -5.9% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 1290 | -6.4% | -4.9% | 39% | -6.7% | -8.4% | 1307 | -6.5% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 771 | -6.7% | -4.9% | 38% | -7.2% | -10.8% | 779 | -6.9% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 771 | -6.9% | -5.0% | 31% | -7.6% | -12.1% | 779 | -7.2% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 771 | -7.1% | -4.3% | 43% | -7.6% | -10.0% | 779 | -7.3% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 1290 | -7.7% | -4.4% | 44% | -8.0% | -9.9% | 1307 | -7.8% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 3532 | -7.8% | -5.3% | 40% | -8.4% | -9.2% | 3561 | -7.7% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 3122 | -7.8% | -5.1% | 40% | -8.5% | -9.3% | 3149 | -7.7% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 1290 | -7.8% | -5.0% | 38% | -8.2% | -10.9% | 1307 | -7.9% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 771 | -7.8% | -5.0% | 28% | -11.0% | -13.8% | 779 | -8.3% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 1290 | -7.9% | -5.1% | 27% | -10.9% | -13.4% | 1307 | -8.1% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 1290 | -8.1% | -5.3% | 30% | -8.7% | -12.1% | 1307 | -8.3% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 3122 | -8.4% | -5.6% | 39% | -8.9% | -10.5% | 3149 | -8.4% |
| all+K | every checked coin | stop -50%, out at +60% | 3532 | -8.8% | -6.0% | 38% | -9.3% | -10.7% | 3561 | -8.8% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 3122 | -8.9% | -4.8% | 46% | -9.6% | -10.6% | 3149 | -8.9% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 3532 | -9.0% | -4.9% | 46% | -9.6% | -10.5% | 3561 | -8.9% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 1290 | -10.1% | -5.6% | 24% | -11.1% | -13.5% | 1307 | -10.3% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 771 | -10.6% | -5.3% | 23% | -12.0% | -14.9% | 779 | -10.8% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 1290 | -14.1% | -51.8% | 21% | -23.2% | -27.1% | 1307 | -14.6% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 771 | -18.1% | -32.8% | 20% | -27.0% | -34.4% | 779 | -18.6% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 674 | -23.6% | -81.8% | 20% | -39.6% | -45.5% | 763 | -23.4% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 111320 | -8.5% | -5.0% | 4% | 115201 | -8.5% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 16899 | -17.8% | -18.1% | 7% | 17447 | -17.8% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 6001 | -29.0% | -56.0% | 23% | 6305 | -28.7% |

## Reality check: paper S vs the lab

196 paper S trades on coins the lab also scored, same entry (within 30 s): paper got -18.8% per trade, the lab's K simulation -18.9%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 196 | -18.8% | -53.7% | 28% |
| busy | 138 | -15.8% | -53.7% | 31% |
| swap | 96 | -18.7% | -53.8% | 30% |
| notdump | 171 | -16.9% | -53.7% | 30% |
| smart | 185 | -17.8% | -53.7% | 29% |
| flow | 104 | -12.0% | -53.7% | 33% |
| swapflow | 45 | -11.3% | -53.9% | 36% |
| m2 | 79 | -10.8% | -53.7% | 34% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
