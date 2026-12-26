# What I bring back from large companies

The examples in Part Three were synthetic. The three in this chapter are real. They are projects I worked on for very large companies, which I describe without their names. I include them because the principles in this book are the ones I have used at that scale, and because large companies have already paid for some lessons that you can have for free.

## One: a control tower for deliveries

A Fortune Global 500 company ships products all over the world, through many logistics partners. It needed to know, market by market and partner by partner, whether deliveries arrived on time and in full, and if not, why. Performance was spread across regions and providers, and there was no single place to see it. At the same time, growing volumes of data were making the existing reports slower and more expensive to run.

*What was built.* A balanced scorecard and a delivery dashboard, with a "loss tree" that breaks every point of lost performance down into its causes. A reporting pack that scores each main logistics partner on shipping, delivery, and stock accuracy, with root causes attached. And, underneath, a restructuring of the data models.

*What changed.* Teams see which markets and partners fall short, and do not have to wait for customers to complain. Effort goes to the causes that cost the most. Conversations with partners are based on facts. Reports became 2.25 times faster while the capacity to run them cost 2.15 times less.

**What a small company can take from it.** Almost every element has a small version: OTIF from your own data, causes ranked by money, a scorecard for each carrier. That is Chapter 13. The lesson I would underline is the last one. The large gain in cost came from *tidying the data model*, not from buying more capacity. When something is slow and expensive, look at how it is arranged before you buy a bigger one. We saw the same with the café, the workshop and the vans.

## Two: one view of a growing business

One of the 500 largest companies in Europe was expanding its network of charging stations for electric vehicles in several markets. Management needed to see how much the stations were used, how often they were available, what they earned, and how each market was developing. The data behind the answers had to move to a modern platform without interrupting the reports the business relied on each day.

*What was built.* I led the migration to a lakehouse in Microsoft Fabric with the three rooms from Chapter 19: raw, cleaned, arranged for questions. On top of it is a semantic model with shared definitions, and reports. Automated quality checks run inside the pipelines.

*What changed.* There is one view of the business, comparable across markets. Business analysts answer their own questions and do not wait for a new report. Problems in the data are found before they reach the people who decide.

**What a small company can take from it.** Three things. The full *history of changes* was kept, so that past results stay stable when something is reorganized. Even simple-sounding measures needed a definition: how do you calculate the availability of a charger from its status messages, and how do you divide a charging session that runs across several hours? Your business has questions like these too. Settle them once. And the quality checks were set up *with the business* and not for it, because only the business knows what is impossible.

## Three: data that AI can work with

Another of Europe's 500 largest companies wanted its sales teams around the world to act on the right opportunities at the right time, guided by AI in a new application. Which customers should I meet? Which opportunities should I pursue? Where does this order stand? How well stocked are our products at this customer? It also wanted chatbots that would answer such questions *correctly*.

*What was built.* A data architecture organized by business area, a semantic layer prepared for AI in which each term, measure and relationship has one definition, and the pipelines that feed more than ten AI use cases. In parallel, we developed a way of working in which the team itself uses AI to design and build, and coached people until everyone could.

*What changed.* Account managers receive information and recommendations they can act on. The chatbots answer from defined terms and do not guess. The team delivers more than ten times faster.

**What a small company can take from it.** The visible part is the chatbot. What makes its answers right is out of sight: definitions, quality and structure. If someone offers you the chatbot without the rest, you now know what to ask. And the gain in speed came from a *process* that included AI, with coaching, checks and standards. Giving everyone a license would not have done it.

## What large companies would envy

It would be a mistake to conclude that a small company should imitate a large one. You have advantages they would pay a great deal for.

- **You can decide in a day.** In a large company, agreeing on the definition of "on time" can take months. You need one lunch.
- **You can see the whole chain.** The person who buys, the one who sells and the one who collects sit in the same corridor.
- **You have few systems.** Three sources to connect, not three hundred.
- **You know your customers by name.** When the list says that one of them is slipping away, someone knows why.
- **You have little to replace.** No twenty-year-old warehouse that nobody dares to touch.

What you did not have was the money for a team of specialists to do the technical work. That was the real barrier, and it is the one that has come down.

What remains is the part that never depended on size: choosing the right decision, checking the data, acting on the result, looking back honestly and doing it again. Large companies find that difficult too.

## A last word

I began with a café and a sentence: "it's always been three." I hope you now hear such sentences differently. Not as mistakes. Most of them were good decisions once. They are places where your company stopped asking, and where asking again might be worth something.

You do not need a strategy for this, or a platform, or permission. Choose one sentence this week. Put a number next to it. See what you would do differently. If the answer is "nothing," you have spent an afternoon and gained some confidence. If the answer is "something," do it, and check whether it worked.

Then choose the next.

I would be glad to hear how it goes. If you would like to talk through your first decision, the last page tells you how to reach me.
