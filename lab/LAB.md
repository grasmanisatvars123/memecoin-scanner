# Strategy lab

Updated 2026-12-02 21:53 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 154 checked coins scored (0 forward), 1770 brand-new launches.

Read it with care: with 42 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| all+hold | every checked coin | hold 55 min | 0 | - | - | - | - | - | 154 | +0.6% |
| all+K | every checked coin | stop -50%, out at +60% | 0 | - | - | - | - | - | 154 | +5.7% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 0 | - | - | - | - | - | 154 | +2.9% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 0 | - | - | - | - | - | 154 | -0.8% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 0 | - | - | - | - | - | 154 | +2.2% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 154 | -0.6% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 154 | +5.3% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 0 | - | - | - | - | - | 46 | +50.2% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 0 | - | - | - | - | - | 46 | +13.4% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 0 | - | - | - | - | - | 46 | +1.5% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 0 | - | - | - | - | - | 46 | +1.0% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 0 | - | - | - | - | - | 46 | +8.2% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 46 | +7.3% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 46 | +29.1% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 0 | - | - | - | - | - | 57 | -17.0% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 0 | - | - | - | - | - | 57 | +10.7% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 0 | - | - | - | - | - | 57 | +2.9% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 0 | - | - | - | - | - | 57 | -1.0% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 0 | - | - | - | - | - | 57 | +4.3% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 57 | +7.3% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 57 | -5.2% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 0 | - | - | - | - | - | 72 | -4.1% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 0 | - | - | - | - | - | 72 | +9.4% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 0 | - | - | - | - | - | 72 | +1.4% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 0 | - | - | - | - | - | 72 | -3.1% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 0 | - | - | - | - | - | 72 | +2.6% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 72 | +0.6% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 72 | +1.9% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 0 | - | - | - | - | - | 36 | +36.8% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 0 | - | - | - | - | - | 36 | +16.3% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 0 | - | - | - | - | - | 36 | +2.7% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 0 | - | - | - | - | - | 36 | -2.1% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 0 | - | - | - | - | - | 36 | +8.0% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 36 | +3.6% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 36 | +7.8% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 0 | - | - | - | - | - | 139 | +7.8% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 0 | - | - | - | - | - | 139 | +8.2% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 0 | - | - | - | - | - | 139 | +3.0% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 0 | - | - | - | - | - | 139 | -0.2% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 0 | - | - | - | - | - | 139 | +4.7% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 139 | +1.4% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 139 | +7.6% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 0 | - | - | - | 1770 | -7.9% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 0 | - | - | - | 287 | -18.0% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 0 | - | - | - | 88 | -20.3% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
