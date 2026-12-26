# The warehouse: a memory for your company

A data warehouse is a place where copies of the data from your different systems come together, are checked, are given common names and are kept. It is not where you run the business. You run the business in the ERP, the till and the webshop. The warehouse is where you *understand* it.

If the word sounds too large for your company, think of it as a memory. Your operational systems are like a person who is very good at today. They know the current stock, the current address, the current price. Ask them what the stock was on the first of March, or what this customer was paying before the last price change, and many of them cannot tell you. They have overwritten it. A warehouse remembers.

## Why memory is worth money

Think of how many decisions in Part Three depended on history. The forecast needs two years or more. Price sensitivity needs the prices actually charged and the weeks on promotion. The rhythm of each customer needs all their orders. Control limits need a year of ordinary weeks. Checking whether an investment paid off needs the forecast you made two years ago.

None of that can be bought later. If you begin to store it today, in two years you will have two years of history. If you begin in two years, you will have none. This is the strongest argument I know for starting early and small: **the value of a warehouse grows by itself, simply because time passes.**

## What happens inside

There are many products and many opinions, but the idea is stable. The data passes through three rooms.

![From source systems to decisions, through three rooms.](fig:warehouse)

**The first room keeps the data as it arrived.** Nothing is corrected. If someone asks where a number came from, you can always go back to the original. In our jargon this is called the *bronze* layer.

**The second room cleans and connects.** Here the rules from Chapter 7 are applied. Impossible rows are set aside and reported. The customer who is "ACME Ltd" in one system and "Acme Limited" in another becomes one customer. Dates look the same everywhere. This is the *silver* layer.

**The third room is arranged for questions.** The data is organized in the way people think about the business: *facts*, which are things that happened, such as an order line, a delivery or a payment; and *dimensions*, which are the things you ask about, such as customer, product, supplier, place and date. "Sales by product by month," "late deliveries by carrier," "overdue invoices by customer" are then all the same kind of question. This is the *gold* layer.

You may hear this called a medallion architecture, and the platform a lakehouse. The names change from time to time. The three rooms do not: *as it arrived, cleaned and connected, arranged for questions.*

## The handful of tables that matters

In Chapter 17 we found that fifteen decisions rest on about eight basic tables. That is your design. For a small company, the third room can look like this:

| Things that happen (facts) | Things you ask about (dimensions) |
|---|---|
| Order lines | Customer |
| Deliveries | Product |
| Invoices and payments | Supplier |
| Stock, one snapshot a day | Place (shop, warehouse, depot) |
| Purchases received | Date |
| Expenses | Employee or team |

Begin with one or two rows of the left column, the ones that your first proven decision needs, and with the dimensions they touch. Add a row when a new decision needs it. Never add a table because it might be useful one day.

**A daily snapshot of the stock** deserves a special mention. It is one small table and it takes minutes to set up. Almost no operational system keeps it. Without it you cannot answer "how often were we out of stock last year?", and every sales figure is suspect, because a product that sold nothing may simply not have been on the shelf.

**And keep the changes.** When a customer moves from one sales region to another, or a product changes category, do not overwrite the old value. Add a new one with a date. Otherwise last year's results change every time you reorganize, and nobody will understand why.

## The third use is free

Now to the economics, which is why I care about this more than about the technology.

The first use of a warehouse pays for the plumbing, and it feels expensive. Suppose it is the delivery scorecard from Chapter 13. You connect orders, shipments, deliveries and products.

The second use needs customers and invoices. Half of the data is already there. You add two tables and you have the collections list.

The third use, customers who are slipping away, needs customers, orders and dates. **All of it is already there.** The question can be answered in a day. And something new has appeared that was not planned: you can now ask whether customers who received late deliveries order less, or pay later. No system could have told you, because it is not a question about deliveries or about payments. It is a question about your business.

![The same tables serve one decision after another. Dots mark the tables each decision uses.](fig:reuse)

This is what I mean when I say that analytical systems are *assets*. A report is used up when it has been read. A clean, connected customer table is used by every question that comes after it. It behaves like a well-built road and not like fuel.

## Other returns that rarely appear in the business case

**One version of the truth.** The argument about whose number is right goes away, and the meeting starts where it should: what do we do?

**Quality that is watched.** Checks that run each night find the wrong price on Tuesday and not at year-end.

**Independence from people.** What Eleni knew is now in the system, documented, and she can go on holiday.

**Independence from vendors.** When you replace the ERP, the history stays.

**Value in the company itself.** I would expect a bank, an investor or a buyer to look differently at a business that can answer their questions the same afternoon.

**Readiness for AI.** An assistant can only be as good as what it can read. We come to this next.

## Cloud, in practical terms

Until not long ago, a warehouse meant buying servers and hiring someone to look after them. Today it is a service that you rent. You pay for storage, which is cheap, and for computing, which you use for minutes a day. You can start small and grow, and someone else does the maintenance and the backups.

For a small company I would look for these properties, whichever product you choose:

- You pay for what you use, and you can set a limit on spending.
- It connects to the systems you already have without custom programming.
- Your reporting tool and your AI tools can read from it.
- You can choose where the data is stored, for example within the EU.
- You can export everything in an open format. If leaving is difficult, think twice.
- Someone in your area knows it. The best technology that nobody around you understands is a bad choice.

If your company already works with one large provider's office tools, its data platform is often the natural place to look first, because identities, permissions and reports fit together. In my projects I have worked with Microsoft Fabric, Databricks and Snowflake, among others. Any of them can do what this chapter describes. For a small company, so can much simpler things: a single database and a few scheduled scripts already make a perfectly respectable warehouse.

!!! note "Costs that surprise people"
    Rented computing has one danger. A badly designed report that refreshes too often can cost more than the rest of the platform. Set spending alerts on the first day. Refresh once a night unless a decision really needs it more often. Good design pays here: in one of my projects, restructuring the data models improved report performance relative to capacity cost by more than four times.

## What a first version looks like

For one proven decision, a first version is modest: two or three source systems, a nightly load, a dozen checks, four to six tables in the third room, one report. It should take weeks and not quarters. If a proposal on your desk is for eighteen months and starts with "phase one: load all data," ask which decision will be better at the end of the second month. If the answer is unclear, change the proposal.

!!! keep "To take away"
    - The warehouse is your company's memory. History cannot be bought later, so start small and start early.
    - Three rooms: as it arrived, cleaned and connected, arranged for questions.
    - Build only the tables that a proven decision needs. The third use is nearly free.
    - Set spending limits, refresh nightly, and make sure you can leave.
