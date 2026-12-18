# Strategy lab

Updated 2026-12-18 12:45 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 10175 checked coins scored (9957 forward), 175043 brand-new launches. Smart wallets known: 2629.

Read it with care: with 70 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 3209 | +94838.8% | -82.6% | 19% | -32.6% | -94859.8% | 3273 | +92984.5% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 8780 | +42541.9% | -64.4% | 17% | -8.2% | -27687.5% | 8977 | +41608.1% |
| all+hold | every checked coin | hold 55 min | 9957 | +37509.2% | -64.1% | 16% | -11.1% | -24419.2% | 10175 | +36705.2% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 2249 | -6.8% | -4.5% | 42% | -7.2% | -8.4% | 2305 | -6.7% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 3808 | -6.9% | -4.7% | 43% | -7.1% | -8.1% | 3914 | -6.8% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 2249 | -7.5% | -2.9% | 48% | -7.9% | -9.3% | 2305 | -7.3% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 3808 | -7.6% | -2.7% | 49% | -7.8% | -8.9% | 3914 | -7.4% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 2083 | -8.0% | -5.2% | 48% | -8.2% | -9.7% | 2097 | -8.1% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 3387 | -8.4% | -5.0% | 48% | -8.6% | -9.7% | 3469 | -8.2% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 2249 | -8.6% | -5.1% | 34% | -8.9% | -11.8% | 2305 | -8.2% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 1896 | -8.7% | -4.9% | 48% | -9.1% | -10.5% | 2017 | -8.2% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 2083 | -8.8% | +25.0% | 55% | -9.0% | -10.7% | 2097 | -8.8% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 3387 | -9.0% | +25.0% | 56% | -9.2% | -10.5% | 3469 | -8.8% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 2249 | -9.1% | -4.8% | 41% | -9.5% | -11.7% | 2305 | -8.7% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 3808 | -9.4% | -5.0% | 41% | -9.6% | -11.3% | 3914 | -9.0% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 1896 | -9.4% | +25.0% | 56% | -9.8% | -11.5% | 2017 | -8.9% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 2249 | -9.6% | -5.0% | 29% | -11.3% | -13.6% | 2305 | -9.3% |
| attn+s50t100 | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at 2x | 291 | -9.7% | -50.1% | 31% | -18.6% | -27.8% | 291 | -9.7% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 3209 | -9.8% | -10.2% | 44% | -10.2% | -11.2% | 3273 | -9.6% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 2249 | -9.9% | -5.9% | 26% | -11.2% | -13.4% | 2305 | -9.7% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 3808 | -10.0% | -6.8% | 26% | -10.8% | -12.6% | 3914 | -9.9% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 3808 | -10.1% | -5.8% | 33% | -10.3% | -12.5% | 3914 | -9.9% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 9957 | -11.2% | -8.8% | 37% | -11.4% | -12.0% | 10175 | -11.1% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 8780 | -11.3% | -7.4% | 37% | -11.5% | -12.1% | 8977 | -11.2% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 2083 | -11.4% | -30.8% | 45% | -11.6% | -14.1% | 2097 | -11.2% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 3209 | -11.5% | +24.9% | 52% | -11.8% | -13.1% | 3273 | -11.3% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 2083 | -11.5% | -50.9% | 35% | -12.0% | -15.0% | 2097 | -11.5% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 3808 | -11.6% | -5.5% | 28% | -12.7% | -14.6% | 3914 | -11.4% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 3387 | -11.7% | -29.7% | 46% | -12.0% | -13.9% | 3469 | -11.4% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 8780 | -12.4% | -9.1% | 24% | -13.3% | -14.3% | 8977 | -12.1% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 9957 | -12.7% | -5.1% | 43% | -12.9% | -13.6% | 10175 | -12.5% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 8780 | -12.8% | -5.1% | 43% | -13.0% | -13.7% | 8977 | -12.5% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 9957 | -12.8% | -17.3% | 23% | -13.4% | -14.3% | 10175 | -12.7% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 3387 | -12.9% | -51.4% | 36% | -13.2% | -15.6% | 3469 | -12.7% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 9957 | -13.0% | -10.5% | 24% | -13.8% | -14.8% | 10175 | -12.7% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 1896 | -13.1% | -37.7% | 46% | -13.5% | -16.0% | 2017 | -12.0% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 1896 | -13.1% | -51.7% | 36% | -13.7% | -16.9% | 2017 | -12.6% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 3387 | -13.3% | -17.9% | 30% | -14.3% | -15.9% | 3469 | -13.0% |
| attn+s20t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -20%, out at +30% | 291 | -13.3% | -10.4% | 42% | -13.9% | -18.1% | 291 | -13.3% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 8780 | -13.4% | -17.1% | 23% | -14.0% | -15.0% | 8977 | -13.2% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 1896 | -13.9% | -18.0% | 29% | -15.4% | -17.5% | 2017 | -13.9% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 2083 | -14.3% | -18.8% | 29% | -15.5% | -17.4% | 2097 | -14.2% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 8780 | -14.5% | -37.4% | 28% | -14.9% | -16.1% | 8977 | -14.3% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 2083 | -14.5% | -31.8% | 32% | -16.1% | -18.7% | 2097 | -14.6% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 8780 | -14.6% | -14.9% | 35% | -14.8% | -15.8% | 8977 | -14.2% |
| all+K | every checked coin | stop -50%, out at +60% | 9957 | -14.7% | -19.4% | 35% | -14.9% | -15.9% | 10175 | -14.5% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 3209 | -14.8% | -19.5% | 27% | -15.7% | -17.3% | 3273 | -14.5% |
| attn1+s20t30 | first checked coin named after an outside trend | stop -20%, out at +30% | 125 | -14.8% | -19.1% | 35% | -15.8% | -21.3% | 125 | -14.8% |
| attn+s35t30 | name matches an outside trend (Google Trends / Wikipedia) | stop -35%, out at +30% | 291 | -14.8% | -4.8% | 48% | -15.4% | -20.0% | 291 | -14.8% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 3209 | -14.8% | -42.4% | 42% | -15.2% | -17.1% | 3273 | -14.4% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 9957 | -15.1% | -39.9% | 27% | -15.5% | -16.6% | 10175 | -14.9% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 3209 | -15.3% | -27.1% | 30% | -17.3% | -19.2% | 3273 | -14.7% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 3209 | -15.5% | -52.7% | 33% | -15.9% | -18.3% | 3273 | -15.3% |
| attn1+trail25 | first checked coin named after an outside trend | trail 25% from the top, stop -50% | 125 | -16.6% | -20.0% | 23% | -21.6% | -26.6% | 125 | -16.6% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 1896 | -16.7% | -43.8% | 32% | -18.7% | -21.5% | 2017 | -16.1% |
| attn+K | name matches an outside trend (Google Trends / Wikipedia) | stop -50%, out at +60% | 291 | -16.8% | -27.8% | 39% | -17.8% | -24.0% | 291 | -16.8% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 3387 | -17.5% | -44.2% | 31% | -18.8% | -21.0% | 3469 | -17.3% |
| attn1+s35t30 | first checked coin named after an outside trend | stop -35%, out at +30% | 125 | -17.5% | -12.2% | 40% | -18.5% | -24.8% | 125 | -17.5% |
| attn1+s50t100 | first checked coin named after an outside trend | stop -50%, out at 2x | 125 | -19.1% | -50.1% | 27% | -21.9% | -31.2% | 125 | -19.1% |
| attn+buyers8 | name matches an outside trend (Google Trends / Wikipedia) | out when <8 buyers in 60 s, stop -50% | 291 | -19.6% | -10.2% | 24% | -21.7% | -25.8% | 291 | -19.6% |
| attn+trail25 | name matches an outside trend (Google Trends / Wikipedia) | trail 25% from the top, stop -50% | 291 | -22.1% | -21.7% | 24% | -25.4% | -29.8% | 291 | -22.1% |
| attn1+K | first checked coin named after an outside trend | stop -50%, out at +60% | 125 | -22.8% | -48.2% | 31% | -24.7% | -32.8% | 125 | -22.8% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 2249 | -22.8% | -88.1% | 20% | -26.8% | -30.6% | 2305 | -22.2% |
| attn1+buyers8 | first checked coin named after an outside trend | out when <8 buyers in 60 s, stop -50% | 125 | -22.9% | -12.9% | 24% | -26.5% | -31.2% | 125 | -22.9% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 3808 | -24.5% | -91.2% | 19% | -27.5% | -30.5% | 3914 | -24.5% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 1896 | -30.2% | -91.5% | 20% | -38.8% | -43.1% | 2017 | -29.4% |
| attn+hold | name matches an outside trend (Google Trends / Wikipedia) | hold 55 min | 291 | -30.2% | -75.6% | 18% | -46.5% | -52.8% | 291 | -30.2% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 2083 | -32.7% | -87.8% | 20% | -35.1% | -39.4% | 2097 | -32.9% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 3387 | -33.2% | -92.0% | 20% | -38.5% | -41.5% | 3469 | -33.2% |
| attn1+hold | first checked coin named after an outside trend | hold 55 min | 125 | -36.4% | -63.6% | 18% | -46.4% | -53.3% | 125 | -36.4% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 175043 | -8.3% | -5.0% | 3% | 175043 | -8.3% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 21493 | -18.4% | -18.1% | 8% | 21493 | -18.4% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 8495 | -34.3% | -61.7% | 25% | 8495 | -34.3% |

## Speed test: does a faster click help?

The same 10071 coins, entered N seconds after the first trade we recorded after the check (the lab's rules use 15 s). Same 5% costs at every speed. Mean per trade (win rate).

| Entry delay | stop -50%, out at +60% | stop -50%, out at 2x | hold 55 min |
|---|---|---|---|
| 2 s | -14.2% (36%) | -14.6% (28%) | +34037.8% (17%) |
| 5 s | -14.4% (36%) | -14.7% (28%) | +33817.2% (17%) |
| 10 s | -14.5% (35%) | -14.8% (28%) | +33812.7% (17%) |
| 15 s | -14.4% (35%) | -14.9% (28%) | +33822.7% (17%) |
| 30 s | -14.4% (35%) | -15.0% (27%) | +31982.9% (17%) |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
