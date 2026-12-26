# Appendix D. The demos, and further reading

Each example in Part Three has a full write-up on my blog, with worked numbers and the limits of the method. Nearly all have an open-source demo as well: a small Python project that generates sample data, checks it, runs the analysis and writes an Excel workbook. The demos are for learning. They are not production systems, and each repository has a disclaimer that you should read.

## How to use a demo

1. Open the repository, click the green **Code** button, and choose **Download ZIP**. You do not need to know Git.
2. Unzip it into a folder.
3. Ask an AI coding assistant to set up a Python environment and install what is listed in `requirements.txt`, or follow the README.
4. Run it with the sample data, and compare the result with the blog post.
5. Then replace the sample file with your own, with the same columns.

## By chapter

| Chapter | Topic | Demo on GitHub (github.com/MattProtopapas/…) |
|---|---|---|
| 9 | Lead conversion and value | [Leads-Valuation](https://github.com/MattProtopapas/Leads-Valuation) |
| 9 | Customer segmentation | [customer-segmentation-profiling](https://github.com/MattProtopapas/customer-segmentation-profiling) |
| 9 | Churn and win-back | [Churn-prediction-for-smes](https://github.com/MattProtopapas/Churn-prediction-for-smes) |
| 10 | Market basket analysis | [Market-Basket-Analysis-Demo](https://github.com/MattProtopapas/Market-Basket-Analysis-Demo) |
| 10 | Product profitability | [product-profitability-for-smes](https://github.com/MattProtopapas/product-profitability-for-smes) |
| 11 | Pricing | [pricing-for-smes](https://github.com/MattProtopapas/pricing-for-smes) |
| 11 | A/B testing | [ab-testing-promos-for-smes](https://github.com/MattProtopapas/ab-testing-promos-for-smes) |
| 12 | Demand forecasting | [simple-demand-forecasting](https://github.com/MattProtopapas/simple-demand-forecasting) |
| 12 | Inventory control | [Inventory-Control-Demo](https://github.com/MattProtopapas/Inventory-Control-Demo) |
| 12 | Working capital in inventory | [Inventories-Finance-Demo](https://github.com/MattProtopapas/Inventories-Finance-Demo) |
| 13 | OTIF and logistics partners | [OTIF-3PL-Demo](https://github.com/MattProtopapas/OTIF-3PL-Demo) |
| 13 | Supplier scorecards | [supplier-risk-analysis](https://github.com/MattProtopapas/supplier-risk-analysis) |
| 14 | Staffing | [staffing-for-smes](https://github.com/MattProtopapas/staffing-for-smes) |
| 14 | Scheduling and capacity | [Scheduling-capacity-planning](https://github.com/MattProtopapas/Scheduling-capacity-planning) |
| 14 | Quality control | [lean-six-sigma-demo](https://github.com/MattProtopapas/lean-six-sigma-demo) |
| 14 | Depots and routes | [Location-routing-optimization](https://github.com/MattProtopapas/Location-routing-optimization) |
| 15 | Cash-flow risk | [break-even-analysis](https://github.com/MattProtopapas/break-even-analysis) |
| 15 | Receivables | [receivables-collection-for-smes](https://github.com/MattProtopapas/receivables-collection-for-smes) |
| 15 | Expense anomalies | [expense-anomaly-detection-for-smes](https://github.com/MattProtopapas/expense-anomaly-detection-for-smes) |
| 16 | Capital budgeting | [capital-budgeting](https://github.com/MattProtopapas/capital-budgeting) |
| 16 | Portfolio optimization | [Markowitz-Portfolio-Optimization-Demo](https://github.com/MattProtopapas/Markowitz-Portfolio-Optimization-Demo) |
| 17 | One-page KPI dashboard | [kpi-dashboard-for-smes](https://github.com/MattProtopapas/kpi-dashboard-for-smes) |

The blog is at [mattprotopapas.github.io](https://mattprotopapas.github.io/). Slides for most topics are on the [Operations](https://kedrosanalytics.com/operations.html), [Finance](https://kedrosanalytics.com/finance.html) and [Marketing](https://kedrosanalytics.com/marketing.html) pages of [kedrosanalytics.com](https://kedrosanalytics.com/).

## Further reading

The methods in this book are well established. If you want to go to the source:

- R. Brealey and S. Myers, *Principles of Corporate Finance*. The standard text on investment decisions and net present value (Chapter 16).
- S. Ross, R. Westerfield and J. Jaffe, *Corporate Finance*. See the part on short-term finance for the cash cycle and the balance between carrying and shortage costs (Chapter 12).
- DAMA International, *DAMA-DMBOK: Data Management Body of Knowledge*. A reference on data ownership, quality and architecture (Chapters 7 and 19).
- H. Markowitz, "Portfolio Selection," 1952. The origin of portfolio optimization (Chapter 16).
- M. Nigrini's work on Benford's law in accounting, the source of the thresholds used in the expense demo (Chapter 15).
