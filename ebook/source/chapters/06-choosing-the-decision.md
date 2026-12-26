# Choosing the decision

The most important choice in analytics is made before any data is touched. A mediocre analysis of the right decision beats a brilliant analysis of the wrong one. This chapter is a method for choosing well, in four moves: state the decision, find its drivers, size it, and rank the candidates.

## State it as a decision

People bring topics. "Inventory." "Marketing." "Our customers." A topic cannot be analyzed usefully, because there is no way to know when you are finished. A decision can.

A well-stated decision has five parts:

> **[Who]** decides **[what]**, choosing between **[options]**, every **[how often]**, in order to improve **[measure]**.

Compare:

| Topic | Decision |
|---|---|
| Inventory | The purchasing manager decides how much of each product to order, and when, every week, to reduce cash in stock without increasing stockouts. |
| Marketing | The owner decides how to divide the monthly budget between paid ads, search and referrals, to increase the value of customers won per euro spent. |
| Late payments | The bookkeeper decides which ten customers to call each Monday, to reduce overdue cash. |
| New machine | The board decides whether to buy a fourth machine this year, or change the scheduling rule, to deliver more orders on time. |

The last row shows why the options matter. If the options are "buy" or "don't buy," you will analyze the machine. Once "change the order in which we run the jobs" is on the list, the analysis is different, and in the demo it was also the answer.

If you struggle to fill in **who**, stop there. A decision that belongs to nobody will not improve, however good the analysis. Assigning it is the first improvement.

## Find what drives it

Suppose the goal is "improve profit." It is too large to act on. You need to break it down until you reach something a person can change.

The tool I recommend is the logic tree, which the consulting world describes with the acronym MECE: mutually exclusive, collectively exhaustive. It means that the branches do not overlap and nothing is missing. Profit is revenue minus cost. There is no third part, and nothing belongs to both. Revenue is customers times spend per customer. And so on, until the leaves are things you could do on a Monday.

![A driver tree for cash. Each leaf is something a person can act on, and most have a chapter in this book.](fig:tree)

The tree does three things for you. It keeps you from jumping to the first explanation, because the other branches are visible and look at you. It shows which branches you can already measure and which you cannot. And it connects departments: in the tree above, the purchasing manager, the sales team and the bookkeeper all find their own work under the same goal.

Once you have the tree, treat each branch as a hypothesis. "We are short of cash because customers pay late" can be checked. In the receivables example it could be checked precisely: of the 63 days it took to collect, about 48 were created by the company's own payment terms and 15 by lateness. If the owner's real wish was to get to 45 days, chasing customers could not have delivered it. Only new terms could.

!!! note "Trees are hypotheses"
    A driver tree is your current theory of how the business works. When the numbers do not fit it, for example when delivery performance collapses while all its supposed causes look healthy, update the tree. A company that revises its tree twice a year is learning.

## Put a rough value on it

You do not need precision here. You need to know whether you are looking at five thousand euros or five hundred thousand. Use the multiplication from Chapter 1 and round numbers.

**Example: safety stock.** We hold about €400,000 of buffer stock. Suppose better forecasts could reduce it by between 5% and 15%. That releases €20,000 to €60,000 of cash, once, and saves perhaps a tenth of that every year in holding costs. Useful, not dramatic.

**Example: discounts.** We sell €3 million a year, of which a third is at an average discount of 15%. That is roughly €175,000 of price reductions a year. If half of those discounts go to customers who would have bought anyway, the question is worth something like €80,000 a year, every year. Better.

**Example: customers leaving.** We have €6 million of recurring customers and lose perhaps 10% of the revenue each year. If a fifth of that could be saved at a 35% margin, it is €42,000 of contribution a year, and it accumulates, because a retained customer stays for more than one year.

Write the assumptions next to the result. They are the part you will correct later, and they are often more revealing than the estimate.

## Rank the candidates

By now you may have eight or ten candidate decisions. Give each one a score from 1 to 5 on four questions.

1. **Value.** From the rough estimate.
2. **Data.** Do we already have what we need, in a form we can export this week?
3. **Freedom to act.** Can the decision owner change something within a month, without a new contract or a new system?
4. **Speed of proof.** How soon will we know whether it worked?

Then multiply. Multiplying is better than adding, because a 1 anywhere should hurt. A decision worth a fortune with no data behind it, or that nobody is free to change, is not a first project.

![Ranking candidate decisions for a first round. The scores are an example, not a recommendation.](fig:ranking)

For a first round I weigh the last two questions the most. The first project has a second purpose beyond its own value: it has to show your colleagues that this works. A modest gain, proved in six weeks, buys more support than a large one promised for next year.

## Good first projects

Some decisions tend to score well almost everywhere, because the data is already in the accounting or sales system and the action needs no one's permission:

- **Which overdue invoices to chase first** (Chapter 15). The data is in your ledger. The action is a phone call. You see the cash.
- **Which customers are going quiet** (Chapter 9). Three columns from the invoicing system. The action is, again, a phone call.
- **Duplicate and unusual expenses** (Chapter 15). One export, an afternoon of review, and money back.
- **How to shape the roster** (Chapter 14). Till receipts and a current rota. Results in weeks.

And some that I would keep for the second round, because they need more data, more trust or more time to prove: price changes across the range, choosing a depot, a new forecasting process, dual-sourcing.

## Write the brief

Before starting, put the following on a single page. I call it the decision canvas, and there is a blank one in Appendix A.

1. The decision, in one sentence, with its owner.
2. How it is made today, and what the habit is.
3. The measure that will show improvement, and how it is defined.
4. The rough value, with assumptions.
5. The data needed, where it lives, and who can export it.
6. What the owner will do with each possible result.
7. The date of the decision, and the date we will check.

Point 6 deserves the most care. Write it before you see the numbers: "If fewer than five products can take a price rise, we do nothing this year. If more than ten can, we raise the top five by 5% in March." It takes ten minutes. It reveals whether the analysis can change anything, and it protects you from reading the results the way you would like them to be.

!!! keep "To take away"
    - Turn topics into decisions: who, what, between which options, how often, to improve what.
    - Break big goals into drivers until you reach something a person can do.
    - Rank by value × data × freedom to act × speed of proof, and let speed decide the first one.
    - Write down what you will do with each possible result, before you have it.
