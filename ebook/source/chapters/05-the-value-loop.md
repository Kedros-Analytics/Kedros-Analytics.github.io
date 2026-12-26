# The value loop

A small company cannot wait two years for an analytics program to pay off. It has to see value quickly, and then use that value to pay for the next step. That constraint is healthy. It forces the discipline that many large programs lack.

The process I use has five steps. It goes around in a loop, and each time around it leaves something behind that makes the next round cheaper.

![The value loop: five steps, then around again.](fig:loop)

## Step 1. Decide the business goal

Start from a goal and a decision, never from the data. "We have a lot of sales data, what can we do with it?" is a common opening question, and it leads to interesting charts and no results. "We keep running out of our best products while the warehouse is full" leads somewhere.

At this step you also decide which kind of analysis fits. The examples in Part Three are good candidates for a first round, because they work with data most companies already have. The choice of analysis then determines which data you need. That order matters: **the analytics determine which data are required**, and this protects you from collecting everything just in case.

*Output: one sentence describing the decision, the person who makes it, and a rough value.* Chapter 6 shows how to get there.

## Step 2. Look at the data, honestly

Do we have data of good quality for this decision? There are two answers, and both are useful.

**If the data is good**, perform the analysis, generate the insight, decide what to do next.

**If the data is bad**, you have learned something about a process. Data does not become bad by itself. If a third of your deliveries have no actual delivery date, nobody is recording it, which means nobody in your company can know whether you keep your promises. If the same customer appears four times, there is no agreed way of creating customers. Fix the process that produces the data and you often improve the business directly, before any analysis takes place.

This is one of the ideas I would most like readers to take from this book. A data quality problem is a process problem that has left evidence.

*Output: a data set you trust, and a list of what was excluded and why.* That is Chapter 7.

## Step 3. Improve the process

An insight that stays in a document is worth nothing. In this step you specify what will change: who does what, from when, by which rule. Where the choice is complicated, prescriptive methods can compare options. Where it is simple, a rule of thumb derived from the analysis is enough: "reorder at 470 units," "call before the due date for these three customers," "four people from eleven to three."

Then make the change. Start small if you can. One product group, one shop, one week.

*Output: a changed way of working, with an owner and a start date.*

## Step 4. Confirm the gain

Did it work? This is the step that gets skipped, and skipping it is expensive in a way that takes time to show. If you do not check, you cannot tell your successes from your failures, so you will repeat both. You also lose the argument for the next investment.

Checking means recalculating the same measure in the same way after the change, and comparing it with something fair. Sometimes that means a control group. Chapter 8 explains when. After that, simple automated monitoring keeps an eye on the measure, because improvements tend to erode when attention moves on.

*Output: a number, in money, that finance would accept.*

## Step 5. Achieve economies of scale

Now, and only now, automate. You have an analysis that changed a decision and earned money. The data it needs is worth collecting automatically, on a schedule, into a repository. That repository can then be used to:

1. repeat the analysis without extra effort,
2. monitor and improve the quality of the data,
3. bring together data for more advanced analytics,
4. build AI agents that take over the simplest decisions.

*Output: a reusable asset.* Part Four is about this step.

Then the next iteration begins, with a better starting position than the last one. The second question almost always needs some of the data that the first one did.

## Why the order matters

The loop looks obvious on paper. In practice companies run it in a different order, and each variation fails in its own way.

**Technology first.** The company buys a platform, spends a year moving data into it, and then looks for a use. By then the sponsor has lost patience. The platform may be excellent. It is answering no question.

**Data first.** The company decides to clean everything before analyzing anything. Data cleaning has no natural end, and without a decision to serve there is no way of knowing what is clean enough. A delivery date that is right to the day is good enough for a service measure and useless for scheduling a loading dock.

**Analysis only.** Somebody clever produces an excellent study every few months. Each starts from scratch, with a new export and new assumptions. Nothing accumulates. When that person leaves, the capability leaves too.

**Automation without confirmation.** The process is automated before anyone checked that it helps. Now it does the wrong thing every night at two o'clock, reliably.

## How big should a round be?

Small enough to finish in weeks. As a rule of thumb, a first round should fit into four to eight weeks from choosing the decision to having changed something, with most of the calendar time spent on agreeing definitions and on trying the change, and not on computing. Confirming the gain takes as long as the business needs: a roster shows results in a fortnight, and a retention campaign may need two quarters.

If a round looks like it will take six months, it contains more than one decision. Split it.

## An example of a full turn

Here is how the café from Chapter 1 would go around.

*Goal.* Reduce lost customers without raising the total wage bill by more than the gain. The owner decides the roster every month. Rough value: if we lose ten customers on a Saturday at ten euros each, that is already thousands a year.

*Data.* Export six months of till receipts: time, type of transaction, duration, value. In the demo, 2% of the tickets were unusable. Some of them were stamped at three in the morning. That turned out to be worth a question by itself: a clock error, or someone closing out late?

*Improve.* Compare the staff needed in each hour with the staff rostered. Move the third person's early and late Saturday hours to a fourth person at lunchtime. Add one person from five to seven on weekdays.

*Confirm.* Six weeks later, export the receipts again. Are more customers being served between eleven and three? Has the average waiting time come down? Is contribution, after the extra wages, higher than in comparable weeks?

*Scale.* If yes, have the receipts flow automatically into a table every night. The staffing grid refreshes each quarter with no effort. And the same table, without any extra work, now holds what you need to see which products are bought together. The second question has become cheap.

That last sentence is the economic argument of this book. We will put numbers on it in Chapter 22.

!!! keep "To take away"
    - Goal, data, improvement, confirmation, scale. Then again.
    - Bad data is a finding. It points at a process that needs repair.
    - Automate only what has already proved its worth.
    - A round that takes more than two months to reach a change contains more than one decision.
