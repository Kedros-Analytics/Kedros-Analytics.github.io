# What gets in the way

If the methods are old, the data exists and the tools have become cheap, why do so many companies still decide by feel? Over the years I have seen the same obstacles again and again, whatever the size of the company and however enthusiastic its people. There are five.

## 1. Reports without focus

Business reports tend to present data that is broad, generic, and disconnected from the decisions people have to make. Sales by region. Costs by month. The reader looks, nods, and goes back to work.

Knowing the volume of your sales, or the number on the bottom line, is important, but it does not tell you what to do to improve them. For that you need to focus on what *drives* sales, profit and value.

Large companies solve this with people: experts in every function and consultants who define the measures and find the root causes. A smaller company has three options. It can adapt a set of measures that works in its industry. It can use a framework that says what to look at. Or it can take a structured problem-solving approach and work out its own drivers, which is my preference and the subject of Chapter 6.

When I was leading the BI and Big Data team at PeopleCert, we worked with a management consultant to model the entire set of business processes, and then built a set of interconnected reports for senior stakeholders to review and decide how to move the business forward. What stayed with me was the order of the work. The model of the business came first. The reports followed from it.

## 2. Data nobody manages

In large companies the data is locked in silos. In smaller ones it lives in spreadsheets, with uncontrolled processes and plenty of room for error. The result is similar: people stop trusting the numbers. Once two reports have disagreed in a meeting, every later report starts with a discussion of whether it is right.

The remedies have unglamorous names: ownership, definitions, documentation, quality checks. In a small company they can be very light. One named person who is responsible for the customer list. One page that says what counts as an "active customer." One automatic check that rejects an invoice dated before the order. Chapter 7 is about this, and it is the chapter I would least like you to skip.

## 3. Systems that do not talk to each other

The sales are in one system, the stock in another, the deliveries in the transport company's portal, and the customer notes in someone's inbox. Answering a question that crosses two of them takes a person half a day of copying and matching. So the question gets asked once a year.

This is called a fragmented data architecture, and its cost is mostly invisible, because nobody records the questions that were never asked. The long-term answer is a single place where the data comes together automatically. That is the subject of Part Four. The short-term answer is to do it by hand once, for one decision, to find out whether the answer is worth automating.

## 4. Tools bought and not used

Many companies already own more analytical capability than they use. The licenses are paid for. What is missing is people who are comfortable with them. So every question goes to the one colleague who "knows the system," who becomes a bottleneck, and the rest of the company waits or guesses.

This is mainly a people problem. It is solved with training, with simpler tools, and with small successes that make colleagues curious. It is not solved with another license. AI assistants help here, because they lower the skill needed to ask a question. They also raise the skill needed to judge the answer, which is why I keep returning to literacy.

## 5. The gap between knowing and doing

The last obstacle is the one that hurts most. The analysis was done, it was correct, everybody agreed, and nothing happened.

Valuable insights go unused for ordinary reasons. Nobody was named as the owner. The insight arrived the week after the order was placed. It required two departments to agree and they report to different people. It came as a forty-page document.

Closing this gap is a matter of design. Decide who will act and when, *before* you do the analysis, and deliver the result in a form that person can use on that day: a call list rather than a chart, a grid for the roster rather than a paper on queueing theory.

![The five obstacles, and where this book addresses each.](fig:barriers)

## What these have in common

Read the list again and count how many are technology problems. Perhaps one and a half: the third, and part of the second. The others are about focus, ownership, skills and follow-through.

That is why I organize my work around four pillars, and not around a product. They need to grow together, because the weakest one limits the rest.

- **People and culture.** Evidence over instinct in decisions. Teams that understand AI and are not afraid of a number that contradicts them. In-house skill, with expert guidance where needed.
- **Data management.** Clear ownership and quality checks. The understanding that bad data usually reveals a process that needs fixing. Governed access to data that has been prepared for use.
- **Analytical sophistication.** From describing to prescribing. Quick wins first, expert depth later. Confirm the gains, then iterate.
- **Systems and data readiness.** Repositories that refresh themselves. Assets that can be reused as you grow. Business context built in, so that AI can work with them.

With business value in the middle. If an initiative strengthens a pillar and you cannot say which decision will improve as a result, postpone it.

![The four pillars. Business value is what holds them together.](fig:pillars)

## A quick self-assessment

Give yourself a score from 1 to 4 on each line. There is no prize for honesty except that the exercise is useless without it.

| | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **Decisions** | By feel | Numbers looked at sometimes | Numbers expected for big decisions | Expected result written down and checked afterwards |
| **Data** | In people's heads and files | Exported by hand when needed | One agreed version of key lists | Checked automatically, with owners |
| **Analysis** | Totals | Breakdowns and causes | Forecasts and scenarios | Recommendations with a price on each option |
| **Systems** | Separate | Linked by spreadsheets | Combined on a schedule | One warehouse with shared definitions |
| **People** | One expert | A few comfortable users | Every manager reads the numbers | Managers ask for and challenge the numbers |

A small company that is somewhere around 1 and 2, with one line better than the rest, has nothing to be ashamed of. The purpose is not to reach 4 everywhere. It is to see which line is holding back the decision you care about. If your data line is at 1 and your ambition is a pricing model, start with the price list.

!!! keep "To take away"
    - The obstacles are mostly about focus, ownership and follow-through. Software fixes only a part of them.
    - People, data, analysis and systems have to advance together. The weakest sets the pace.
    - Decide who will act, and when, before starting the analysis.
