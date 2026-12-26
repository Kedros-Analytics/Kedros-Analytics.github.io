# The analytical engine

Put the pieces from the last chapters together, and you get something more than a warehouse with reports on top. You get a system that takes in what happens in your business, compares it with what you expected, suggests or takes an action, and then observes the result. I call this an analytical engine. This chapter describes what it consists of, how much freedom to give it, and why it becomes more valuable with age.

## The parts

![The analytical engine. What makes it an engine is the line that returns from the result to the data.](fig:engine)

**Memory.** The warehouse: what happened, cleaned and connected (Chapter 19).

**Language.** The semantic layer: what the words mean (Chapter 20).

**Reasoning.** The methods of Part Three: forecasts, rankings, limits, simulations. They are small programs that run on a schedule. Most of them are not AI in today's sense of the word, and that is fine. They are exact, cheap and explainable.

**Conversation.** Assistants that let people ask questions in their own words, and explain results.

**Action.** Lists, alerts and drafts, and for some decisions, software that acts.

**Feedback.** What was done, and what happened then. This is the part that gets forgotten, and without it you have a very sophisticated reporting system. If the engine recommends calling twenty customers, it needs to know which were called, what they said and whether they ordered again. Then next quarter's list can be better than this one's.

## A day in the life

To make this less abstract, here is an ordinary Tuesday in a company that has built such an engine step by step. It is an invented company, but there is nothing in it that is not possible today.

*During the night*, yesterday's orders, deliveries, payments and stock levels arrive. The checks run. Eleven rows are rejected, and the list goes to their owners. The forecast for the products that sold is updated.

*At seven*, the reorder proposals are ready. For 38 simple products, orders within the agreed limits have been sent to the supplier automatically. Four proposals wait for the purchasing manager: two are for A products, one is unusually large, and one is for a product on promotion next week.

*At eight*, the bookkeeper opens a list of six calls. Reminders for recent invoices went out by themselves. One of the six has a note: "This customer has two incomplete deliveries this month. Speak to logistics first."

*At ten*, the sales manager asks the assistant: "Which customers in the north ordered less this quarter than last, and did any have late deliveries?" The answer takes a few seconds: nine names, four with late deliveries, with the definition of "late" shown below and a link to the rows. The question had never been asked before, and nobody had to build a report.

*At eleven*, a red signal: the on-time rate of one supplier has been below its limit for three weeks. The prepared action appears with it. Call them, and check the stock of the seven products that depend on them.

*In the afternoon*, the owner decides whether to accept a large order at a low price. The engine provides the load of the coming weeks, the contribution after handling, and this customer's payment history. It does not make a recommendation. The owner knows that this customer opens the door to another, and accepts.

What strikes me about this day is how little of it is spectacular. No robot is running the company. A number of small things are simply on time, and the people spend their hours on the four proposals, the difficult call and the large order.

## How much freedom?

For each decision, choose deliberately how much you hand over. I use five levels:

![Five levels of autonomy. Choose one for every decision, and move one step at a time.](fig:autonomy)

1. **Inform.** It shows the facts.
2. **Recommend.** It proposes an action with a reason. A person decides.
3. **Act after approval.** It prepares everything, and a person presses the button.
4. **Act and report.** It acts within limits and tells you. You can undo it.
5. **Act alone.** It acts, and somebody reviews the results as a whole from time to time.

The right level depends on four properties of the decision:

- **How much can one mistake cost?** A reminder sent by error costs an apology. A wrong price on the website costs a day's margin.
- **Can it be undone?** An order can often be cancelled the same day. A message to a customer cannot be unsent.
- **How often does it happen?** Automating something that happens twice a year is rarely worth it.
- **How clear is the rule?** If two of your experienced people would decide differently, a machine should not decide at all yet.

| Decision | A sensible level to aim for | Why |
|---|---|---|
| Reminder for an invoice 5 days overdue | 4 or 5 | Cheap, frequent, clear |
| Reorder of a C product within limits | 4 | Frequent, small, usually reversible |
| Reorder of an A product | 3 | Large amounts |
| Marking an expense for review | 4 | Marking harms nobody. *Judging* stays with a person |
| Win-back call | 2 | It is a relationship |
| Price change | 2 or 3 | Visible to customers |
| Blocking a customer's orders | 2 | Hard to undo |
| Investment, hiring, dismissal | 1 | People decide |

Begin one level lower than you think you need, and compare. Let the engine recommend for two months while people decide as before, and record both. If the recommendations would have been as good, move up a step. If not, you will know where the rule is incomplete, and you will have found out without paying for it.

!!! warning "Before you let software act"
    - **Limits:** a maximum amount per action and per day, and a list of what is excluded.
    - **A log:** what was done, when, on which data, for which reason.
    - **A stop button** that a normal person can find.
    - **An owner** who looks at a sample every week.
    - **A defined reaction to missing data.** If last night's stock did not arrive, the right action is no action.
    - **A security review.** Software that reads incoming emails or documents *and* can act must never treat instructions found in them as orders from you.
    - **Openness.** Your team knows what is automated. Where decisions affect individual people, check the law first.

## Why it gains value with time

A machine in your workshop loses value each year. A system like this does the opposite, for four reasons.

*History accumulates.* Each week makes the forecasts, limits and estimates a little better.

*Uses add up.* Each new question finds more of its data already in place.

*Feedback teaches.* You learn which recommendations worked. No competitor can buy that, because it is about your customers and your suppliers.

*Knowledge stays.* When a person leaves, their rules, definitions and reasons remain, written down and in use.

And there is something harder to measure. A company that has made its decisions explicit, "we reorder at this level, for this reason," can discuss and improve them. A company whose decisions live in habits cannot even see them. I think this may be the largest long-term benefit of all, and it would exist even if the computers were switched off.

There is a condition. An engine needs maintenance, like any other. Suppliers change, products change, the meaning of a word changes. If nobody owns it, it will go on giving yesterday's answers with today's date on them. Plan a few days a month. If that is too much for the value it creates, simplify it.

!!! keep "To take away"
    - An engine has memory, language, reasoning, conversation, action and feedback. Feedback is the one people forget.
    - Choose a level of autonomy for each decision by cost of error, reversibility, frequency and clarity of the rule.
    - Start one level lower and let it run in parallel with people.
    - Machines wear out. A maintained analytical system becomes more valuable, because history, uses and lessons accumulate.
