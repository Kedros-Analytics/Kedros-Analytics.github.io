# What sells together, and what really earns

Once you know which customers matter, the next question is what to offer them. This chapter looks at the product range from two sides: which products belong together in the customer's mind, and which of them actually make you money. The two questions are usually asked in different departments. They should be asked together, for a reason that will become clear at the end.

## Reading the receipts

!!! decision "The decision"
    Which products to place together, suggest together or bundle, every quarter, to sell more to the customers who are already in the shop.

Every receipt is a small piece of evidence about how your products relate to each other. Bread next to butter. Pasta next to its sauce. Most companies collect this automatically and never look at it again.

People do have ideas about what belongs together, and the ideas are often right. They only cover the combinations somebody happened to think of. A shop with thirty products has 435 possible pairs, and one with five hundred has over a hundred thousand. A computer checks all of them in seconds, with a method called market basket analysis. It reports three numbers for each combination:

- **Support:** how common is it? The share of all baskets that contain the combination.
- **Confidence:** how reliable is it? Of the baskets with the first product, how many also have the second?
- **Lift:** is it real? How many times more likely is the second product than it would be in an average basket? Above 1 means a genuine connection. A product that is in half of all baskets will appear next to everything, and lift corrects for that.

The demo simulates a small grocery with 3,000 baskets and finds 71 rules. Some of the strongest:

| Combination | Support | Confidence | Lift |
|---|---|---|---|
| Butter and jam → bread | 2.4% | 100% | 10.9 |
| Diapers and baby wipes | 6.6% | 69% to 86%, by direction | 9.0 |
| Pasta and tomato sauce | 6.0% | 65% to 86%, by direction | 9.3 |
| Beer → chips | 4.6% | 36% to 43% | 3.3 |

The second row says "by direction," and that is where the opportunity is. People who buy wipes also take diapers 86% of the time. People who buy diapers take wipes only 69% of the time. So nearly a third of the customers who buy diapers walk past the wipes, although the two are strongly connected. The higher number in the other direction suggests the gap can be narrowed.

**What is it worth?** If a shelf change or a prompt at the checkout closed half of that gap, this small shop would sell about 23 more packs of wipes in six months, for about $115. I am giving you that number because it is honest. One rule in one small shop is worth very little. The case for this analysis rests on three other things: there are dozens of rules, a real business has more volume, and acting on a rule costs almost nothing. You move a shelf. You add a line to a product page.

**What to change.** Export three to six months of receipts. Ignore combinations found in fewer than 1% or 2% of baskets. From the rest, choose three to five in which the product being *pulled along* has a good margin. Make them visible for thirty days, then measure how often they are bought together, compared with before and with a shop or a week where you changed nothing.

## The best seller that loses money

!!! decision "The decision"
    Which products to grow, reprice, fix or drop, once a year and before the next purchase order, to earn more from the same space.

"The product being pulled along has a good margin." Do you know which ones do?

Ask an owner which product makes the most money and they will usually name the best seller. In the demo, a distributor with 38 products and €7.33 million of revenue, **three of the four biggest sellers lose money.** They bring in €1.7 million, nearly a quarter of the business, and lose €96,750. The top five products by revenue account for 42% of sales and 1.6% of the profit.

This can stay hidden for years, because of how costs are usually shared out. Most companies know their gross margin, the price minus the purchase cost. That leaves out two costs which grow with every unit sold. The first is *returns*: the revenue goes back and only part of the product can be resold. The second is *handling*: the minutes to pick, pack and ship, and again when something is returned.

Take a tent that sells for €21.59 and costs €14.80, a respectable margin of 31%. But 12.8% of the tents come back and each takes 5.3 minutes to handle. After those two costs, the tent contributes €2.78, about 40% of what the margin promised.

Then comes overhead: the rent, the supervisors, the returns desk. The common method is a flat percentage of sales, 15% here. It is simple, and it is wrong in a predictable direction. It charges too little to bulky, awkward products and too much to compact, easy ones. The alternative is to split overhead into a few pools and share each by what causes it: handling costs by handling minutes, space costs by space used, and only the rest by revenue. This is a light version of activity-based costing, and it takes an afternoon.

For the tent, the overhead goes from €59,054 to €111,650. It ends the year with a loss of €60,927. Two of the three big loss-makers would have looked *profitable* under the flat percentage. The usual method did not only get the amount wrong. It got the sign wrong, and the company kept reordering.

![Revenue and profit of the four biggest sellers. Three of them lose money. Synthetic data.](fig:products)

I call these products busy fools, an old expression. They are the most dangerous items in a range, because nobody questions them.

## Fix, shrink or drop?

A loss does not automatically mean the product should go. The right action depends on *where* it stops making money, and this is a point where a careless spreadsheet gives expensive advice.

**Loses money on every unit, before any rent.** The tent contributes €2.78, and each one causes €3.79 of handling overhead. Each sale makes things worse, and more volume makes them worse still. Dropping it is worth about €18,000 a year and frees the space.

**Covers its own costs but not its share of the rent.** The chew toy, second in revenue, loses €5,142 after overhead. If you drop it, though, the rent stays. Its positive contribution disappears and the whole company is poorer. It is also 4% short of its break-even volume. A small price rise, cheaper packaging or fewer returns would fix it. So fix it.

**Far from break-even, but positive per unit.** The bird feeder is 31% short. It needs a real change, or less space.

The final step is to ask what the space could earn instead. When space is the limit, rank products by **margin per unit of space** and give the best ones room to grow until you reach what the market will buy. In the demo, the same warehouse with a different mix could earn up to €350,000 more a year, 29% of today's profit. Treat that as a ceiling. It assumes your estimates of demand are right and that customers who came for a dropped product will buy another. The direction is more reliable than the size.

## Why the two analyses belong together

Here is the reason I put them in one chapter. Products are not independent. Before you drop the bird feeder, look at the receipts. If the customers who buy it also take the most profitable seed mix in the same order, the feeder is doing a job that its own line in the accounts does not show. The profitability analysis says "drop." The basket analysis says "wait."

This happens constantly, and it is a practical argument for having your data in one place. When sales receipts, returns, handling times and purchase prices live in four systems, each department optimizes with the part it can see. When they come together, the person deciding sees the whole product.

| When | What happens | Who |
|---|---|---|
| Every quarter | Product pairs are refreshed. Three are tested for thirty days. | Sales |
| Every quarter | Contribution per product after returns and handling. New loss-makers are flagged. | Finance, purchasing |
| Once a year, before buying | Full range review: grow, fix, shrink, drop. Basket check before any drop. | Management team |

!!! keep "To take away"
    - Receipts tell you which products belong together. Act on pairs where the second product has a good margin.
    - Revenue is not profit. Charge each product with its returns, its handling and its space.
    - Drop what loses money on every unit. Fix what nearly breaks even. Rent does not go away when a product does.
    - Look at the baskets before you cut the range.

*Go deeper:* [Market basket analysis](https://mattprotopapas.github.io/2026/08/03/how-can-a-small-company-use-market-basket-analysis/) · [Product profitability](https://mattprotopapas.github.io/2026/12/05/which-of-your-products-actually-make-money/)
