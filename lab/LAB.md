# Strategy lab

Updated 2026-12-17 13:04 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 8749 checked coins scored (8720 forward), 154396 brand-new launches. Smart wallets known: 2953.

Read it with care: with 70 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 3065 | +99297.5% | -78.8% | 19% | -27.0% | -99312.1% | 3073 | +99038.8% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 7698 | +48527.3% | -63.6% | 17% | -3.5% | -31572.3% | 7725 | +48357.5% |
| all+hold | every checked coin | hold 55 min | 8720 | +42842.4% | -63.0% | 17% | -0.4% | -27870.2% | 8749 | +42700.3% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2576 | +7.8% | -17.9% | 36% | +5.8% | +2.2% | 2576 | +7.8% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 3065 | +1.8% | -17.6% | 34% | -0.8% | -3.4% | 3073 | +1.8% |
| attn+buyers8 | name matches an outside trend (Google Trends / Wikipedia) | out when <8 buyers in 60 s, stop -50% | 217 | +0.9% | -10.2% | 28% | -11.6% | -16.9% | 217 | +0.9% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 2576 | +0.6% | -78.8% | 19% | -22.2% | -38.8% | 2576 | +0.6% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 2576 | -0.2% | -17.3% | 32% | -2.5% | -4.9% | 2576 | -0.2% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 2576 | -0.8% | -43.9% | 41% | -1.3% | -4.0% | 2576 | -0.8% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 8720 | -0.9% | -8.7% | 27% | -1.8% | -3.5% | 8749 | -0.8% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 7698 | -1.7% | -7.6% | 27% | -2.7% | -4.2% | 7725 | -1.6% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 1820 | -1.9% | -29.8% | 37% | -4.2% | -7.8% | 1909 | -2.2% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 3132 | -2.7% | -34.8% | 35% | -4.2% | -7.3% | 3140 | -2.7% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 1820 | -2.9% | -45.9% | 42% | -3.4% | -6.8% | 1909 | -3.0% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 2576 | -4.0% | +16.8% | 51% | -4.3% | -6.5% | 2576 | -4.0% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 3065 | -4.2% | -46.7% | 39% | -5.6% | -7.8% | 3073 | -4.2% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 2576 | -4.5% | +25.0% | 52% | -4.9% | -6.1% | 2576 | -4.5% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 3065 | -4.6% | -17.6% | 30% | -6.5% | -8.5% | 3073 | -4.7% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 3132 | -4.7% | -47.2% | 40% | -5.1% | -7.6% | 3140 | -4.8% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 3132 | -5.0% | -16.1% | 33% | -6.3% | -8.3% | 3140 | -5.1% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 2576 | -5.0% | +25.0% | 60% | -5.3% | -6.7% | 2576 | -5.0% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 1820 | -5.0% | +22.7% | 53% | -5.3% | -6.8% | 1909 | -4.8% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 1820 | -5.1% | -16.3% | 33% | -6.9% | -9.3% | 1909 | -6.0% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 8720 | -5.2% | -15.7% | 26% | -5.9% | -7.3% | 8749 | -5.1% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 1820 | -5.3% | +25.0% | 61% | -5.5% | -7.3% | 1909 | -5.2% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 3132 | -5.4% | +13.9% | 52% | -5.7% | -6.8% | 3140 | -5.4% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 3065 | -6.1% | -2.5% | 49% | -6.6% | -7.6% | 3073 | -6.1% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 3132 | -6.1% | +25.0% | 60% | -6.3% | -7.6% | 3140 | -6.1% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 3132 | -6.3% | +5.6% | 50% | -6.5% | -8.6% | 3140 | -6.3% |
| attn+s50t100 | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at 2x | 217 | -6.3% | -37.1% | 37% | -8.0% | -17.0% | 217 | -6.3% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 1820 | -6.3% | +12.1% | 51% | -6.5% | -9.3% | 1909 | -5.8% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 7698 | -6.6% | -15.7% | 25% | -7.4% | -8.8% | 7725 | -6.6% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 1903 | -7.0% | -4.7% | 40% | -7.4% | -8.7% | 1911 | -7.1% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 3156 | -7.1% | -4.9% | 41% | -7.4% | -8.4% | 3173 | -7.1% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 3065 | -7.2% | +25.0% | 56% | -7.7% | -8.8% | 3073 | -7.2% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 3065 | -7.7% | -5.3% | 48% | -8.0% | -10.0% | 3073 | -7.7% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 1903 | -7.7% | -3.8% | 45% | -8.1% | -9.6% | 1911 | -7.8% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 1903 | -7.9% | -5.1% | 33% | -8.3% | -11.3% | 1911 | -8.0% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 3156 | -8.0% | -3.9% | 46% | -8.3% | -9.4% | 3173 | -8.0% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 7698 | -8.0% | -27.7% | 32% | -8.6% | -9.9% | 7725 | -8.0% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 8720 | -8.3% | -31.1% | 31% | -8.9% | -10.1% | 8749 | -8.3% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 8720 | -8.7% | -5.6% | 40% | -8.9% | -9.5% | 8749 | -8.7% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 7698 | -8.8% | -5.4% | 40% | -9.1% | -9.7% | 7725 | -8.8% |
| attn+trail25 | name matches an outside trend (Google Trends / Wikipedia) | trail 25% from the top, stop -50% | 217 | -9.2% | -22.7% | 27% | -17.1% | -22.3% | 217 | -9.2% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 1903 | -9.3% | -4.9% | 39% | -9.7% | -12.0% | 1911 | -9.4% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 1903 | -9.3% | -5.0% | 28% | -11.2% | -13.5% | 1911 | -9.5% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 3156 | -9.6% | -5.0% | 39% | -9.8% | -11.7% | 3173 | -9.6% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 3156 | -9.7% | -5.4% | 32% | -10.0% | -12.3% | 3173 | -9.8% |
| attn+s20t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -20%, out at +30% | 217 | -9.9% | -4.9% | 46% | -10.5% | -15.2% | 217 | -9.9% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 1903 | -10.0% | -5.8% | 24% | -11.3% | -13.4% | 1911 | -10.0% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 7698 | -10.0% | -6.4% | 39% | -10.3% | -11.4% | 7725 | -10.0% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 8720 | -10.1% | -4.9% | 46% | -10.3% | -11.0% | 8749 | -10.1% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 7698 | -10.1% | -4.8% | 46% | -10.4% | -11.1% | 7725 | -10.1% |
| all+K | every checked coin | stop -50%, out at +60% | 8720 | -10.2% | -7.8% | 39% | -10.4% | -11.5% | 8749 | -10.2% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 3156 | -10.2% | -6.1% | 25% | -11.2% | -12.9% | 3173 | -10.3% |
| attn+s35t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -35%, out at +30% | 217 | -10.5% | +25.0% | 52% | -11.2% | -16.3% | 217 | -10.5% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 3156 | -10.7% | -5.2% | 27% | -12.1% | -14.1% | 3173 | -10.8% |
| attn+K | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at +60% | 217 | -11.1% | -15.6% | 44% | -12.4% | -19.5% | 217 | -11.1% |
| attn1+s50t100 | first checked coin named after an outside trend | stop -50%, out at 2x | 86 | -11.5% | -48.5% | 31% | -15.4% | -27.1% | 86 | -11.5% |
| attn1+trail25 | first checked coin named after an outside trend | trail 25% from the top, stop -50% | 86 | -11.9% | -20.1% | 24% | -18.5% | -24.3% | 86 | -11.9% |
| attn1+s35t30 | first checked coin named after an outside trend | stop -35%, out at +30% | 86 | -12.3% | -5.2% | 45% | -13.6% | -20.7% | 86 | -12.3% |
| attn1+s20t30 | first checked coin named after an outside trend | stop -20%, out at +30% | 86 | -12.5% | -19.3% | 37% | -13.9% | -20.2% | 86 | -12.5% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 3132 | -12.6% | -87.1% | 19% | -31.5% | -45.1% | 3140 | -12.7% |
| attn1+K | first checked coin named after an outside trend | stop -50%, out at +60% | 86 | -18.0% | -39.8% | 36% | -20.7% | -30.6% | 86 | -18.0% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 1903 | -19.8% | -67.6% | 20% | -25.6% | -29.0% | 1911 | -20.0% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 3156 | -20.5% | -82.2% | 20% | -24.8% | -27.8% | 3173 | -20.7% |
| attn1+buyers8 | first checked coin named after an outside trend | out when <8 buyers in 60 s, stop -50% | 86 | -22.4% | -13.0% | 24% | -26.8% | -32.3% | 86 | -22.4% |
| attn+hold | name matches an outside trend (Google Trends / Wikipedia) | hold 55 min | 217 | -26.0% | -74.0% | 19% | -40.8% | -48.9% | 217 | -26.0% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 1820 | -27.8% | -86.1% | 19% | -35.5% | -39.7% | 1909 | -27.6% |
| attn1+hold | first checked coin named after an outside trend | hold 55 min | 86 | -29.3% | -61.7% | 20% | -43.8% | -52.5% | 86 | -29.3% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 154396 | -8.3% | -5.0% | 3% | 154396 | -8.3% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 19214 | -18.4% | -18.0% | 8% | 19214 | -18.4% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 7397 | -33.7% | -61.2% | 25% | 7397 | -33.7% |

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

The same 3664 coins, entered N seconds after the first trade we recorded after the check (the lab's rules use 15 s). Same 5% costs at every speed. Mean per trade (win rate).

| Entry delay | stop -50%, out at +60% | stop -50%, out at 2x | hold 55 min |
|---|---|---|---|
| 2 s | -9.9% (41%) | -9.0% (32%) | -25.3% (16%) |
| 5 s | -10.4% (40%) | -9.3% (32%) | -26.5% (16%) |
| 10 s | -10.6% (40%) | -9.6% (32%) | -26.7% (16%) |
| 15 s | -10.9% (39%) | -10.2% (31%) | -26.9% (16%) |
| 30 s | -11.3% (39%) | -11.1% (31%) | -26.5% (16%) |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
