# Evaluation results (2026-12-11)

LLM: openai/gpt-oss-120b | Top-k: 8 | minimum similarity: 0.6

## T1: explicit

**Question:** What is a bid cap?

**Generated answer:**

A bid cap is a manual bidding option that sets a maximum amount you’re willing to bid in every auction (specifically the Bid Per Estimated Action), capping the highest price you can pay per impression or action. It limits the bid amount but does not guarantee the cost reported after the auction.  

**Key points**  
- Caps the highest price you can bid in each auction, rather than letting Meta bid dynamically [3][5].  
- Sets a maximum value for the Bid Per Estimated Action (not per impression) [2].  
- Acts as a control across auctions to reach your audience, but the actual cost you pay may be lower and is reported separately [4][6][7].  
- Recommended only for advanced advertisers who can accurately predict conversion rates [5][3].  
- If you want to control average cost rather than a hard ceiling, a cost‑per‑result goal may be more appropriate [1].

**Cited sources:**

- [1] meta_03_bid_strategies.pdf, page 3 (About Bid Cap)
- [2] meta_03_bid_strategies.pdf, page 3 (About Bid Cap)
- [3] meta_03_bid_strategies.pdf, page 1 (About Meta Bid Strategies)
- [4] meta_03_bid_strategies.pdf, page 3 (Best Practices for Bid Cap)
- [5] meta_03_bid_strategies.pdf, page 2 (About Meta Bid Strategies)
- [6] meta_03_bid_strategies.pdf, page 3 (About Bid Cap)
- [7] meta_03_bid_strategies.pdf, page 4 (Best Practices for Bid Cap)

**Top-k chunks retrieved:**

| # | similarity | sent to the LLM | chunk id | source | page | article |
|---|---|---|---|---|---|---|
| 1 | 0.84 | yes | `meta_03_bid_strategies_p3_c4` | meta_03_bid_strategies.pdf | 3 | About Bid Cap |
| 2 | 0.84 | yes | `meta_03_bid_strategies_p3_c3` | meta_03_bid_strategies.pdf | 3 | About Bid Cap |
| 3 | 0.81 | yes | `meta_03_bid_strategies_p1_c4` | meta_03_bid_strategies.pdf | 1 | About Meta Bid Strategies |
| 4 | 0.76 | yes | `meta_03_bid_strategies_p3_c6` | meta_03_bid_strategies.pdf | 3 | Best Practices for Bid Cap |
| 5 | 0.76 | yes | `meta_03_bid_strategies_p2_c2` | meta_03_bid_strategies.pdf | 2 | About Meta Bid Strategies |
| 6 | 0.73 | yes | `meta_03_bid_strategies_p3_c5` | meta_03_bid_strategies.pdf | 3 | About Bid Cap |
| 7 | 0.71 | yes | `meta_03_bid_strategies_p4_c1` | meta_03_bid_strategies.pdf | 4 | Best Practices for Bid Cap |
| 8 | 0.68 | yes | `meta_03_bid_strategies_p1_c1` | meta_03_bid_strategies.pdf | 1 | About Meta Bid Strategies |

## T2: explicit

**Question:** How much can Meta overspend my daily budget?

**Generated answer:**

Meta can spend **up to 75 % more than your set daily budget** on any given day (i.e., up to 175 % of the budget). If you enable ad‑set budget sharing, the ceiling rises to **up to 210 % of the daily budget** [2][3][5].

**Key points**

- Daily spend will never exceed **1.75 × your daily budget** on a single day [2].
- With budget sharing, up to **20 % of the flexible daily budget** can be shared, allowing a total of **210 % of the daily budget** [3][5].
- Weekly spend is capped at **7 × your daily budget** (or 8 × if sharing) [2][5].
- When you change the budget mid‑week, Meta adds a **flexibility margin of up to 25 % of the daily budget** for the remainder of the week [6][7].

**Figures not found in the sources:** 8

**Cited sources:**

- [2] meta_04_budgets_scheduling.pdf, page 3 (About Daily Budgets)
- [3] meta_04_budgets_scheduling.pdf, page 3 (About Daily Budgets)
- [5] meta_04_budgets_scheduling.pdf, page 3 (About Daily Budgets)
- [6] meta_04_budgets_scheduling.pdf, page 7 (About Changing Your Daily Budget)
- [7] meta_04_budgets_scheduling.pdf, page 5 (About Daily Budgets)

**Top-k chunks retrieved:**

| # | similarity | sent to the LLM | chunk id | source | page | article |
|---|---|---|---|---|---|---|
| 1 | 0.82 | yes | `meta_04_budgets_scheduling_p3_c6` | meta_04_budgets_scheduling.pdf | 3 | About Daily Budgets |
| 2 | 0.81 | yes | `meta_04_budgets_scheduling_p3_c4` | meta_04_budgets_scheduling.pdf | 3 | About Daily Budgets |
| 3 | 0.80 | yes | `meta_04_budgets_scheduling_p3_c3` | meta_04_budgets_scheduling.pdf | 3 | About Daily Budgets |
| 4 | 0.80 | yes | `meta_04_budgets_scheduling_p6_c2` | meta_04_budgets_scheduling.pdf | 6 | About Daily Budgets |
| 5 | 0.79 | yes | `meta_04_budgets_scheduling_p3_c5` | meta_04_budgets_scheduling.pdf | 3 | About Daily Budgets |
| 6 | 0.78 | yes | `meta_04_budgets_scheduling_p7_c2` | meta_04_budgets_scheduling.pdf | 7 | About Changing Your Daily Budget |
| 7 | 0.77 | yes | `meta_04_budgets_scheduling_p5_c1` | meta_04_budgets_scheduling.pdf | 5 | About Daily Budgets |
| 8 | 0.77 | yes | `meta_04_budgets_scheduling_p7_c1` | meta_04_budgets_scheduling.pdf | 7 | About Changing Your Daily Budget |

## T3: multi-passage

**Question:** How much time from posting an ad to having the first purchase?

**Generated answer:**

The ad can start delivering only after Meta’s review (up to 24 hours), and you usually need to wait until the learning phase gathers about 50 optimization events—which often takes up to a week—to see stable results such as the first purchase.  

**Practical steps**

- **Create the ad and let it be reviewed** – it may take up to 24 hours before it can run [1].  
- **Allow the learning phase to complete** – the system typically exits learning after about 50 results in the week after the last significant edit [2][3].  
- **Monitor results** – check the “Results” and “Last significant edit” columns in Ads Manager to see when enough events have accumulated [8].  
- **If you’re using a ROAS goal**, aim for at least 50‑100 weekly conversions for the system to optimize efficiently [7].

**Not covered by my documents:** an exact, guaranteed timeframe from ad launch to the first purchase.

**Cited sources:**

- [1] meta_04_budgets_scheduling.pdf, page 8 (About Scheduling Ads)
- [2] meta_01_auction_delivery.pdf, page 5 (Troubleshoot Ad Performance: You're Not Receiving Enough Results)
- [3] meta_02_learning_performance_goals.pdf, page 1 (About the learning phase for ad sets in Meta Ads Manager)
- [7] meta_02_learning_performance_goals.pdf, page 6 (About ROAS goal)
- [8] meta_02_learning_performance_goals.pdf, page 1 (About the learning phase for ad sets in Meta Ads Manager)

**Top-k chunks retrieved:**

| # | similarity | sent to the LLM | chunk id | source | page | article |
|---|---|---|---|---|---|---|
| 1 | 0.74 | yes | `meta_04_budgets_scheduling_p8_c3` | meta_04_budgets_scheduling.pdf | 8 | About Scheduling Ads |
| 2 | 0.70 | yes | `meta_01_auction_delivery_p5_c4` | meta_01_auction_delivery.pdf | 5 | Troubleshoot Ad Performance: You're Not Receiving Enough Results |
| 3 | 0.69 | yes | `meta_02_learning_performance_goals_p1_c2` | meta_02_learning_performance_goals.pdf | 1 | About the learning phase for ad sets in Meta Ads Manager |
| 4 | 0.68 | yes | `meta_04_budgets_scheduling_p9_c1` | meta_04_budgets_scheduling.pdf | 9 | Schedule An Ad Set in Meta Ads Manager |
| 5 | 0.68 | yes | `meta_04_budgets_scheduling_p4_c4` | meta_04_budgets_scheduling.pdf | 4 | About Daily Budgets |
| 6 | 0.68 | yes | `meta_04_budgets_scheduling_p8_c4` | meta_04_budgets_scheduling.pdf | 8 | About Scheduling Ads |
| 7 | 0.67 | yes | `meta_02_learning_performance_goals_p6_c3` | meta_02_learning_performance_goals.pdf | 6 | About ROAS goal |
| 8 | 0.67 | yes | `meta_02_learning_performance_goals_p1_c3` | meta_02_learning_performance_goals.pdf | 1 | About the learning phase for ad sets in Meta Ads Manager |

## T4: reformulation

**Question:** Can Facebook spend more money than what I set per day?

**Generated answer:**

Yes – Meta can exceed the exact daily amount you set.

- On a day with strong inventory, Meta may spend **up to 75 % over your daily budget** [6][7].  
- If you enable **ad‑set budget sharing**, an additional up to 20 % can be pooled from other sets, allowing **as much as 210 % of the daily budget** to be spent [6][7].  
- When you change the budget mid‑day, the new **spending limit for the rest of the day** is also **75 % higher than the highest daily budget in effect** [2][8].  
- If spend ever exceeds **daily budget × 1.75**, Meta may consider a refund at the campaign or ad‑set level [3].

So while the platform aims to stay near your target, it is designed to overspend within these defined limits to capture better opportunities.

**Cited sources:**

- [2] meta_04_budgets_scheduling.pdf, page 5 (About Daily Budgets)
- [3] meta_04_budgets_scheduling.pdf, page 6 (About Daily Budgets)
- [6] meta_04_budgets_scheduling.pdf, page 3 (About Daily Budgets)
- [7] meta_04_budgets_scheduling.pdf, page 3 (About Daily Budgets)
- [8] meta_04_budgets_scheduling.pdf, page 7 (About Changing Your Daily Budget)

**Top-k chunks retrieved:**

| # | similarity | sent to the LLM | chunk id | source | page | article |
|---|---|---|---|---|---|---|
| 1 | 0.74 | yes | `meta_04_budgets_scheduling_p4_c1` | meta_04_budgets_scheduling.pdf | 4 | About Daily Budgets |
| 2 | 0.72 | yes | `meta_04_budgets_scheduling_p5_c4` | meta_04_budgets_scheduling.pdf | 5 | About Daily Budgets |
| 3 | 0.70 | yes | `meta_04_budgets_scheduling_p6_c2` | meta_04_budgets_scheduling.pdf | 6 | About Daily Budgets |
| 4 | 0.70 | yes | `meta_04_budgets_scheduling_p5_c1` | meta_04_budgets_scheduling.pdf | 5 | About Daily Budgets |
| 5 | 0.69 | yes | `meta_04_budgets_scheduling_p4_c2` | meta_04_budgets_scheduling.pdf | 4 | About Daily Budgets |
| 6 | 0.69 | yes | `meta_04_budgets_scheduling_p3_c3` | meta_04_budgets_scheduling.pdf | 3 | About Daily Budgets |
| 7 | 0.69 | yes | `meta_04_budgets_scheduling_p3_c5` | meta_04_budgets_scheduling.pdf | 3 | About Daily Budgets |
| 8 | 0.68 | yes | `meta_04_budgets_scheduling_p7_c1` | meta_04_budgets_scheduling.pdf | 7 | About Changing Your Daily Budget |

## T5: not in the corpus

**Question:** How much does a Google Ads click cost?

**Generated answer:**

I don't have enough information in my documents to answer this question.

**Cited sources:**

- none

**Top-k chunks retrieved:**

| # | similarity | sent to the LLM | chunk id | source | page | article |
|---|---|---|---|---|---|---|
| 1 | 0.68 | yes | `meta_02_learning_performance_goals_p5_c5` | meta_02_learning_performance_goals.pdf | 5 | About Performance Goals |
| 2 | 0.65 | yes | `meta_02_learning_performance_goals_p5_c3` | meta_02_learning_performance_goals.pdf | 5 | About Performance Goals |
| 3 | 0.64 | yes | `meta_02_learning_performance_goals_p3_c5` | meta_02_learning_performance_goals.pdf | 3 | About Performance Goals |
| 4 | 0.63 | yes | `meta_03_bid_strategies_p4_c4` | meta_03_bid_strategies.pdf | 4 | About cost per result goal |
| 5 | 0.63 | yes | `meta_02_learning_performance_goals_p3_c4` | meta_02_learning_performance_goals.pdf | 3 | About Performance Goals |
| 6 | 0.63 | yes | `meta_02_learning_performance_goals_p4_c2` | meta_02_learning_performance_goals.pdf | 4 | About Performance Goals |
| 7 | 0.62 | yes | `meta_02_learning_performance_goals_p5_c2` | meta_02_learning_performance_goals.pdf | 5 | About Performance Goals |
| 8 | 0.62 | yes | `meta_01_auction_delivery_p2_c3` | meta_01_auction_delivery.pdf | 2 | About ad relevance diagnostics |
