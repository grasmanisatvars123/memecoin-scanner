# Strategy lab

Updated 2026-12-13 23:49 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 6297 checked coins scored (6268 forward), 129276 brand-new launches. Smart wallets known: 2620.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 2195 | +138668.4% | -77.0% | 19% | -23.5% | -138643.1% | 2203 | +138164.6% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 5537 | +67477.8% | -60.9% | 18% | +6.3% | -43879.2% | 5564 | +67150.1% |
| all+hold | every checked coin | hold 55 min | 6268 | +59613.8% | -60.2% | 18% | +11.1% | -38757.9% | 6297 | +59339.0% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 1812 | +15.8% | -75.8% | 20% | -16.0% | -39.8% | 1812 | +15.8% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1812 | +11.9% | -14.1% | 38% | +9.4% | +5.2% | 1812 | +11.9% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2195 | +5.1% | -15.9% | 35% | +1.8% | -1.4% | 2203 | +5.1% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 1242 | +4.3% | -25.8% | 38% | +0.9% | -3.2% | 1331 | +3.4% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 2173 | +3.4% | -84.6% | 21% | -23.9% | -43.3% | 2181 | +3.2% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2173 | +2.0% | -31.4% | 36% | -0.1% | -3.9% | 2181 | +2.0% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 6268 | +0.9% | -8.1% | 27% | -0.4% | -2.3% | 6297 | +0.9% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 1812 | +0.8% | -16.2% | 33% | -2.4% | -5.0% | 1812 | +0.8% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 1812 | +0.2% | -42.4% | 42% | -0.5% | -3.6% | 1812 | +0.2% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 5537 | -0.4% | -7.2% | 27% | -1.8% | -3.5% | 5564 | -0.4% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 1242 | -0.9% | -44.2% | 42% | -1.5% | -5.5% | 1331 | -1.2% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 2195 | -2.6% | -46.4% | 39% | -4.6% | -7.3% | 2203 | -2.7% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 2173 | -3.1% | -45.7% | 41% | -3.6% | -6.6% | 2181 | -3.2% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 1812 | -3.2% | +20.4% | 51% | -3.6% | -6.2% | 1812 | -3.2% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 1812 | -4.1% | +25.0% | 53% | -4.7% | -6.0% | 1812 | -4.1% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 1242 | -4.1% | +25.0% | 62% | -4.3% | -6.4% | 1331 | -4.0% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 1242 | -4.3% | +25.0% | 53% | -4.7% | -6.4% | 1331 | -4.0% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 1812 | -4.3% | +25.0% | 61% | -4.8% | -6.4% | 1812 | -4.3% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 1242 | -4.5% | +41.0% | 52% | -4.7% | -8.1% | 1331 | -3.9% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 2173 | -4.6% | -15.4% | 32% | -6.2% | -8.4% | 2181 | -4.7% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 2195 | -4.7% | -17.3% | 30% | -7.3% | -9.4% | 2203 | -4.8% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 2173 | -4.7% | +20.0% | 52% | -5.1% | -6.4% | 2181 | -4.8% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 2173 | -4.9% | +11.4% | 51% | -5.1% | -7.6% | 2181 | -4.9% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 6268 | -4.9% | -15.4% | 25% | -5.9% | -7.5% | 6297 | -4.9% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 1242 | -4.9% | -15.8% | 32% | -7.0% | -9.8% | 1331 | -6.2% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 2173 | -5.3% | +25.0% | 60% | -5.5% | -7.1% | 2181 | -5.3% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 2195 | -5.6% | -1.6% | 49% | -6.2% | -7.4% | 2203 | -5.6% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 1352 | -6.3% | -5.0% | 28% | -8.9% | -11.4% | 1360 | -6.5% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 1352 | -6.4% | -4.7% | 40% | -6.7% | -8.4% | 1360 | -6.5% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 2195 | -6.4% | +25.0% | 57% | -7.1% | -8.4% | 2203 | -6.5% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 5537 | -6.6% | -15.5% | 25% | -7.7% | -9.2% | 5564 | -6.6% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 2261 | -6.9% | -4.9% | 40% | -7.2% | -8.4% | 2278 | -6.9% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 2195 | -6.9% | -5.0% | 48% | -7.3% | -9.6% | 2203 | -7.0% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 1352 | -7.1% | -4.1% | 45% | -7.4% | -9.3% | 1360 | -7.2% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 1352 | -7.2% | -5.0% | 32% | -7.6% | -11.2% | 1360 | -7.4% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 5537 | -7.8% | -26.3% | 31% | -8.6% | -10.1% | 5564 | -7.8% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 2261 | -7.8% | -4.3% | 45% | -8.1% | -9.5% | 2278 | -7.9% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 6268 | -8.1% | -30.0% | 31% | -8.8% | -10.2% | 6297 | -8.1% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 1352 | -8.3% | -4.8% | 38% | -8.6% | -11.5% | 1360 | -8.4% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 2261 | -8.5% | -5.1% | 27% | -10.4% | -12.7% | 2278 | -8.6% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 6268 | -8.9% | -5.6% | 40% | -9.2% | -9.9% | 6297 | -8.8% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 5537 | -9.1% | -5.5% | 39% | -9.5% | -10.2% | 5564 | -9.0% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 2261 | -9.2% | -5.0% | 38% | -9.6% | -11.7% | 2278 | -9.3% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 2261 | -9.6% | -5.3% | 31% | -10.0% | -12.6% | 2278 | -9.7% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 5537 | -10.1% | -6.3% | 38% | -10.5% | -11.7% | 5564 | -10.1% |
| all+K | every checked coin | stop -50%, out at +60% | 6268 | -10.2% | -7.4% | 38% | -10.5% | -11.7% | 6297 | -10.2% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 6268 | -10.3% | -5.0% | 46% | -10.7% | -11.4% | 6297 | -10.3% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 5537 | -10.4% | -4.9% | 45% | -10.8% | -11.6% | 5564 | -10.3% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 2261 | -10.7% | -5.8% | 24% | -11.9% | -13.6% | 2278 | -10.8% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 1352 | -10.9% | -5.5% | 23% | -12.5% | -14.7% | 1360 | -11.0% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 2261 | -16.0% | -66.0% | 20% | -21.9% | -25.4% | 2278 | -16.2% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 1352 | -16.5% | -50.7% | 21% | -24.7% | -28.5% | 1360 | -16.8% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 1242 | -21.1% | -83.4% | 20% | -32.4% | -37.7% | 1331 | -21.1% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 129276 | -8.5% | -5.0% | 4% | 129276 | -8.5% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 18923 | -18.4% | -18.3% | 7% | 18923 | -18.4% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 6476 | -30.9% | -58.8% | 24% | 6476 | -30.9% |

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
