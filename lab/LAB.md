# Strategy lab

Updated 2026-12-15 11:28 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 7452 checked coins scored (7423 forward), 136817 brand-new launches. Smart wallets known: 2603.

Read it with care: with 70 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 2588 | +117604.4% | -78.4% | 19% | -26.6% | -117604.3% | 2596 | +117241.8% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 6548 | +57054.5% | -63.0% | 17% | +0.6% | -37111.1% | 6575 | +56820.1% |
| all+hold | every checked coin | hold 55 min | 7423 | +50332.9% | -62.3% | 17% | +4.3% | -32733.8% | 7452 | +50136.9% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2171 | +8.4% | -16.1% | 37% | +6.2% | +2.5% | 2171 | +8.4% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 2171 | +5.4% | -77.9% | 19% | -21.1% | -41.1% | 2171 | +5.4% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2588 | +2.1% | -16.8% | 34% | -0.8% | -3.6% | 2596 | +2.0% |
| attn+s50t100 | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at 2x | 32 | +0.7% | -5.1% | 41% | -9.0% | -27.4% | 32 | +0.7% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 1505 | +0.6% | -27.5% | 37% | -2.2% | -6.0% | 1594 | +0.1% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2614 | -0.1% | -32.4% | 36% | -1.9% | -5.3% | 2622 | -0.1% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 7423 | -0.2% | -8.4% | 27% | -1.4% | -3.1% | 7452 | -0.2% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 6548 | -1.3% | -7.3% | 27% | -2.4% | -4.1% | 6575 | -1.3% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 2171 | -1.4% | -44.0% | 41% | -2.0% | -4.9% | 2171 | -1.4% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 2171 | -1.9% | -17.6% | 32% | -4.5% | -6.9% | 2171 | -1.9% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 1505 | -2.4% | -45.3% | 42% | -2.9% | -6.7% | 1594 | -2.6% |
| attn1+s50t100 | first checked coin named after an outside trend | stop -50%, out at 2x | 15 | -4.0% | -5.3% | 33% | -28.7% | -39.7% | 15 | -4.0% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 2171 | -4.2% | +8.0% | 50% | -4.6% | -6.9% | 2171 | -4.2% |
| attn+K | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at +60% | 32 | -4.3% | -1.3% | 47% | -10.4% | -25.5% | 32 | -4.3% |
| attn1+s35t30 | first checked coin named after an outside trend | stop -35%, out at +30% | 15 | -4.4% | -0.7% | 47% | -11.7% | -21.3% | 15 | -4.4% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 2588 | -4.4% | -46.9% | 38% | -6.1% | -8.5% | 2596 | -4.4% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 2614 | -4.4% | -46.6% | 40% | -4.9% | -7.6% | 2622 | -4.5% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 2171 | -4.8% | +20.8% | 52% | -5.4% | -6.6% | 2171 | -4.8% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 2171 | -5.0% | +25.0% | 60% | -5.4% | -6.9% | 2171 | -5.0% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 1505 | -5.1% | +22.6% | 52% | -5.4% | -7.0% | 1594 | -4.8% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 1505 | -5.1% | +25.0% | 60% | -5.4% | -7.3% | 1594 | -4.9% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 2614 | -5.2% | -85.9% | 20% | -27.8% | -44.0% | 2622 | -5.3% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 2614 | -5.4% | +11.6% | 51% | -5.8% | -7.0% | 2622 | -5.5% |
| attn+s35t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -35%, out at +30% | 32 | -5.5% | +25.0% | 56% | -8.7% | -19.9% | 32 | -5.5% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 1505 | -5.6% | +16.6% | 51% | -5.9% | -8.9% | 1594 | -5.0% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 2614 | -5.7% | +8.0% | 50% | -5.9% | -8.1% | 2622 | -5.7% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 7423 | -5.9% | -15.9% | 25% | -6.7% | -8.2% | 7452 | -5.8% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 2614 | -6.0% | +25.0% | 59% | -6.3% | -7.7% | 2622 | -6.1% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 2588 | -6.3% | -3.2% | 48% | -6.9% | -7.9% | 2596 | -6.3% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 2614 | -6.3% | -16.4% | 32% | -7.8% | -9.9% | 2622 | -6.5% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 1612 | -6.6% | -4.6% | 40% | -6.9% | -8.4% | 1620 | -6.7% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 2588 | -6.7% | -17.9% | 29% | -9.0% | -10.8% | 2596 | -6.8% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 1612 | -6.9% | -5.0% | 33% | -7.3% | -10.6% | 1620 | -7.1% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 2673 | -7.1% | -4.9% | 40% | -7.4% | -8.5% | 2690 | -7.1% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 1612 | -7.2% | -3.9% | 45% | -7.5% | -9.2% | 1620 | -7.3% |
| attn1+trail25 | first checked coin named after an outside trend | trail 25% from the top, stop -50% | 15 | -7.2% | -5.4% | 27% | -31.6% | -43.0% | 15 | -7.2% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 2588 | -7.2% | +25.0% | 56% | -7.8% | -9.0% | 2596 | -7.3% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 1612 | -7.3% | -5.0% | 28% | -9.5% | -11.9% | 1620 | -7.5% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 6548 | -7.4% | -16.0% | 25% | -8.3% | -9.8% | 6575 | -7.4% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 1505 | -7.5% | -16.8% | 32% | -9.2% | -11.8% | 1594 | -8.5% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 2588 | -7.8% | -5.6% | 48% | -8.2% | -10.3% | 2596 | -7.8% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 2673 | -7.9% | -4.2% | 45% | -8.2% | -9.5% | 2690 | -7.9% |
| attn+buyers8 | name matches an outside trend (Google Trends / Wikipedia) | out when <8 buyers in 60 s, stop -50% | 32 | -8.2% | -4.5% | 25% | -17.2% | -24.1% | 32 | -8.2% |
| attn+s20t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -20%, out at +30% | 32 | -8.4% | -1.3% | 47% | -11.8% | -22.0% | 32 | -8.4% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 6548 | -8.5% | -28.2% | 31% | -9.2% | -10.6% | 6575 | -8.5% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 1612 | -8.5% | -4.8% | 39% | -8.8% | -11.4% | 1620 | -8.6% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 7423 | -8.8% | -31.2% | 31% | -9.4% | -10.7% | 7452 | -8.8% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 7423 | -9.0% | -5.7% | 40% | -9.3% | -10.0% | 7452 | -9.0% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 2673 | -9.2% | -5.1% | 27% | -10.8% | -13.0% | 2690 | -9.3% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 2673 | -9.2% | -5.0% | 39% | -9.5% | -11.5% | 2690 | -9.3% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 6548 | -9.2% | -5.5% | 39% | -9.6% | -10.2% | 6575 | -9.2% |
| attn1+s20t30 | first checked coin named after an outside trend | stop -20%, out at +30% | 15 | -9.3% | -5.3% | 33% | -17.9% | -24.7% | 15 | -9.3% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 2673 | -9.4% | -5.3% | 31% | -9.8% | -12.3% | 2690 | -9.5% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 7423 | -10.4% | -5.0% | 45% | -10.7% | -11.4% | 7452 | -10.4% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 6548 | -10.5% | -6.6% | 38% | -10.8% | -12.0% | 6575 | -10.5% |
| attn1+hold | first checked coin named after an outside trend | hold 55 min | 15 | -10.5% | -5.4% | 27% | -45.2% | -53.3% | 15 | -10.5% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 6548 | -10.5% | -4.9% | 45% | -10.9% | -11.6% | 6575 | -10.5% |
| all+K | every checked coin | stop -50%, out at +60% | 7423 | -10.6% | -8.0% | 38% | -10.8% | -11.9% | 7452 | -10.6% |
| attn1+buyers8 | first checked coin named after an outside trend | out when <8 buyers in 60 s, stop -50% | 15 | -10.6% | -4.2% | 27% | -26.5% | -33.9% | 15 | -10.6% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 1612 | -11.3% | -5.6% | 23% | -12.7% | -14.7% | 1620 | -11.3% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 2673 | -11.5% | -5.9% | 24% | -12.6% | -14.2% | 2690 | -11.6% |
| attn1+K | first checked coin named after an outside trend | stop -50%, out at +60% | 15 | -14.6% | -5.3% | 33% | -32.0% | -42.9% | 15 | -14.6% |
| attn+trail25 | name matches an outside trend (Google Trends / Wikipedia) | trail 25% from the top, stop -50% | 32 | -17.3% | -12.2% | 25% | -32.5% | -41.2% | 32 | -17.3% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 1612 | -18.3% | -57.1% | 21% | -25.2% | -28.7% | 1620 | -18.5% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 2673 | -18.4% | -74.9% | 20% | -23.4% | -26.5% | 2690 | -18.5% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 1505 | -24.1% | -84.9% | 19% | -33.5% | -38.2% | 1594 | -24.0% |
| attn+hold | name matches an outside trend (Google Trends / Wikipedia) | hold 55 min | 32 | -34.8% | -70.9% | 22% | -53.0% | -63.5% | 32 | -34.8% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 136817 | -8.5% | -5.0% | 4% | 136817 | -8.5% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 19393 | -18.6% | -18.4% | 7% | 19393 | -18.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 6838 | -32.4% | -60.5% | 25% | 6838 | -32.4% |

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

The same 2390 coins, entered N seconds after the first trade we recorded after the check (the lab's rules use 15 s). Same 5% costs at every speed. Mean per trade (win rate).

| Entry delay | stop -50%, out at +60% | stop -50%, out at 2x | hold 55 min |
|---|---|---|---|
| 2 s | -11.7% (39%) | -11.4% (30%) | -26.4% (15%) |
| 5 s | -12.1% (38%) | -11.9% (30%) | -26.4% (15%) |
| 10 s | -11.9% (38%) | -11.5% (30%) | -26.6% (14%) |
| 15 s | -12.2% (38%) | -12.2% (30%) | -26.7% (14%) |
| 30 s | -12.1% (38%) | -12.6% (29%) | -26.3% (14%) |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
