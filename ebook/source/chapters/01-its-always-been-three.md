# "It's always been three"

Ask the owner of a café how many people they put on a Saturday and the answer comes instantly: three. Ask why three, and the answer is slower. It's always been three. Two isn't enough at lunchtime. We tried four once and they stood around.

All of those can be true at the same time. In a demonstration I built around exactly this question, three people were too few from eleven until three, and too many before ten and after six. The café had the right number of hours on Saturday, 36 of them. They were in the wrong places. The roster was paying for both mistakes at once: wages for people with nothing to do in the quiet hours, and customers who looked at the queue at half past twelve and walked out.

Over the whole week, that habit cost the café in the example about €95,000 a year. Nobody had decided to spend €95,000. It was not on an invoice. It did not appear in the accounts, because no accounting system has a line for the customer who didn't buy.

"It's always been three" is a decision. It was made once, by someone, for a reason that may have been excellent at the time. Then it was repeated every Saturday for years without being made again.

## Habits are decisions you have stopped noticing

Every company runs on sentences like that one. You will recognize most of these:

- "We always order a hundred of those."
- "Cost plus forty percent."
- "Twenty percent off always works."
- "First come, first served. It's the fairest."
- "Most of them pay fine. There are one or two slow ones."
- "Sales were up, so the campaign worked."
- "Nikos has driven the north run for ten years, so he knows it."
- "We've never really had a problem with that supplier."

There is real knowledge in these sentences. Nikos does know the north run. The person who orders a hundred has probably seen what happens when you order fifty. I do not think experience is the enemy of analysis, and an analysis that ignores it is usually a poor one.

The trouble is that a sentence like this cannot tell you three things: how much it costs to be wrong, whether it is still true, and what would have to change for it to stop being true. A number can. "We need four people from eleven to three on Saturdays, because 64 customers an hour arrive at noon and each takes about two and a half minutes" is a statement you can check next quarter. If arrivals drop to 45, you know to change it. "It's always been three" has no such handle.

## What a decision is worth

Before looking at any method, it helps to have a rough way of pricing a decision. I use a simple multiplication:

**value of improving a decision = what is at stake each time × how often you make it × how much better you could do**

A roster is a small decision. The café in the example spends around €2,600 a week on wages and loses about €2,400 a week in contribution from customers who give up waiting. The improvement available was €1,831 a week. Small, but it repeats fifty-two times a year, and that is how it reaches €95,000.

At the other end are decisions you make once a year with a large sum attached. In another demo, a company receives twenty capital proposals. Funding all twenty destroys about a million dollars of value; funding only the eleven that deserve it creates $1.3 million. That decision is made in one meeting.

Between these two sit most of the decisions that matter in a small company: what to buy this month, which products to discount, which customers to call. Each is moderately large and is made often enough to add up. We will come back to this in the next chapter, because this middle group is where analytics has always been the most useful.

![Size of the opportunity in six demonstration companies, per year unless marked. Synthetic data; companies differ in size, so read each on its own.](fig:opportunity)

Look at what these six have in common. None requires a new product, a new market or a new customer. They come from doing something the company already does in a different way: the same staff, the same vans, the same warehouse space, the same money owed by the same customers.

## Why the losses stay hidden

If the amounts are this large, why does nobody notice? I see four reasons, and they are worth knowing because each of them will also try to hide the problem from you.

**The totals look fine.** In a demo with 142 business units, one group of units held about $99 million too much inventory and another group about $89 million too little. Added together they were off by only ten million, so the consolidated balance sheet looked healthy. Meanwhile 120 of the 142 units were running the wrong policy. Averages are where problems go to hide.

**The cost lands somewhere else.** A best-selling product that is awkward to pack and often returned looks wonderful in the sales report. Its costs sit in the warehouse wage bill, on the returns desk and in the rent. Nobody sees them on the same page.

**The loss is something that did not happen.** The walk-out, the order that went to a competitor, the discount given to someone who would have paid full price. Accounting systems record transactions. They are silent about the ones you missed.

**It gets worse slowly.** In one receivables example, the average time to collect cash went from 50 to 63 days in eighteen months. Nothing in the payment terms changed. The customers just got slower, and nobody raised an alarm because each month was only a little worse than the last.

## A number is the start of a better conversation

The idea behind this whole book, and behind everything I write on my blog, fits in five words: replace gut feel with a number. I want to be careful about what that means, because it is easy to make it sound like a machine should run your company.

It means that when three people around a table disagree about how many staff Saturday needs, they stop comparing opinions and start comparing assumptions. Is the average transaction really two and a half minutes? Will customers wait five minutes or ten? Those are answerable. The person with ten years behind the counter becomes more valuable in that conversation, because they are the one who knows that a coach stops outside every second Saturday, and the data does not.

It means that a decision leaves a trace. You wrote down what you expected. Three months later you can look, and either you were right or you learned something. A company that does this for two years knows things about itself that its competitors do not.

And it means knowing how sure you are. Some of the most useful results in Part Three are of the form "we cannot tell yet, and here is how much more data it would take." That is a much better position than false confidence, and a very different one from a shrug.

## Why now

None of the mathematics in this book is new. The formula for staffing a counter was published in 1917. Control charts for quality date from 1924. The forecasting method I use most often is from around 1960. Large companies have applied these methods for decades.

What kept them out of smaller companies was the cost of the work around the formula: extracting data, cleaning it, writing the code, building the report, and paying someone who knew how to do all of it. AI tools have changed that part. I built the first of my published demos, a complete small program that generates leads, checks them, runs them through a sales funnel and writes an Excel report, in under fifteen minutes with an AI assistant. A few years earlier it would have been days of work.

Yet adoption follows company size closely. According to Eurostat, 17% of small enterprises in the EU used AI technologies in 2025, against 30% of medium-sized and 55% of large ones[^eurostat]. The companies for which the cost has fallen the most, in relative terms, are the ones using it least.

[^eurostat]: Eurostat, *Use of artificial intelligence in enterprises*, 2025 data, enterprises with 10 or more employees and self-employed persons.

That gap is an opportunity, and it will not stay open forever. But I would not start by buying an AI tool. I would start by listening for sentences like "it's always been three."

!!! keep "To take away"
    - A habit is a decision that is being repeated without being made. Many of them are still right. You cannot tell which without a number.
    - Price a decision as stake × frequency × possible improvement. Small and frequent often beats large and rare.
    - Losses hide in totals, in other departments' costs, in things that did not happen, and in slow drifts.

!!! try "Try this"
    For one week, write down every sentence you hear that contains "always", "usually" or "we've never." At the end of the week, put a rough yearly value next to each. The top three are your candidates for Part Two.
