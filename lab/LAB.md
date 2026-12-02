# Strategy lab

Updated 2026-12-02 21:55 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 173 checked coins scored (0 forward), 2316 brand-new launches.

Read it with care: with 42 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| all+hold | every checked coin | hold 55 min | 0 | - | - | - | - | - | 173 | -5.9% |
| all+K | every checked coin | stop -50%, out at +60% | 0 | - | - | - | - | - | 173 | +1.2% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 0 | - | - | - | - | - | 173 | +0.7% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 0 | - | - | - | - | - | 173 | -2.1% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 0 | - | - | - | - | - | 173 | -0.1% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 173 | -2.8% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 173 | +3.8% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 0 | - | - | - | - | - | 51 | +32.9% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 0 | - | - | - | - | - | 51 | +10.7% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 0 | - | - | - | - | - | 51 | +4.0% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 0 | - | - | - | - | - | 51 | +2.1% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 0 | - | - | - | - | - | 51 | +9.6% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 51 | +4.7% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 51 | +30.8% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 0 | - | - | - | - | - | 62 | -22.8% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 0 | - | - | - | - | - | 62 | +7.3% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 0 | - | - | - | - | - | 62 | +4.3% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 0 | - | - | - | - | - | 62 | -0.7% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 0 | - | - | - | - | - | 62 | +6.6% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 62 | +6.1% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 62 | -2.3% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 0 | - | - | - | - | - | 78 | -9.0% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 0 | - | - | - | - | - | 78 | +5.6% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 0 | - | - | - | - | - | 78 | +1.5% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 0 | - | - | - | - | - | 78 | -2.8% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 0 | - | - | - | - | - | 78 | +3.9% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 78 | +0.4% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 78 | +1.9% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 0 | - | - | - | - | - | 43 | +27.6% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 0 | - | - | - | - | - | 43 | +11.5% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 0 | - | - | - | - | - | 43 | +4.0% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 0 | - | - | - | - | - | 43 | +0.1% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 0 | - | - | - | - | - | 43 | +11.8% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 43 | +1.7% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 43 | +11.5% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 0 | - | - | - | - | - | 154 | +1.8% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 0 | - | - | - | - | - | 154 | +4.0% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 0 | - | - | - | - | - | 154 | +0.9% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 0 | - | - | - | - | - | 154 | -1.6% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 0 | - | - | - | - | - | 154 | +2.5% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 154 | -0.7% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 154 | +5.7% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 0 | - | - | - | 2316 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 0 | - | - | - | 364 | -19.0% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 0 | - | - | - | 124 | -30.9% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
