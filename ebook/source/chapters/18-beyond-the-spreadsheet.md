# Beyond the spreadsheet

Let me begin the technical part of this book by defending the spreadsheet. It is the most successful analytics tool ever made. Everyone has it, everyone can read it, and it is where most good ideas in a company are tried first. Every demo behind Part Three writes its results to an Excel workbook, on purpose, because that is something a manager can open.

So the question is not how to get rid of spreadsheets. It is which jobs they should stop doing.

## Four jobs in one file

A typical company spreadsheet does four things at once:

1. It **stores** data, pasted in from somewhere.
2. It **defines** the business, in formulas. What counts as late is hidden in cell H7.
3. It **calculates**.
4. It **presents**.

For the fourth job, and for trying things out, it is excellent. The first two are where trouble comes from. When the data is a copy, nobody knows how old it is. When the definitions live in formulas, there are as many definitions as there are files.

You can tell that a spreadsheet has taken on too much by the way people talk about it:

- "Which version is the right one?"
- "Don't touch that sheet, only Eleni knows how it works."
- "The numbers are from last month. I'll update it when I have time."
- "Finance has a different figure."
- "It takes me two days every month."

Each of these sentences has a cost. The last has one you can calculate.

## The hidden cost of doing it by hand

Think about what happens when an analysis is a success. The first time, someone spends a few days on it. The owner likes it and asks for it every month. Then the next analysis is a success as well.

Each success adds a permanent task. After a year or two, your most capable analyst spends the first ten days of the month copying, pasting, matching customer names and fixing dates. They have no time for the next question. You hired a brain, and you are using it as a cable between two systems.

What usually happens next is quieter. The analyses are not cancelled. They are refreshed a little less often, then "when needed," and after a while they are a file from last spring. The company believes that it has a process for reorder levels, and it has a memory of one.

In Chapter 22 I put numbers on this. The short version is that manual work grows with every analysis you add, while a shared system costs more at the start and then grows slowly.

## Signs that it is time

I would not recommend a data platform to every company. A business with one shop, one system and three regular questions can live happily with exports and a well-organized workbook for years.

It is time to think about something better when several of these are true:

- The same data is prepared by hand more than twice a month.
- An important question needs data from two or more systems.
- Two reports have given different answers to the same question in a meeting.
- A regular analysis depends on one person being present.
- You have confirmed gains from at least two analyses, and you would like to keep getting them.
- You want to use AI on your own data, and the honest answer to "which data?" is "several files."

The fifth point is the one I insist on. **Confirmed value first, system second.** The loop in Chapter 5 puts automation last for a reason.

## Steps, not a leap

You do not jump from a workbook to an enterprise platform. There are sensible stages, and it is fine to stop at any one of them.

![Stages of data infrastructure for a growing company. It is fine to stop at the stage that fits.](fig:stages)

**Stage 1: orderly files.** Raw exports in one folder and never edited. Definitions on one page. One workbook per analysis, which reads from the raw files and does not contain pasted data. This costs nothing and prevents half of the problems above. You can do it this week.

**Stage 2: scripted preparation.** The cleaning and the checks are done by a small program and not by hand. This is what my demos are: generate or load, validate, analyze, write the workbook. An AI assistant can write such a program for you, and a person can run it with one command. The big gain is that it does the same thing every time and leaves a list of what it rejected.

**Stage 3: a small warehouse.** The data from your main systems lands automatically every night in one database, is checked, and is organized into the basic tables. Reports read from there. This is the point where the work stops growing with every question.

**Stage 4: a shared analytical layer.** Definitions live in one place, on top of the warehouse. Every report and every AI assistant uses the same ones.

**Stage 5: AI-powered decisions.** Assistants answer questions, and agents take care of simple, frequent decisions inside limits you set.

Notice that each stage preserves what came before. The checks you wrote at stage 2 are the checks that run at stage 3. The page of definitions from stage 1 is the beginning of stage 4. Work done in the right order is never thrown away.

## What about buying a tool?

Your accounting or sales software probably has reports built in, and may now have an AI assistant too. Use them. They are the cheapest option for questions that live inside *one* system.

Their limit is the boundary of the system. The accounting package does not know which deliveries were late. The delivery portal does not know which customers stopped ordering. As we saw in Chapter 17, the most valuable questions cross those lines.

There is a second limit. If your definitions and your history live inside a vendor's product, you lose them when you change vendors. Systems for running the business come and go every ten years or so. The history of your business should outlive them. That alone is a good reason to keep a copy of your own data in a place that you control.

!!! keep "To take away"
    - Keep spreadsheets for exploring and presenting. Take away the storing and the defining.
    - Every successful manual analysis creates a permanent task. That is how capable people become cables.
    - Move up one stage at a time, after the value has been confirmed.
    - Your history should belong to you and not to a software vendor.

!!! try "Try this"
    List the regular reports in your company and write next to each how many hours a month it takes to prepare. Add them up. Most owners have never seen this number.
