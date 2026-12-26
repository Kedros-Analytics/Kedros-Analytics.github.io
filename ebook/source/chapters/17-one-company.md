# One company, one chain, one page

So far each decision has had its own chapter. In your company they are not separate. They are links in a chain, and a problem that starts at one end tends to be noticed at the other, by someone who cannot do anything about it.

## Follow one late pallet

A supplier begins to deliver a few days late. Not dramatically. The purchasing manager notices and is annoyed, and orders a little earlier next time.

Three weeks later, a popular product runs out. Two customers receive incomplete orders. One complains and the other does not. The one who complained also decides not to pay the invoice until the missing items arrive, which is reasonable. The bookkeeper sees an overdue invoice and sends a reminder, which is irritating. The customer's next order goes to a competitor.

At the end of the quarter, the owner looks at the bank balance and wonders why it is lower than expected, in a quarter with good sales. The conclusion is that customers have become slow to pay, and that somebody should chase them.

Everyone in this story did their job. Each saw their own part. The cause was a supplier, and the symptom was cash.

![How a problem travels through a company.](fig:chain)

## Leading and lagging

This gives us the most practical distinction in performance measurement. **Lagging** measures tell you how things turned out: sales, profit, the bank balance. **Leading** measures move first. Sales and the bank balance are the last numbers to move. By the time they do, the cause has usually been visible for weeks in a number nobody was watching.

In my dashboard demo, a distributor has two years of weekly data on twelve measures, with a story like the one above hidden in it. Supplier deliveries started slipping at the beginning of October and crossed their limit by the end of the month. Deliveries to customers broke only in the middle of November, **three weeks later**. On the cash side, overdue invoices jumped **five weeks before** the average collection time crossed its limit. Last of all came the number that owners worry about: the weeks of cash remaining fell from 10.5 to 7.3.

Three to five weeks of warning. In a small company that is enough time to call another supplier, warn the customers and arrange the credit line. Without it, you do the same things later, under pressure and at a higher price.

## Twelve numbers on one page

Most companies have either two numbers, sales and the bank balance, or a forty-tab spreadsheet that nobody opens. I recommend twelve measures on a single page: one to three per area, with at least four of them leading.

| Area | Leading | Lagging |
|---|---|---|
| **Customers** | Revenue at risk | Sales |
| **Products** | Share of sales made at a discount | Gross margin |
| **Stock** | Forecast accuracy | Days of stock |
| **Delivery** | Supplier on-time rate | On time and in full |
| **Operations** | Load of the next four weeks | |
| **Cash** | Overdue share of receivables | Collection time, weeks of cash |

It is a starting point. Replace what does not fit, and keep the total at twelve. Whatever does not fit on one page will not be read.

For every measure, prepare three things:

**A target from your own history.** The demo uses the best quarter of last year's weeks as its target. You have reached it before, so it is possible. A round number from a conference is neither yours nor credible. If last year was poor, set the bar higher.

**Limits that separate signal from noise,** as in Chapter 8. Then a color means something:

- **Green:** on target, or improving.
- **Amber:** off target, but within normal movement. Watch. Do not act.
- **Red:** a real change for the worse. Act.

**An action, written in advance.** What will we do when this turns red, and who? Write it now, calmly, while nothing is red. In the week it happens, you will be glad not to have to invent it.

In the demo, on the last week, six of the twelve are red, two amber and four green. That looks like a company in trouble everywhere. Read with the chain in mind, it is two problems: suppliers leading to deliveries, and overdue invoices leading to cash. Six meetings become two. One of the green ones is also worth a question. Gross margin had been above its average for eight weeks in a row, which is a real improvement and not luck. Find out what changed, and keep doing it.

## Fifteen minutes on Monday

The page is only useful with a routine attached to it. The routine can be very short.

1. **Red tiles first.** For each, what does the prepared action say, and who starts it today? If a tile was red last week as well, did the action happen?
2. **Follow the chain.** Is this red a cause or a consequence? Look one step back.
3. **Amber: read aloud, no discussion.** This is the hardest rule to follow and the one that saves the most time.
4. **Green that is really improving.** One sentence on why.
5. **Stop.** Problems that need more than two minutes get their own meeting with only the people involved.

What makes this work is what it *excludes*. Nobody explains normal variation. Nobody presents slides. Nobody is asked why sales were 3% lower than last week.

## What the chain says about systems

Look again at the story of the late pallet. To see it as one story, you need supplier receipts, stock, customer deliveries, invoices and payments, for the same products and the same customers, on the same timeline. Each of these exists. They live in different places, with different codes for the same customer.

A person can bring them together once. I would encourage you to do it, on paper, for one real case from last quarter. It is an excellent exercise for a management team. To see it every Monday, you need the data to come together without anyone's help.

That is the subject of Part Four. Before that, a summary of what we have seen, because it will also be the list of what the system has to be able to do.

| Decision | Rhythm | Chapter | Main data |
|---|---|---|---|
| Where to spend on marketing | Monthly | 9 | Leads, sources, customers |
| Which customers to call | Weekly | 9 | Orders per customer |
| What to bundle and place together | Quarterly | 10 | Receipts |
| Which products to grow or drop | Yearly | 10 | Sales, returns, handling, space |
| Prices and promotions | Quarterly | 11 | Prices charged, units, costs |
| What and when to reorder | Weekly | 12 | Sales, stock, delivery times |
| Where money sits in stock | Quarterly | 12 | Stock, payables, receivables |
| Carriers and causes of failure | Monthly | 13 | Order lines, deliveries |
| Suppliers | Twice a year | 13 | Receipts, defects, prices |
| Rosters | Monthly | 14 | Till times, current roster |
| Job order and load | Daily, weekly | 14 | Jobs, hours, due dates |
| Cash buffer | Monthly | 15 | Planned receipts and payments |
| Collections | Weekly | 15 | Invoices, payments |
| Expense review | Monthly | 15 | Ledger |
| Investments | Yearly | 16 | Proposals |

Fifteen decisions. Now read the last column on its own. There are only a handful of basic tables behind all of them: customers, products, suppliers, orders, deliveries, invoices, payments, stock. **You do not need fifteen systems to support fifteen decisions. You need one good set of those tables.** That is the case for a data warehouse, in a sentence.

!!! keep "To take away"
    - Problems travel. The place where you notice one is rarely the place where it started.
    - Watch leading measures. In the demo they gave three to five weeks of warning.
    - Twelve measures, one page, each with a target, limits and a prepared action.
    - Fifteen decisions rest on about eight basic tables.

*Go deeper:* the [KPI dashboard demo](https://github.com/MattProtopapas/kpi-dashboard-for-smes) and the [finance examples](https://kedrosanalytics.com/finance.html)
