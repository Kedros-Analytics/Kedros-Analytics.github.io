# Which customers deserve your attention?

Attention is the scarcest resource in a small company. There is never enough of it for every lead, every account and every complaint, so it goes to whoever asks for it most loudly. This chapter is about directing it on purpose, at three moments: when a possible customer appears, when you decide how to treat the ones you have, and when one of them begins to drift away.

## Winning them: where should the marketing money go?

!!! decision "The decision"
    How to divide the marketing budget and the sales team's time between channels, every month, to increase the value of customers won per euro spent.

I had to face this one myself. I was working full time on a project while coordinating a team on another, and I had no time left to create content that would attract new clients. Should I pay someone to write posts for the company? Should I buy ads? I could not answer without knowing what a lead would cost, how many leads turn into opportunities and then into clients, and what an average client is worth over the whole relationship. Without those numbers, any answer would have been a guess with a budget attached.

Most small companies know how many leads they get. Fewer know what happened to them. Take a shop that receives a thousand leads a month:

| Source | Leads | Customers | Conversion |
|---|---|---|---|
| Paid ads | 500 | 10 | 2% |
| Organic search | 300 | 18 | 6% |
| Referrals | 200 | 24 | 12% |

Count leads, and paid ads are the most important channel. Count customers, and they are the least. Referrals convert six times better.

Conversion alone can mislead as well. A channel that converts fewer leads but brings customers who stay for years may be worth more than one that converts many who buy once. So you need a second number, **customer lifetime value**: the total you expect to earn from a customer over the relationship. Put the two together and you get the most useful figure in marketing, the **value per lead**. In my demo, a hundred leads produced fourteen customers worth $73,526 between them, or $735 per lead. If a channel costs $50 per lead, it is very likely worth it. If it costs $900, it is not, however many leads it brings. For a real decision, use contribution rather than revenue in the lifetime value, because it is contribution that pays for the ads.

**Where in the funnel is the problem?** The demo splits the journey into two steps. 40% of leads became real opportunities, and 35% of opportunities became customers. These two numbers have different owners. A low first number usually points at targeting: marketing is attracting the wrong people. A low second number points at the sales process: slow follow-up, an unclear offer, the wrong price. If you only look at the overall 14%, the two departments can blame each other forever.

**What is an improvement worth?** Take 500 leads a month, a conversion of 5% and an average sale of $1,000. That is 25 customers and $25,000. Raise conversion to 6% and the same leads give you 30 customers and $30,000. One point of conversion is 20% more revenue with no additional spending on leads. This is why I would look at follow-up speed before I looked at a larger advertising budget.

**What to change.** Move some budget from the weakest channel to the strongest, in steps, and measure again: referrals will not convert at 12% forever if you triple them. Agree on a response time for new leads. Record the source of every new customer, today, even if it is a single extra column in a spreadsheet, because this is the one piece of data that cannot be reconstructed later.

## Keeping them: who is actually important?

!!! decision "The decision"
    Which groups of customers get a personal contact, which get an offer, and which get nothing, every quarter, to protect the revenue you already have.

Most companies treat all customers the same. The same email, the same discount, the same win-back offer. The offer that could have brought back a large customer is spent on somebody who was never going to buy again.

The simplest useful way to separate them uses three facts you already hold: how **recently** they bought, how **frequently**, and how much **money** they spent. The method is called RFM. Score each customer from low to high on each, and combine the scores into groups with names people can use in a meeting: Champions, Loyal, At Risk, Hibernating.

In the demo, 950 customers gave this picture:

| Group | Customers | Average spend | Days since last purchase |
|---|---|---|---|
| Champions | 65 | $5,428 | 57 |
| At Risk | 116 | $4,801 | 601 |
| Need Attention | 91 | $4,629 | 1,130 |
| Can't Lose Them | 44 | $3,064 | 910 |
| Hibernating | 224 | $405 | 949 |

The Champions are pleasant to look at, and they are already buying. The interesting rows are the next three. Those 251 people, a quarter of the customer base, have spent about $1.11 million in the past, more than three times as much as the Champions. They proved that they will pay real money. And they have gone quiet.

![Past spending of Champions compared with the three groups that have gone quiet. Synthetic data.](fig:segments)

Compare them with the Hibernating group: almost as many people, a similar silence, and an average spend of $405. A blanket discount sent to everyone treats the two as equal.

There was another quiet finding in the same data. Only 84.7% of the customers had ever bought anything. About one in seven had registered and stopped there. Getting people to sign up and getting them to buy are two different problems, and a revenue report shows neither.

!!! note "Two methods are better than one"
    The demo also groups the same customers with a clustering algorithm, which finds natural groups without rules. It put 181 customers in its "high value" group, nearly three times as many as the Champions, because it included big spenders who had slowed down. Neither answer is wrong. Where a simple rule and an algorithm disagree, you have usually found the customers worth talking about.

## Losing them: who is about to leave?

!!! decision "The decision"
    Which customers to call this week, ranked by the revenue at risk, before they have left.

Recency has a weakness. Ninety days without an order means nothing for a customer who buys twice a year, and it is an alarm for one who buys every month. The remedy is to compare each customer with their *own* rhythm.

Take the days since the last order and divide by the customer's usual number of days between orders. Someone who orders every 22 days and has been silent for 72 is at 3.2 times their normal interval. Turn that ratio into a probability with a simple curve, in which twice the normal interval means a fifty-fifty chance. Then multiply by what the customer is worth in a year. The result is **revenue at risk**, in euros, for every customer you have.

The demo company sells to 285 businesses worth €6.24 million a year. Of that, €1.84 million is at risk. The most instructive line is the first one on the list. A logistics customer with 31 orders and €180,000 of total spending, which the RFM method labels "Loyal." They used to order every 22.7 days. They have been silent for 72. That single account has €70,000 at risk, more than any other, and a standard report would have said that no action was needed.

The list is short enough to use. The top ten accounts hold 23% of the revenue at risk and the top twenty hold 36%. Two people can call twenty customers in a week.

![The first ten and twenty customers on the list, as a share of all revenue at risk. Synthetic data.](fig:churn)

**Call before you discount.** The first action should be a call from the person who knows the account. It costs nothing, it does not teach customers to wait for an offer, and it tells you something the data cannot: the buyer has left, a competitor came in, the project ended, the last delivery was a mess. If you hear the last one several times, you have found a cause that belongs in Chapter 13.

**Test the offer.** If you then want to try a win-back offer, give it to half of the list and hold back the other half, as described in Chapter 8. In the demo the offer appeared to earn a 36% return, and the sample was far too small to believe it. That is normal in a small company. Repeat the test over several rounds before you make it a policy.

## How this becomes a process

Each of these three analyses is useful once. They are worth much more as a routine.

| When | What happens | Who |
|---|---|---|
| Every week | The list of new customers slipping away is refreshed. The top five are called. | Account managers |
| Every month | Conversion and value per lead by channel. One budget decision. | Owner, marketing |
| Every quarter | Customer groups are recalculated. Offers are planned per group. | Sales and marketing |

The data behind all three is the same: customers, orders, dates, amounts, and where each customer came from. Collected by hand, that is a morning of work every time, so by the third month nobody does it. Collected automatically in one place, the weekly list costs nothing and is on Maria's desk on Monday. And because the data now includes history, new questions open up. Do customers from referrals stay longer? Do those who received a late delivery order less in the following three months? The second question connects sales with logistics, and no single system in your company can answer it today.

!!! keep "To take away"
    - Judge channels by value per lead, compared with cost per lead.
    - The customers to protect are often those who spent a lot and have gone quiet.
    - Compare every customer with their own rhythm, and rank by revenue at risk.
    - Call first, discount later, and test before making it a policy.

*Go deeper:* [Lead conversion](https://mattprotopapas.github.io/2026/07/22/lead-conversion-analytics-for-small-companies/) · [Customer segmentation](https://mattprotopapas.github.io/2026/08/09/how-can-companies-profile-and-segment-their-customers/) · [Churn and win-back](https://mattprotopapas.github.io/2026/11/14/which-customers-are-about-to-leave-and-is-it-worth-winning-them-back/)
