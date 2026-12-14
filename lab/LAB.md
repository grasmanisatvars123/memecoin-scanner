# Strategy lab

Updated 2026-12-14 16:44 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 7108 checked coins scored (7079 forward), 138672 brand-new launches. Smart wallets known: 2576.

Read it with care: with 70 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 2464 | +123525.3% | -78.0% | 19% | -25.4% | -123517.8% | 2472 | +123125.3% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 6247 | +59805.5% | -62.8% | 18% | +2.5% | -38896.8% | 6274 | +59548.0% |
| all+hold | every checked coin | hold 55 min | 7079 | +52780.9% | -61.9% | 17% | +6.5% | -34322.1% | 7108 | +52565.4% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2072 | +8.8% | -16.1% | 37% | +6.6% | +2.7% | 2072 | +8.8% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 2072 | +7.8% | -77.6% | 19% | -20.0% | -40.9% | 2072 | +7.8% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2464 | +2.4% | -17.0% | 34% | -0.7% | -3.5% | 2472 | +2.3% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 1421 | +0.9% | -27.9% | 37% | -2.1% | -6.0% | 1510 | +0.3% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 7079 | +0.0% | -8.4% | 27% | -1.1% | -2.9% | 7108 | +0.1% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2488 | -0.2% | -33.7% | 36% | -2.1% | -5.6% | 2496 | -0.2% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 6247 | -1.0% | -7.3% | 27% | -2.2% | -3.9% | 6274 | -0.9% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 2072 | -1.0% | -17.4% | 32% | -3.8% | -6.3% | 2072 | -1.0% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 2072 | -1.3% | -44.0% | 41% | -1.9% | -4.9% | 2072 | -1.3% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 1421 | -2.4% | -45.4% | 42% | -2.9% | -6.8% | 1510 | -2.6% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 2488 | -2.7% | -85.7% | 20% | -26.5% | -43.5% | 2496 | -2.8% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 2488 | -4.2% | -46.4% | 40% | -4.6% | -7.4% | 2496 | -4.2% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 2464 | -4.2% | -46.8% | 38% | -6.0% | -8.5% | 2472 | -4.3% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 2072 | -4.2% | +5.7% | 50% | -4.7% | -7.0% | 2072 | -4.2% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 2072 | -4.6% | +24.2% | 52% | -5.2% | -6.4% | 2072 | -4.6% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 2072 | -4.8% | +25.0% | 60% | -5.2% | -6.7% | 2072 | -4.8% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 1421 | -4.9% | +25.0% | 61% | -5.2% | -7.1% | 1510 | -4.8% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 1421 | -4.9% | +23.8% | 52% | -5.3% | -6.9% | 1510 | -4.6% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 2488 | -5.3% | +11.5% | 51% | -5.7% | -6.9% | 2496 | -5.3% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 7079 | -5.5% | -15.7% | 25% | -6.3% | -7.8% | 7108 | -5.4% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 2488 | -5.5% | +4.0% | 50% | -5.8% | -8.1% | 2496 | -5.6% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 1421 | -5.7% | +11.8% | 51% | -5.9% | -9.0% | 1510 | -5.0% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 2488 | -5.8% | -16.1% | 32% | -7.4% | -9.5% | 2496 | -6.0% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 2488 | -5.9% | +25.0% | 59% | -6.1% | -7.5% | 2496 | -5.9% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 2464 | -6.1% | -3.0% | 49% | -6.7% | -7.8% | 2472 | -6.1% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 2464 | -6.3% | -17.9% | 29% | -8.6% | -10.5% | 2472 | -6.3% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 1526 | -6.4% | -4.6% | 40% | -6.8% | -8.3% | 1534 | -6.5% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 1421 | -6.7% | -16.4% | 32% | -8.4% | -11.1% | 1510 | -7.7% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 2552 | -6.9% | -4.9% | 40% | -7.2% | -8.3% | 2569 | -7.0% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 1526 | -6.9% | -5.0% | 28% | -9.2% | -11.7% | 1534 | -7.1% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 6247 | -7.0% | -15.8% | 25% | -7.9% | -9.4% | 6274 | -7.0% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 2464 | -7.1% | +25.0% | 56% | -7.7% | -8.9% | 2472 | -7.1% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 1526 | -7.1% | -4.0% | 45% | -7.5% | -9.2% | 1534 | -7.2% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 1526 | -7.1% | -5.0% | 32% | -7.6% | -10.9% | 1534 | -7.3% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 2552 | -7.7% | -4.3% | 45% | -8.0% | -9.3% | 2569 | -7.7% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 2464 | -7.8% | -5.7% | 47% | -8.2% | -10.4% | 2472 | -7.8% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 6247 | -8.2% | -27.5% | 31% | -9.0% | -10.4% | 6274 | -8.3% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 1526 | -8.4% | -4.8% | 39% | -8.8% | -11.5% | 1534 | -8.5% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 7079 | -8.6% | -30.9% | 31% | -9.3% | -10.5% | 7108 | -8.6% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 7079 | -8.9% | -5.7% | 40% | -9.2% | -9.9% | 7108 | -8.9% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 6247 | -9.0% | -5.5% | 40% | -9.4% | -10.1% | 6274 | -9.0% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 2552 | -9.0% | -5.1% | 27% | -10.7% | -13.0% | 2569 | -9.1% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 2552 | -9.1% | -5.0% | 39% | -9.4% | -11.4% | 2569 | -9.2% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 2552 | -9.4% | -5.3% | 31% | -9.8% | -12.3% | 2569 | -9.5% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 7079 | -10.3% | -5.0% | 46% | -10.6% | -11.3% | 7108 | -10.2% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 6247 | -10.3% | -4.9% | 45% | -10.7% | -11.4% | 6274 | -10.3% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 6247 | -10.4% | -6.6% | 38% | -10.7% | -11.9% | 6274 | -10.4% |
| all+K | every checked coin | stop -50%, out at +60% | 7079 | -10.5% | -8.0% | 38% | -10.8% | -11.9% | 7108 | -10.5% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 1526 | -11.0% | -5.7% | 23% | -12.5% | -14.5% | 1534 | -11.1% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 2552 | -11.2% | -5.9% | 24% | -12.3% | -14.0% | 2569 | -11.3% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 2552 | -17.3% | -72.8% | 20% | -22.5% | -25.8% | 2569 | -17.5% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 1526 | -17.4% | -56.5% | 21% | -24.7% | -28.4% | 1534 | -17.7% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 1421 | -22.9% | -84.9% | 19% | -32.7% | -37.7% | 1510 | -22.8% |
| attn+hold | name matches an outside trend (Google Trends / Wikipedia) | hold 55 min | 0 | - | - | - | - | - | 0 | - |
| attn+K | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at +60% | 0 | - | - | - | - | - | 0 | - |
| attn+s35t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -35%, out at +30% | 0 | - | - | - | - | - | 0 | - |
| attn+s20t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -20%, out at +30% | 0 | - | - | - | - | - | 0 | - |
| attn+s50t100 | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at 2x | 0 | - | - | - | - | - | 0 | - |
| attn+trail25 | name matches an outside trend (Google Trends / Wikipedia) | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 0 | - |
| attn+buyers8 | name matches an outside trend (Google Trends / Wikipedia) | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 0 | - |
| attn1+hold | first checked coin named after an outside trend | hold 55 min | 0 | - | - | - | - | - | 0 | - |
| attn1+K | first checked coin named after an outside trend | stop -50%, out at +60% | 0 | - | - | - | - | - | 0 | - |
| attn1+s35t30 | first checked coin named after an outside trend | stop -35%, out at +30% | 0 | - | - | - | - | - | 0 | - |
| attn1+s20t30 | first checked coin named after an outside trend | stop -20%, out at +30% | 0 | - | - | - | - | - | 0 | - |
| attn1+s50t100 | first checked coin named after an outside trend | stop -50%, out at 2x | 0 | - | - | - | - | - | 0 | - |
| attn1+trail25 | first checked coin named after an outside trend | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 0 | - |
| attn1+buyers8 | first checked coin named after an outside trend | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 0 | - |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 138672 | -8.5% | -5.0% | 4% | 138672 | -8.5% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 20050 | -18.5% | -18.3% | 7% | 20050 | -18.5% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 6971 | -31.5% | -59.6% | 24% | 6971 | -31.5% |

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

The same 2053 coins, entered N seconds after the first trade we recorded after the check (the lab's rules use 15 s). Same 5% costs at every speed. Mean per trade (win rate).

| Entry delay | stop -50%, out at +60% | stop -50%, out at 2x | hold 55 min |
|---|---|---|---|
| 2 s | -11.7% (39%) | -11.7% (30%) | -24.6% (15%) |
| 5 s | -12.2% (38%) | -12.0% (30%) | -24.6% (15%) |
| 10 s | -12.1% (38%) | -11.6% (30%) | -24.9% (14%) |
| 15 s | -12.2% (38%) | -12.1% (30%) | -24.3% (14%) |
| 30 s | -11.9% (38%) | -12.4% (29%) | -24.2% (14%) |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
