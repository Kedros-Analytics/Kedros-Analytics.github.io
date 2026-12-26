# The owner, the coach and the player

Decisions come in three kinds: strategic, tactical and operational. The words are used loosely, so let me fix them with an example from football.

The **owners** of a team make decisions for the long term. What kind of club do we want to be in five years? Whom do we hire as a coach? What budget do we give for players? These are strategic decisions. There are few of them, they are hard to reverse, and they shape everything below.

The **coach** makes tactical decisions. Who starts on Sunday? Do we play 4-4-2 or 3-5-2? When do we make a substitution? The horizon is a match, a month, a season. The decisions repeat, but never in exactly the same circumstances.

The **players** make operational decisions, in play. Pass or dribble, shoot or hold. There are hundreds in a single match, each one takes a second, and no single one is worth a meeting.

It is a simplified picture. Where I come from, it is not unusual to see the owner dictate to the coach who should start, or even walk down to the pitch to complain to the referee. Small companies will recognize that owner. Often it is the same person, wearing all three shirts on the same afternoon.

## Where analytics helps most

You might expect analytics to be most valuable at the top, where the stakes are highest. It is not, and it is worth understanding why.

**Strategic decisions need synthesis.** Whether to enter a new country is a question with many parts: market size, competitors, financing, people, and what you want your working life to look like. Analysis helps with each part. It cannot put them together. The person deciding has to combine what the numbers say about the present, and the possible futures, with their own understanding of the business. Here analytics plays an important supporting role.

**Tactical decisions are where analytics has done the most.** Finance, marketing and operations each have a century of methods for exactly this level: how much stock to hold, which customers to target, how to price, how many people to schedule, which projects to fund. These decisions repeat often enough to have data behind them. They are complicated enough that intuition misses things. And they are contained enough that a model can cover the decision from end to end: what is happening, why, what is likely next, and what to do about it. Most of Part Three is at this level, on purpose.

**Operational decisions benefit from automation.** Which invoice to chase this morning, whether to reorder this item, whether this expense line looks odd. Each one is worth little, so it only makes sense to improve them if doing so costs almost nothing per decision. For decades that meant writing fixed rules into software. Now it is also where AI has a natural place, a point I will develop in Part Four.

![The three kinds of decision, and how analytics and AI contribute to each.](fig:decisions)

| | Strategic | Tactical | Operational |
|---|---|---|---|
| **Who** | Owner, board | Manager, head of function | Everyone, every day |
| **How often** | Yearly or less | Weekly to quarterly | Many times a day |
| **Examples** | Enter a market, buy a competitor, change the business model | Stock policy, prices, rosters, which projects to fund | Reorder this item, call this customer, review this invoice |
| **What analytics does** | Informs the parts | Supports the whole decision | Triggers, ranks, automates |
| **What people do** | Synthesize and choose | Set goals, judge, override | Handle exceptions |

## Not every decision deserves analysis

There is a mistake on the other side as well. Some operational questions are simple, and a simple answer is the right one. If you want to know which orders have been invoiced, you do not need a data warehouse and you do not need advanced mathematics. You need to compare two lists from two systems with a few business rules.

I say this as someone who builds data warehouses. If you only have a hammer, everything looks like a nail, and our industry sells a lot of hammers. The right amount of analysis is the amount that changes the decision, and the effort should be in proportion to what the decision is worth.

A useful test has three questions:

1. **Does the decision repeat, or is it large?** If neither, use your judgment and move on.
2. **Could the answer plausibly surprise you?** If you would do the same thing whatever the number says, do not calculate the number.
3. **Can you act on it?** If a contract, a regulation or a promise fixes the outcome for the next two years, put the analysis off until just before you are free to change it.

The second question saves the most time. A report can be requested, built, delivered, admired and never used, because the person asking had already decided. If you catch yourself looking for a number to support a decision, that is a different activity, and not one this book can help with.

## The levels are connected

The levels depend on each other in both directions. A strategic choice, such as "we compete on service, not price," should show up as a tactical target, such as 80% of customers served within five minutes, and then as an operational rule, such as calling the flexible shift when the queue passes six people. When the levels are disconnected, you get a company whose website promises reliability and whose workshop sequences jobs by whoever shouts loudest.

Information should also travel up. One operational record, the time printed on a till receipt, is worthless on its own. Seventy-six thousand of them, in the café example, become a tactical answer about rosters. Two years of rosters and walk-outs become part of a strategic answer about whether to open a second shop.

This is the first reason why *systems* matter, and we will come back to it. The same small facts feed all three levels, if someone keeps them.

!!! keep "To take away"
    - Analytics informs strategic decisions, supports tactical ones from end to end, and helps automate operational ones.
    - Start at the tactical level. That is where the methods are proven, the data exists and the money is.
    - Analysis that cannot change what you do is a cost.

!!! try "Try this"
    List the ten decisions that took most of your time last month. Mark each S, T or O. Then mark which ones you will make again next month. The tactical ones that repeat are where to begin.
