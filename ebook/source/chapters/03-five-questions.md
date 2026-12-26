# Five questions, each worth more than the last

Analytics is the use of available data to get insight into a business problem and act on it. That covers a lot, from a monthly sales table to a program that reorders stock by itself. It helps to see it as a series of five questions. Each builds on the one before, and each is usually worth more than the one before.

![The five stages of analytical maturity.](fig:maturity)

1. **Descriptive: what has happened?** Summaries of the past. Sales, costs, margins, key measures against target.
2. **Diagnostic: why did it happen?** Looking underneath a measure that has turned red, to find the causes.
3. **Predictive: what might happen?** Using what we know about causes and patterns to anticipate.
4. **Prescriptive: what should we do?** Comparing options and choosing the best one, within real limits.
5. **Agentic: decide and act.** For simple, day-to-day decisions, letting software take the action, inside boundaries you set.

The best way to understand the ladder is to climb it with one problem. Let us take a distributor whose customers complain about deliveries.

## One problem, five stages

The company in this demonstration sells construction tools and consumables. It ships from six warehouses through five transport companies. Asked how good its delivery service is, it would have said "pretty good, though the carrier has been a bit slow lately."

**What has happened?** Over twelve months, 88.7% of order lines arrived on time and in full, against a target of 93.3%. About one line in nine failed. The value of orders that did not arrive as promised was €2.78 million. That is descriptive, and it already changes the conversation, because "pretty good" has turned into one euro in eleven.

**Why did it happen?** Goods left the warehouses on time 97.1% of the time, but were delivered on time only 92.6% of the time. So a large part of the problem is in transport and not in the warehouse. One carrier delivered only 77.6% of its lines on time. One site was responsible for a third of the failed lines. And one single product, a protective glove that kept running out of stock, accounted for over a third of all the value never delivered. Ten root causes were recorded; four explained 80% of the money.

**What might happen?** Forecast the demand for that glove and you can see the next stockout before it happens. Look at the pattern by month and you can say that, unless something changes, next year will look the same, because this gap was between four and five points for twelve months in a row. It is structural.

**What should we do?** Now compare options. How much safety stock on the glove, given how variable its demand and its supplier are? Renegotiate with the slow carrier, or move the volume to one of the two that meet their targets, and at what price? Those questions have answers in euros.

**Decide and act.** The reorder for the glove can be placed automatically when stock reaches the calculated level. A late shipment can trigger a message to the customer before the customer calls. The contract with the carrier, on the other hand, stays with a person, who now walks into that meeting with a scorecard.

Notice what changed on the way up. At the first stage the output was a number. At the second it was a short list of causes with owners. By the fourth it was a choice between actions. The value came from the later stages, but it could not have been reached without the first.

## Why you cannot skip steps

Each stage depends on the quality of the one below. A forecast built on a sales history with wrong dates will be wrong with great precision. An agent that reorders stock based on inventory records that are 90% accurate will confidently order the wrong things.

So when a company wants AI, the first conversation should be about the first two stages. Do we agree on what "on time" means? Does the system record the actual delivery date at all? In many companies it does not, and that is the first finding, before any analysis has been run.

This is not a reason to spend two years "getting the data right" before doing anything useful. That is the opposite mistake, and just as expensive. You climb the ladder for *one decision at a time*. The distributor can go from the first to the fourth stage for gloves in a few weeks, while its marketing is still at stage one. In Part Two I describe how.

## Dashboards are a beginning

Most companies that invest in analytics stop at the first stage. They build dashboards. Dashboards are useful, and I have built hundreds of reports in my career, but a dashboard that shows sales and costs in twelve colors does not tell anyone what to do.

Test yours. Pick any chart on it and ask: if this number doubled, or halved, who would do what? If there is no answer, that chart is decoration. The areas that need improvement should be evident, the reasons should be one step away, and there should be a clear path to action. A one-page report that does that is worth more than forty tabs that do not.

There is a good way to make this concrete, which we will use again in Chapter 17: for every measure on the page, write down in advance what you will do when it turns red. If you cannot, it does not belong on the page.

## What sophistication is for

It would be natural to conclude that the more advanced the method, the better. The evidence from my own demos says something more interesting.

In the forecasting example, I compared three methods on thirty products. The most sophisticated of the three was the best choice for fifteen of them, exactly half. A simple moving average won for twelve, and "the same as this week last year" won for three. Choosing the right method per product cut the average error from 32% to 26%. Using the cleverest method everywhere would have been worse.

In the pricing example, the most valuable insight came from arithmetic you could do on paper: how much extra volume does a 20% discount need, just to stand still? For a product with a thin margin the answer was over 500%, and no statistical model was needed to see that the promotion should not run.

So the rule I follow is **quick wins first, expert depth later.** Use the simplest approach that improves the decision, confirm the gain, and add sophistication only where the remaining value justifies it. There is always a specialist who can take a pricing or routing problem further than I have in this book. By the time you call them, you should know what the next improvement is worth.

!!! keep "To take away"
    - Five questions: what happened, why, what next, what should we do, can it be done automatically.
    - Climb the ladder one decision at a time. You do not have to bring the whole company up together.
    - The simplest method that changes the decision is the right one to start with.
