# Paying for it

An investment in analytics should pass the same test as any other in Chapter 16: does it add more than it costs? This is asked less often than you would think, partly because the people who sell it prefer to talk about possibilities, and partly because the benefits are thought to be impossible to measure. They are not. Most of them can be estimated quite well, if you did the first rounds by hand.

## Where the money comes from

There are three kinds of benefit. Keep them apart, because they convince different people and have different degrees of certainty.

**Better decisions.** Less stock, fewer lost customers, better prices. It is by far the largest group, and it does not come from the system. It comes from changed behavior. You have confirmed figures for it from your ledger in Chapter 8.

**Less manual work.** Hours no longer spent on preparing data. This is easy to count and often overstated. Hours saved are only money if the person does something more valuable instead, or if you did not have to hire someone.

**Options.** Questions you will be able to answer that you cannot ask today. This is real and cannot be calculated. Mention it, and leave it out of the sum.

## The cost of doing it by hand

Here is some simple arithmetic that shows why a shared system pays off, and also when it does not. The figures are my own illustration. Replace them with yours.

A company adds one new regular analysis every quarter, and each is refreshed every month.

*By hand.* A new analysis takes 10 days, because the data has to be found, extracted, cleaned and matched every time. Each monthly refresh takes 1.5 days.

*With a shared system.* Building the first version takes 30 days. After that a new analysis takes 5 days, because much of the data is ready. A refresh takes a tenth of a day, mostly for looking at the result. Maintenance and subscriptions together cost the equivalent of 3 days a month.

![Cumulative effort of the two approaches over three years, in days of work. Illustrative assumptions, given in the text.](fig:economics)

For the first year, working by hand is cheaper. This is the honest part, and it is why I keep telling you to begin without a system. The lines cross after thirteen months, when there are five analyses. After three years, the manual approach has used up 471 days and the system 221.

The total is not the most important thing in this chart, though. By the end of the third year, refreshing twelve analyses by hand takes 18 days every month. That is one person's entire job. In real life it does not happen. What happens is that the analyses stop being refreshed. So the comparison is not between a cheaper and a more expensive way of getting the same result. It is between having twelve living analyses and having two, plus ten old files.

Change the assumptions and see what moves. If you only ever need two analyses, the system does not pay on effort alone. If each refresh takes only an hour, it does not either. If the refresh is weekly, it pays much earlier. **The number of repetitions decides.** One-off questions do not justify a platform. Decisions with a rhythm do.

## Build the business case backwards

Since future benefits are uncertain, turn the question around, as we did with the suppliers in Chapter 13. Instead of asking what it will bring, ask what it would *have to* bring.

Suppose the first version costs €25,000 and running it costs €10,000 a year. Over three years that is €55,000, or a little over €18,000 a year. What would have to be true to earn that?

- €180,000 less stock, if holding stock costs you 10% a year, *or*
- two customers kept, each with €30,000 of yearly sales at a 30% margin, *or*
- a 1% better margin on €1.8 million of sales, *or*
- a few days less of collection time together with part of any of the above.

Look at your list from Part Two. If one confirmed gain already covers it, the discussion is over. If you need four optimistic assumptions at once, wait. You will have better information in six months.

This way of asking has another advantage. It gives the project a goal. "This has to keep two customers a year" is a sentence people remember.

## Spend in steps

Never approve the whole amount. Approve the next step.

| Step | You spend | You must have before the next step |
|---|---|---|
| 1. By hand | Days of your own time | One confirmed gain |
| 2. Scripted | Days, perhaps some help | Two or three analyses that run on demand and are used |
| 3. First warehouse | Weeks, a modest monthly fee | The same analyses running by themselves, and one new use of the same data |
| 4. Shared definitions and an assistant | Weeks | People asking questions without help, and answers that match the reports |
| 5. Agents | Weeks per decision | Two months of parallel running with good results |

If a step does not deliver what is in the last column, stop and find out why before spending more. Usually the reason is not technical. Nobody changed the decision.

## Buy, build or hire?

**Do it yourself** when you have a curious person with time. With AI assistance a motivated analyst or controller can reach step 2, and sometimes 3. Their knowledge of the business is worth more than technical polish.

**Hire a specialist for a limited piece of work** when you need a good foundation or a method you do not have: the design of the warehouse, a pricing study, a routing problem. Agree on a decision that will improve, and make sure that you own the code, the data and the documentation at the end. Ask that one of your people works alongside them. If the knowledge leaves with the specialist, you rented the result.

**Buy a finished product** when your need is standard and lives in one system: route planning, staff schedules, collection reminders. Check that you can get your data out.

**Hire a full-time person** when the maintenance and the next questions fill a week, every week. That is usually later than people think.

I am a consultant, so take this with the appropriate grain of salt: the best outcome of working with someone like me is that you need them less for the same thing next year, and call them for something more difficult.

## Mistakes that cost the most

Most of these follow from the obstacles in Chapter 4, and they are the expensive ones:

- Paying for a platform before there is a decision that needs it.
- Loading everything "to have it."
- Buying real-time data for decisions made once a month.
- Counting revenue as if it were profit in the business case.
- Forgetting maintenance, so that the system slowly becomes wrong.
- Automating a bad process. It then happens faster.
- Leaving no budget for training. It should be a line in the plan with an amount next to it.

!!! keep "To take away"
    - The largest benefit comes from changed decisions, and you can confirm it by hand before you build.
    - Manual work wins at first and loses later. Repetition is what makes a system pay.
    - Ask what the investment would *have to* bring, and whether that is plausible.
    - Approve one step at a time, with a condition for the next.
