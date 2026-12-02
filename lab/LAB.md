# Strategy lab

Updated 2026-12-02 21:58 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 185 checked coins scored (0 forward), 2316 brand-new launches. Smart wallets known: 128.

Read it with care: with 49 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| all+hold | every checked coin | hold 55 min | 0 | - | - | - | - | - | 185 | -7.5% |
| all+K | every checked coin | stop -50%, out at +60% | 0 | - | - | - | - | - | 185 | +0.4% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 0 | - | - | - | - | - | 185 | +0.1% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 0 | - | - | - | - | - | 185 | -2.4% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 0 | - | - | - | - | - | 185 | -0.4% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 185 | -3.0% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 185 | +3.1% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 0 | - | - | - | - | - | 52 | +30.5% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 0 | - | - | - | - | - | 52 | +9.2% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 0 | - | - | - | - | - | 52 | +3.1% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 0 | - | - | - | - | - | 52 | +1.7% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 0 | - | - | - | - | - | 52 | +8.1% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 52 | +4.0% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 52 | +28.9% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 0 | - | - | - | - | - | 67 | -24.1% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 0 | - | - | - | - | - | 67 | +5.9% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 0 | - | - | - | - | - | 67 | +3.7% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 0 | - | - | - | - | - | 67 | -1.3% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 0 | - | - | - | - | - | 67 | +5.9% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 67 | +4.9% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 67 | -2.2% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 0 | - | - | - | - | - | 85 | -12.0% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 0 | - | - | - | - | - | 85 | +3.4% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 0 | - | - | - | - | - | 85 | +0.4% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 0 | - | - | - | - | - | 85 | -3.6% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 0 | - | - | - | - | - | 85 | +2.3% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 85 | -0.8% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 85 | +0.7% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 0 | - | - | - | - | - | 44 | +24.9% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 0 | - | - | - | - | - | 44 | +9.7% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 0 | - | - | - | - | - | 44 | +2.9% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 0 | - | - | - | - | - | 44 | -0.3% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 0 | - | - | - | - | - | 44 | +10.0% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 44 | +1.0% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 44 | +9.7% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 0 | - | - | - | - | - | 164 | +0.1% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 0 | - | - | - | - | - | 164 | +3.4% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 0 | - | - | - | - | - | 164 | +0.2% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 0 | - | - | - | - | - | 164 | -1.8% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 0 | - | - | - | - | - | 164 | +2.5% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 164 | -0.9% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 164 | +5.0% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 0 | - | - | - | - | - | 10 | +36.6% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 0 | - | - | - | - | - | 10 | +32.1% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 0 | - | - | - | - | - | 10 | +13.1% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 0 | - | - | - | - | - | 10 | -4.4% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 0 | - | - | - | - | - | 10 | +11.7% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 0 | - | - | - | - | - | 10 | -0.7% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 0 | - | - | - | - | - | 10 | -20.9% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 0 | - | - | - | 2316 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 0 | - | - | - | 364 | -19.0% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 0 | - | - | - | 124 | -30.9% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
