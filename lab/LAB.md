# Strategy lab

Updated 2026-12-16 05:57 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 7864 checked coins scored (7835 forward), 149474 brand-new launches. Smart wallets known: 2687.

Read it with care: with 70 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 2746 | +110836.3% | -78.6% | 19% | -26.3% | -110841.3% | 2754 | +110514.2% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 6907 | +54087.6% | -63.2% | 17% | -0.9% | -35184.1% | 6934 | +53876.8% |
| all+hold | every checked coin | hold 55 min | 7835 | +47684.7% | -62.5% | 17% | +2.5% | -31014.5% | 7864 | +47508.7% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2273 | +8.1% | -16.3% | 37% | +6.0% | +2.3% | 2273 | +8.1% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 2273 | +4.0% | -78.6% | 19% | -21.3% | -40.4% | 2273 | +4.0% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2746 | +1.6% | -17.3% | 34% | -1.1% | -3.8% | 2754 | +1.6% |
| attn+buyers8 | name matches an outside trend (Google Trends / Wikipedia) | out when <8 buyers in 60 s, stop -50% | 83 | +0.7% | -5.2% | 32% | -10.8% | -17.8% | 83 | +0.7% |
| attn1+trail25 | first checked coin named after an outside trend | trail 25% from the top, stop -50% | 35 | +0.1% | -12.6% | 34% | -15.9% | -26.2% | 35 | +0.1% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 1605 | -0.2% | -28.1% | 37% | -2.9% | -6.5% | 1694 | -0.7% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 7835 | -0.8% | -8.5% | 27% | -1.8% | -3.5% | 7864 | -0.7% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2768 | -1.0% | -33.9% | 36% | -2.7% | -6.1% | 2776 | -1.0% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 2273 | -1.2% | -43.8% | 41% | -1.8% | -4.6% | 2273 | -1.2% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 2273 | -1.2% | -17.5% | 32% | -3.8% | -6.1% | 2273 | -1.2% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 6907 | -1.6% | -7.4% | 27% | -2.7% | -4.4% | 6934 | -1.6% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 1605 | -2.2% | -45.4% | 42% | -2.7% | -6.3% | 1694 | -2.4% |
| attn+s50t100 | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at 2x | 83 | -2.8% | -16.3% | 40% | -6.5% | -19.9% | 83 | -2.8% |
| attn1+hold | first checked coin named after an outside trend | hold 55 min | 35 | -3.5% | -37.4% | 29% | -37.5% | -53.1% | 35 | -3.5% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 2273 | -4.1% | +8.3% | 50% | -4.5% | -6.7% | 2273 | -4.1% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 2746 | -4.1% | -46.7% | 39% | -5.7% | -8.1% | 2754 | -4.2% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 2768 | -4.6% | -46.8% | 40% | -5.0% | -7.7% | 2776 | -4.6% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 2273 | -4.9% | +22.5% | 52% | -5.4% | -6.5% | 2273 | -4.9% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 1605 | -5.0% | +24.6% | 52% | -5.4% | -7.0% | 1694 | -4.8% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 1605 | -5.2% | +25.0% | 61% | -5.4% | -7.2% | 1694 | -5.0% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 2273 | -5.2% | +25.0% | 60% | -5.6% | -7.1% | 2273 | -5.2% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 7835 | -5.6% | -15.9% | 25% | -6.4% | -7.9% | 7864 | -5.6% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 2768 | -5.6% | +12.3% | 51% | -5.9% | -7.1% | 2776 | -5.7% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 1605 | -5.6% | +16.6% | 51% | -5.9% | -8.8% | 1694 | -5.1% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 2746 | -5.8% | -17.8% | 30% | -7.9% | -9.8% | 2754 | -5.9% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 2768 | -5.9% | -16.4% | 32% | -7.3% | -9.3% | 2776 | -6.0% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 2768 | -6.0% | +3.5% | 50% | -6.2% | -8.4% | 2776 | -6.0% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 2746 | -6.2% | -3.1% | 49% | -6.8% | -7.8% | 2754 | -6.2% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 2768 | -6.3% | +25.0% | 59% | -6.5% | -7.9% | 2776 | -6.4% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 1605 | -6.3% | -16.5% | 32% | -7.9% | -10.5% | 1694 | -7.3% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 1728 | -6.8% | -4.7% | 40% | -7.2% | -8.6% | 1736 | -6.8% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 1728 | -7.0% | -5.0% | 33% | -7.4% | -10.5% | 1736 | -7.1% |
| attn1+s35t30 | first checked coin named after an outside trend | stop -35%, out at +30% | 35 | -7.0% | +16.6% | 51% | -10.1% | -20.4% | 35 | -7.0% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 6907 | -7.2% | -15.9% | 25% | -8.1% | -9.5% | 6934 | -7.2% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 2746 | -7.2% | +25.0% | 56% | -7.8% | -9.0% | 2754 | -7.3% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 2855 | -7.3% | -4.9% | 40% | -7.6% | -8.7% | 2872 | -7.4% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 1728 | -7.4% | -4.0% | 45% | -7.9% | -9.4% | 1736 | -7.5% |
| attn+K | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at +60% | 83 | -7.6% | -5.2% | 46% | -10.0% | -20.8% | 83 | -7.6% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 2768 | -7.6% | -86.6% | 19% | -29.1% | -44.4% | 2776 | -7.8% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 2746 | -7.7% | -5.6% | 48% | -8.1% | -10.1% | 2754 | -7.7% |
| attn+s20t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -20%, out at +30% | 83 | -7.8% | -0.7% | 49% | -9.0% | -16.5% | 83 | -7.8% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 1728 | -8.1% | -5.0% | 28% | -10.1% | -12.5% | 1736 | -8.2% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 2855 | -8.3% | -4.3% | 45% | -8.6% | -9.8% | 2872 | -8.3% |
| attn1+s20t30 | first checked coin named after an outside trend | stop -20%, out at +30% | 35 | -8.3% | -2.0% | 46% | -11.4% | -21.1% | 35 | -8.3% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 6907 | -8.5% | -28.2% | 31% | -9.2% | -10.5% | 6934 | -8.5% |
| attn+trail25 | name matches an outside trend (Google Trends / Wikipedia) | trail 25% from the top, stop -50% | 83 | -8.5% | -18.4% | 30% | -18.5% | -26.9% | 83 | -8.5% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 1728 | -8.6% | -4.8% | 39% | -9.1% | -11.5% | 1736 | -8.7% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 7835 | -8.7% | -31.1% | 31% | -9.4% | -10.6% | 7864 | -8.7% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 7835 | -8.9% | -5.7% | 40% | -9.2% | -9.8% | 7864 | -8.9% |
| attn+s35t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -35%, out at +30% | 83 | -9.1% | +25.0% | 54% | -10.3% | -18.4% | 83 | -9.1% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 6907 | -9.1% | -5.5% | 40% | -9.4% | -10.1% | 6934 | -9.1% |
| attn1+s50t100 | first checked coin named after an outside trend | stop -50%, out at 2x | 35 | -9.2% | -35.0% | 34% | -19.0% | -34.1% | 35 | -9.2% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 2855 | -9.6% | -5.0% | 39% | -9.9% | -11.8% | 2872 | -9.7% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 2855 | -9.7% | -5.4% | 31% | -10.0% | -12.4% | 2872 | -9.8% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 2855 | -9.8% | -5.1% | 27% | -11.3% | -13.5% | 2872 | -9.9% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 7835 | -10.4% | -5.0% | 46% | -10.7% | -11.4% | 7864 | -10.4% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 6907 | -10.4% | -6.7% | 38% | -10.7% | -11.8% | 6934 | -10.4% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 6907 | -10.5% | -4.9% | 45% | -10.8% | -11.6% | 6934 | -10.5% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 1728 | -10.5% | -5.7% | 24% | -11.9% | -14.0% | 1736 | -10.6% |
| all+K | every checked coin | stop -50%, out at +60% | 7835 | -10.5% | -8.2% | 38% | -10.8% | -11.9% | 7864 | -10.5% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 2855 | -11.0% | -6.1% | 25% | -12.0% | -13.7% | 2872 | -11.1% |
| attn1+buyers8 | first checked coin named after an outside trend | out when <8 buyers in 60 s, stop -50% | 35 | -14.7% | -5.3% | 31% | -25.4% | -33.4% | 35 | -14.7% |
| attn1+K | first checked coin named after an outside trend | stop -50%, out at +60% | 35 | -18.0% | -5.4% | 37% | -24.8% | -38.0% | 35 | -18.0% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 1728 | -18.3% | -61.0% | 21% | -24.7% | -28.2% | 1736 | -18.5% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 2855 | -19.5% | -77.7% | 20% | -24.2% | -27.3% | 2872 | -19.7% |
| attn+hold | name matches an outside trend (Google Trends / Wikipedia) | hold 55 min | 83 | -23.1% | -74.0% | 24% | -43.1% | -52.3% | 83 | -23.1% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 1605 | -24.7% | -85.6% | 19% | -33.4% | -38.1% | 1694 | -24.6% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 149474 | -8.2% | -5.0% | 3% | 149474 | -8.2% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 18996 | -18.6% | -18.2% | 8% | 18996 | -18.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 6931 | -33.1% | -60.9% | 25% | 6931 | -33.1% |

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

The same 2800 coins, entered N seconds after the first trade we recorded after the check (the lab's rules use 15 s). Same 5% costs at every speed. Mean per trade (win rate).

| Entry delay | stop -50%, out at +60% | stop -50%, out at 2x | hold 55 min |
|---|---|---|---|
| 2 s | -10.9% (39%) | -10.4% (31%) | -26.8% (15%) |
| 5 s | -11.3% (39%) | -10.8% (31%) | -26.9% (15%) |
| 10 s | -11.8% (38%) | -10.7% (31%) | -27.0% (15%) |
| 15 s | -11.8% (38%) | -11.5% (30%) | -27.0% (15%) |
| 30 s | -11.9% (38%) | -12.1% (30%) | -27.0% (15%) |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
