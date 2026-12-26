# Appendix B. A catalog of measures

These are the measures used in this book, with a plain formula. Your own definitions may differ. What matters is that you write them down and that everyone uses the same ones. "Leading" measures tend to move first, and "lagging" measures confirm.

## Customers and marketing

| Measure | How to calculate it | Type |
|---|---|---|
| Conversion rate | Customers won ÷ leads received | Leading |
| Cost per lead | Channel spending ÷ leads from that channel | Leading |
| Customer lifetime value | Yearly contribution per customer × expected years as a customer | Lagging |
| Value per lead | Total lifetime value of customers won ÷ all leads | Leading |
| Overdue ratio | Days since last order ÷ usual days between orders | Leading |
| Revenue at risk | Probability of leaving × yearly value | Leading |
| Contribution per person contacted | (Revenue − variable costs − discount) ÷ everyone in the group, buyers or not | Lagging |

## Products and prices

| Measure | How to calculate it | Type |
|---|---|---|
| Contribution per unit | Net price after returns − cost of goods − handling | Lagging |
| Margin per unit of space | (Contribution − handling overhead) ÷ space per unit | Lagging |
| Break-even volume | Overhead carried by the product ÷ contribution per unit | Leading |
| Extra volume needed for a discount | Old unit margin ÷ new unit margin − 1 | Leading |
| Price elasticity | % change in volume ÷ % change in price | Leading |
| Lift | Confidence of the pair ÷ share of baskets with the second product | Leading |

## Stock

| Measure | How to calculate it | Type |
|---|---|---|
| Forecast error (MAPE) | Average of the absolute % errors | Leading |
| Forecast bias | Average of (forecast − actual) ÷ average actual sales | Leading |
| Safety stock | Service factor × forecast error × √ delivery time | Setting |
| Reorder point | Expected sales during delivery time + safety stock | Setting |
| Days of stock | Average stock ÷ cost of goods per day | Lagging |
| Cash conversion cycle | Days of stock + days receivable − days payable | Lagging |

For safety stock, use the same time unit in both places, for example the weekly forecast error and the delivery time in weeks. The service factor is about 1.64 for 95% and 2.33 for 99%.

## Deliveries and suppliers

| Measure | How to calculate it | Type |
|---|---|---|
| OTIF | Order lines on time and complete ÷ all order lines | Lagging |
| On-time shipping | Lines shipped by the planned date ÷ all lines | Leading |
| Supplier on-time rate | Deliveries received on time ÷ all deliveries | Leading |
| Variability of delivery time | Standard deviation ÷ average delivery time | Leading |
| Effective unit cost | Price × (1 + defect rate × cost of a defect as a multiple of price) | Lagging |

## Capacity and quality

| Measure | How to calculate it | Type |
|---|---|---|
| Workload | Arrivals per hour × service time in hours | Leading |
| Utilization | Workload ÷ people or machines available | Leading |
| Weekly load | Hours of work released ÷ hours available | Leading |
| Total lateness | Sum of hours or days past the due date | Lagging |
| Control limits | Average ± 3 standard deviations, from a normal period | Setting |
| Process capability (Cpk) | Distance from the average to the nearest tolerance limit ÷ 3 standard deviations | Leading |

## Cash and investment

| Measure | How to calculate it | Type |
|---|---|---|
| DSO | Receivables ÷ credit sales in the period × days in the period | Lagging |
| Best-possible DSO | The same, counting only invoices not yet due | Setting |
| Days of lateness | DSO − best-possible DSO | Lagging |
| Overdue share | Overdue receivables ÷ all receivables | Leading |
| Weeks of cash | Cash ÷ average net weekly outflow, or simulate as in Chapter 15 | Lagging |
| Net present value | Sum of yearly cash flows ÷ (1 + rate)^year − investment | Leading |

!!! note "Do not track them all"
    There are more than thirty measures here. Your page has room for twelve. The rest are for diagnosis, when one of the twelve turns red.
