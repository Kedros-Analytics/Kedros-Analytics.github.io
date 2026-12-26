# What AI is good for, and what it isn't

Two opinions about AI are common among business owners. One is that it will change everything and we are already late. The other is that it is a toy that writes polite emails. I disagree with both, and I would like to replace them with something more useful: a list of the jobs AI does well in decision making, the ones it does badly, and what you need to have in place for either.

## Three jobs

**AI as a builder.** Every data pipeline, every report, every analysis in this book is made of code. Writing code is something AI tools have become very good at. This is where I have seen the largest and most certain gains. In one of my projects for a large European company, we created an AI-assisted development process together with the team, and it now delivers more than ten times faster. For a small company the effect is even more important. Work that was not affordable at all is now a matter of days.

**AI as an analyst's assistant.** You ask a question in plain language, "how many of these did we sell last month in the north?", and receive a number or a chart. This works well under one condition, which I explain below.

**AI as an agent.** The software does not only answer. It *acts*: it sends the reminder, creates the order, assigns the ticket. This works for simple, frequent decisions with clear rules. The next chapter is about it.

And there is a job it does not do. It does not take over tactical decisions as a whole. It can prepare the forecast, calculate the options and draft the recommendation. Deciding whether to raise prices in the month your largest competitor closed a factory needs context that is not in any table, and someone who will answer for the result.

## Why AI gets your business wrong

Ask a general AI assistant about photosynthesis and it will do well, because the world has written a great deal about it. Ask it "how many active customers do we have?" and it has a problem. Nobody ever wrote down, in anything it was trained on, what *you* mean by active. Is it one order in twelve months? Do returns count? Are the two companies of the same owner one customer?

If you connect it directly to your database it will see tables with names like `CUST_MST_02` and a column called `STAT` with the values 1, 3 and 7. It cannot know that 7 means "blocked for non-payment." What it does next is the dangerous part. It does not stop. It picks the most plausible interpretation and gives you an answer, well written, with a decimal point.

An employee in their first week would say "sorry, what does 7 mean?" The assistant often will not.

![With and without a semantic layer: the same question, two very different routes.](fig:semantic)

The remedy is the **semantic layer.** It is a description of your business that sits between the data and whoever asks. It says that an *active customer* is one with at least one paid order in the last 365 days, returns excluded; that *margin* is calculated in this way; that customers relate to orders like this; that when people here say "the north" they mean these four regions. The assistant no longer invents. It looks up the definition, and the calculation is done by the system in the same way for everyone.

You began to write this layer in Chapter 7, on one page. That is why I insisted.

It has a second benefit which has nothing to do with AI. A semantic layer makes *people* agree as well. The dashboard, the monthly report and the assistant give the same answer, because all three ask the same source.

In the project I just mentioned, this was the heart of the work: one definition for every business term, measure and relationship, so that chatbots answer real business questions correctly instead of guessing.

## Good practices that already hold up

This field is young, and some of today's advice will not survive. These practices have held up so far, and most are older than AI.

**Ask it to write the analysis, not to be the analysis.** This is the most useful practical rule I know. You can paste a table into a chatbot and ask for conclusions. Or you can ask it to write a small program that does the calculation. Prefer the second. You can read the program, test it and run it again next month with the same result. Your data does not have to leave your company. And it costs a fraction, because the AI works once and not every time. The published demos in Part Three were built this way.

**Check the inputs automatically.** Everything in Chapter 7 matters more when nobody looks at each row anymore.

**Test the code.** AI writes convincing code with convincing errors. Ask it to write tests as well: cases where you know the answer. If a function calculates the days late, try it with a date before the due date, on the due date, with no date. A few examples you have worked out by hand are worth more than any amount of explanation.

**Compare with something you know.** Before you believe a new number, reproduce an old one. If the new system says that last year's revenue was €4.31 million and your accounts say €4.28 million, find out why before you go on. It is nearly always a definition.

**Keep a person responsible.** "The AI calculated it" is not an acceptable answer in a meeting. Every number has an owner with a name.

**Decide what may leave the house.** Know which tools your people use, on what terms, where the data is processed, and whether it may be used for training. Give people an approved option. If you only prohibit, they will use their private accounts.

## A guide to choosing the right tool

A large part of the frustration with AI comes from using it for work that something simpler does better.

| The task | The better tool |
|---|---|
| The same calculation every time, exactly right | Ordinary code or a formula, perhaps written by AI |
| A forecast from numbers | A statistical method, as in Chapter 12 |
| A fixed rule: "if overdue by 30 days, call" | A rule |
| Reading free text: emails, complaints, delivery notes | A language model |
| Matching messy names: "Acme Ltd" and "ACME Limited" | A language model or matching software, with a person confirming |
| Turning a question into a query | A language model with a semantic layer |
| Explaining a result to a colleague | A language model, checked by you |
| Deciding between two good options with consequences | You |

The rows in the middle are where language models are truly new. Small companies have a lot of information in text that nobody has ever analyzed: the reasons in the complaint emails, the notes from sales visits, the comments on returns. A language model can read a thousand of them and sort them into the eight causes you defined in Chapter 13. This turns text into a column, and a column can be counted, ranked and put in a warehouse. It is one of the most valuable and least advertised uses.

## Literacy is the new bottleneck

When it was hard to get an answer, few people asked, and the ones who did usually understood the answer. Now anyone can get a chart in a minute. That is progress, and it moves the difficulty to another place. The scarce skill is no longer producing the number. It is knowing whether to believe it.

I would teach every manager five questions. They work for an AI, for a consultant and for a colleague with a spreadsheet:

1. What exactly does this measure, and what is left out?
2. Compared with what?
3. How much would it move by itself, if nothing had changed?
4. What else could explain it?
5. What would we do differently if it were the opposite?

A team that asks these every time is safer with a mediocre AI than a team that asks none is with the best one.

## Real value and wishful thinking

You will be offered many AI products in the coming years. These questions separate them quickly:

- *Which decision improves, and by how much?* If the answer is about productivity in general, ask for one task and how long it takes today.
- *What happens when it is wrong?* There should be an answer. If the answer is that it is not wrong, end the meeting.
- *How will it learn what our words mean?* That is the semantic layer question. Many demonstrations look excellent because they run on tidy sample data.
- *What does it cost when everyone uses it?*
- *Can we try it on our own data for a month, with a measure we agree on now?*

Good decision making has always depended on telling fact from hype, value from loss, and opportunity from risk. Those are human abilities, and AI has made them more valuable.

!!! keep "To take away"
    - AI does three jobs well: building, answering, and acting on simple things. The first is where the gains are most certain today.
    - It does not know what your words mean. The semantic layer teaches it, and makes people agree as well.
    - Ask AI to write the analysis, then check it, keep it and run it again.
    - Use language models for language. Use statistics for forecasts and rules for rules.
