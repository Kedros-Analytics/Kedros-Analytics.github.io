# Stock: how much, when, and why so much?

For a company that holds physical goods, stock is usually one of the largest amounts of money it owns, and the least examined. It is wrong in two directions at once. The warehouse is full, and the product the customer wants is not there.

Three questions belong together here, and they are often asked by three different people. *What will sell?* is a sales question. *How much should we order, and when?* is a purchasing question. *How much money should be tied up in all this?* is a finance question. The answer to each is an input to the next.

## What will sell next month?

!!! decision "The decision"
    Which products can be ordered straight from a forecast, which need a person's judgment, and how much buffer each one needs, every month.

Ask the person who places the orders and the answer is "about the same as last month," or "a bit more, Christmas is coming." Sometimes that is right. But the order goes in weeks before the sale, and each error turns into an empty shelf or a pallet that stays until spring.

A forecast for a small company does not have to be sophisticated. The demo uses three methods that have been in textbooks for decades:

- **Same week last year.** Good for strongly seasonal products.
- **Average of the last eight weeks.** Good for products without a season, and for products whose level has changed.
- **Holt-Winters**, which follows level, trend and season together. Good for products with a clear pattern and at least two years of history.

What matters more than the method is a fair test. Hide the last three months, let each method forecast them blind, and compare with what really happened. It is the only honest way to know how a method works on *your* products.

On thirty products, no method won everywhere:

![Average forecast error on thirty products: one method for all, compared with the best method for each. Synthetic data.](fig:forecast)

The most useful output was not the forecast. It was knowing how wrong each forecast tends to be, because that sorts the range into three groups:

- **Easy** (3 products): wrong by 9% on average. Order from the forecast.
- **Moderate** (18 products): 22%. Order from the forecast, with a sensible buffer.
- **Hard** (9 products): 40%. The forecast is a starting point. A person has to look.

This tells the purchasing manager where to spend their time: on nine products and not on thirty.

**Watch the direction, not only the size.** One product had an average error of 28%, which sounds acceptable. But the error was nearly always in the same direction, and following the forecast would have meant ordering over a fifth too much, every week, for three months. This is called bias. Check it before each order. It is the systematic mistake, and systematic mistakes are the ones that fill warehouses.

**Tell the forecast what you know.** Weeks with a promotion were forecast with an error of 49%, and ordinary weeks with 25%. The sales history knows nothing about next month's campaign. The person who planned it does. Keeping the promotion calendar next to the forecast costs nothing, and those numbers show what it is worth.

## How much to order, and when?

!!! decision "The decision"
    For each product, at what level to reorder and how much, and which products deserve close attention.

Three classic ideas do most of the work.

**Not all products deserve the same care.** Sort them by the money that flows through them in a year. In the demo, the top half of the products represented 80% of the value, and the bottom quarter represented 5%. This is called ABC analysis. Give the A products tight control and frequent review. Give the C products a simple rule and forget them. Nobody should spend the same time on a fastener worth $50 a year as on a component worth $2 million.

![Share of products and share of value in each class. Synthetic data.](fig:abc)

**Reorder at a level, not at a feeling.** The *reorder point* is what you expect to sell while you wait for the delivery, plus a buffer. Two products with the same sales can need very different levels: one with a supplier who needs three days, and one with a supplier who needs sixty.

**Choose the buffer on purpose.** *Safety stock* depends on how uncertain demand is, how long and how reliable the delivery is, and how often you are willing to run out. The last one is a business decision. Being in stock 99% of the time costs much more than 95%. For your best product it is worth it. For the fastener it is not.

There is a fourth, the *economic order quantity*, which balances the cost of placing an order against the cost of holding stock. Use it as a sanity check. Suppliers' minimum quantities and truck sizes usually decide the matter in the end, and if the calculated quantity is too small to bring you back above your reorder point, order more or order more often.

## What a better forecast buys

Now connect the two. The buffer protects you from what you *cannot* predict. If you ignore the forecast, you treat every movement in demand as uncertain, including the ones that happen each year at the same time. If you have a forecast, you only need a buffer against its error.

In the demo, sizing the buffer by forecast error needed 20% fewer units of safety stock, about €46,000 less stock at list price, with the same service. The average hides the interesting part. For the easy products the buffer fell by 58%, and for the hard ones by 15%. For seven products it *rose*, because the forecast was worse than expected. That is also a useful message. Something is driving those products that the sales history does not contain. Find out what.

A round number for a sense of scale: a company with €1 million in stock, where 10% is excess, can release €100,000 without removing a single product from its range. That is a one-time release of cash. For a small company it can be the difference between negotiating with the bank and not needing to.

## How much money should be in stock at all?

!!! decision "The decision"
    Where to release money from stock and where to invest more, by product group, warehouse or business unit, every quarter.

The finance question sits one level above. Holding stock has a cost: the money tied up, the space, the risk that it goes out of date. Not holding it also has a cost, in lost sales and disappointed customers. Somewhere between them is a level where the total is lowest. For each part of the business you can ask whether you are above it or below it.

The demo looks at 142 business units. On average nothing is alarming: 66 days of stock, 48 days to be paid by customers, 44 days to pay suppliers. That gives a **cash conversion cycle** of 70 days, the time between paying a supplier and being paid by a customer.

Then look at the units one by one. Only 22 of the 142 are near their best level. 57 hold too much, about $99 million in total. 63 hold too little, by about $89 million. The two errors nearly cancel in the total, which is why the balance sheet looked healthy.

![Too much here, too little there, and a total that looks fine. Synthetic data.](fig:workingcapital)

You probably do not have 142 business units. You have product groups, or two warehouses, or a shop and a webshop. The lesson is the same: **never manage stock by its total.** "Reduce stock by 10%" is an instruction that hurts the units that were already short and barely touches the ones that were overflowing. "Release from these four groups and invest in those two" is a decision.

The softest number here is the cost of running out, because nobody records the sale you did not make. Estimate it, note the assumption, and treat the result as a way to find where to look first.

## How this becomes a process

| When | What happens | Who |
|---|---|---|
| Every month | Forecast refreshed. Person reviews the hard products and adds promotions. Bias checked. | Purchasing with sales |
| Every week | Reorder list: products below their level, A products first. | Purchasing |
| Every quarter | Reorder levels and buffers recalculated. ABC classes updated. | Purchasing |
| Every quarter | Stock by group, compared with its best level. Release here, invest there. | Finance |

This is a good example of an analysis that dies without a system. The formulas are easy. Doing them for two hundred products every month by hand is not, so the reorder levels are calculated once, typed into the ERP, and are wrong within half a year. When sales history, stock and supplier delivery times flow into one place automatically, the levels refresh themselves. The person who used to calculate can now do what only a person can do, which is to ask why July had a spike.

It is also a natural place for an agent, later. Reordering a C product when it reaches its level is a small, frequent, reversible decision with clear rules. That is exactly the kind worth delegating, as we will see in Chapter 21.

!!! keep "To take away"
    - Test simple forecasts on your own hidden data. Use the best one per product.
    - Knowing how wrong the forecast is tells you how much buffer you need and where a person should look.
    - Give A products attention and C products a rule.
    - Manage stock by group. Totals hide opposite mistakes.

*Go deeper:* [Demand forecasting](https://mattprotopapas.github.io/2026/10/05/how-can-a-small-business-forecast-demand-for-next-month/) · [Inventory control](https://mattprotopapas.github.io/2026/07/27/inventory-control-for-Small-and-Medium-companies/) · [Working capital in inventory](https://mattprotopapas.github.io/2026/08/27/how-much-working-capital-should-be-tied-up-in-inventory/)
