# Strategy lab

Updated 2026-12-18 05:23 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 10146 checked coins scored (9928 forward), 173986 brand-new launches. Smart wallets known: 2630.

Read it with care: with 70 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 3199 | +95135.5% | -82.5% | 19% | -32.4% | -95155.9% | 3263 | +93269.8% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 8754 | +42668.4% | -64.3% | 17% | -8.0% | -27769.6% | 8951 | +41729.1% |
| all+hold | every checked coin | hold 55 min | 9928 | +37618.9% | -64.1% | 16% | -11.0% | -24490.3% | 10146 | +36810.3% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 2239 | -6.6% | -4.5% | 42% | -7.0% | -8.2% | 2295 | -6.5% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 3788 | -6.8% | -4.7% | 43% | -7.0% | -8.0% | 3894 | -6.7% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 2239 | -7.2% | -2.8% | 48% | -7.6% | -9.0% | 2295 | -7.0% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 3788 | -7.4% | -2.5% | 49% | -7.7% | -8.8% | 3894 | -7.3% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 2080 | -8.0% | -5.2% | 48% | -8.2% | -9.7% | 2094 | -8.1% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 2239 | -8.2% | -5.1% | 34% | -8.6% | -11.5% | 2295 | -7.9% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 3377 | -8.3% | -4.9% | 48% | -8.5% | -9.6% | 3459 | -8.2% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 1889 | -8.5% | -4.9% | 48% | -8.9% | -10.4% | 2010 | -8.1% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 2080 | -8.8% | +25.0% | 55% | -9.0% | -10.7% | 2094 | -8.8% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 2239 | -8.9% | -4.8% | 41% | -9.3% | -11.5% | 2295 | -8.4% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 3377 | -8.9% | +25.0% | 56% | -9.1% | -10.4% | 3459 | -8.7% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 3788 | -9.2% | -5.0% | 41% | -9.5% | -11.2% | 3894 | -8.9% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 1889 | -9.2% | +25.0% | 56% | -9.7% | -11.3% | 2010 | -8.7% |
| attn+s50t100 | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at 2x | 284 | -9.4% | -49.5% | 31% | -18.5% | -27.8% | 284 | -9.4% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 2239 | -9.4% | -5.0% | 29% | -11.1% | -13.4% | 2295 | -9.1% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 2239 | -9.7% | -5.9% | 26% | -11.0% | -13.2% | 2295 | -9.5% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 3199 | -9.7% | -10.0% | 44% | -10.0% | -11.1% | 3263 | -9.5% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 3788 | -9.9% | -6.8% | 26% | -10.7% | -12.5% | 3894 | -9.8% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 3788 | -9.9% | -5.8% | 33% | -10.2% | -12.4% | 3894 | -9.8% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 9928 | -11.2% | -8.8% | 37% | -11.4% | -12.0% | 10146 | -11.1% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 8754 | -11.3% | -7.3% | 37% | -11.5% | -12.1% | 8951 | -11.1% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 2080 | -11.4% | -30.9% | 45% | -11.6% | -14.1% | 2094 | -11.2% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 3199 | -11.4% | +25.0% | 52% | -11.7% | -13.0% | 3263 | -11.2% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 3788 | -11.5% | -5.4% | 28% | -12.6% | -14.5% | 3894 | -11.3% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 2080 | -11.6% | -50.9% | 35% | -12.0% | -15.0% | 2094 | -11.5% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 3377 | -11.6% | -29.4% | 47% | -11.9% | -13.9% | 3459 | -11.3% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 8754 | -12.4% | -9.1% | 24% | -13.3% | -14.2% | 8951 | -12.1% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 9928 | -12.7% | -5.1% | 43% | -12.9% | -13.5% | 10146 | -12.5% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 8754 | -12.7% | -5.0% | 43% | -12.9% | -13.6% | 8951 | -12.5% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 3377 | -12.8% | -51.3% | 36% | -13.1% | -15.5% | 3459 | -12.6% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 9928 | -12.8% | -17.2% | 23% | -13.3% | -14.3% | 10146 | -12.7% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 1889 | -12.8% | -51.5% | 37% | -13.4% | -16.6% | 2010 | -12.3% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 1889 | -12.9% | -37.0% | 46% | -13.3% | -15.9% | 2010 | -11.8% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 9928 | -12.9% | -10.5% | 24% | -13.8% | -14.7% | 10146 | -12.7% |
| attn+s20t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -20%, out at +30% | 284 | -13.0% | -10.3% | 42% | -13.6% | -17.8% | 284 | -13.0% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 3377 | -13.2% | -17.7% | 30% | -14.2% | -15.9% | 3459 | -13.0% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 8754 | -13.4% | -17.0% | 23% | -13.9% | -15.0% | 8951 | -13.2% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 1889 | -13.7% | -17.9% | 29% | -15.2% | -17.3% | 2010 | -13.7% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 2080 | -14.4% | -18.8% | 29% | -15.5% | -17.5% | 2094 | -14.2% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 8754 | -14.4% | -37.2% | 28% | -14.9% | -16.0% | 8951 | -14.2% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 8754 | -14.5% | -14.9% | 35% | -14.7% | -15.8% | 8951 | -14.2% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2080 | -14.6% | -32.2% | 32% | -16.2% | -18.7% | 2094 | -14.6% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 3199 | -14.6% | -19.4% | 27% | -15.5% | -17.2% | 3263 | -14.3% |
| attn+s35t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -35%, out at +30% | 284 | -14.7% | -4.8% | 48% | -15.2% | -19.9% | 284 | -14.7% |
| all+K | every checked coin | stop -50%, out at +60% | 9928 | -14.7% | -19.3% | 35% | -14.9% | -15.9% | 10146 | -14.4% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 3199 | -14.8% | -42.3% | 42% | -15.1% | -17.0% | 3263 | -14.3% |
| attn1+s20t30 | first checked coin named after an outside trend | stop -20%, out at +30% | 119 | -14.9% | -19.1% | 34% | -15.9% | -21.5% | 119 | -14.9% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 9928 | -15.0% | -39.8% | 27% | -15.4% | -16.5% | 10146 | -14.9% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 3199 | -15.2% | -27.1% | 30% | -17.2% | -19.1% | 3263 | -14.5% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 3199 | -15.4% | -52.6% | 33% | -15.8% | -18.1% | 3263 | -15.1% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 1889 | -16.5% | -43.7% | 32% | -18.5% | -21.3% | 2010 | -15.9% |
| attn+K | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at +60% | 284 | -16.9% | -28.2% | 39% | -18.0% | -24.1% | 284 | -16.9% |
| attn1+trail25 | first checked coin named after an outside trend | trail 25% from the top, stop -50% | 119 | -17.0% | -19.9% | 23% | -22.2% | -27.2% | 119 | -17.0% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 3377 | -17.4% | -44.2% | 31% | -18.7% | -21.0% | 3459 | -17.3% |
| attn1+s35t30 | first checked coin named after an outside trend | stop -35%, out at +30% | 119 | -18.0% | -14.9% | 39% | -19.1% | -25.4% | 119 | -18.0% |
| attn+buyers8 | name matches an outside trend (Google Trends / Wikipedia) | out when <8 buyers in 60 s, stop -50% | 284 | -19.4% | -10.2% | 24% | -21.6% | -25.6% | 284 | -19.4% |
| attn1+s50t100 | first checked coin named after an outside trend | stop -50%, out at 2x | 119 | -19.6% | -50.1% | 26% | -22.6% | -31.9% | 119 | -19.6% |
| attn+trail25 | name matches an outside trend (Google Trends / Wikipedia) | trail 25% from the top, stop -50% | 284 | -22.1% | -21.4% | 24% | -25.5% | -29.8% | 284 | -22.1% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 2239 | -22.5% | -87.5% | 20% | -26.5% | -30.3% | 2295 | -21.9% |
| attn1+buyers8 | first checked coin named after an outside trend | out when <8 buyers in 60 s, stop -50% | 119 | -23.3% | -12.9% | 24% | -27.2% | -31.8% | 119 | -23.3% |
| attn1+K | first checked coin named after an outside trend | stop -50%, out at +60% | 119 | -24.1% | -48.7% | 29% | -26.2% | -34.2% | 119 | -24.1% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 3788 | -24.3% | -91.2% | 19% | -27.4% | -30.4% | 3894 | -24.3% |
| attn+hold | name matches an outside trend (Google Trends / Wikipedia) | hold 55 min | 284 | -29.8% | -75.7% | 18% | -46.5% | -52.8% | 284 | -29.8% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 1889 | -29.9% | -91.4% | 20% | -38.5% | -42.9% | 2010 | -29.1% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 2080 | -32.7% | -87.9% | 20% | -35.1% | -39.4% | 2094 | -33.0% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 3377 | -33.1% | -92.0% | 20% | -38.4% | -41.4% | 3459 | -33.2% |
| attn1+hold | first checked coin named after an outside trend | hold 55 min | 119 | -36.4% | -63.6% | 17% | -46.8% | -53.9% | 119 | -36.4% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 173986 | -8.3% | -5.0% | 3% | 173986 | -8.3% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 21587 | -18.4% | -18.1% | 8% | 21587 | -18.4% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 8446 | -34.2% | -61.7% | 25% | 8446 | -34.2% |

## Speed test: does a faster click help?

The same 10043 coins, entered N seconds after the first trade we recorded after the check (the lab's rules use 15 s). Same 5% costs at every speed. Mean per trade (win rate).

| Entry delay | stop -50%, out at +60% | stop -50%, out at 2x | hold 55 min |
|---|---|---|---|
| 2 s | -14.1% (36%) | -14.6% (28%) | +34132.8% (17%) |
| 5 s | -14.4% (36%) | -14.6% (28%) | +33911.7% (17%) |
| 10 s | -14.4% (35%) | -14.7% (28%) | +33907.1% (17%) |
| 15 s | -14.4% (35%) | -14.8% (28%) | +33917.1% (17%) |
| 30 s | -14.4% (35%) | -14.9% (27%) | +32072.2% (17%) |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
