# Strategy lab

Updated 2026-12-08 05:02 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 3218 checked coins scored (3189 forward), 104947 brand-new launches. Smart wallets known: 1805.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 1134 | +268425.0% | -75.8% | 20% | -29.4% | -268232.1% | 1142 | +266544.1% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 2828 | +120507.7% | -55.9% | 19% | -5.4% | -96261.0% | 2855 | +119367.6% |
| all+hold | every checked coin | hold 55 min | 3189 | +106878.8% | -55.4% | 18% | +8.0% | -85356.1% | 3218 | +105915.3% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 875 | +44.5% | -74.1% | 22% | -18.6% | -69.1% | 875 | +44.5% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 1124 | +32.3% | -83.0% | 23% | -19.9% | -56.8% | 1132 | +31.7% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 875 | +12.6% | -10.9% | 39% | +7.7% | +2.9% | 875 | +12.6% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 875 | +3.2% | -33.4% | 43% | +2.2% | -2.4% | 875 | +3.2% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1124 | +2.9% | -26.6% | 38% | -0.6% | -5.3% | 1132 | +2.9% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 603 | +2.8% | -19.6% | 39% | -2.0% | -7.1% | 692 | +1.3% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 603 | +2.4% | -37.5% | 44% | +1.2% | -4.4% | 692 | +1.4% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1134 | +2.2% | -12.6% | 36% | -1.1% | -4.8% | 1142 | +2.1% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 875 | +1.0% | -13.9% | 35% | -1.4% | -5.3% | 875 | +1.0% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 3189 | +1.0% | -7.4% | 28% | -0.8% | -3.2% | 3218 | +1.1% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 1124 | -0.1% | -40.9% | 42% | -1.0% | -5.1% | 1132 | -0.3% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2828 | -0.4% | -6.3% | 28% | -1.9% | -4.3% | 2855 | -0.3% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 603 | -1.2% | -13.1% | 35% | -4.8% | -8.8% | 692 | -4.2% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 875 | -1.8% | +55.0% | 52% | -2.0% | -6.0% | 875 | -1.8% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 1124 | -2.1% | -13.3% | 34% | -4.7% | -7.6% | 1132 | -2.4% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 603 | -2.2% | +55.0% | 53% | -2.5% | -7.2% | 692 | -1.2% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 1134 | -2.6% | -42.5% | 40% | -3.4% | -7.3% | 1142 | -2.7% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 603 | -2.8% | +25.0% | 63% | -3.1% | -6.1% | 692 | -2.7% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 1124 | -2.9% | +54.9% | 52% | -3.1% | -6.6% | 1132 | -2.9% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 603 | -3.3% | +25.0% | 54% | -3.8% | -6.4% | 692 | -2.9% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 3189 | -3.5% | -13.1% | 26% | -4.9% | -6.8% | 3218 | -3.4% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 875 | -3.5% | +25.0% | 63% | -3.8% | -6.3% | 875 | -3.5% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 875 | -4.0% | +25.0% | 55% | -4.6% | -6.7% | 875 | -4.0% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 1124 | -4.2% | +25.0% | 53% | -4.8% | -6.6% | 1132 | -4.3% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 1134 | -4.3% | +3.1% | 50% | -5.4% | -7.0% | 1142 | -4.4% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 1124 | -4.7% | +25.0% | 61% | -4.9% | -7.1% | 1132 | -4.8% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 1134 | -4.8% | +25.0% | 58% | -5.8% | -7.6% | 1142 | -4.8% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 1134 | -4.9% | -2.9% | 49% | -5.4% | -8.6% | 1142 | -5.0% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 2828 | -5.1% | -13.1% | 25% | -6.4% | -8.4% | 2855 | -5.1% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 724 | -5.2% | -4.7% | 40% | -5.8% | -8.0% | 732 | -5.5% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 724 | -5.7% | -4.8% | 38% | -6.3% | -9.9% | 732 | -5.9% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 1134 | -5.7% | -15.4% | 31% | -8.0% | -10.7% | 1142 | -5.9% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 2828 | -5.9% | -17.9% | 32% | -6.6% | -8.7% | 2855 | -6.0% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 724 | -6.0% | -5.0% | 32% | -6.7% | -11.3% | 732 | -6.3% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 3189 | -6.2% | -22.6% | 32% | -6.9% | -8.8% | 3218 | -6.3% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 1207 | -6.4% | -4.9% | 39% | -6.7% | -8.5% | 1224 | -6.5% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 724 | -6.6% | -4.3% | 44% | -7.1% | -9.6% | 732 | -6.8% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 1207 | -7.2% | -5.0% | 39% | -7.6% | -10.5% | 1224 | -7.4% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 1207 | -7.7% | -4.4% | 44% | -8.0% | -10.0% | 1224 | -7.8% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 1207 | -7.7% | -5.2% | 31% | -8.4% | -11.9% | 1224 | -7.9% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 2828 | -7.8% | -5.2% | 40% | -8.6% | -9.4% | 2855 | -7.8% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 3189 | -7.9% | -5.3% | 40% | -8.6% | -9.4% | 3218 | -7.9% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 724 | -8.0% | -5.0% | 28% | -11.4% | -14.2% | 732 | -8.4% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 1207 | -8.1% | -5.1% | 27% | -11.3% | -13.9% | 1224 | -8.3% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 2828 | -8.2% | -5.6% | 39% | -8.8% | -10.4% | 2855 | -8.2% |
| all+K | every checked coin | stop -50%, out at +60% | 3189 | -8.5% | -5.9% | 38% | -9.1% | -10.6% | 3218 | -8.6% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 2828 | -8.9% | -4.9% | 46% | -9.7% | -10.7% | 2855 | -8.9% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 3189 | -9.1% | -4.9% | 46% | -9.8% | -10.7% | 3218 | -9.1% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 1207 | -10.2% | -5.6% | 24% | -11.2% | -13.7% | 1224 | -10.4% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 724 | -10.4% | -5.3% | 23% | -11.9% | -14.8% | 732 | -10.6% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 1207 | -13.3% | -53.8% | 21% | -22.9% | -27.1% | 1224 | -13.7% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 724 | -17.7% | -36.4% | 21% | -27.1% | -34.9% | 732 | -18.2% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 603 | -18.9% | -80.1% | 21% | -36.8% | -43.2% | 692 | -19.3% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 101066 | -8.5% | -5.0% | 4% | 104947 | -8.5% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 15234 | -17.7% | -18.0% | 7% | 15782 | -17.7% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 5430 | -29.0% | -55.7% | 23% | 5734 | -28.6% |

## Reality check: paper S vs the lab

190 paper S trades on coins the lab also scored, same entry (within 30 s): paper got -19.0% per trade, the lab's K simulation -19.4%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 190 | -19.0% | -53.7% | 28% |
| busy | 135 | -17.0% | -53.7% | 30% |
| swap | 95 | -18.3% | -53.8% | 30% |
| notdump | 166 | -17.3% | -53.7% | 30% |
| smart | 180 | -18.3% | -53.7% | 28% |
| flow | 102 | -14.0% | -53.7% | 31% |
| swapflow | 45 | -11.3% | -53.9% | 36% |
| m2 | 77 | -13.4% | -53.7% | 32% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
