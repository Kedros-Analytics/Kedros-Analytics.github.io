# Cash: enough, on time, and well spent

Companies rarely fail because they are unprofitable. They fail because they run out of cash on a Tuesday. A profitable company with slow customers can be unable to pay its salaries, and the profit and loss account will not have warned it.

Three questions cover most of the risk. Will we have enough? Why does it arrive so late? And is any of it leaving when it shouldn't?

## How low will the balance go?

!!! decision "The decision"
    How much cash to keep, or what credit line to arrange, looking 90 days ahead, every month.

A small company has €45,000 in the bank. Its spreadsheet forecast says that it will take in €242,865 over the next 90 days and pay out €261,545, and end the quarter with about €26,300. The owner wants never to go below €10,000. The forecast looks safe.

The forecast has two problems. It shows the *end* and not the *lowest point on the way*. And it gives one number for each line, as if customers always paid on the day they said they would.

A better method is to run the 90 days thousands of times on a computer. Each time, customers pay a little early or rather late, bills are a bit higher or lower, and occasionally a machine breaks. Then count how often things go wrong. This is called Monte Carlo simulation, and it takes a few seconds.

The same company, the same data:

- In **24%** of the runs the account goes below zero at some point.
- In **44%** it falls below the €10,000 cushion.
- To be 95% sure of staying above the cushion, the company needs about **€28,000 more** than it has.

![A forecast that ends comfortably, and the chance of running short on the way. Synthetic data.](fig:cash)

Why so different? Cash is not an average. Payroll takes €29,800 out on one day. The receipts are scattered over the month. An invoice paid three days after payroll is, on payday, as bad as one never paid.

**What makes it worse?** This is where a simulation earns its place. Change one thing and run it again:

| What happens | Chance of running short | Extra cash needed to be 95% safe |
|---|---|---|
| As forecast | 24% | €27,975 |
| Sales 10% higher, steadier | 4% | €6,932 |
| Customers pay one week later | 62% | €45,277 |
| All costs 10% higher | 68% | €51,760 |
| Sales 15% lower, slower payments | 89% | €70,748 |

One week. If customers pay one week later, the risk goes from one in four to nearly two in three, almost the same damage as a 10% rise in every cost the company has. How quickly customers pay is a financing decision, and most companies leave it to the customers.

**What to change.** Arrange the credit line now, while you do not need it and can show the bank why you want it. Look for the danger dates, which here follow payday on the 25th. Moving one large supplier payment by a week costs nothing. And look at who pays late, which brings us to the next question.

## Why does it arrive so late?

!!! decision "The decision"
    Which customers to call this week, and which need different terms, to bring in cash that is already yours.

"Most of them pay fine. There are one or two slow ones." It is nearly always true, and nearly always incomplete.

The usual measure is **DSO**, days sales outstanding: how many days of sales are sitting in unpaid invoices. In the demo it is 63 days. Is that good? You cannot tell, and this is the weakness of the number. It could be excellent for a company that offers 60 days and terrible for one that offers 30.

So split it in two. **Best-possible DSO** is what you would have if everyone paid exactly on the due date. It is the part created by your own terms. The rest is lateness:

- 48.6 days come from the terms.
- **14.8 days come from lateness.** At about €11,700 of sales a day, that is roughly €172,000 that should already be in the bank.

Now you know which conversation to have. Chasing can win back up to 15 days. If you want more than that, change the terms.

**Then find out who.** It is nearly always concentrated:

![Share of all overdue cash held by the largest late payers. Synthetic data.](fig:receivables)

One customer owes 41% of everything overdue. It has paid every one of its 78 invoices late, by 43 days on average. Three customers hold 70%. This is not a problem with "customers." It is three phone calls, made by somebody senior.

**And look at behavior, not balances.** Two other customers in the demo each owe about €95,000, none of it overdue today. One pays on the due date. The other pays on average 18 days late. In the usual report the two look identical. The call to the second should happen *before* the due date.

**What to change.** Match the action to the age. A friendly reminder in the first 30 days, sent automatically. A phone call after that, ending with a date. After 90 days, a senior person, a written payment plan, and no new deliveries until it is agreed. The older an invoice, the smaller the chance that it is ever paid.

One caution. Some late invoices are disputes. The customer is not paying because the delivery was short or the price was wrong. A reminder will only annoy them. These invoices are messages from the previous chapters, and they should go to the person who can fix the cause.

## Is any of it leaving when it shouldn't?

!!! decision "The decision"
    Which expenses to review before the books close, and which controls to tighten.

"My bookkeeper checks everything." "Anything over five thousand needs my signature." Both are good practices, and both have blind spots.

Most wrong payments are not fraud. A supplier's invoice is entered twice with a slightly different number. A large job is split into three bills "to save time." Somebody types one zero too many. Now and then it *is* fraud. In small companies all of these tend to be discovered the same way, by accident, months later.

The demo is a ledger of 20,619 lines and €20.2 million, with problems hidden in it. Four simple tests look for them:

**Duplicates.** Same supplier, same amount, a few days apart, or the same invoice number once you ignore dashes and spaces. It found six invoices paid twice. In one case two different people had approved the two copies, each believing it was new. The money comes back with six emails.

**Payments just below the limit.** If amounts above €5,000 need a second signature, count the payments between €4,750 and €5,000 and compare with the ranges on either side. The count should fall steadily as amounts rise:

![Number of payments around a €5,000 approval limit. Synthetic data.](fig:threshold)

There is a bump exactly where there should not be one, about fifty payments more than expected. One supplier received seven payments between €4,760 and €4,988 in two weeks. The rule was shaping behavior, and not in the way it was meant to.

**Unusual for this supplier.** €5,000 is normal for one supplier and twenty times too much for another. Compare each payment with that supplier's own history.

**Invented numbers.** In real collections of amounts, the first digit is a 1 about 30% of the time and a 9 only about 5%. This is Benford's law. People who make up numbers do not know it. The ledger as a whole looked perfectly normal. Looking at each approver separately, one of them did not: 600 invented claims, each looking harmless on its own.

In total the tests marked 148 lines, 0.7% of the ledger. That is an afternoon of review, and all the planted problems were among them. So were 91 innocent lines, and that is the correct trade-off. A test that never bothers anybody never finds anything.

!!! note "A flag is a question, not an accusation"
    The person with the most payments below the limit may simply manage the maintenance contracts. Ask before you conclude, and ask politely, in private. The way you handle the first flag decides whether your team sees this as protection or as surveillance. Tell people that the checks exist, and why.

**What to change.** Correct the process and not only the lines. Block repeated invoice numbers when they are entered. Require a second signature on the *total* per supplier per month, and not only on each invoice. The bump then has nowhere to hide.

## How this becomes a process

| When | What happens | Who |
|---|---|---|
| Every week | Call list: overdue invoices ranked by amount and age. Automatic reminders for the recent ones. | Bookkeeper |
| Every month | 90-day cash simulation with the real balance. Danger dates marked. | Finance, owner |
| Every month, before closing | Four expense tests. Review of the marked lines. | Finance |
| Every quarter | Payment behavior by customer. Terms and limits adjusted. | Finance, sales |

Of all the chapters in this part, this is where I would advise most companies to begin. The data sits in one system, the accounting software. The actions need no one's permission. And the result is something every owner understands immediately: money in the bank.

!!! keep "To take away"
    - Look at the lowest point of the balance, not at its end, and at the chance of getting there.
    - One week of later payments can be as dangerous as 10% higher costs.
    - Separate lateness from your own terms. Then call the three customers who hold most of the overdue cash.
    - Four simple tests turn 20,000 expense lines into an afternoon of review.

*Go deeper:* [Cash-flow risk](https://mattprotopapas.github.io/2026/11/07/how-much-cash-does-a-small-business-need-to-avoid-running-short/) · [Receivables](https://mattprotopapas.github.io/2026/12/12/why-is-the-cash-from-your-sales-arriving-so-late/) · [Expense anomalies](https://mattprotopapas.github.io/2026/12/19/are-there-expenses-in-your-books-that-shouldnt-be-there/)
