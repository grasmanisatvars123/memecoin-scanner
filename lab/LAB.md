# Strategy lab

Updated 2026-12-17 19:00 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 8811 checked coins scored (8782 forward), 156192 brand-new launches. Smart wallets known: 2978.

Read it with care: with 70 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 3089 | +98525.6% | -78.8% | 19% | -27.2% | -98541.2% | 3097 | +98270.9% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 7752 | +48189.1% | -63.8% | 18% | -3.6% | -31352.6% | 7779 | +48021.6% |
| all+hold | every checked coin | hold 55 min | 8782 | +42539.8% | -63.1% | 17% | -0.5% | -27673.6% | 8811 | +42399.7% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2588 | +8.5% | -17.6% | 36% | +6.4% | +2.8% | 2588 | +8.5% |
| attn+buyers8 | name matches an outside trend (Google Trends / Wikipedia) | out when <8 buyers in 60 s, stop -50% | 234 | +2.0% | -10.2% | 29% | -10.9% | -16.7% | 234 | +2.0% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 3089 | +1.9% | -17.6% | 34% | -0.6% | -3.4% | 3097 | +1.9% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 2588 | +0.6% | -78.8% | 19% | -22.2% | -38.7% | 2588 | +0.6% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 2588 | -0.3% | -17.3% | 32% | -2.6% | -5.0% | 2588 | -0.3% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 2588 | -0.7% | -43.6% | 41% | -1.2% | -3.9% | 2588 | -0.7% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 8782 | -0.8% | -8.7% | 27% | -1.7% | -3.4% | 8811 | -0.7% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 7752 | -1.5% | -7.6% | 27% | -2.5% | -4.1% | 7779 | -1.5% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 1835 | -2.1% | -29.8% | 37% | -4.5% | -8.0% | 1924 | -2.5% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 3151 | -2.8% | -34.8% | 35% | -4.3% | -7.4% | 3159 | -2.8% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 1835 | -3.2% | -46.3% | 42% | -3.6% | -7.0% | 1924 | -3.3% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 2588 | -3.8% | +18.2% | 51% | -4.2% | -6.3% | 2588 | -3.8% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 3089 | -4.3% | -46.9% | 39% | -5.8% | -8.0% | 3097 | -4.4% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 2588 | -4.5% | +25.0% | 52% | -4.9% | -6.1% | 2588 | -4.5% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 3089 | -4.8% | -17.6% | 30% | -6.7% | -8.7% | 3097 | -4.9% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 3151 | -4.9% | -47.4% | 40% | -5.2% | -7.8% | 3159 | -4.9% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 2588 | -5.0% | +25.0% | 60% | -5.3% | -6.7% | 2588 | -5.0% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 3151 | -5.1% | -16.2% | 32% | -6.4% | -8.4% | 3159 | -5.2% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 1835 | -5.1% | +21.9% | 53% | -5.4% | -6.9% | 1924 | -4.9% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 8782 | -5.2% | -15.8% | 26% | -5.9% | -7.3% | 8811 | -5.2% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 1835 | -5.3% | -16.4% | 33% | -7.1% | -9.5% | 1924 | -6.2% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 3151 | -5.4% | +14.0% | 52% | -5.7% | -6.8% | 3159 | -5.4% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 1835 | -5.4% | +25.0% | 61% | -5.6% | -7.4% | 1924 | -5.3% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 3151 | -6.1% | +25.0% | 60% | -6.3% | -7.6% | 3159 | -6.1% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 3089 | -6.2% | -2.5% | 49% | -6.7% | -7.7% | 3097 | -6.2% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 3151 | -6.2% | +8.0% | 50% | -6.4% | -8.5% | 3159 | -6.3% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 1835 | -6.4% | +11.6% | 51% | -6.6% | -9.4% | 1924 | -5.9% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 7752 | -6.7% | -15.7% | 25% | -7.4% | -8.8% | 7779 | -6.7% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 3181 | -7.3% | -4.9% | 41% | -7.5% | -8.6% | 3198 | -7.3% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 1921 | -7.3% | -4.7% | 40% | -7.7% | -9.0% | 1929 | -7.3% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 3089 | -7.3% | +25.0% | 56% | -7.8% | -9.0% | 3097 | -7.3% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 3089 | -7.8% | -5.3% | 48% | -8.1% | -10.1% | 3097 | -7.8% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 1921 | -8.0% | -4.0% | 45% | -8.4% | -9.9% | 1929 | -8.1% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 7752 | -8.1% | -28.2% | 32% | -8.7% | -10.0% | 7779 | -8.1% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 3181 | -8.2% | -4.0% | 46% | -8.4% | -9.6% | 3198 | -8.2% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 8782 | -8.4% | -31.2% | 31% | -8.9% | -10.1% | 8811 | -8.4% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 1921 | -8.4% | -5.1% | 32% | -8.8% | -11.8% | 1929 | -8.5% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 8782 | -8.8% | -5.6% | 40% | -9.0% | -9.6% | 8811 | -8.7% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 7752 | -8.8% | -5.4% | 40% | -9.1% | -9.8% | 7779 | -8.8% |
| attn+s50t100 | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at 2x | 234 | -9.4% | -44.5% | 36% | -11.0% | -19.8% | 234 | -9.4% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 1921 | -9.6% | -4.9% | 39% | -10.0% | -12.3% | 1929 | -9.7% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 1921 | -9.6% | -5.0% | 28% | -11.5% | -13.8% | 1929 | -9.8% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 3181 | -9.7% | -5.0% | 39% | -10.0% | -11.8% | 3198 | -9.8% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 3181 | -10.1% | -5.5% | 32% | -10.3% | -12.7% | 3198 | -10.1% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 7752 | -10.1% | -6.5% | 39% | -10.3% | -11.4% | 7779 | -10.1% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 8782 | -10.2% | -4.9% | 46% | -10.4% | -11.1% | 8811 | -10.2% |
| all+K | every checked coin | stop -50%, out at +60% | 8782 | -10.2% | -7.8% | 39% | -10.4% | -11.5% | 8811 | -10.2% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 7752 | -10.2% | -4.8% | 46% | -10.5% | -11.2% | 7779 | -10.2% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 1921 | -10.3% | -5.8% | 24% | -11.6% | -13.7% | 1929 | -10.3% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 3181 | -10.5% | -6.3% | 25% | -11.4% | -13.1% | 3198 | -10.5% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 3181 | -10.8% | -5.2% | 27% | -12.2% | -14.2% | 3198 | -10.9% |
| attn+s20t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -20%, out at +30% | 234 | -11.7% | -5.2% | 45% | -12.3% | -17.0% | 234 | -11.7% |
| attn+trail25 | name matches an outside trend (Google Trends / Wikipedia) | trail 25% from the top, stop -50% | 234 | -12.4% | -24.2% | 25% | -19.9% | -24.8% | 234 | -12.4% |
| attn+s35t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -35%, out at +30% | 234 | -12.4% | +21.6% | 51% | -13.1% | -18.1% | 234 | -12.4% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 3151 | -12.8% | -87.1% | 19% | -31.6% | -45.1% | 3159 | -12.8% |
| attn1+s50t100 | first checked coin named after an outside trend | stop -50%, out at 2x | 92 | -13.0% | -49.7% | 30% | -16.6% | -27.9% | 92 | -13.0% |
| attn+K | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at +60% | 234 | -13.0% | -23.3% | 43% | -14.3% | -21.2% | 234 | -13.0% |
| attn1+s20t30 | first checked coin named after an outside trend | stop -20%, out at +30% | 92 | -14.4% | -19.6% | 36% | -15.7% | -22.0% | 92 | -14.4% |
| attn1+s35t30 | first checked coin named after an outside trend | stop -35%, out at +30% | 92 | -14.4% | -8.2% | 44% | -15.8% | -22.8% | 92 | -14.4% |
| attn1+trail25 | first checked coin named after an outside trend | trail 25% from the top, stop -50% | 92 | -14.9% | -21.3% | 23% | -21.1% | -26.8% | 92 | -14.9% |
| attn1+K | first checked coin named after an outside trend | stop -50%, out at +60% | 92 | -19.5% | -46.2% | 35% | -22.0% | -31.5% | 92 | -19.5% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 1921 | -20.2% | -69.9% | 20% | -26.0% | -29.3% | 1929 | -20.4% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 3181 | -20.9% | -82.4% | 20% | -25.1% | -28.1% | 3198 | -21.1% |
| attn1+buyers8 | first checked coin named after an outside trend | out when <8 buyers in 60 s, stop -50% | 92 | -23.0% | -13.0% | 25% | -27.1% | -32.4% | 92 | -23.0% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 1835 | -27.9% | -86.1% | 19% | -35.6% | -39.8% | 1924 | -27.7% |
| attn+hold | name matches an outside trend (Google Trends / Wikipedia) | hold 55 min | 234 | -29.9% | -75.9% | 18% | -43.6% | -51.3% | 234 | -29.9% |
| attn1+hold | first checked coin named after an outside trend | hold 55 min | 92 | -32.9% | -63.9% | 18% | -46.6% | -54.8% | 92 | -32.9% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 156192 | -8.3% | -5.0% | 3% | 156192 | -8.3% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 19473 | -18.5% | -18.1% | 8% | 19473 | -18.5% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 7507 | -33.9% | -61.4% | 25% | 7507 | -33.9% |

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

## Reality check: paper T vs the lab

1 paper T trades on coins the lab also scored, same entry (within 30 s): paper got +91.7% per trade, the lab's K simulation +55.0%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 1 | +91.7% | +91.7% | 100% |
| flow | 1 | +91.7% | +91.7% | 100% |
| notdump | 1 | +91.7% | +91.7% | 100% |
| attn | 1 | +91.7% | +91.7% | 100% |
| attn1 | 1 | +91.7% | +91.7% | 100% |

## Speed test: does a faster click help?

The same 3726 coins, entered N seconds after the first trade we recorded after the check (the lab's rules use 15 s). Same 5% costs at every speed. Mean per trade (win rate).

| Entry delay | stop -50%, out at +60% | stop -50%, out at 2x | hold 55 min |
|---|---|---|---|
| 2 s | -10.0% (41%) | -9.2% (32%) | -24.9% (16%) |
| 5 s | -10.5% (40%) | -9.5% (32%) | -26.4% (16%) |
| 10 s | -10.7% (40%) | -9.7% (32%) | -26.5% (16%) |
| 15 s | -11.0% (39%) | -10.3% (31%) | -26.7% (16%) |
| 30 s | -11.4% (39%) | -11.2% (31%) | -26.5% (16%) |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
