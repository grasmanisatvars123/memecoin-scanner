# Strategy lab

Updated 2026-12-17 21:28 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 10135 checked coins scored (9917 forward), 171022 brand-new launches. Smart wallets known: 2634.

Read it with care: with 70 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 3195 | +95254.7% | -82.6% | 19% | -32.4% | -95275.0% | 3259 | +93384.3% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 8746 | +42707.5% | -64.3% | 17% | -8.0% | -27794.9% | 8943 | +41766.5% |
| all+hold | every checked coin | hold 55 min | 9917 | +37660.7% | -64.0% | 16% | -10.9% | -24517.4% | 10135 | +36850.3% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 2234 | -6.5% | -4.5% | 43% | -6.9% | -8.2% | 2290 | -6.4% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 3777 | -6.7% | -4.7% | 43% | -7.0% | -8.0% | 3883 | -6.7% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 2234 | -7.2% | -2.8% | 48% | -7.6% | -9.0% | 2290 | -7.0% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 3777 | -7.4% | -2.6% | 49% | -7.7% | -8.8% | 3883 | -7.3% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 2076 | -8.1% | -5.2% | 47% | -8.3% | -9.7% | 2090 | -8.1% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 2234 | -8.2% | -5.1% | 34% | -8.6% | -11.5% | 2290 | -7.9% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 3372 | -8.3% | -5.0% | 48% | -8.5% | -9.6% | 3454 | -8.2% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 1889 | -8.5% | -4.9% | 48% | -8.9% | -10.4% | 2010 | -8.1% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 2234 | -8.9% | -4.8% | 41% | -9.3% | -11.5% | 2290 | -8.4% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 2076 | -8.9% | +25.0% | 55% | -9.1% | -10.7% | 2090 | -8.8% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 3372 | -8.9% | +25.0% | 56% | -9.1% | -10.4% | 3454 | -8.7% |
| attn+s50t100 | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at 2x | 282 | -9.0% | -49.5% | 31% | -18.2% | -27.6% | 282 | -9.0% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 3777 | -9.2% | -5.0% | 41% | -9.4% | -11.2% | 3883 | -8.9% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 1889 | -9.2% | +25.0% | 56% | -9.7% | -11.3% | 2010 | -8.7% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 2234 | -9.4% | -5.0% | 29% | -11.2% | -13.4% | 2290 | -9.2% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 2234 | -9.6% | -5.9% | 26% | -10.9% | -13.1% | 2290 | -9.5% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 3195 | -9.7% | -10.0% | 44% | -10.0% | -11.1% | 3259 | -9.5% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 3777 | -9.9% | -5.7% | 33% | -10.2% | -12.4% | 3883 | -9.7% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 3777 | -9.9% | -6.7% | 26% | -10.7% | -12.5% | 3883 | -9.8% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 9917 | -11.2% | -8.8% | 37% | -11.4% | -12.0% | 10135 | -11.1% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 8746 | -11.2% | -7.3% | 37% | -11.5% | -12.1% | 8943 | -11.1% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 2076 | -11.3% | -30.7% | 45% | -11.6% | -14.1% | 2090 | -11.2% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 3195 | -11.4% | +25.0% | 52% | -11.7% | -13.0% | 3259 | -11.2% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 3777 | -11.4% | -5.4% | 28% | -12.6% | -14.5% | 3883 | -11.3% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 2076 | -11.5% | -50.9% | 35% | -12.0% | -15.0% | 2090 | -11.5% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 3372 | -11.6% | -29.0% | 47% | -11.8% | -13.8% | 3454 | -11.2% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 8746 | -12.4% | -9.1% | 24% | -13.3% | -14.2% | 8943 | -12.1% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 9917 | -12.7% | -5.1% | 43% | -12.9% | -13.5% | 10135 | -12.5% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 8746 | -12.7% | -5.0% | 43% | -12.9% | -13.6% | 8943 | -12.5% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 3372 | -12.8% | -51.3% | 36% | -13.1% | -15.5% | 3454 | -12.6% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 9917 | -12.8% | -17.2% | 23% | -13.3% | -14.3% | 10135 | -12.7% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 1889 | -12.8% | -51.5% | 37% | -13.4% | -16.6% | 2010 | -12.3% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 1889 | -12.9% | -37.0% | 46% | -13.3% | -15.9% | 2010 | -11.8% |
| attn+s20t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -20%, out at +30% | 282 | -12.9% | -9.1% | 42% | -13.4% | -17.7% | 282 | -12.9% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 9917 | -12.9% | -10.5% | 24% | -13.8% | -14.7% | 10135 | -12.7% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 3372 | -13.3% | -17.8% | 30% | -14.3% | -15.9% | 3454 | -13.0% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 8746 | -13.3% | -17.0% | 23% | -13.9% | -15.0% | 8943 | -13.2% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 1889 | -13.7% | -17.9% | 29% | -15.2% | -17.3% | 2010 | -13.7% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 8746 | -14.4% | -37.2% | 28% | -14.9% | -16.0% | 8943 | -14.2% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 2076 | -14.5% | -18.8% | 29% | -15.6% | -17.6% | 2090 | -14.3% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 8746 | -14.5% | -14.8% | 35% | -14.7% | -15.7% | 8943 | -14.2% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2076 | -14.5% | -32.0% | 32% | -16.1% | -18.6% | 2090 | -14.5% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 3195 | -14.6% | -19.4% | 27% | -15.5% | -17.1% | 3259 | -14.3% |
| attn1+s20t30 | first checked coin named after an outside trend | stop -20%, out at +30% | 118 | -14.6% | -18.0% | 35% | -15.7% | -21.3% | 118 | -14.6% |
| all+K | every checked coin | stop -50%, out at +60% | 9917 | -14.7% | -19.2% | 35% | -14.9% | -15.8% | 10135 | -14.4% |
| attn+s35t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -35%, out at +30% | 282 | -14.7% | -4.8% | 48% | -15.2% | -19.9% | 282 | -14.7% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 3195 | -14.8% | -42.4% | 42% | -15.1% | -17.0% | 3259 | -14.4% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 9917 | -15.0% | -39.8% | 27% | -15.4% | -16.5% | 10135 | -14.8% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 3195 | -15.2% | -27.1% | 30% | -17.2% | -19.2% | 3259 | -14.6% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 3195 | -15.4% | -52.6% | 33% | -15.8% | -18.1% | 3259 | -15.1% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 1889 | -16.5% | -43.7% | 32% | -18.5% | -21.3% | 2010 | -15.9% |
| attn+K | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at +60% | 282 | -16.6% | -27.8% | 39% | -17.7% | -23.9% | 282 | -16.6% |
| attn1+trail25 | first checked coin named after an outside trend | trail 25% from the top, stop -50% | 118 | -16.8% | -19.7% | 23% | -22.0% | -27.0% | 118 | -16.8% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 3372 | -17.4% | -44.2% | 31% | -18.6% | -20.9% | 3454 | -17.2% |
| attn1+s35t30 | first checked coin named after an outside trend | stop -35%, out at +30% | 118 | -17.7% | -13.5% | 39% | -18.8% | -25.2% | 118 | -17.7% |
| attn1+s50t100 | first checked coin named after an outside trend | stop -50%, out at 2x | 118 | -19.1% | -49.4% | 26% | -22.1% | -31.4% | 118 | -19.1% |
| attn+buyers8 | name matches an outside trend (Google Trends / Wikipedia) | out when <8 buyers in 60 s, stop -50% | 282 | -19.2% | -10.2% | 24% | -21.4% | -25.5% | 282 | -19.2% |
| attn+trail25 | name matches an outside trend (Google Trends / Wikipedia) | trail 25% from the top, stop -50% | 282 | -22.0% | -21.4% | 24% | -25.4% | -29.8% | 282 | -22.0% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 2234 | -22.5% | -87.9% | 20% | -26.5% | -30.3% | 2290 | -21.8% |
| attn1+buyers8 | first checked coin named after an outside trend | out when <8 buyers in 60 s, stop -50% | 118 | -22.8% | -12.4% | 24% | -26.7% | -31.3% | 118 | -22.8% |
| attn1+K | first checked coin named after an outside trend | stop -50%, out at +60% | 118 | -23.6% | -48.5% | 30% | -25.7% | -33.8% | 118 | -23.6% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 3777 | -24.2% | -91.3% | 19% | -27.3% | -30.3% | 3883 | -24.2% |
| attn+hold | name matches an outside trend (Google Trends / Wikipedia) | hold 55 min | 282 | -29.5% | -75.7% | 18% | -46.3% | -52.7% | 282 | -29.5% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 1889 | -29.9% | -91.4% | 20% | -38.5% | -42.9% | 2010 | -29.1% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 2076 | -32.6% | -87.8% | 20% | -35.0% | -39.3% | 2090 | -32.8% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 3372 | -33.0% | -92.0% | 20% | -38.3% | -41.3% | 3454 | -33.1% |
| attn1+hold | first checked coin named after an outside trend | hold 55 min | 118 | -35.8% | -63.5% | 17% | -46.3% | -53.4% | 118 | -35.8% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 171022 | -8.3% | -5.0% | 3% | 171022 | -8.3% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 21381 | -18.5% | -18.1% | 8% | 21381 | -18.5% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 8303 | -34.1% | -61.6% | 25% | 8303 | -34.1% |

## Reality check: paper S vs the lab

251 paper S trades on coins the lab also scored, same entry (within 30 s): paper got -19.9% per trade, the lab's K simulation -19.8%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 251 | -19.9% | -53.7% | 27% |
| busy | 174 | -17.2% | -53.8% | 30% |
| swap | 119 | -16.8% | -53.9% | 31% |
| notdump | 214 | -16.9% | -53.7% | 30% |
| smart | 176 | -14.2% | -53.7% | 31% |
| flow | 131 | -15.5% | -53.9% | 30% |
| swapflow | 59 | -13.0% | -54.1% | 34% |
| m2 | 100 | -14.5% | -53.9% | 32% |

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

The same 10032 coins, entered N seconds after the first trade we recorded after the check (the lab's rules use 15 s). Same 5% costs at every speed. Mean per trade (win rate).

| Entry delay | stop -50%, out at +60% | stop -50%, out at 2x | hold 55 min |
|---|---|---|---|
| 2 s | -14.1% (36%) | -14.5% (28%) | +34170.3% (17%) |
| 5 s | -14.4% (36%) | -14.6% (28%) | +33949.0% (17%) |
| 10 s | -14.4% (35%) | -14.7% (28%) | +33944.3% (17%) |
| 15 s | -14.4% (35%) | -14.8% (28%) | +33954.4% (17%) |
| 30 s | -14.4% (35%) | -14.9% (27%) | +32107.5% (17%) |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
