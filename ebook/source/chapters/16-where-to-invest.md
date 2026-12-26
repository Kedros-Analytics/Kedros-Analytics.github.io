# Where to put the money

Sooner or later there is money to invest and more ideas than money. A production line, a bigger warehouse, new vans, solar panels, a new system. Every sponsor believes in their project, and each case is told as a story. "This will modernize the plant." "This department hasn't had an investment in years." None of these are wrong. They just do not answer the question of whether the project will make the company richer or poorer.

## One measure for every proposal

!!! decision "The decision"
    Which investment proposals to fund and which to refuse, once or twice a year, by the value they add and not by who presents them best.

The measure is **net present value**, NPV. Take all the money the project will bring in future years, reduce each amount because money later is worth less than money now and because it might not arrive, add it up, and subtract what the project costs. If the result is positive, the project adds value. If it is negative, it destroys value, however good the presentation was.

The rate at which you reduce future money is your cost of capital: roughly, what your lenders and owners expect to earn given the risk. If you do not know yours, ask your accountant, and test the decision with a rate a few points higher and lower.

Two other measures are more popular, and both can mislead when used alone.

**Payback** asks how quickly you get the money back. It is easy to understand, and useful as a check on risk. It ignores everything that happens after the payback date.

**Rate of return** (IRR) gives a percentage. People love percentages. But a percentage says nothing about size.

## Twenty proposals

In the demo, a company receives twenty proposals. Look at three of them:

| Project | Investment | Rate of return | Value added (NPV) | Decision |
|---|---|---|---|---|
| Renewable energy | $1,605,144 | 20.4% | $311,531 | Accept |
| R&D facility | $621,155 | 29.5% | $229,956 | Accept |
| Automation robotics | $1,931,581 | 5.1% | −$599,517 | Reject |

The R&D facility has the highest return of all twenty. It would win most meetings. The energy project adds 35% more value because it is bigger. If you can afford both, do both. If you rank by percentage and the money runs out, you may end up funding the smaller gain.

The robotics project was the largest request, and the worst. Size and quality are unrelated.

In total, eleven projects were worth funding: $11.24 million, creating $1.30 million of value. The nine others asked for almost the same amount and would have destroyed $2.31 million. A company that funds everything, because each story was good, does not end up a little lower. It turns a gain of $1.30 million into a loss of about $1.01 million.

![Value created by funding the eleven good projects, all twenty, or only the nine others. Synthetic data.](fig:capital)

When you argue for this kind of discipline, use the second half of that sentence. The value you *avoided losing* is usually more persuasive than the value you gained.

## Look again at the marginal ones

An accept is not always an accept. Three of the approved projects were only just positive, and they had something in common. Their yearly income never fully repaid the investment within the life of the project. They came out ahead only because of the value of the equipment when it is sold at the end.

This is a legitimate result, and it is fragile. If you are wrong about the resale price in eight years, the project is a loss. So look at *why* a project is positive and not only at whether it is. Then ask what I call the three uncomfortable questions:

1. What single assumption, if wrong, would turn this negative? How sure are we of it?
2. What would we do with this money otherwise?
3. If we say no, what actually happens?

## A one-page form is half of the benefit

The analysis is only as good as the forecasts that go into it, and sponsors are optimists. You cannot remove that, but a common form helps a great deal: the amount, the useful life, the yearly income and costs, the resale value, the assumption that matters most, and the name of the person who will be asked about it in two years.

Then apply the checks from Chapter 7 to the forms themselves. In the demo, four proposals were rejected before any calculation. One had a negative amount. One had three years of income for a project of six years. One had a discount rate of 85%. Errors like these are easy to make at eleven at night before the deadline, and just as easy to miss.

And look back. A year or two later, compare the forecast with what really happened. Hardly anyone does this. After two rounds you will know who in your company forecasts well and by how much the others need to be discounted. Proposals also become more careful as soon as people know that someone will look.

## Investing in products and space

Not all investments come as proposals. Every meter of shelf you give to one product is an investment that another product did not get. Every euro of stock is a loan to a supplier's product. Chapters 10 and 12 were, in that sense, also about capital allocation, and they use the same principle: rank by **value per unit of whatever is scarce**.

- If money is scarce, rank projects by value added per euro invested.
- If space is scarce, rank products by margin per square meter.
- If machine hours are scarce, rank orders by margin per hour, when *accepting* them.
- If your own time is scarce, and it usually is, rank your decisions the same way.

## A word about surplus cash

If you have cash beyond the buffer from Chapter 15, you or your advisor will think about where to keep it. I will not advise on that. It is a matter for a licensed professional who knows your situation. But there is a lesson in portfolio analysis that applies to every forecast in this book, so let me borrow it.

The classic method, which goes back to Harry Markowitz in 1952, looks for the mix of assets with the best expected return for a given level of risk. In my demo I generated eight artificial assets with *known* true returns, and then estimated the returns from three years of daily history, as one would do in reality. One asset had a true return of 15.7% a year, among the best. The estimate from its history was **minus 21%**. Another was mediocre, at 4.2%, and its history showed 24%.

Three years of daily data, hundreds of observations, and the conclusion was backwards. The method was correct. The past was simply noisy, and any program that optimizes on noisy history will build on the noise with complete confidence.

Remember this when somebody shows you a precise recommendation from an impressive tool, including an AI. Ask how much history it is based on, and how different that history could have been by luck. The more a method *optimizes*, the more it depends on what you feed it.

The other half of the lesson is more cheerful. Combining things that do not move together reduces risk. In that example every mix on the efficient line was better than any single asset. That holds for customers, for suppliers and for sources of revenue, and not only for shares.

## How this becomes a process

| When | What happens | Who |
|---|---|---|
| Any time | Proposals arrive on one form. | Anyone |
| Once or twice a year | All proposals ranked together by NPV. Marginal ones discussed. Refusals explained. | Management team |
| A year after each approval | Forecast against reality. | Finance, sponsor |

Ranking all proposals *together* is the most important word in that table. When they are decided one by one, as they arrive, each is compared with nothing, and the money goes to whoever asks first.

!!! keep "To take away"
    - Use value added in euros as the deciding measure. Use payback and percentages as supporting information.
    - Decide on proposals together, on one form, and look back afterwards.
    - Rank by value per unit of whatever is scarce: money, space, machine hours, your time.
    - Be most careful with precise recommendations built on short histories.

*Go deeper:* [Capital projects](https://mattprotopapas.github.io/2026/08/08/how-can-companies-decide-which-capital-projects-to-fund/) · [Portfolio optimization](https://mattprotopapas.github.io/2026/08/07/how-can-investors-use-portfolio-optimization/)
