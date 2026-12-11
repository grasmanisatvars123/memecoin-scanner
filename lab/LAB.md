# Strategy lab

Updated 2026-12-11 05:54 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 4796 checked coins scored (4767 forward), 128380 brand-new launches. Smart wallets known: 2374.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 1668 | +182486.6% | -74.8% | 20% | -24.7% | -182414.5% | 1676 | +181615.2% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 4224 | +88459.4% | -56.1% | 19% | +14.9% | -57506.2% | 4251 | +87897.2% |
| all+hold | every checked coin | hold 55 min | 4767 | +78390.8% | -56.0% | 18% | +20.9% | -50950.6% | 4796 | +77916.6% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 1354 | +26.0% | -74.4% | 22% | -16.0% | -48.0% | 1354 | +26.0% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 1636 | +13.7% | -82.1% | 22% | -22.5% | -47.9% | 1644 | +13.4% |
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1354 | +11.0% | -11.9% | 39% | +7.9% | +3.7% | 1354 | +11.0% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1668 | +3.7% | -12.8% | 36% | -0.0% | -3.2% | 1676 | +3.6% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 1354 | +2.1% | -37.6% | 43% | +1.1% | -2.4% | 1354 | +2.1% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 1354 | +1.7% | -16.2% | 33% | -1.9% | -4.8% | 1354 | +1.7% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 914 | +1.2% | -18.9% | 39% | -2.0% | -6.1% | 1003 | +0.3% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1636 | +0.8% | -26.2% | 37% | -1.5% | -5.4% | 1644 | +0.8% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 914 | +0.6% | -41.5% | 43% | -0.2% | -4.8% | 1003 | +0.0% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 4767 | +0.5% | -7.3% | 28% | -1.1% | -3.0% | 4796 | +0.6% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 4224 | -0.8% | -6.3% | 28% | -2.4% | -4.2% | 4251 | -0.8% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 1668 | -1.0% | -43.9% | 40% | -3.5% | -6.7% | 1676 | -1.1% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 1636 | -1.8% | -42.9% | 41% | -2.4% | -5.8% | 1644 | -1.9% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 1354 | -3.1% | +20.8% | 51% | -3.8% | -6.6% | 1354 | -3.1% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 914 | -3.6% | +38.7% | 52% | -3.9% | -7.7% | 1003 | -2.9% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 1354 | -3.6% | +25.0% | 54% | -4.5% | -6.0% | 1354 | -3.6% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 914 | -3.8% | -15.7% | 33% | -6.2% | -9.5% | 1003 | -5.7% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 914 | -3.9% | +25.0% | 62% | -4.2% | -6.6% | 1003 | -3.7% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 1354 | -4.1% | +25.0% | 62% | -4.7% | -6.5% | 1354 | -4.1% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 1636 | -4.2% | +11.6% | 51% | -4.4% | -7.3% | 1644 | -4.3% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 914 | -4.3% | +25.0% | 52% | -4.6% | -6.7% | 1003 | -3.9% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 4767 | -4.3% | -14.3% | 25% | -5.4% | -7.1% | 4796 | -4.3% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 1636 | -4.5% | +22.5% | 52% | -4.9% | -6.4% | 1644 | -4.6% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 1668 | -4.7% | -17.0% | 30% | -7.7% | -9.8% | 1676 | -4.8% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 1636 | -4.8% | -15.5% | 32% | -6.6% | -9.0% | 1644 | -5.0% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 1636 | -5.2% | +25.0% | 60% | -5.4% | -7.2% | 1644 | -5.3% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 1668 | -5.4% | -1.7% | 49% | -6.2% | -7.5% | 1676 | -5.5% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 4224 | -5.7% | -14.3% | 25% | -6.9% | -8.6% | 4251 | -5.7% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 1059 | -6.2% | -5.0% | 32% | -6.8% | -10.6% | 1067 | -6.5% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 1668 | -6.2% | -4.8% | 48% | -6.6% | -9.3% | 1676 | -6.3% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 1668 | -6.3% | +25.0% | 57% | -7.0% | -8.5% | 1676 | -6.3% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 4224 | -6.3% | -22.0% | 32% | -7.5% | -9.1% | 4251 | -6.4% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 1059 | -6.3% | -4.7% | 38% | -6.7% | -8.5% | 1067 | -6.5% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 1746 | -6.7% | -4.9% | 39% | -6.9% | -8.4% | 1763 | -6.7% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 4767 | -6.8% | -25.5% | 31% | -7.8% | -9.3% | 4796 | -6.8% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 1059 | -6.8% | -5.0% | 28% | -9.1% | -11.6% | 1067 | -7.1% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 1059 | -7.1% | -4.8% | 38% | -7.6% | -10.6% | 1067 | -7.3% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 1059 | -7.4% | -4.3% | 43% | -7.7% | -9.8% | 1067 | -7.5% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 1746 | -7.9% | -4.4% | 44% | -8.1% | -9.8% | 1763 | -8.0% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 1746 | -8.1% | -5.1% | 31% | -8.5% | -11.5% | 1763 | -8.2% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 1746 | -8.1% | -5.0% | 38% | -8.4% | -10.8% | 1763 | -8.2% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 1746 | -8.2% | -5.0% | 27% | -10.4% | -12.5% | 1763 | -8.4% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 4767 | -8.4% | -5.3% | 40% | -8.8% | -9.6% | 4796 | -8.4% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 4224 | -8.6% | -5.2% | 40% | -9.1% | -9.9% | 4251 | -8.5% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 4224 | -9.2% | -5.8% | 38% | -9.7% | -11.0% | 4251 | -9.2% |
| all+K | every checked coin | stop -50%, out at +60% | 4767 | -9.5% | -6.6% | 38% | -9.9% | -11.2% | 4796 | -9.5% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 4767 | -9.8% | -4.9% | 45% | -10.3% | -11.1% | 4796 | -9.8% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 4224 | -9.8% | -4.9% | 45% | -10.4% | -11.2% | 4251 | -9.8% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 1059 | -9.9% | -5.3% | 23% | -11.0% | -13.6% | 1067 | -10.0% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 1746 | -10.1% | -5.6% | 24% | -10.8% | -13.0% | 1763 | -10.2% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 1746 | -15.1% | -48.0% | 22% | -21.8% | -25.1% | 1763 | -15.4% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 1059 | -16.8% | -22.6% | 22% | -23.5% | -29.2% | 1067 | -17.1% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 914 | -20.4% | -79.4% | 21% | -34.6% | -39.9% | 1003 | -20.6% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 128380 | -8.6% | -5.0% | 4% | 128380 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 20024 | -18.2% | -18.3% | 7% | 20024 | -18.2% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 6747 | -28.8% | -55.8% | 23% | 6747 | -28.8% |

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

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
