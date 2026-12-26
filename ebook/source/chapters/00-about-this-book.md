# Before you start

Every organization has data. Very few turn it into clarity.

I have spent more than twenty years in data and analytics, as a data analyst, data architect, data engineer, BI manager and consultant, for more than thirty European organizations. Most of that time was inside large companies, working alongside skilled people in all of those roles. I saw what their work makes possible: before an important decision, somebody can show the numbers, and the people deciding expect to see them.

Smaller companies make decisions that matter just as much to the people who work there. They decide how much stock to buy, who works on Saturday, which customer to call, which machine to pay for. They usually make them on experience, quickly, and with nobody asking what the last such decision was worth. For a long time that was a reasonable way to work, because the alternative cost a fortune. It no longer does. What used to need an enterprise team and an enterprise budget is within reach of a company with a few people and a set of ordinary exports from its accounting and sales systems.

This book is about how to use that change well. It is not mainly about tools, because the tools are the part that is getting easier. It is about three things that are still hard.

**Choosing the right decision to improve.** Analytics that does not change a decision has cost money and produced nothing. So every example here starts from a decision, and ends with who does what differently.

**Following a process.** A clever analysis done once is a report. The same analysis done every month, on data you trust, by a person who has the authority to act on it, is a capability. The difference between the two is a structured process, and that process is the main argument of this book.

**Building something that lasts.** Each analysis needs data, definitions and checks. If you throw those away each time, the tenth analysis costs as much as the first. If you keep them, in a data warehouse and an analytical layer that people and AI can both use, each new question becomes cheaper to answer than the last. That is where the long-term value is.

## Who this book is for

It is written for people who run small and mid-sized companies, or a function inside one: owners, general managers, and heads of finance, operations, sales or marketing. You do not need to know statistics or write code. Where a method has a name, I give it, so that you can look it up or ask for it, and then I explain what it does in ordinary language.

If you are the analyst or the IT person in such a company, you will find the business side of your work here: how to choose what to build first, how to argue for it, and how to make sure it gets used.

## How it is organized

**Part One** makes the case: what decisions are worth, which kinds of decision analytics improves, and what usually gets in the way.

**Part Two** describes the process, step by step, from a business goal to a confirmed gain, and then to the next round.

**Part Three** is the longest. It goes through the decisions that small and mid-sized companies make every week in marketing, operations and finance, with worked numbers.

**Part Four** is about systems: when to move beyond spreadsheets, what a data warehouse is for, how AI fits in, and how to pay for it sensibly.

**Part Five** is about people, routines, and a plan for the first hundred days. The appendices hold the working material: a decision canvas, a catalog of measures, a list of the data to export for each analysis, and links to the free demos.

You can read Part Three in any order. If you have a specific problem this week, such as late payments, too much stock or a promotion to judge, go straight to that chapter, then come back to Part Two before you try to make the result permanent.

!!! note "About the numbers"
    The worked examples in Part Three come from demonstration projects I have published on my blog. Each uses **synthetic data**: a computer-generated company with realistic behavior, and often with problems planted on purpose so that we can check whether the method finds them. They show how a method works and what kind of answer it gives. They are not client results, and they are not a forecast of what you will find in your own company.

    Some examples are in euros and some in dollars, as in the original demos. Company, customer and product names in them are invented. The few real projects I describe, in Chapter 26, are identified as such.

One more thing. Nothing here is a substitute for professional financial, legal or investment advice. The output of an analysis is an input to your decision. The decision is still yours, and I will argue throughout that this is how it should be.
