# Doing more with what you have

"We need more people." "We need another machine." "We need another van." Sometimes that is true. Very often, though, the capacity exists and is in the wrong place, at the wrong hour or in the wrong order. This chapter covers four decisions about capacity. In all four, the demos came to the same conclusion: rearrange before you buy.

## People: how many on a Saturday?

!!! decision "The decision"
    How many people to schedule in each hour of each day, once a month, balancing wages against customers who give up waiting.

You know the café by now. Here is how the answer is found.

Each till receipt carries a time. Average them over all Saturdays and you know how many customers arrive in each hour. Each receipt also shows, or you can measure with a stopwatch, how long it took to serve. Multiply the two. On Saturday at noon, 64 customers an hour at 157 seconds each means that on average 2.8 people are busy serving at any moment.

So three people should be enough? This is where intuition fails. Customers do not arrive evenly. With three people on the shift, each is busy 94% of the time, and a small bunching of arrivals creates a queue that never quite clears. The average wait is nearly thirteen minutes. With a fourth person it almost disappears: 95% are served within five minutes.

The relationship between how busy people are and how long customers wait is not a straight line. It is flat for a long time and then rises like a wall.

![Average waiting time against how busy the staff are, calculated for three people and a service time of 157 seconds.](fig:queue)

This curve explains many arguments about staffing. At 75% busy, everything looks fine, and cutting an hour seems harmless. At 90%, one absence or one coach outside the door causes chaos. If your people are busy all the time, your customers are waiting.

The formula behind it, Erlang C, was developed for telephone exchanges in 1917. Applied to every hour of the week, it gives a grid of the people needed, which you can lay over your current roster:

- **Saturday** needed 36 staff-hours and had 36, in the wrong places. Move four of them.
- **Every weekday from five to seven** was one person short. Ten hours a week cost €140 in wages and saved about €750.
- **Friday** was scheduled like a Tuesday. It needed 35 hours and got 27.

In total, 19 more hours a week, €266 more in wages, and €2,100 of contribution recovered.

**How good should the service be?** That too can be calculated. The demo compares four promises:

![Total weekly cost, wages plus lost contribution, for the current roster and four service promises. Synthetic data.](fig:staffing)

Serving 80% within five minutes was cheapest overall. At 95% you pay for people to shorten a queue that nobody would have left. Perfect service has a price, and it is worth knowing it before promising it.

A grid is not a rota. It knows nothing about breaks, training, contracts or who has a child to pick up at four. It tells you where the hours need to be. Building a humane schedule around that is work for a person who knows the team.

## Machines: in what order should the jobs run?

!!! decision "The decision"
    Which job goes next when a machine becomes free, every day, and whether late orders justify another machine.

Ask a workshop how it orders its work and you will hear "first come, first served," or "whoever is shouting loudest." Then ask why orders are late, and you will hear "we're just busy."

The demo is a furniture workshop with three machines and 57 jobs over four weeks, running at about 90% of capacity. The same jobs were run under six different rules for choosing the next one:

| Rule for the next job | Late jobs | Total hours late | On time |
|---|---|---|---|
| First come, first served | 11 | 41.8 | 80.7% |
| Shortest job first | 7 | 24 | 88% |
| Earliest due date | 2 | 4.8 | 96.5% |
| Least time to spare | 2 | 5.3 | 96.5% |
| Most behind for its size (critical ratio) | 4 | 1.7 | 93% |
| Most valuable per hour | — | 115 | — |

Same machines, same people, same orders. In every case the whole batch was finished within a few hours of the same moment. The rule does not change how much work gets done. It changes who waits.

The last row is worth remembering. Running the most valuable work first sounds commercial, and it produced by far the worst result: the large, less profitable jobs were pushed back until they were a disaster. It is a good rule for deciding which work to *accept*. It is a bad one for deciding what to do next.

**Do we need a fourth machine?** On this evidence, no. With the better rule, a fourth machine would remove three late jobs and about one hour of lateness, and every machine would stand idle a quarter of the time. The real problem was elsewhere. The average load was 86%, but one week was at 129% and another at 113%. The solution to that is upstream: before promising a date, look at the load in that week.

## Quality: has something changed?

!!! decision "The decision"
    When to stop and investigate a machine, when to leave it alone, and whether a quality problem needs an operator or an investment.

Every production line measures things, and most use the measurement to ask one question: is this unit good or bad? The same numbers can answer a much more valuable one: *is the process still behaving normally?*

The demo is a bottling line that aims at 500 g with a tolerance of 6 g either way. Every hour, five bottles are weighed. For thirteen days the averages moved around inside their normal limits. Then for one day they were about three grams higher, outside the limits.

Nearly every bottle that day still passed inspection. A bottle at 503.5 g is well within tolerance. A company that only checks for good or bad would have shipped the entire day without noticing, and given away 3.5 g in each bottle. On a line filling 10,000 bottles a day, that drift is about 33 kg of product given away daily. The control chart from Chapter 8 showed it on the same day.

The second finding goes deeper. After the machine is repaired, is the process good enough? The measure is **process capability**, which compares the natural spread of the process with the tolerance the customer allows. Below 1, the process cannot keep within the tolerance even on its best day. Customers often require 1.33. This line was at 0.96.

The distinction between the two findings is, for me, the most useful idea in quality management:

- **Something changed.** There is a specific cause: a worn seal, a new batch of material. The operator can find it, and the chart says when it started.
- **Nothing changed, and it is still not good enough.** The process as designed varies too much. No operator can fix that by being more careful. It needs a decision by management: repair, replace, or renegotiate the tolerance.

Blaming the crew for the second is unfair and useless, and the numbers prove it. They also give you the business case. In this example about 2% of production was defective, so for a plant shipping €1 million a year that is on the order of €21,000 of scrap, rework and returns, before counting the customers who quietly leave.

You do not need a factory to use this. The same two questions work for the error rate in order entry, the time to answer a quote, or the number of returns per week.

## Vans: where from, and in what order?

!!! decision "The decision"
    Which stops go on which van each day, and, every few years, where the depot should be.

"Nikos has driven the north run for ten years." "It was the cheapest unit we could find when we started." Both decisions were made once and then repeated 250 days a year.

The demo has 38 customers around Athens. Planning the routes so that neighbors share a van, in a sensible order, took the distance from 652 to 303 km a day. That is €56,695 a year, with the same seven vans, the same depot and the same customers.

For the depot, the cheapest rent was not the cheapest option. That site cost €34,600 a year, the lowest of eight, and finished third, because the vans had to drive 70 km more each day than from the best one. Compare the *total* cost, never the rent. And the best two sites were €98 a year apart, which means the calculation has done its work and you can choose by the lease, the parking or the room to grow.

**A second depot**, closer to the customers? The driving saved about €5,000 a year, and the building cost €34,000. In this network, no. In yours, perhaps. It is a question with an answer.

One more result is worth a second look. Fuel and mileage were only 19% of the transport cost. The vans and the drivers were 81%. One of the seven vans ran at 40% of its load. The most expensive thing on the plan was a half-empty van, and the solution is to talk with a few customers about delivery days, not to drive faster.

## The common pattern

In each of these four cases, someone would have been justified in asking for money: more staff, a fourth machine, a new filling head, a second depot. In each case the analysis found a cheaper step to take first, and showed what the investment would really bring if it were still needed afterwards.

| When | What happens | Who |
|---|---|---|
| Every day | Next-job rule in use. Quality chart looked at. Overruled choices noted. | Team leaders |
| Every week | Load of the coming weeks checked before dates are promised. | Planning, sales |
| Every month | Roster compared with the requirement. | Shop or branch manager |
| When customers change by 10% to 15% | Routes re-planned. | Logistics |
| Before any capacity investment | Best use of existing capacity demonstrated first. | Owner |

I would make that last line a policy. *Nobody asks for new capacity without showing the current capacity well arranged.* It costs a few days of analysis, and it can save a machine.

!!! keep "To take away"
    - Waiting time explodes as people or machines approach full use. Leave some slack, at the right hours.
    - Changing the order of work is free. Try it before buying a machine.
    - Ask whether the process has changed, and separately whether it is good enough. The two have different owners.
    - Compare total cost, not rent. Fill the van before you optimize the fuel.

*Go deeper:* [Staffing](https://mattprotopapas.github.io/2026/10/18/how-many-staff-do-you-actually-need-on-a-saturday/) · [Job scheduling](https://mattprotopapas.github.io/2026/11/28/in-what-order-should-a-small-workshop-run-its-jobs/) · [Quality control](https://mattprotopapas.github.io/2026/08/29/how-can-a-small-manufacturer-keep-quality-under-control/) · [Depots and routes](https://mattprotopapas.github.io/2026/11/01/where-should-we-put-the-depot-and-which-routes-should-our-vans-drive/)
