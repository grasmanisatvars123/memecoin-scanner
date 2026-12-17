# Strategy lab

Updated 2026-12-17 00:05 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 8409 checked coins scored (8380 forward), 150906 brand-new launches. Smart wallets known: 2877.

Read it with care: with 70 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 2939 | +103556.8% | -78.6% | 19% | -25.9% | -103566.1% | 2947 | +103275.5% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 7393 | +50530.7% | -63.2% | 18% | -2.2% | -32873.1% | 7420 | +50346.7% |
| all+hold | every checked coin | hold 55 min | 8380 | +44582.2% | -62.6% | 17% | +1.1% | -28999.2% | 8409 | +44428.3% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2456 | +8.5% | -17.1% | 36% | +6.3% | +2.7% | 2456 | +8.5% |
| attn+buyers8 | name matches an outside trend (Google Trends / Wikipedia) | out when <8 buyers in 60 s, stop -50% | 165 | +5.2% | -8.6% | 30% | -10.7% | -16.0% | 165 | +5.2% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 2456 | +2.9% | -78.5% | 19% | -21.0% | -38.5% | 2456 | +2.9% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2939 | +2.2% | -17.5% | 34% | -0.5% | -3.2% | 2947 | +2.2% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 2456 | -0.2% | -17.6% | 32% | -2.5% | -5.0% | 2456 | -0.2% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 8380 | -0.7% | -8.6% | 27% | -1.7% | -3.4% | 8409 | -0.7% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 2456 | -0.9% | -43.9% | 41% | -1.5% | -4.2% | 2456 | -0.9% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 1738 | -1.4% | -29.3% | 37% | -3.8% | -7.4% | 1827 | -1.7% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 7393 | -1.5% | -7.5% | 27% | -2.6% | -4.2% | 7420 | -1.5% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2978 | -2.2% | -34.8% | 35% | -3.7% | -7.0% | 2986 | -2.2% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 1738 | -2.3% | -45.4% | 42% | -2.8% | -6.3% | 1827 | -2.5% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 2939 | -3.8% | -46.6% | 39% | -5.2% | -7.5% | 2947 | -3.8% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 2456 | -3.9% | +16.8% | 51% | -4.3% | -6.5% | 2456 | -3.9% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 2939 | -4.3% | -17.9% | 30% | -6.3% | -8.3% | 2947 | -4.4% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 2456 | -4.7% | +23.3% | 52% | -5.2% | -6.3% | 2456 | -4.7% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 2978 | -4.7% | -47.1% | 40% | -5.1% | -7.7% | 2986 | -4.8% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 1738 | -5.1% | -16.8% | 32% | -7.0% | -9.5% | 1827 | -6.1% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 1738 | -5.1% | +21.8% | 52% | -5.5% | -7.0% | 1827 | -4.9% |
| attn+s50t100 | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at 2x | 165 | -5.2% | -35.1% | 38% | -7.3% | -17.3% | 165 | -5.2% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 2978 | -5.2% | -16.6% | 32% | -6.5% | -8.6% | 2986 | -5.3% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 2456 | -5.2% | +25.0% | 60% | -5.6% | -7.0% | 2456 | -5.2% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 8380 | -5.3% | -15.9% | 26% | -6.0% | -7.5% | 8409 | -5.3% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 1738 | -5.4% | +25.0% | 61% | -5.7% | -7.4% | 1827 | -5.3% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 2978 | -5.6% | +11.8% | 51% | -5.9% | -7.1% | 2986 | -5.7% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 1738 | -6.0% | +15.5% | 51% | -6.3% | -9.1% | 1827 | -5.5% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 2939 | -6.2% | -2.9% | 49% | -6.7% | -7.7% | 2947 | -6.2% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 2978 | -6.3% | +3.5% | 50% | -6.6% | -8.7% | 2986 | -6.4% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 2978 | -6.4% | +25.0% | 59% | -6.6% | -7.9% | 2986 | -6.4% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 7393 | -6.8% | -15.9% | 25% | -7.6% | -9.0% | 7420 | -6.8% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 1834 | -7.1% | -4.7% | 40% | -7.5% | -8.8% | 1842 | -7.1% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 2939 | -7.3% | +25.0% | 56% | -7.8% | -8.9% | 2947 | -7.3% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 3031 | -7.3% | -4.9% | 40% | -7.6% | -8.7% | 3048 | -7.4% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 1834 | -7.5% | -5.1% | 33% | -7.9% | -11.0% | 1842 | -7.6% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 2939 | -7.6% | -5.2% | 48% | -7.9% | -9.9% | 2947 | -7.6% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 1834 | -7.8% | -4.1% | 45% | -8.2% | -9.8% | 1842 | -7.9% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 7393 | -8.2% | -27.7% | 31% | -8.9% | -10.2% | 7420 | -8.2% |
| attn1+s35t30 | first checked coin named after an outside trend | stop -35%, out at +30% | 65 | -8.2% | -2.0% | 48% | -9.8% | -17.2% | 65 | -8.2% |
| attn1+s50t100 | first checked coin named after an outside trend | stop -50%, out at 2x | 65 | -8.3% | -37.4% | 32% | -13.3% | -26.0% | 65 | -8.3% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 3031 | -8.3% | -4.2% | 46% | -8.6% | -9.8% | 3048 | -8.4% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 8380 | -8.6% | -31.1% | 31% | -9.2% | -10.4% | 8409 | -8.6% |
| attn+trail25 | name matches an outside trend (Google Trends / Wikipedia) | trail 25% from the top, stop -50% | 165 | -8.6% | -22.7% | 27% | -18.2% | -23.9% | 165 | -8.6% |
| attn+s20t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -20%, out at +30% | 165 | -8.7% | -4.9% | 46% | -9.4% | -14.6% | 165 | -8.7% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 8380 | -8.9% | -5.7% | 40% | -9.2% | -9.8% | 8409 | -8.9% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 7393 | -9.0% | -5.5% | 40% | -9.3% | -10.0% | 7420 | -9.0% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 1834 | -9.0% | -5.0% | 28% | -11.0% | -13.3% | 1842 | -9.2% |
| attn1+trail25 | first checked coin named after an outside trend | trail 25% from the top, stop -50% | 65 | -9.1% | -19.9% | 26% | -17.8% | -24.1% | 65 | -9.1% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 1834 | -9.1% | -4.8% | 39% | -9.6% | -11.9% | 1842 | -9.2% |
| attn1+s20t30 | first checked coin named after an outside trend | stop -20%, out at +30% | 65 | -9.3% | -10.9% | 38% | -10.9% | -17.3% | 65 | -9.3% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 3031 | -9.8% | -5.0% | 39% | -10.0% | -11.9% | 3048 | -9.8% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 3031 | -9.8% | -5.4% | 32% | -10.1% | -12.5% | 3048 | -9.9% |
| attn+s35t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -35%, out at +30% | 165 | -10.0% | +25.0% | 52% | -10.6% | -16.4% | 165 | -10.0% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 2978 | -10.1% | -86.6% | 19% | -30.0% | -44.3% | 2986 | -10.2% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 7393 | -10.3% | -6.6% | 38% | -10.6% | -11.7% | 7420 | -10.3% |
| attn+K | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at +60% | 165 | -10.3% | -13.3% | 44% | -12.1% | -19.9% | 165 | -10.3% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 8380 | -10.3% | -4.9% | 46% | -10.6% | -11.3% | 8409 | -10.3% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 1834 | -10.4% | -5.8% | 24% | -11.8% | -13.9% | 1842 | -10.5% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 7393 | -10.4% | -4.9% | 46% | -10.7% | -11.4% | 7420 | -10.4% |
| all+K | every checked coin | stop -50%, out at +60% | 8380 | -10.4% | -8.0% | 38% | -10.7% | -11.7% | 8409 | -10.4% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 3031 | -10.4% | -5.1% | 27% | -11.9% | -14.0% | 3048 | -10.5% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 3031 | -10.9% | -6.3% | 25% | -11.9% | -13.6% | 3048 | -11.0% |
| attn1+K | first checked coin named after an outside trend | stop -50%, out at +60% | 65 | -15.7% | -35.0% | 37% | -19.1% | -29.8% | 65 | -15.7% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 1834 | -19.3% | -65.6% | 21% | -25.4% | -28.7% | 1842 | -19.5% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 3031 | -20.2% | -79.5% | 20% | -24.6% | -27.6% | 3048 | -20.3% |
| attn1+buyers8 | first checked coin named after an outside trend | out when <8 buyers in 60 s, stop -50% | 65 | -20.3% | -11.4% | 25% | -26.1% | -31.9% | 65 | -20.3% |
| attn1+hold | first checked coin named after an outside trend | hold 55 min | 65 | -20.8% | -56.3% | 22% | -39.8% | -50.2% | 65 | -20.8% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 1738 | -26.3% | -85.9% | 19% | -34.4% | -38.7% | 1827 | -26.1% |
| attn+hold | name matches an outside trend (Google Trends / Wikipedia) | hold 55 min | 165 | -28.2% | -69.3% | 20% | -42.1% | -49.3% | 165 | -28.2% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 150906 | -8.2% | -5.0% | 3% | 150906 | -8.2% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 18743 | -18.4% | -18.1% | 8% | 18743 | -18.4% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 7089 | -33.4% | -61.0% | 25% | 7089 | -33.4% |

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

The same 3332 coins, entered N seconds after the first trade we recorded after the check (the lab's rules use 15 s). Same 5% costs at every speed. Mean per trade (win rate).

| Entry delay | stop -50%, out at +60% | stop -50%, out at 2x | hold 55 min |
|---|---|---|---|
| 2 s | -10.5% (40%) | -9.8% (32%) | -24.2% (16%) |
| 5 s | -11.0% (39%) | -10.2% (32%) | -25.5% (16%) |
| 10 s | -11.3% (39%) | -10.4% (31%) | -25.7% (16%) |
| 15 s | -11.5% (39%) | -10.9% (31%) | -25.9% (16%) |
| 30 s | -11.8% (38%) | -11.8% (30%) | -25.7% (15%) |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
