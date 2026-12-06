# Strategy lab

Updated 2026-12-06 01:26 UTC. Paper only: nothing is bought. Rules frozen since 2026-12-02T22:00:00Z; "forward" = coins checked after that (the rule never saw them). 1890 checked coins scored (1861 forward), 64738 brand-new launches. Smart wallets known: 890.

Read it with care: with 56 rules, the best one beats the rest by luck alone. A rule is worth real money only if its forward mean stays above zero over 100+ coins AND its "low" (mean minus 2 standard errors) is above zero AND it still wins without its 3 best coins.

| Rule | Entry | Exit | Forward n | Mean | Median | Wins | No top 3 | Low | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|---|---|---|
| smart+buyers8 | a smart wallet bought in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 384 | +4.8% | -8.5% | 43% | -1.9% | -6.8% | 384 | +4.8% |
| smart+s50t100 | a smart wallet bought in the 15 s before entry | stop -50%, out at 2x | 384 | +0.1% | -37.0% | 42% | -1.4% | -8.3% | 384 | +0.1% |
| smart+trail25 | a smart wallet bought in the 15 s before entry | trail 25% from the top, stop -50% | 384 | -1.4% | -11.6% | 34% | -4.3% | -9.0% | 384 | -1.4% |
| smart+s35t30 | a smart wallet bought in the 15 s before entry | stop -35%, out at +30% | 384 | -1.8% | +25.0% | 65% | -2.3% | -5.9% | 384 | -1.8% |
| m2+buyers8 | M2: 15+ buyers, net SOL in, price not down 10%+ | out when <8 buyers in 60 s, stop -50% | 315 | -2.5% | -25.9% | 40% | -10.2% | -15.6% | 404 | -4.0% |
| m2+K | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at +60% | 315 | -2.5% | +48.1% | 53% | -3.2% | -9.5% | 404 | -0.9% |
| smart+K | a smart wallet bought in the 15 s before entry | stop -50%, out at +60% | 384 | -2.6% | +55.0% | 52% | -3.2% | -9.0% | 384 | -2.6% |
| m2+s50t100 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -50%, out at 2x | 315 | -2.7% | -43.7% | 42% | -3.8% | -11.7% | 404 | -3.3% |
| m2+trail25 | M2: 15+ buyers, net SOL in, price not down 10%+ | trail 25% from the top, stop -50% | 315 | -2.7% | -13.6% | 32% | -9.0% | -13.7% | 404 | -7.6% |
| smart+s20t30 | a smart wallet bought in the 15 s before entry | stop -20%, out at +30% | 384 | -3.0% | +25.0% | 56% | -3.5% | -6.9% | 384 | -3.0% |
| busy+buyers8 | 15+ different buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 656 | -3.0% | -31.5% | 37% | -8.4% | -13.1% | 664 | -3.0% |
| all+buyers8 | every checked coin | out when <8 buyers in 60 s, stop -50% | 1861 | -3.1% | -8.3% | 27% | -5.7% | -8.4% | 1890 | -2.9% |
| busy+s50t100 | 15+ different buyers in the 15 s before entry | stop -50%, out at 2x | 656 | -3.2% | -43.3% | 42% | -4.1% | -9.5% | 664 | -3.4% |
| m2+s35t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -35%, out at +30% | 315 | -3.2% | +25.0% | 63% | -3.6% | -7.8% | 404 | -2.9% |
| busy+K | 15+ different buyers in the 15 s before entry | stop -50%, out at +60% | 656 | -3.3% | +19.2% | 52% | -3.8% | -8.2% | 664 | -3.4% |
| flow+buyers8 | net SOL in and 5+ buyers in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 648 | -3.5% | -13.1% | 37% | -7.6% | -11.7% | 656 | -3.7% |
| flow+s20t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -20%, out at +30% | 648 | -3.8% | +0.2% | 50% | -5.5% | -7.6% | 656 | -3.9% |
| m2+s20t30 | M2: 15+ buyers, net SOL in, price not down 10%+ | stop -20%, out at +30% | 315 | -3.9% | +25.0% | 53% | -4.5% | -8.1% | 404 | -3.0% |
| flow+s35t30 | net SOL in and 5+ buyers in the 15 s before entry | stop -35%, out at +30% | 648 | -4.4% | +25.0% | 59% | -6.2% | -8.5% | 656 | -4.5% |
| notdump+buyers8 | price not down 10%+ in the 15 s before entry | out when <8 buyers in 60 s, stop -50% | 1638 | -4.5% | -7.1% | 28% | -6.5% | -9.2% | 1665 | -4.4% |
| busy+s20t30 | 15+ different buyers in the 15 s before entry | stop -20%, out at +30% | 656 | -4.5% | +23.9% | 52% | -4.9% | -7.4% | 664 | -4.7% |
| busy+s35t30 | 15+ different buyers in the 15 s before entry | stop -35%, out at +30% | 656 | -4.7% | +25.0% | 61% | -5.1% | -8.0% | 664 | -4.9% |
| swapflow+s20t30 | PumpSwap + net SOL in | stop -20%, out at +30% | 455 | -5.0% | -4.5% | 41% | -5.9% | -8.6% | 463 | -5.4% |
| flow+K | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at +60% | 648 | -5.1% | -0.8% | 50% | -5.9% | -10.1% | 656 | -5.2% |
| swapflow+K | PumpSwap + net SOL in | stop -50%, out at +60% | 455 | -5.4% | -4.8% | 40% | -6.3% | -10.9% | 463 | -5.7% |
| flow+s50t100 | net SOL in and 5+ buyers in the 15 s before entry | stop -50%, out at 2x | 648 | -6.3% | -46.9% | 39% | -7.1% | -12.5% | 656 | -6.5% |
| all+trail25 | every checked coin | trail 25% from the top, stop -50% | 1861 | -6.5% | -14.6% | 24% | -8.6% | -10.6% | 1890 | -6.3% |
| swap+s20t30 | already migrated (PumpSwap) | stop -20%, out at +30% | 748 | -6.5% | -4.8% | 40% | -7.0% | -9.2% | 765 | -6.6% |
| flow+trail25 | net SOL in and 5+ buyers in the 15 s before entry | trail 25% from the top, stop -50% | 648 | -6.6% | -15.2% | 29% | -10.5% | -13.5% | 656 | -6.9% |
| swapflow+s35t30 | PumpSwap + net SOL in | stop -35%, out at +30% | 455 | -6.7% | -3.7% | 46% | -7.5% | -10.7% | 463 | -7.0% |
| busy+trail25 | 15+ different buyers in the 15 s before entry | trail 25% from the top, stop -50% | 656 | -7.1% | -13.8% | 30% | -10.4% | -13.6% | 664 | -7.6% |
| notdump+trail25 | price not down 10%+ in the 15 s before entry | trail 25% from the top, stop -50% | 1638 | -7.4% | -13.9% | 23% | -9.5% | -11.6% | 1665 | -7.5% |
| swap+K | already migrated (PumpSwap) | stop -50%, out at +60% | 748 | -7.5% | -4.9% | 39% | -8.2% | -11.8% | 765 | -7.8% |
| busy+hold | 15+ different buyers in the 15 s before entry | hold 55 min | 656 | -7.7% | -87.3% | 23% | -26.5% | -34.0% | 664 | -8.2% |
| notdump+s20t30 | price not down 10%+ in the 15 s before entry | stop -20%, out at +30% | 1638 | -8.0% | -5.3% | 39% | -9.4% | -10.4% | 1665 | -8.0% |
| swapflow+s50t100 | PumpSwap + net SOL in | stop -50%, out at 2x | 455 | -8.1% | -5.1% | 32% | -9.3% | -15.0% | 463 | -8.6% |
| swap+s35t30 | already migrated (PumpSwap) | stop -35%, out at +30% | 748 | -8.2% | -4.2% | 46% | -8.7% | -11.3% | 765 | -8.4% |
| all+s20t30 | every checked coin | stop -20%, out at +30% | 1861 | -8.3% | -5.6% | 38% | -9.5% | -10.4% | 1890 | -8.2% |
| swap+s50t100 | already migrated (PumpSwap) | stop -50%, out at 2x | 748 | -8.3% | -5.3% | 32% | -9.5% | -13.8% | 765 | -8.7% |
| notdump+s50t100 | price not down 10%+ in the 15 s before entry | stop -50%, out at 2x | 1638 | -8.5% | -24.5% | 31% | -9.6% | -12.2% | 1665 | -8.6% |
| all+s50t100 | every checked coin | stop -50%, out at 2x | 1861 | -8.9% | -27.9% | 30% | -9.9% | -12.3% | 1890 | -8.9% |
| notdump+K | price not down 10%+ in the 15 s before entry | stop -50%, out at +60% | 1638 | -8.9% | -5.7% | 38% | -10.1% | -12.0% | 1665 | -9.0% |
| notdump+s35t30 | price not down 10%+ in the 15 s before entry | stop -35%, out at +30% | 1638 | -9.2% | -4.9% | 45% | -10.6% | -11.8% | 1665 | -9.2% |
| all+s35t30 | every checked coin | stop -35%, out at +30% | 1861 | -9.6% | -5.0% | 45% | -10.8% | -11.9% | 1890 | -9.5% |
| all+K | every checked coin | stop -50%, out at +60% | 1861 | -9.6% | -6.7% | 38% | -10.6% | -12.5% | 1890 | -9.7% |
| notdump+hold | price not down 10%+ in the 15 s before entry | hold 55 min | 1638 | -9.7% | -56.0% | 19% | -19.4% | -23.6% | 1665 | -10.3% |
| swap+hold | already migrated (PumpSwap) | hold 55 min | 748 | -10.5% | -68.3% | 22% | -24.6% | -30.9% | 765 | -11.3% |
| swap+trail25 | already migrated (PumpSwap) | trail 25% from the top, stop -50% | 748 | -10.5% | -5.9% | 24% | -11.9% | -14.6% | 765 | -10.8% |
| swapflow+trail25 | PumpSwap + net SOL in | trail 25% from the top, stop -50% | 455 | -10.9% | -5.3% | 24% | -12.7% | -15.8% | 463 | -11.2% |
| all+hold | every checked coin | hold 55 min | 1861 | -11.2% | -56.3% | 19% | -19.8% | -23.7% | 1890 | -11.6% |
| smart+hold | a smart wallet bought in the 15 s before entry | hold 55 min | 384 | -11.2% | -74.9% | 24% | -27.6% | -35.4% | 384 | -11.2% |
| swapflow+buyers8 | PumpSwap + net SOL in | out when <8 buyers in 60 s, stop -50% | 455 | -12.0% | -5.0% | 29% | -16.2% | -19.5% | 463 | -12.6% |
| swap+buyers8 | already migrated (PumpSwap) | out when <8 buyers in 60 s, stop -50% | 748 | -12.2% | -5.4% | 27% | -16.2% | -18.8% | 765 | -12.4% |
| m2+hold | M2: 15+ buyers, net SOL in, price not down 10%+ | hold 55 min | 315 | -15.8% | -86.2% | 21% | -50.2% | -59.5% | 404 | -17.2% |
| swapflow+hold | PumpSwap + net SOL in | hold 55 min | 455 | -18.8% | -58.5% | 20% | -33.3% | -44.9% | 463 | -19.5% |
| flow+hold | net SOL in and 5+ buyers in the 15 s before entry | hold 55 min | 648 | -21.7% | -79.0% | 20% | -38.4% | -44.2% | 656 | -22.2% |

## Brand-new launches (bought 60 s after birth)

| Rule | Entry | Forward n | Mean | Median | Wins | All-time n | All-time mean |
|---|---|---|---|---|---|---|---|
| nb_all | every launch, buy at 60 s | 60857 | -8.6% | -5.0% | 4% | 64738 | -8.6% |
| nb_1_15 | launch with 1-15 SOL in the curve at 60 s | 9311 | -17.6% | -17.9% | 7% | 9859 | -17.6% |
| nb_15_85 | launch with 15-85 SOL in the curve at 60 s (big early buys) | 3283 | -29.8% | -55.6% | 21% | 3587 | -29.1% |

## Reality check: paper M2 vs the lab

218 paper M2 trades on coins the lab also scored, same entry (within 30 s): paper got -5.9% per trade, the lab's K simulation -9.4%. The lab is too rosy if its number is much higher. Below: the paper trades' real results, split by the lab's entry filters.

| Filter | Paper trades | Mean | Median | Wins |
|---|---|---|---|---|
| all | 218 | -5.9% | -52.7% | 45% |
| flow | 209 | -6.2% | -52.7% | 45% |
| busy | 217 | -5.6% | -52.7% | 46% |
| swap | 137 | +2.3% | +55.8% | 53% |
| swapflow | 132 | +3.0% | +55.8% | 53% |
| notdump | 217 | -6.1% | -52.7% | 45% |
| m2 | 208 | -6.0% | -52.7% | 45% |
| smart | 96 | -3.6% | -52.7% | 49% |

Made by lab.py (.github/workflows/lab.yml, every 2 hours).
