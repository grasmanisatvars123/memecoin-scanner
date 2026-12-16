# Strategy lab

Updated 2026-12-16 17:15 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 8186 checked coins scored (8157 forward), 150883 brand-new launches. Smart wallets known: 2727.

Read it with care: with 70 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 2857 | +106528.2% | -78.6% | 19% | -27.3% | -106538.4% | 2865 | +106230.5% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 7193 | +51935.9% | -63.1% | 17% | -2.0% | -33786.7% | 7220 | +51741.5% |
| all+hold | every checked coin | hold 55 min | 8157 | +45801.3% | -62.5% | 17% | +1.4% | -29791.5% | 8186 | +45638.9% |
| attn+buyers8 | name matches an outside trend (Google Trends / Wikipedia) | out when <8 buyers in 60 s, stop -50% | 133 | +8.3% | -10.0% | 28% | -11.5% | -17.4% | 133 | +8.3% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2382 | +7.5% | -17.3% | 36% | +5.5% | +1.9% | 2382 | +7.5% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 2382 | +2.0% | -78.4% | 19% | -22.2% | -40.4% | 2382 | +2.0% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2857 | +1.5% | -17.4% | 34% | -1.1% | -3.8% | 2865 | +1.4% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 8157 | -0.9% | -8.6% | 27% | -1.9% | -3.6% | 8186 | -0.9% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 2382 | -1.1% | -17.6% | 32% | -3.5% | -5.9% | 2382 | -1.1% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 2382 | -1.1% | -44.0% | 41% | -1.7% | -4.5% | 2382 | -1.1% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 1682 | -1.4% | -28.9% | 37% | -3.9% | -7.5% | 1771 | -1.8% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 7193 | -1.8% | -7.5% | 27% | -2.8% | -4.5% | 7220 | -1.8% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2887 | -2.1% | -34.7% | 35% | -3.8% | -7.0% | 2895 | -2.1% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 1682 | -2.4% | -45.4% | 42% | -2.9% | -6.4% | 1771 | -2.6% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 2857 | -3.9% | -46.6% | 39% | -5.4% | -7.8% | 2865 | -4.0% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 2382 | -4.1% | +12.0% | 50% | -4.5% | -6.7% | 2382 | -4.1% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 2382 | -4.7% | +24.8% | 52% | -5.2% | -6.4% | 2382 | -4.7% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 2887 | -4.9% | -47.1% | 40% | -5.3% | -7.9% | 2895 | -5.0% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 1682 | -5.1% | +24.9% | 53% | -5.4% | -7.0% | 1771 | -4.8% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 2382 | -5.3% | +25.0% | 60% | -5.7% | -7.0% | 2382 | -5.3% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 2857 | -5.3% | -17.9% | 30% | -7.4% | -9.3% | 2865 | -5.4% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 1682 | -5.4% | +25.0% | 61% | -5.6% | -7.4% | 1771 | -5.2% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 8157 | -5.6% | -15.9% | 25% | -6.3% | -7.8% | 8186 | -5.5% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 2887 | -5.7% | +12.9% | 51% | -6.0% | -7.1% | 2895 | -5.7% |
| attn1+trail25 | first checked coin named after an outside trend | trail 25% from the top, stop -50% | 48 | -5.9% | -14.0% | 29% | -17.7% | -25.5% | 48 | -5.9% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 2887 | -6.1% | -16.7% | 32% | -7.4% | -9.4% | 2895 | -6.2% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 1682 | -6.1% | +14.3% | 51% | -6.3% | -9.2% | 1771 | -5.5% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 2857 | -6.1% | -2.5% | 49% | -6.6% | -7.7% | 2865 | -6.1% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 1682 | -6.4% | -16.8% | 32% | -7.9% | -10.5% | 1771 | -7.3% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 2887 | -6.4% | +3.1% | 50% | -6.6% | -8.8% | 2895 | -6.4% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 2887 | -6.4% | +25.0% | 59% | -6.6% | -8.0% | 2895 | -6.4% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 1782 | -7.0% | -4.7% | 40% | -7.4% | -8.7% | 1790 | -7.0% |
| attn+trail25 | name matches an outside trend (Google Trends / Wikipedia) | trail 25% from the top, stop -50% | 133 | -7.1% | -24.4% | 27% | -19.0% | -25.3% | 133 | -7.1% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 7193 | -7.1% | -15.9% | 25% | -7.9% | -9.3% | 7220 | -7.1% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 2857 | -7.2% | +25.0% | 56% | -7.8% | -8.9% | 2865 | -7.3% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 1782 | -7.3% | -5.1% | 33% | -7.8% | -10.9% | 1790 | -7.5% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 2941 | -7.4% | -4.9% | 40% | -7.7% | -8.7% | 2958 | -7.4% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 2857 | -7.7% | -5.5% | 48% | -8.0% | -10.0% | 2865 | -7.7% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 1782 | -7.7% | -4.0% | 45% | -8.1% | -9.6% | 1790 | -7.8% |
| attn+s50t100 | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at 2x | 133 | -7.7% | -37.1% | 36% | -10.5% | -21.2% | 133 | -7.7% |
| attn1+s35t30 | first checked coin named after an outside trend | stop -35%, out at +30% | 48 | -8.1% | -1.3% | 48% | -10.3% | -18.9% | 48 | -8.1% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 2941 | -8.3% | -4.2% | 45% | -8.6% | -9.8% | 2958 | -8.4% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 7193 | -8.3% | -27.8% | 31% | -9.0% | -10.3% | 7220 | -8.4% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 1782 | -8.5% | -5.0% | 28% | -10.5% | -12.8% | 1790 | -8.6% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 8157 | -8.7% | -31.1% | 31% | -9.3% | -10.5% | 8186 | -8.7% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 8157 | -8.9% | -5.7% | 40% | -9.2% | -9.8% | 8186 | -8.9% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 2887 | -9.0% | -86.4% | 20% | -29.5% | -44.3% | 2895 | -9.1% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 7193 | -9.1% | -5.5% | 40% | -9.4% | -10.1% | 7220 | -9.0% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 1782 | -9.1% | -4.8% | 39% | -9.5% | -11.9% | 1790 | -9.2% |
| attn1+s20t30 | first checked coin named after an outside trend | stop -20%, out at +30% | 48 | -9.5% | -5.4% | 42% | -11.8% | -19.7% | 48 | -9.5% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 2941 | -9.8% | -5.0% | 39% | -10.1% | -12.0% | 2958 | -9.9% |
| attn+s20t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -20%, out at +30% | 133 | -9.9% | -5.0% | 47% | -10.7% | -16.8% | 133 | -9.9% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 2941 | -9.9% | -5.4% | 31% | -10.2% | -12.6% | 2958 | -10.0% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 2941 | -10.2% | -5.1% | 27% | -11.6% | -13.7% | 2958 | -10.2% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 8157 | -10.4% | -5.0% | 46% | -10.7% | -11.4% | 8186 | -10.4% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 7193 | -10.4% | -6.7% | 38% | -10.7% | -11.8% | 7220 | -10.4% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 7193 | -10.5% | -4.9% | 45% | -10.8% | -11.5% | 7220 | -10.5% |
| all+K | every checked coin | stop -50%, out at +60% | 8157 | -10.5% | -8.2% | 38% | -10.8% | -11.8% | 8186 | -10.5% |
| attn+K | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at +60% | 133 | -10.8% | -13.3% | 43% | -13.1% | -21.5% | 133 | -10.8% |
| attn1+s50t100 | first checked coin named after an outside trend | stop -50%, out at 2x | 48 | -10.8% | -43.1% | 31% | -17.9% | -31.2% | 48 | -10.8% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 1782 | -10.8% | -5.8% | 24% | -12.2% | -14.3% | 1790 | -10.9% |
| attn1+hold | first checked coin named after an outside trend | hold 55 min | 48 | -11.0% | -52.5% | 23% | -36.5% | -49.0% | 48 | -11.0% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 2941 | -11.2% | -6.2% | 25% | -12.2% | -13.8% | 2958 | -11.3% |
| attn+s35t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -35%, out at +30% | 133 | -11.6% | +16.6% | 50% | -12.5% | -19.0% | 133 | -11.6% |
| attn1+K | first checked coin named after an outside trend | stop -50%, out at +60% | 48 | -17.5% | -32.9% | 35% | -22.3% | -33.8% | 48 | -17.5% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 1782 | -19.0% | -62.1% | 21% | -25.3% | -28.7% | 1790 | -19.2% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 2941 | -19.7% | -78.0% | 20% | -24.2% | -27.2% | 2958 | -19.8% |
| attn1+buyers8 | first checked coin named after an outside trend | out when <8 buyers in 60 s, stop -50% | 48 | -20.4% | -21.8% | 23% | -28.4% | -34.7% | 48 | -20.4% |
| attn+hold | name matches an outside trend (Google Trends / Wikipedia) | hold 55 min | 133 | -24.4% | -69.3% | 20% | -41.5% | -49.6% | 133 | -24.4% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 1682 | -25.9% | -85.5% | 19% | -34.2% | -38.7% | 1771 | -25.7% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 150883 | -8.2% | -5.0% | 3% | 150883 | -8.2% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 18980 | -18.5% | -18.1% | 8% | 18980 | -18.5% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 7056 | -33.1% | -60.8% | 25% | 7056 | -33.1% |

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

The same 3115 coins, entered N seconds after the first trade we recorded after the check (the lab's rules use 15 s). Same 5% costs at every speed. Mean per trade (win rate).

| Entry delay | stop -50%, out at +60% | stop -50%, out at 2x | hold 55 min |
|---|---|---|---|
| 2 s | -10.7% (40%) | -10.2% (32%) | -26.1% (15%) |
| 5 s | -11.3% (39%) | -10.6% (31%) | -26.5% (15%) |
| 10 s | -11.6% (39%) | -10.6% (31%) | -26.7% (15%) |
| 15 s | -11.8% (38%) | -11.2% (30%) | -26.9% (15%) |
| 30 s | -12.0% (38%) | -12.2% (30%) | -26.8% (15%) |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
