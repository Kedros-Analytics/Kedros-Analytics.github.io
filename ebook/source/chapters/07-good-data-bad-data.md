# Good data, bad data

Every demo I have published includes a step that no reader ever asks for. Before any analysis runs, a small program reads every row of the data, compares it against a set of rules, rejects the rows that break one, and writes down why. Only then does the analysis begin.

It would be easier to leave it out. I keep it because in real projects it is where the first useful finding usually appears, and because an analysis built on unchecked data has a particular way of failing: it looks exactly like a good one.

## What bad data does to a decision

In the demos the errors are planted on purpose, so the *rate* of errors tells you nothing about your company. The *types* are the ones that turn up in real systems, and the interesting column is the last.

| Example | Rows rejected | A typical error | What it would have caused |
|---|---|---|---|
| Deliveries | 214 of 2,954 | Three product records were wrong | 94 order lines depended on those three products, and fell with them |
| Café tickets | 1,560 of 77,941 | 198 tickets stamped outside opening hours | Phantom customers at 3 a.m., and staff rostered to serve them |
| Weekly sales | 95 of 4,681 | Negative sales, impossible dates | A forecast quietly learning from a week with minus 45 units |
| Prices | 201 of 6,657 | Revenue that is not price × units | A price sensitivity that looks precise and means nothing |
| Campaign | 201 of 10,001 | Recipients in neither group | A third, invisible group in a two-group test |
| Invoices | 55 of 1,796 | Paid before they were issued | A distorted collection time, the number your bank looks at |
| Customers (B2B) | 16 of 301 | Missing industry, zero orders | 15 real customers missing from the call list |
| Workshop jobs | 4 of 61 | Processing hours that are not a number | A job promised to a customer and never scheduled |

Read the last three rows again. Bad data does two kinds of harm. It distorts averages, which is the harm everyone thinks of. It also makes real things disappear. A customer missing from the list cannot be saved. A job missing from the schedule will be late. In the delivery routing example, two genuine customers were dropped from the plan because of a mislabeled record and a blank name. If nobody reads the rejection report, those two customers simply never get a delivery slot.

So rejecting a bad row is half of the job. The other half is a person who looks at the list of rejected rows and repairs them at the source.

## Six rules that catch most of it

You do not need special software to begin. These six checks can be done in a spreadsheet, and any AI assistant can write them for you in a few minutes.

1. **Required.** The field cannot be empty. An invoice without a customer, a ticket without a time.
2. **Possible.** The value has to be able to exist. No negative prices, no 31 February, no return rate of 140%.
3. **Recognized.** The value has to be on the agreed list. If "Delivery" is not a transaction type you offer, a ticket with that type is a mistake. If the product code is not in the product list, the order line has nowhere to go.
4. **Consistent.** Fields have to agree with each other. Paid date after invoice date. Delivered quantity not greater than shipped quantity. Revenue equal to price times units.
5. **Unique.** The same thing should appear only once, including when it is written slightly differently. In the expense example, invoice 0028-2026-24001 and invoice 0028/2026-24001 were the same bill, paid twice.
6. **Plausible.** Possible, but strange. A discount rate of 85%. A service time of over an hour in a café. These need a person to look, and the check's role is to ask.

The fourth is the most productive and the least used. Most systems check single fields when you type. Very few check whether the fields make sense together.

!!! note "Checks are not infallible"
    In the supplier example, the program correctly rejected one supplier with a defect rate of 180%, and then let a duplicate company through, because the original record carrying the same code had already been rejected. Automatic checks catch most problems and not all. Somebody who knows the business still has to read the first page of the result and say "wait, why is this company here twice?"

## Data problems are process problems

When you find a pattern in the rejected rows, resist the temptation to just clean them. Ask why they exist.

*Fourteen customers with a first purchase before their registration date.* The staff at the counter register customers after the sale, when there is time. The date in the system is the date somebody caught up. If you want to measure how long new customers take to buy, you need to change what happens at the counter.

*Invoices with no actual delivery date.* The transport company has it, and nobody asked for it. That is a clause in the next contract.

*A percentage typed in the wrong place.* The input form accepts anything. That is a five-minute fix, and it prevents the error forever.

Each of these improves the business and not only the data. The missing delivery date means nobody could have known whether promises were kept. Data quality work feels like housekeeping. Done this way, it is one of the cheapest forms of process improvement you will find.

## Agree on what the words mean

The second source of trouble has nothing to do with errors. The data is correct and people disagree about it, because the same word means different things.

What is "on time"? In my delivery demo, a delivery within two days after the promised date counts. Many contracts allow no days at all. Move that one setting and the headline measure changes, with not a single van driving differently.

Other words that start arguments: *customer* (anyone registered, or anyone who has paid?), *active* (bought within a year, or a quarter?), *revenue* (before or after returns, with or without tax?), *margin* (before or after delivery costs?), *late* (after the due date, or after the reminder?).

Write the definitions down. A page is enough to start: the term, the definition in one sentence, the formula if there is one, and the name of the person who can change it. In the 18-tab workbook of the delivery demo, the last tab holds nothing except definitions. It is the least glamorous and the most important. The first thing a supplier does when shown a scorecard that will cost it money is to ask how "on time" was defined.

That page has a second life. When you later connect an AI assistant to your data, it will need to know what "active customer" means in *your* company. No language model was trained on that. The page of definitions grows into what is called a semantic layer, and Chapter 20 explains why it decides whether an AI gives you answers or inventions.

## Light governance for a small company

Large organizations have governance councils. You need four names and four habits.

**Names.** One owner each for customers, products, suppliers and finance data. The owner is a business person. They decide the definitions, and they receive the list of rejected rows.

**Habits.**

- New codes are created by one person, not by everyone.
- The checks run automatically whenever data is loaded, and the report goes to the owner.
- Every result states what was excluded. "Based on 1,741 invoices; 55 excluded, list attached" is a sentence that builds trust.
- Personal data stays where it belongs. If an analysis does not need names, remove them before it starts. Know who can see what, and keep in mind that data protection rules, GDPR in Europe, apply to a company of ten people as well.

## Good enough is a real standard

Finally, do not let this chapter become a reason to wait. The question is never "is the data perfect?" It is "is it good enough for this decision?"

You can check by asking how wrong the data would have to be to change what you do. In the depot example the best site was €19,828 a year cheaper than the worst, and only €98 cheaper than the runner-up. The data was certainly good enough to rule out the worst site. No data in the world would be good enough to choose between the first two, and it does not matter. Pick the one with the better lease.

!!! keep "To take away"
    - Check before you analyze: required, possible, recognized, consistent, unique, plausible.
    - Bad data distorts averages, and it also makes real customers, jobs and costs disappear.
    - Ask what process produced the error, and repair that.
    - Write down what your words mean. You will need that page again when you bring in AI.
    - "Good enough for this decision" is the standard.
