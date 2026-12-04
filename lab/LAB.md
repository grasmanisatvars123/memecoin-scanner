# Strategy lab

Updated 2026-12-04 17:17 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1244 checked coins scored (1021 forward), 38823 brand-new launches. Smart wallets known: 894.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 256 | +24908.1% | -9.6% | 42% | -5.9% | -24815.9% | 277 | +23018.1% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 257 | +24802.3% | -5.1% | 34% | -14.6% | -24728.7% | 316 | +20170.8% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 445 | +23224.9% | -5.8% | 31% | -14.2% | -10448.2% | 552 | +18721.9% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 334 | +19092.1% | -7.3% | 42% | -3.9% | -19037.1% | 400 | +15944.0% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 445 | +14348.1% | -66.0% | 25% | +1265.8% | -4742.2% | 552 | +11563.1% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1021 | +12072.0% | -13.1% | 26% | -7.2% | -4041.6% | 1244 | +9907.2% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 445 | +11738.1% | -5.4% | 36% | -3.8% | -6915.1% | 552 | +9461.6% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 445 | +11737.0% | -4.8% | 43% | -5.0% | -6916.3% | 552 | +9461.0% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 445 | +11733.5% | -4.9% | 42% | -8.4% | -6919.7% | 552 | +9457.3% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 445 | +11732.7% | -4.5% | 46% | -9.3% | -6920.6% | 552 | +9457.3% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 445 | +11730.6% | -6.7% | 28% | -12.5% | -6929.6% | 552 | +9455.2% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1021 | +10125.2% | -7.3% | 29% | -4.6% | -4568.8% | 1244 | +8311.0% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 900 | +9291.8% | -12.7% | 26% | -9.2% | -6737.7% | 1097 | +7622.3% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 900 | +7082.8% | -5.8% | 30% | -5.3% | -7080.7% | 1097 | +5811.3% |
| all+hold | every checked coin | hold 55 min | 1021 | +6244.3% | -53.2% | 20% | +540.3% | -2088.1% | 1244 | +5122.3% |
| all+K | every checked coin | stop -50%, out at +60% | 1021 | +5114.4% | -7.2% | 37% | -3.3% | -3023.7% | 1244 | +4197.6% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1021 | +5114.0% | -6.2% | 38% | -3.7% | -3024.1% | 1244 | +4197.1% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1021 | +5114.0% | -18.0% | 32% | -3.7% | -3024.2% | 1244 | +4196.9% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1021 | +5112.8% | -5.1% | 42% | -4.9% | -3025.4% | 1244 | +4196.5% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 900 | +2658.2% | -52.3% | 21% | -14.7% | -668.2% | 1097 | +2179.2% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 257 | +2183.2% | -59.4% | 24% | -27.0% | -2213.0% | 316 | +1776.6% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 900 | +1402.3% | -5.9% | 38% | -3.1% | -1401.1% | 1097 | +1150.6% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 900 | +1401.3% | -14.0% | 33% | -4.1% | -1402.2% | 1097 | +1149.3% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 900 | +1401.0% | -5.7% | 39% | -4.5% | -1402.5% | 1097 | +1149.0% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 900 | +1400.0% | -5.0% | 43% | -5.4% | -1403.4% | 1097 | +1148.6% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 126 | +15.4% | +8.2% | 53% | +8.9% | -0.8% | 136 | +13.7% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 126 | +13.3% | +28.3% | 61% | +6.6% | -0.7% | 136 | +14.7% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 345 | +6.1% | -4.7% | 48% | +2.7% | -3.4% | 429 | +4.3% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 345 | +6.0% | +20.3% | 58% | +3.5% | -1.5% | 429 | +4.6% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 257 | +5.6% | -3.8% | 47% | -1.5% | -7.7% | 316 | +4.0% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 334 | +5.6% | +9.4% | 53% | +2.5% | -2.4% | 400 | +4.7% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 126 | +4.8% | +18.7% | 67% | +1.2% | -3.5% | 136 | +5.8% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 257 | +4.5% | -5.0% | 38% | -3.1% | -10.1% | 316 | +2.6% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 256 | +3.9% | +6.4% | 52% | +0.1% | -5.1% | 277 | +3.8% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 126 | +3.8% | +10.4% | 58% | +0.2% | -4.0% | 136 | +4.7% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 256 | +2.9% | -12.9% | 43% | -1.3% | -7.7% | 277 | +1.7% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 334 | +2.5% | -11.7% | 44% | -0.5% | -6.7% | 400 | +1.4% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 257 | +0.3% | -4.5% | 46% | -6.6% | -11.9% | 316 | -1.5% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 334 | +0.2% | +1.5% | 52% | -1.7% | -4.9% | 400 | -0.5% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 345 | +0.1% | +11.2% | 56% | -1.2% | -4.5% | 429 | -1.0% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 345 | -0.5% | +17.9% | 62% | -1.9% | -5.5% | 429 | -0.7% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 334 | -0.6% | +13.3% | 58% | -2.4% | -6.0% | 400 | -0.9% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 257 | -0.6% | +0.3% | 50% | -7.5% | -13.0% | 316 | -1.7% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 256 | -1.0% | +4.7% | 52% | -3.1% | -6.7% | 277 | -2.0% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 256 | -1.2% | +14.2% | 58% | -3.4% | -7.3% | 277 | -1.3% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 126 | -2.5% | -8.8% | 44% | -10.9% | -18.4% | 136 | -2.6% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 345 | -3.8% | -13.7% | 42% | -9.8% | -15.4% | 429 | -3.7% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 126 | -5.2% | -6.4% | 37% | -11.8% | -16.8% | 136 | -4.5% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 334 | -6.9% | -10.8% | 32% | -10.5% | -14.5% | 400 | -7.3% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 256 | -7.6% | -10.7% | 35% | -11.3% | -15.5% | 277 | -8.3% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 257 | -9.5% | -5.5% | 29% | -12.7% | -16.9% | 316 | -9.7% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 345 | -11.2% | -10.5% | 35% | -14.0% | -17.9% | 429 | -10.1% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 256 | -14.1% | -70.0% | 26% | -29.6% | -41.0% | 277 | -14.4% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 345 | -17.0% | -87.8% | 27% | -30.7% | -39.7% | 429 | -19.9% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 126 | -21.1% | -84.0% | 25% | -50.3% | -70.0% | 136 | -22.8% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 334 | -22.0% | -74.4% | 23% | -34.6% | -43.7% | 400 | -16.7% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 34942 | -8.8% | -5.0% | 3% | 38823 | -8.8% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 5202 | -18.1% | -18.1% | 7% | 5750 | -18.1% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 1936 | -32.0% | -57.9% | 21% | 2240 | -30.6% |

## Reality check: paper M2 vs the lab

92 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got +2.0% per trade, the lab's K simulation -0.8%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 92 | +2.0% | +53.2% | 52% |
| flow | 86 | +2.4% | +53.2% | 52% |
| busy | 91 | +2.6% | +53.3% | 53% |
| swap | 66 | +16.1% | +56.2% | 65% |
| swapflow | 62 | +17.5% | +56.2% | 66% |
| notdump | 91 | +1.4% | +53.2% | 52% |
| m2 | 85 | +3.1% | +53.3% | 53% |
| smart | 48 | -3.9% | -52.7% | 48% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
