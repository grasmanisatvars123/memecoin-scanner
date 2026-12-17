# Strategy lab

Updated 2026-12-17 05:53 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 8593 checked coins scored (8564 forward), 151616 brand-new launches. Smart wallets known: 2937.

Read it with care: with 70 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 3004 | +101314.4% | -78.9% | 19% | -26.9% | -101327.4% | 3012 | +101045.2% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 7555 | +49446.0% | -63.6% | 17% | -3.3% | -32169.6% | 7582 | +49269.8% |
| all+hold | every checked coin | hold 55 min | 8564 | +43623.1% | -62.9% | 17% | -0.1% | -28377.4% | 8593 | +43475.8% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2526 | +7.8% | -17.7% | 36% | +5.8% | +2.1% | 2526 | +7.8% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 3004 | +1.7% | -17.6% | 34% | -1.0% | -3.7% | 3012 | +1.6% |
| attn+buyers8 | name matches an outside trend (Google Trends / Wikipedia) | out when <8 buyers in 60 s, stop -50% | 189 | +1.2% | -8.8% | 29% | -12.8% | -17.7% | 189 | +1.2% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 2526 | +1.0% | -78.8% | 19% | -22.3% | -39.2% | 2526 | +1.0% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 2526 | -0.4% | -17.5% | 32% | -2.6% | -5.1% | 2526 | -0.4% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 2526 | -0.8% | -43.5% | 41% | -1.3% | -4.0% | 2526 | -0.8% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 8564 | -1.0% | -8.7% | 27% | -1.9% | -3.6% | 8593 | -0.9% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 7555 | -1.8% | -7.6% | 27% | -2.9% | -4.5% | 7582 | -1.8% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 1785 | -2.1% | -30.4% | 36% | -4.5% | -8.1% | 1874 | -2.5% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 1785 | -2.6% | -45.4% | 42% | -3.0% | -6.5% | 1874 | -2.7% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 3068 | -2.6% | -35.2% | 35% | -4.1% | -7.3% | 3076 | -2.6% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 3004 | -4.0% | -46.6% | 39% | -5.5% | -7.7% | 3012 | -4.0% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 2526 | -4.0% | +14.8% | 51% | -4.4% | -6.6% | 2526 | -4.0% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 3004 | -4.4% | -17.7% | 30% | -6.3% | -8.3% | 3012 | -4.5% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 3068 | -4.4% | -46.8% | 41% | -4.8% | -7.3% | 3076 | -4.5% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 2526 | -4.5% | +25.0% | 52% | -5.0% | -6.1% | 2526 | -4.5% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 3068 | -4.9% | -16.3% | 32% | -6.2% | -8.3% | 3076 | -5.0% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 2526 | -5.1% | +25.0% | 60% | -5.4% | -6.8% | 2526 | -5.1% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 1785 | -5.1% | +21.9% | 52% | -5.4% | -6.9% | 1874 | -4.9% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 1785 | -5.1% | -16.7% | 32% | -7.0% | -9.4% | 1874 | -6.1% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 8564 | -5.2% | -15.8% | 26% | -5.9% | -7.3% | 8593 | -5.2% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 1785 | -5.4% | +25.0% | 61% | -5.6% | -7.3% | 1874 | -5.2% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 3068 | -5.4% | +13.6% | 52% | -5.7% | -6.8% | 3076 | -5.4% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 3068 | -6.1% | +25.0% | 60% | -6.2% | -7.6% | 3076 | -6.1% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 3004 | -6.2% | -2.6% | 49% | -6.7% | -7.7% | 3012 | -6.2% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 3068 | -6.3% | +4.0% | 50% | -6.5% | -8.6% | 3076 | -6.3% |
| attn+s50t100 | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at 2x | 189 | -6.4% | -35.6% | 37% | -8.3% | -17.8% | 189 | -6.4% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 1785 | -6.4% | +11.6% | 51% | -6.6% | -9.4% | 1874 | -5.8% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 7555 | -6.7% | -15.8% | 25% | -7.5% | -8.9% | 7582 | -6.7% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 1880 | -7.1% | -4.7% | 40% | -7.5% | -8.8% | 1888 | -7.2% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 3114 | -7.1% | -4.9% | 40% | -7.4% | -8.5% | 3131 | -7.2% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 3004 | -7.3% | +25.0% | 56% | -7.8% | -8.9% | 3012 | -7.3% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 3004 | -7.8% | -5.3% | 48% | -8.1% | -10.1% | 3012 | -7.8% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 1880 | -7.8% | -5.1% | 33% | -8.2% | -11.2% | 1888 | -7.9% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 1880 | -7.8% | -4.0% | 45% | -8.2% | -9.7% | 1888 | -7.9% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 3114 | -8.1% | -4.0% | 46% | -8.3% | -9.5% | 3131 | -8.1% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 7555 | -8.1% | -27.5% | 32% | -8.8% | -10.0% | 7582 | -8.1% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 8564 | -8.4% | -30.5% | 31% | -8.9% | -10.1% | 8593 | -8.4% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 8564 | -8.7% | -5.6% | 40% | -9.0% | -9.6% | 8593 | -8.7% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 7555 | -8.9% | -5.4% | 40% | -9.2% | -9.8% | 7582 | -8.8% |
| attn+trail25 | name matches an outside trend (Google Trends / Wikipedia) | trail 25% from the top, stop -50% | 189 | -9.1% | -21.7% | 27% | -17.4% | -22.9% | 189 | -9.1% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 1880 | -9.4% | -4.9% | 39% | -9.8% | -12.2% | 1888 | -9.5% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 1880 | -9.6% | -5.0% | 28% | -11.5% | -13.7% | 1888 | -9.7% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 3114 | -9.6% | -5.4% | 32% | -9.9% | -12.2% | 3131 | -9.7% |
| attn+s20t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -20%, out at +30% | 189 | -9.6% | -4.9% | 46% | -10.4% | -15.3% | 189 | -9.6% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 3114 | -9.7% | -5.0% | 39% | -10.0% | -11.8% | 3131 | -9.8% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 8564 | -10.2% | -4.9% | 46% | -10.4% | -11.1% | 8593 | -10.1% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 7555 | -10.2% | -6.5% | 39% | -10.5% | -11.6% | 7582 | -10.2% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 7555 | -10.2% | -4.9% | 46% | -10.5% | -11.2% | 7582 | -10.2% |
| attn+s35t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -35%, out at +30% | 189 | -10.3% | +25.0% | 52% | -11.0% | -16.4% | 189 | -10.3% |
| all+K | every checked coin | stop -50%, out at +60% | 8564 | -10.3% | -7.9% | 38% | -10.5% | -11.6% | 8593 | -10.3% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 1880 | -10.4% | -5.8% | 24% | -11.7% | -13.8% | 1888 | -10.5% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 3114 | -10.7% | -6.2% | 25% | -11.6% | -13.3% | 3131 | -10.8% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 3114 | -10.8% | -5.2% | 27% | -12.2% | -14.2% | 3131 | -10.8% |
| attn1+trail25 | first checked coin named after an outside trend | trail 25% from the top, stop -50% | 75 | -10.9% | -20.3% | 24% | -18.5% | -24.9% | 75 | -10.9% |
| attn1+s50t100 | first checked coin named after an outside trend | stop -50%, out at 2x | 75 | -11.3% | -44.1% | 31% | -15.7% | -27.8% | 75 | -11.3% |
| attn+K | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at +60% | 189 | -11.7% | -15.6% | 43% | -13.3% | -20.8% | 189 | -11.7% |
| attn1+s35t30 | first checked coin named after an outside trend | stop -35%, out at +30% | 75 | -11.8% | -5.3% | 44% | -13.3% | -20.5% | 75 | -11.8% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 3068 | -12.0% | -87.3% | 19% | -31.4% | -45.2% | 3076 | -12.2% |
| attn1+s20t30 | first checked coin named after an outside trend | stop -20%, out at +30% | 75 | -13.1% | -19.4% | 35% | -14.7% | -21.1% | 75 | -13.1% |
| attn1+K | first checked coin named after an outside trend | stop -50%, out at +60% | 75 | -18.8% | -35.6% | 35% | -21.8% | -32.0% | 75 | -18.8% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 1880 | -20.4% | -68.6% | 20% | -26.3% | -29.6% | 1888 | -20.6% |
| attn1+buyers8 | first checked coin named after an outside trend | out when <8 buyers in 60 s, stop -50% | 75 | -21.3% | -11.4% | 25% | -26.3% | -32.1% | 75 | -21.3% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 3114 | -21.3% | -82.3% | 20% | -25.6% | -28.5% | 3131 | -21.5% |
| attn1+hold | first checked coin named after an outside trend | hold 55 min | 75 | -26.7% | -58.1% | 20% | -43.3% | -52.7% | 75 | -26.7% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 1785 | -27.7% | -86.3% | 19% | -35.6% | -39.9% | 1874 | -27.5% |
| attn+hold | name matches an outside trend (Google Trends / Wikipedia) | hold 55 min | 189 | -30.5% | -72.2% | 19% | -42.6% | -50.1% | 189 | -30.5% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 151616 | -8.2% | -5.0% | 3% | 151616 | -8.2% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 18816 | -18.4% | -18.1% | 8% | 18816 | -18.4% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 7182 | -33.4% | -61.1% | 25% | 7182 | -33.4% |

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

## Speed test: does a faster click help?

The same 3511 coins, entered N seconds after the first trade we recorded after the check (the lab's rules use 15 s). Same 5% costs at every speed. Mean per trade (win rate).

| Entry delay | stop -50%, out at +60% | stop -50%, out at 2x | hold 55 min |
|---|---|---|---|
| 2 s | -10.2% (40%) | -9.3% (32%) | -25.8% (15%) |
| 5 s | -10.7% (40%) | -9.7% (32%) | -27.1% (15%) |
| 10 s | -10.9% (39%) | -9.8% (32%) | -27.2% (15%) |
| 15 s | -11.2% (39%) | -10.3% (31%) | -27.4% (15%) |
| 30 s | -11.4% (39%) | -11.2% (30%) | -27.3% (15%) |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
