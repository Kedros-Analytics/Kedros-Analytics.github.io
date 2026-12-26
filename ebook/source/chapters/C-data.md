# Appendix C. What to export for each analysis

One row per item in the second column. "Useful extra" is not required for a first round, but start recording it if you do not already.

| Analysis | One row per… | Columns you need | How much history | Useful extra |
|---|---|---|---|---|
| Lead value | Lead | Source, date, became opportunity, became customer, value | 6 to 12 months | Response time, cost per channel |
| Customer groups | Customer | First and last purchase, number of purchases, total spent | All | Channel, region |
| Customers leaving | Customer | First and last order, number of orders, total spent | All | Account owner, reason lost |
| Product pairs | Product on a receipt | Receipt number, product, quantity | 3 to 6 months | Shop, time |
| Product profit | Product | Units, price, cost, return rate, handling minutes, space | 12 months | Highest realistic demand |
| Prices | Product and week | Price *charged*, units, unit cost, on promotion or not | 2 years | Competitor price, out of stock or not |
| Promotion test | Person contacted | Group, date, bought or not, amount | The test period | Margin on the order |
| Demand forecast | Product and week | Units sold | 2 to 3 years | Promotion weeks, out-of-stock weeks |
| Reorder levels | Product | Yearly demand, variability, delivery time, cost, stock | 12 months | Minimum order, reliability of supplier |
| Money in stock | Product group or unit | Sales, cost of goods, stock, receivables, payables at start and end | 12 months | Storage cost, estimated cost of stockouts |
| OTIF | Order line | Product, site, carrier, quantity ordered, shipped, delivered; dates promised, shipped, delivered | 6 to 12 months | Reason for failure |
| Supplier scorecard | Supplier and category | Price, average and variability of delivery time, defect rate, volume | 12 to 24 months | Past interruptions, payment terms |
| Roster | Receipt | Time, type, duration | 6 months | Current roster by hour |
| Job order | Job | Hours, earliest start, due date, value | 4 weeks or more | Set-up time, machine needed |
| Quality | Measured unit | Time, value, machine | 20 groups of 5 or more | Operator, material batch |
| Routes and depot | Delivery stop | Location, load, time at the door | A typical day and a peak day | Delivery windows |
| Cash risk | Recurring receipt or payment | Amount, variation, day, usual delay | 12 months to estimate from | One-off items ahead |
| Receivables | Invoice | Customer, invoice date, due date, amount, date paid | 24 months | Disputed or not |
| Expenses | Ledger line | Date, supplier, amount, reference, approver, category | The current year | Purchase order number |
| Investments | Proposal | Amount, life, yearly cash flows, resale value, rate | The current round | Most important assumption |

## How to ask for an export

A message to your IT person or software provider can be this short:

> Please export all invoices from 1 January last year until today, one row per invoice, as a CSV or Excel file, with: customer number, invoice number, invoice date, due date, amount without tax, and date paid (empty if open). Please include credit notes, marked as such. No customer names are needed. Could this file also be created automatically every night?

Ask for numbers and not names where you can. Ask the last question every time. Often the answer is yes.

## How to ask an AI assistant for the checks

You do not have to show it your data. Describe the columns:

> I have a CSV file with the columns customer_id, invoice_id, invoice_date, due_date, amount and paid_date. Write a Python program that reads it and checks each row: required fields are filled; dates are valid; due_date and paid_date are not before invoice_date; amount is above zero; invoice_id is unique, also when dashes, spaces and capitals are ignored. Write valid rows to one file. Write rejected rows to another, with the reason. Print a summary. Then write tests with a few rows for each rule, including an open invoice without a paid_date.

Read the program, or have someone read it. Run the tests. Then run it on your file, on your own computer, and read the rejected rows.
