# Promises kept and broken

A sale is a promise. The customer remembers the order that came four days late, and the one that came on time with half the quantity, and does not much care whose fault it was. This chapter is about measuring the promises you make to customers, and the ones your suppliers make to you, because most of the time the first depend on the second.

## Are your orders arriving on time and in full?

!!! decision "The decision"
    Which carrier to renegotiate or replace, which product needs a buffer, and which warehouse to go and look at, every month, to break fewer promises.

Every logistics provider sends a monthly report, and the report says 96% on time. Meanwhile your sales team says customers are complaining. Both can be right, because they measure different things. The provider may count shipments, or only the part under its control. The customer counts lines on an order.

The measure that settles it is **OTIF**, on time and in full, calculated per order line. If an order has five lines, and four arrive complete and one is short, that order was 80% OTIF. It was not "delivered."

If you supply large retailers, you are being measured this way already, whether you know the number or not. They charge penalties based on it.

## Finding the causes

We met this distributor in Chapter 3. OTIF was 88.7% against a target of 93.3%, and €2.78 million of orders did not arrive as promised. The total tells you there is a problem. Three cuts tell you what to do.

**Split the journey.** The warehouses shipped 97.1% of lines on time, above target. Customers received 92.6% on time. The difference happened on the road. It takes one extra date, the shipping date, to stop blaming the wrong people.

**Look by place.** One site reached only 74.7%. It had 15% of the volume and a third of all failed lines. Looking deeper, its *incoming* side was in trouble: a quarter of the arriving trucks were late, and its stock records were right only 91% of the time. The problem appeared at the outgoing dock and had started at the incoming one. Another site had excellent delivery times and still missed its target, because it kept running out of stock. The same red number needed two entirely different remedies, and a motivational email to everyone would have fixed neither.

**Rank causes by money.** Every failed line was given a cause and a value. Four of ten causes made up 80% of the money.

![Causes of failed deliveries, ranked by the value of the orders affected. Synthetic data.](fig:pareto)

Now assign owners *by cause*. Stockouts belong to purchasing. Carrier delays belong to whoever manages the contract. Customs belongs to whoever prepares the documents. "Improve OTIF" belongs to nobody.

And a single product, a protective glove, accounted for more than a third of the value never delivered. A small company cannot fix everything. It can put a buffer on one glove, open one conversation with one carrier, and send someone to look at one dock.

## The conversation changes

"Your service has been slow lately" is an opinion. The answer to it will be another opinion.

"Your on-time rate on our lanes was 77.6% against 91.4% in the contract, and €494,000 of our customers' orders were late. Two of your competitors meet their target on this scorecard. Here is the list of the 35 lines." That is a different meeting.

Before you go into it, be sure that your definitions are written down and the data has been checked, because the other side will check it for you. State the days of grace. State what you excluded. If the contract does not say what "on time" means, that is the first thing to negotiate.

!!! note "What OTIF cannot tell you"
    It measures whether you keep promises, not whether you are fast. A company that promises delivery in three weeks will have an excellent score while its customers go elsewhere. Look at the delivery time you quote together with how often you keep it.

    And causes have to be recorded to be analyzed. If your system has no field for the reason a delivery failed, add one with six or eight choices. It is among the most profitable fields you will ever add.

## Which suppliers can you trust?

!!! decision "The decision"
    Which suppliers to keep, review or replace, and where a second supplier is worth its cost, once or twice a year.

Now turn around and look at the companies that make promises to you. The usual answers are that we trust the one we have worked with the longest, that this one is the cheapest, and that we have never really had a problem. The last sentence is the dangerous one. A supplier failure is a rare event with a large price.

**Score them on what costs you money.** The demo uses three criteria: price, predictability and quality, with weights that you choose. For delivery it measures *variability* and not speed. A supplier who always takes 30 days is easier to live with than one who takes 20 or 45, because it is the uncertainty that forces you to hold extra stock.

**Price in the defects.** One supplier was 20% cheaper per unit, with 7.6% of its units defective. Counting what defects cost, the advantage fell to 11%. Still cheaper, but half as cheap as the price list said.

**Compare exposure, not only size.** The category with the largest spending, €30.8 million, turned out to be a medium risk, because its supplier was as good as any alternative. Electronic components, at €18.2 million, was high: the current supplier had the best price, the worst reliability of the four available, and a 15% chance of a serious interruption in any year. Risk is the size of the category multiplied by how much better you could do.

## Is a second supplier worth it?

This looks like a matter of temperament. Cautious people want two suppliers, and commercial people want the volume discount from one. It is actually a calculation. Add up the purchase price, the defects, the extra stock, the expected cost of an interruption, and the yearly cost of managing a second supplier, for each option. Then compare.

In the demo a second supplier paid off in five of six categories, by about €260,000 a year on €91 million of spending. The gain is modest. It comes almost entirely from making the worst case smaller.

The most useful result was the **break-even probability**: how likely does a serious interruption have to be before a second supplier pays for itself?

| Category | Chance of interruption | Break-even chance | Verdict |
|---|---|---|---|
| Electronic components | 15.4% | 3.9% | Clearly worth it |
| Packaging | 10.9% | 4.9% | Worth it |
| Plastic housings | 7.1% | 5.1% | Worth it |
| Adhesives | 18.2% | 14.3% | Worth it |
| Fasteners | 11.5% | 10.4% | Too close to call |
| Aluminium | 11.8% | 41.2% | Stay with one |

Look at how this changes the discussion. Nobody knows the exact chance that a supplier will fail next year. But you do not need the exact number. For electronic components you only need to agree that it is more than one in twenty-five. For aluminium, that it is less than four in ten. Most people around the table can agree on both in a minute.

I use this trick everywhere. **When you cannot estimate a number, calculate how large it would have to be to change your decision, and ask whether that is plausible.**

Start small. The recommended share for the second supplier was about 5% of the volume. The purpose is to have a qualified alternative that knows your products and answers your calls, before the bad month arrives.

!!! note "The result depends on the assumptions"
    When I raised the cost of managing a second supplier from €15,000 to €40,000, it paid in only three categories of six. When the second supplier could take over only a fifth of the volume in an emergency, it paid in one. Try your own numbers before you quote mine.

## How this becomes a process

| When | What happens | Who |
|---|---|---|
| Every week | Failed lines get a cause. Customers with a late order are told before they ask. | Customer service |
| Every month | OTIF by site and carrier. Four largest causes, each with an owner. | Operations |
| Every quarter | Scorecard meeting with each logistics partner. | Operations, purchasing |
| Twice a year | Supplier scorecard. One second-source trial. | Purchasing |

Look at the data this needs: orders, shipments, deliveries, stock, supplier receipts. In most companies that is at least three systems, and one of them belongs to somebody else. This is often the use case that first justifies a small data warehouse, because the money is visible and spreadsheets cannot keep up with joining the three. In Chapter 26 I describe what this looks like in a global company. The questions there are the same ones.

!!! keep "To take away"
    - Measure OTIF per order line, from your own data, with written definitions.
    - Split the journey, look by place, rank causes by money, and assign owners by cause.
    - Judge suppliers on predictability and defects as well as price.
    - If a number is unknowable, work out what it would have to be to change your mind.

*Go deeper:* [OTIF and 3PL tracking](https://mattprotopapas.github.io/2026/09/07/are-your-orders-arriving-on-time-and-in-full/) · [Supplier scorecards and risk](https://mattprotopapas.github.io/2026/11/21/which-suppliers-can-a-small-business-trust/)
