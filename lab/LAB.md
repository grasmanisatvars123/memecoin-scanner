# Strategy lab

Updated 2026-12-04 02:31 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 876 checked coins scored (653 forward), 27600 brand-new launches. Smart wallets known: 629.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| swap+hold | already migrated (PumpSwap) | hold 55 min | 301 | +13220.3% | -88.3% | 21% | -30.4% | -13219.7% | 408 | +9748.1% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 301 | +13156.2% | -5.0% | 42% | -10.0% | -13122.2% | 408 | +9704.8% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 301 | +13156.1% | -17.7% | 34% | -11.0% | -13122.4% | 408 | +9704.2% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 301 | +13154.6% | -5.0% | 41% | -11.5% | -13123.9% | 408 | +9702.3% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 301 | +13154.1% | -9.0% | 29% | -17.7% | -13135.1% | 408 | +9702.8% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 301 | +13152.9% | -5.0% | 44% | -13.2% | -13125.6% | 408 | +9702.0% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 301 | +13148.8% | -13.0% | 24% | -19.6% | -13140.4% | 408 | +9698.4% |
| all+hold | every checked coin | hold 55 min | 653 | +6089.2% | -57.9% | 19% | -21.8% | -6109.2% | 876 | +4535.4% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 653 | +6068.5% | -9.0% | 27% | -5.9% | -6060.3% | 876 | +4524.9% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 653 | +6063.0% | -9.2% | 36% | -7.4% | -6060.9% | 876 | +4519.4% |
| all+K | every checked coin | stop -50%, out at +60% | 653 | +6062.7% | -12.8% | 36% | -7.7% | -6061.2% | 876 | +4519.4% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 653 | +6061.8% | -25.7% | 30% | -8.6% | -6062.2% | 876 | +4518.2% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 653 | +6061.2% | -6.1% | 40% | -9.2% | -6062.8% | 876 | +4518.6% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 653 | +6059.5% | -16.0% | 23% | -13.3% | -6069.4% | 876 | +4515.9% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 36 | +20.2% | -99.6% | 19% | -77.9% | -143.8% | 46 | +6.2% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 36 | +17.9% | +24.7% | 58% | -1.6% | -15.5% | 46 | +21.1% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 36 | +16.8% | -5.2% | 50% | -2.8% | -19.7% | 46 | +11.5% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 163 | +5.9% | -4.5% | 47% | -4.1% | -13.7% | 222 | +3.6% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 217 | +4.3% | +18.4% | 57% | +0.5% | -5.4% | 301 | +2.7% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 190 | +3.0% | +5.8% | 52% | -1.8% | -7.6% | 256 | +2.3% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 36 | +2.9% | -25.3% | 39% | -27.3% | -36.6% | 46 | +1.5% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 217 | +2.7% | -6.9% | 46% | -1.9% | -9.3% | 301 | +1.2% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 36 | +1.7% | +16.9% | 67% | -2.1% | -9.9% | 46 | +5.3% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 163 | +1.5% | -6.9% | 37% | -9.6% | -19.6% | 222 | -0.4% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 36 | +0.5% | +5.8% | 56% | -2.7% | -9.2% | 46 | +4.0% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 36 | +0.4% | -10.8% | 28% | -18.3% | -26.1% | 46 | +1.2% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 163 | +0.3% | -4.7% | 45% | -9.2% | -18.1% | 222 | -2.3% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 144 | -0.2% | -1.8% | 49% | -6.0% | -12.5% | 165 | +0.2% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 163 | -1.0% | -0.4% | 49% | -10.5% | -19.6% | 222 | -2.5% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 190 | -1.8% | -9.3% | 40% | -8.4% | -14.5% | 256 | +1.9% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 566 | -2.2% | -7.6% | 28% | -7.3% | -10.7% | 763 | -1.1% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 217 | -2.5% | +8.1% | 55% | -3.8% | -8.1% | 301 | -3.3% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 566 | -2.6% | -10.2% | 36% | -8.6% | -11.9% | 763 | -1.8% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 566 | -2.9% | -8.1% | 37% | -8.9% | -11.4% | 763 | -2.7% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 217 | -3.0% | -22.5% | 39% | -12.6% | -19.7% | 301 | -3.0% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 217 | -3.4% | +16.6% | 59% | -4.9% | -9.6% | 301 | -2.9% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 144 | -3.5% | -28.3% | 39% | -9.2% | -17.6% | 165 | -4.8% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 190 | -3.6% | -20.8% | 41% | -8.3% | -15.8% | 256 | -3.9% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 566 | -4.3% | -22.5% | 30% | -10.3% | -14.1% | 763 | -3.7% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 190 | -4.3% | -0.4% | 50% | -5.7% | -9.9% | 256 | -4.3% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 566 | -4.6% | -5.6% | 41% | -10.6% | -13.2% | 763 | -3.4% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 144 | -5.2% | -13.4% | 38% | -13.5% | -19.4% | 165 | -7.4% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 144 | -5.4% | -3.2% | 49% | -7.2% | -12.0% | 165 | -6.5% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 144 | -5.8% | -75.1% | 26% | -33.5% | -51.0% | 165 | -7.4% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 190 | -6.0% | +7.4% | 54% | -7.3% | -12.1% | 256 | -5.2% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 144 | -6.4% | +7.5% | 54% | -8.6% | -13.7% | 165 | -5.9% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 566 | -11.2% | -15.2% | 24% | -15.4% | -18.1% | 763 | -9.6% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 163 | -11.6% | -6.6% | 33% | -17.7% | -23.2% | 222 | -9.4% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 190 | -11.7% | -12.0% | 27% | -16.5% | -20.9% | 256 | -11.1% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 217 | -12.5% | -99.3% | 25% | -34.4% | -46.7% | 301 | -17.9% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 144 | -12.6% | -13.5% | 31% | -17.6% | -22.4% | 165 | -13.2% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 566 | -13.8% | -56.6% | 19% | -24.3% | -30.3% | 763 | -12.6% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 217 | -14.1% | -11.7% | 31% | -18.5% | -23.1% | 301 | -11.7% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 163 | -17.6% | -11.2% | 24% | -21.0% | -25.9% | 222 | -15.8% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 190 | -19.6% | -79.3% | 22% | -41.7% | -54.8% | 256 | -11.9% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 163 | -27.3% | -92.3% | 21% | -42.9% | -51.8% | 222 | -18.5% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 23719 | -8.8% | -5.0% | 3% | 27600 | -8.8% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 3596 | -18.0% | -18.1% | 7% | 4144 | -18.0% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 1258 | -33.4% | -59.5% | 21% | 1562 | -31.1% |

## Reality check: paper M2 vs the lab

34 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got +1.8% per trade, the lab's K simulation +1.2%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 34 | +1.8% | +53.3% | 53% |
| flow | 30 | +3.0% | +54.8% | 53% |
| busy | 34 | +1.8% | +53.3% | 53% |
| swap | 27 | +8.3% | +56.3% | 59% |
| swapflow | 24 | +12.7% | +56.3% | 62% |
| notdump | 33 | +0.3% | +53.3% | 52% |
| m2 | 30 | +3.0% | +54.8% | 53% |
| smart | 16 | -10.0% | -52.8% | 44% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
